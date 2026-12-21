# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LIC1 Network Disaster Recovery Plan.docx

[Open the file](output/LIC1%20Network%20Disaster%20Recovery%20Plan.docx) · Word document, 381 KB

Loss of the Long Island City data center and recovery to NJ2, Piscataway. Draft for the Risk Committee, Wednesday 22 July 2026. Replaces the 2021 plan, which is withdrawn.

#### Summary for the Committee

**If LIC1 were lost at 02:30 this Sunday, payments, registers and pharmacy systems would be back in just under five hours at most stores.** The last of 47 stores would be back after 14 hours. Pharmacy claims would be down until Wednesday morning. We would lose about 25 minutes of data.

**The Tier 1 objective is not met today.** Two of the nine Tier 1 services, the directory and internal DNS, would be back within the four hours allowed. The Committee was told in November that the objective was met. That exercise timed only the starting of applications: the team was already in the room, LIC1's sign-on servers stayed up, partners were simulated and no owner confirmed a service. BC-02 counts from the loss until the owner confirms.

| **Service**                  | **Objective** | **Down, first users** | **Down, all users** | **Data lost**            | **Down, after items 1 to 8** |
|------------------------------|---------------|-----------------------|---------------------|--------------------------|------------------------------|
| Card payments                | 4 h           | 4 h 45                | 14 h 00             | 25 min (limit 5)         | 3 h 50                       |
| Register central services    | 4 h           | 4 h 45                | 14 h 00             | 25 min (limit 15)        | 3 h 50                       |
| Pharmacy dispensing          | 4 h           | 4 h 50                | 9 h 30              | 25 min (limit 15)        | 3 h 55                       |
| E-prescriptions              | 4 h           | 5 h 25                | 5 h 25              | 25 min (limit 15)        | 3 h 55                       |
| Pharmacy claims              | 4 h           | 77 h 45               | 77 h 45             | 25 min (limit 15)        | 3 h 35                       |
| Online shop                  | 4 h           | 4 h 55                | 4 h 55              | 25 min (limit 30)        | 4 h 00                       |
| Directory and sign-on        | 4 h           | 3 h 30                | 3 h 30              | 25 min (limit 15)        | 2 h 35                       |
| Refill portal and app        | 12 h          | 5 h 05                | 28 h 15             | 25 min (limit 30)        | 4 h 10                       |
| Warehouse management         | 12 h          | 4 h 50                | 4 h 50              | 25 min (limit 15)        | 3 h 55                       |
| Loyalty and coupons          | 12 h          | 4 h 50                | 14 h 00             | 25 min (limit 60)        | 3 h 55                       |
| CCTV central viewing         | 12 h          | 52 h 15               | 52 h 15             | None held                | 28 h 15                      |
| Finance, payroll, scheduling | 72 h          | 52 to 53 h            | 52 to 53 h          | 25 min (limit 4 to 24 h) | 28 to 29 h                   |

Times are in hours and minutes. Green meets the objective; red does not. "All users" includes the 47 stores, and customers whose networks still hold our old address. Data loss after item 6 is expected to be about 4 minutes. The figures assume an untested sign-in to our DNS provider works. If it does not, the shop, refill portal and e-prescriptions wait until Monday evening.

While payments are down, registers accept credit offline up to \$50 a ticket for 24 hours. They cannot take PIN debit, EBT, SNAP or WIC. Pharmacies can hand out only what is already in the will-call bins.

##### What holds us back

- **Nobody can change the NJ2 switches at first.** Four NJ2 devices obey only sign-on servers that are in LIC1. Each takes 50 minutes in the cage to recover.

- **The firewall has one engineer and no deputy.** Jose Morgan cannot reach NJ2 before 04:35. The services that everything else needs wait for him.

- **47 of 186 stores have no path to NJ2,** 24 of them with a pharmacy. 38 can be moved by mobile SIM and 9 must be visited.

- **NJ2 keeps one internet line, not two.** The second, listed as diverse, ends in the LIC1 building. We may plan 800 Mbps on the line left. Our services need up to 1,219. Nine services are held back or moved to the night for about two days.

- **Our public addresses do not work from NJ2.** The DNS master is in LIC1, and two pharmacy partners accept only LIC1 addresses.

- **The nightly data warehouse load fills the link to NJ2,** so every copy falls behind between 01:00 and 05:00. At other hours the loss would be under 4 minutes. At worst, at 04:00, it would be 45.

##### What must be put right, in order

|     | **Work**                                                                                                           | **Proposed date** | **What it changes**                           |
|-----|--------------------------------------------------------------------------------------------------------------------|-------------------|-----------------------------------------------|
| 1   | Plan, passwords and telephone list in the cage; badges; second name with Tristate; own sign-in at the DNS provider | 24 July           | Staff can start. Removes the untested sign-in |
| 2   | NJ2 addresses accepted by ScriptBridge and NorthPoint                                                              | 30 July           | Claims: 77 h 45 to 4 h 30                     |
| 3   | Public names set to expire in 5 minutes                                                                            | 24 July           | Refill portal: 28 h to about 5 h for all      |
| 4   | NJ2 switches corrected, **and** a firewall deputy near NJ2                                                         | 31 July           | 55 minutes off every service. Payments 3 h 50 |
| 5   | 47 stores given a path to NJ2, pharmacies first                                                                    | 14 Aug            | Last store: 14 h to under 4 h                 |
| 6   | Data warehouse copied separately                                                                                   | 14 Aug            | Data loss: 25 minutes to about 4              |
| 7   | Equipment for the faster Tristate line, then a test                                                                | End Aug           | Held services: 52 h to 28 h                   |
| 8   | Second internet line moved off the LIC1 building                                                                   | Order by 31 July  | NJ2 keeps two lines                           |
| 9   | Full exercise on the planning case                                                                                 | 31 Oct            | Shows whether the new figures hold            |
| 10  | Standing directory at NJ2, storage deputy, LIC1 address rights                                                     | Design by 30 Sept | Adds up to 40 minutes of margin               |

**After items 1 to 8 we expect all nine Tier 1 services to meet four hours, but five of them with 10 minutes or less to spare.** The shop would have none. I recommend that the objective is not reported as met until item 9 has shown it. CCTV viewing and store software images would still miss 12 hours.

**A hurricane would be different.** LIC1 stands in evacuation zone 1, below flood level, with its fuel pumps in the cellar. We would have warning and should move to NJ2 before the storm. A planned move loses no data and takes about three hours at a time we choose (section 5.2).

**The Committee is asked to** approve the plan; approve the work and its order; accept the list of services held back (section 4.2); and ask owners to review ten ratings that are lower than a service depending on them (section 7).

#### How to use this plan

**In the cage,** go to section 3. Find your name in the table in section 3.2, then work from the step cards in section 3.4. Write the time you start and finish on each card.

**Declaring officers and the duty manager,** use section 2.

| **Part** | **Content**                                                                     |
|----------|---------------------------------------------------------------------------------|
| 1        | Basis: what the plan covers and who owns it                                     |
| 2        | Calling the plan into use                                                       |
| 3        | Recovery: order, people and step cards 4 to 21                                  |
| 4        | Running from NJ2, and step cards 22 to 26                                       |
| 5        | Lesser events, and events we can see coming                                     |
| 6        | Return to a primary site                                                        |
| 7        | Which objectives are met on approval                                            |
| 8        | What must be put right                                                          |
| 9        | Testing                                                                         |
| A to D   | Addresses; contacts; the 47 stores to move; assumptions and conflicting records |

The workbook "LIC1 Recovery Schedule and Figures" holds the timed schedule, all 39 services, all 188 store records and the working behind each figure. Step numbers match.

#### 1. Basis

| **Item**                 | **Plan**                                                                                                                                        |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **Owner**                | Sharon Murray, Vice President, Infrastructure (assumed; see Appendix D)                                                                         |
| **Event that starts it** | Loss of LIC1, or of contact with it, that cannot be put right within the Tier 1 objective                                                       |
| **Who decides**          | Any two of the Chief Operating Officer, Sharon Murray and Jacob Brown (BC-02 4.2)                                                               |
| **Planning case**        | Total loss of LIC1 without notice at 02:30 on a Sunday. No access, and nothing in the building works (BC-02 2.1). Times use Sunday 19 July 2026 |
| **Recovery site**        | NJ2, 200 Circle Drive North, Piscataway, cage 14, as collected on 6 July 2026. Nothing has been changed there                                   |
| **Leads the work**       | Sharon Murray as recovery director; deputy Jacob Brown. In the cage, Leilani Robinson until 04:30, then Arjun Walker; deputy Lucas Ortiz        |
| **Not covered**          | Evacuation and injury (SF-01)                                                                                                                   |
| **Kept**                 | Printed copy in cage 14, and with each person in Appendix B. The intranet copy is lost with LIC1                                                |

##### Approval

| **Name**      | **Position**                   | **Signature** | **Date** |
|---------------|--------------------------------|---------------|----------|
| Sharon Murray | Vice President, Infrastructure |               |          |
| Jacob Brown   | Director, Business Continuity  |               |          |
|               | For the Risk Committee         |               |          |

#### 2. Calling the plan into use

##### 2.1 From loss to declaration

| **Clock**    | **Who**                             | **Action**                                                                                                                                                                               |
|--------------|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **02:30**    | \-                                  | LIC1 is lost. Recovery time starts now.                                                                                                                                                  |
| **02:45**    | Duty manager (Step 1)               | Escalate to the three declaring officers. Call out all seven staff in Appendix B. Warn Raritan that staff are coming and that Lucas Ortiz's badge has expired. Open the conference call. |
| **by 03:30** | Any two declaring officers (Step 2) | Decide. Say the words below. The duty manager writes down the time and both names.                                                                                                       |
| **03:30**    | Larry Petrov (Step 3)               | Make the binding calls in 2.3.                                                                                                                                                           |

**Declaration:** "LIC1 is lost. We declare the LIC1 recovery plan in force at \[time\]. Recover to NJ2."

**Declare if** two or more Tier 1 services are down, LIC1 cannot be reached or entered, and nobody can say that service will be back by 06:30. Waiting costs more than declaring: each minute of delay is a minute on every service.

**Before declaration** staff may travel, enter the cage, attach cables and read settings. Outside parties may be warned. Nobody changes anything at NJ2, and no order or form is sent (BC-02 4.3).

##### 2.2 Keep LIC1 from coming back by itself

If LIC1 regains power while NJ2 is live, two copies of the business would run at once. At declaration Larry Petrov asks Tristate and Meridian not to restore any LIC1 circuit without his word. Marvin Watson asks the landlord to keep power off our floor. Step 7 also shuts the inter-site link at NJ2.

##### 2.3 Step 3: calls at declaration

Lead: Larry Petrov, by telephone from home. Deputy: Jose Morgan for ScriptBridge and Jacob Brown for the others. **Nobody else can place the Tristate order,** because Table D-1 names only him. If he cannot be found, the line stays at 1 Gbps and the held services stay off.

| **Time**      | **Call**                           | **Say**                                                                                                                                                                                                    | **Done** |
|---------------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| **03:30**     | ScriptBridge, emergency form       | Replace 198.51.100.170 with 203.0.113.170. Ask when the form was received. The four hours run from then. Ask them to hold scripts until we call.                                                           | ☐        |
| **03:40**     | Tristate Network Operations Center | "This is a Recovery Order under Schedule D of TFN-MSA-0917 for circuit TFN-DIA-55119." Confirm by email **within one hour**. Ask whether the 10 Gbps hand-off keeps the addresses 192.0.2.1 and 192.0.2.2. | ☐        |
| **03:50**     | Anchor DNS, telephone support      | Open account recovery by identity check now. This is the fallback if Step 13 cannot sign in. It takes one business day.                                                                                    | ☐        |
| **03:53**     | Paylane operations desk            | We will connect from 203.0.113.172, which is already on your list.                                                                                                                                         | ☐        |
| **03:56**     | Tristate and Meridian              | Do not restore any LIC1 circuit without Larry Petrov's word.                                                                                                                                               | ☐        |
| **Mon 08:00** | NorthPoint service desk (Step 23)  | Replace 198.51.100.171 with 203.0.113.171. Two business days.                                                                                                                                              | ☐        |

##### 2.4 What stores are told at 03:30

Jacob Brown sends this through Store Operations by telephone: "Central systems are down. Take credit offline up to \$50. Do not take PIN debit, EBT or WIC. Pharmacies: hand out will-call only, and ask prescribers to telephone urgent scripts. Use the analog line. Most stores should be back soon after 07:00. Stores on the list of 47 will be called."

#### 3. Recovery

##### 3.1 The shape of the night

(picture: Timeline by person from 02:30 to 08:00. Payments are confirmed at 07:15, after the 06:30 limit.)

Planned times for the first hours. Red steps set the time at which payments return. Dotted lines show travel. Numbers are step numbers.

The red chain is: declare, firewall rules, directory, database, payment switch. The firewall waits for Jose Morgan at 04:35. If he is early, everything after him is early. If he is late, everything is late by the same amount.

##### 3.2 Who does what, and when

| **Step** | **Work**                                  | **Lead**                                                 | **Deputy**         | **Planned**    |
|----------|-------------------------------------------|----------------------------------------------------------|--------------------|----------------|
| 1        | Escalate and call out                     | Duty manager                                             | Next duty manager  | 02:30 to 02:45 |
| 2        | Decide and declare                        | Two declaring officers                                   | Third officer      | 02:45 to 03:30 |
| 3        | Outside calls                             | Larry Petrov                                             | See 2.3            | 03:30 to 04:00 |
| 4        | Promote storage copies                    | Leilani Robinson                                         | None on site ¹     | 03:30 to 04:05 |
| 5        | Regain control of CORE-1                  | Terrence Gutierrez                                       | Lucas Ortiz        | 03:35 to 04:25 |
| 6        | Regain control of EDGE-1                  | Lucas Ortiz                                              | Arjun Walker       | 03:45 to 04:35 |
| 7        | LIC1 ranges on CORE-1                     | Arjun Walker                                             | Lucas Ortiz        | 04:30 to 04:55 |
| 8        | CORE-2: control, then ranges              | Terrence Gutierrez, then Arjun Walker                    | Lucas Ortiz        | 04:25 to 05:30 |
| 9        | **Firewall: recovery rules**              | Jose Morgan                                              | **None**           | 04:35 to 05:05 |
| 10       | Firewall: recovery addresses              | Jose Morgan                                              | **None**           | 05:05 to 05:20 |
| 11       | Store hubs                                | Lucas Ortiz                                              | Terrence Gutierrez | 04:55 to 05:15 |
| 12       | **Directory, sign-on, DNS, time, RADIUS** | Leilani Robinson                                         | None on site ¹     | 05:05 to 05:45 |
| 13       | Public DNS                                | Arjun Walker                                             | Terrence Gutierrez | 05:45 to 06:30 |
| 14       | **Database, message bus, keys**           | Leilani Robinson                                         | Systems on-call    | 05:45 to 06:35 |
| 15       | Move 38 stores by SIM                     | Terrence Gutierrez, Lucas Ortiz; Arjun Walker from 06:30 | Each other         | 05:15 to 09:00 |
| 16       | **Payment switch**                        | Payments on-call                                         | None named         | 06:35 to 07:00 |
| 17       | Register central services                 | Stores on-call                                           | None named         | 06:35 to 07:00 |
| 18       | Pharmacy, certificates, claims, gateway   | Pharmacy and Systems on-call                             | None named         | 06:35 to 07:40 |
| 19       | Price file, catalog, shop                 | Digital on-call                                          | None named         | 06:35 to 07:10 |
| 20       | Tier 2 services                           | Each on-call team                                        | None named         | 05:45 to 07:35 |
| 21       | Visit 9 stores                            | Lucas Ortiz, Terrence Gutierrez                          | Arjun Walker       | 08:45 to 16:15 |

¹ The systems on-call rota works only by VPN, which returns in Step 12. If Leilani Robinson cannot attend, Steps 4 and 12 stop. Put her on the telephone with Arjun Walker in the cage. If Jose Morgan cannot attend, Arjun Walker works Steps 9 and 10 from the cards with Jose on the telephone. Bold steps set the time at which payments return.

##### 3.3 Rules in the cage

- **Bring** photo ID, a laptop with a terminal program, a console cable and a USB stick. Use your own mobile for calls.

- **One person to a device.** The CORE-1 and EDGE-1 recoveries run at the same time. Nothing live depends on them yet. That is why EDGE-1 is done now: later, the restart would cut off every store.

- **Expect a pause of up to 6 seconds after each command.** The device is trying LIC1 first. Do not restart it.

- **Do not arm 198.51.100.128/25 on the edge routers.** The exercise report says they are ready to announce it. Tristate discards it, and other networks reject it. This plan uses 203.0.113.x instead.

- **Remote hands** can fit cables and cycle power within 30 minutes. They do not sign in to equipment.

- **If a step runs 15 minutes over,** tell the cage lead. Steps marked "None" for deputy come first for help.

(picture: Diagram of the NJ2 path: Tristate line, EDGE-1, VLAN 900, firewalls and hubs, core switches, LIC1 server ranges.)

NJ2 in recovery. All store, public and VPN traffic uses the Tristate line and NJ2-EDGE-1.

##### 3.4 Step cards

Times at the top right are the plan. Text in this type is typed exactly: show clock.

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

#### 4. Running from NJ2

##### 4.1 One line, 800 Mbps

(picture: Bar chart of hourly traffic. All services peak at 1,219 Mbps at 17:00. Carried services stay at or below 797 Mbps.)

Internet traffic by hour on the 1 Gbps line. Measured 95th percentile, 8 June to 5 July 2026.

BC-02 allows 80 percent of the committed rate, which is 800 Mbps. With the services below held back, the busiest hour, 17:00, reaches 797. There is no room for anything else between 16:00 and 18:00. After the line is raised to 2 Gbps the limit is 1,600 and everything fits.

##### 4.2 What is held back

| **Service**                           | **Rated** | **Why this one**                                                                                                                     | **Until**              |
|---------------------------------------|-----------|--------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| CCTV central viewing (S16)            | Tier 2    | Store recorders keep 30 days. 131 Mbps, the largest steady load. Can run 01:00 to 10:59 and 19:00 to 21:59 if Asset Protection asks. | Tuesday 06:45          |
| Digital signage (S17)                 | Tier 4    | Screens loop the last playlist.                                                                                                      | Tuesday 06:45          |
| Data warehouse (S32)                  | Tier 3    | Forecast falls back to last week's.                                                                                                  | Tuesday 06:45          |
| Finance ERP (S14)                     | Tier 3    | 72-hour objective.                                                                                                                   | Tuesday 06:45          |
| Payroll (S13)                         | Tier 3    | Runs Tuesday; needs S12 and S14. Bank repeats last week's file on request.                                                           | Tuesday 07:15          |
| Scheduling and time clock (S12)       | Tier 3    | Clocks store punches for 7 days.                                                                                                     | Tuesday 06:45          |
| Vendor-managed inventory portal (S38) | Tier 3    | 72-hour objective.                                                                                                                   | Tuesday 06:45          |
| Intranet (S31)                        | Tier 4    | 14-day objective.                                                                                                                    | Tuesday 06:45          |
| Store software images (S18)           | Tier 2    | No fixed hour. Moved to 23:00 to 07:59, not stopped.                                                                                 | Night of Sunday, 23:00 |

CCTV and store software images are Tier 2 and will miss their 12 hours. They are held because stores trade without them, while loyalty, also Tier 2, touches 61 percent of baskets. **The nightly cloud backup is not held.** While we run from NJ2 it is the only second copy of our data.

**If the 10 Gbps equipment is late,** switch on payroll, finance, time clock, data warehouse, vendor portal and intranet from 19:00 to 10:59 only. They fit in those hours. CCTV does not fit at the same time. This keeps the 72-hour objectives.

##### 4.3 Dates that will not wait

| **When**              | **What happens**                                                                                                        | **Who acts**                         |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Sunday 04:40          | Tristate needs the email that confirms the Recovery Order (one hour after the call)                                     | Larry Petrov                         |
| Monday 02:30          | Stores still cut off can no longer take offline credit. ScriptBridge starts failing held scripts if Step 18 is not done | Terrence Gutierrez; Pharmacy on-call |
| Monday 08:00          | NorthPoint desk opens. Order the new inter-site link and the 10GBASE-LR optics                                          | Larry Petrov                         |
| Monday 14:30          | Stores run short of fresh food (1.5 days of stock) if the warehouses are not shipping                                   | Distribution                         |
| Tuesday               | Payroll run. If the line is not raised, run it after 19:00, or ask the bank to repeat last week's file                  | Human Resources                      |
| **Wednesday 01:30**   | **Public DNS stops if Step 13 is not done.** Anchor keeps its copy for 72 hours from the last transfer                  | Arjun Walker                         |
| Sunday 26 July, 02:30 | Store time clocks are full (7 days)                                                                                     | Human Resources                      |
| Tuesday 18 August     | Decide on a permanent 2 Gbps line (day 30)                                                                              | Sharon Murray                        |
| Sunday 18 October     | Tristate's raised rate ends (90 days). The line falls back to 1 Gbps                                                    | Larry Petrov                         |

##### 4.4 Every day

- **08:00 and 20:00, network lead:** line traffic by hour; tunnels on HUB-1 and HUB-2; core, firewall and hub pairs both healthy. If any hour passes 800 Mbps, hold back the next service in the list: VPN for staff who are not on call first, then loyalty, with the owner's agreement.

- **06:00, systems lead:** last night's cloud backup finished and one file was restored from it.

- **09:00, Sharon Murray:** call with owners. Services down, stores down, next 24 hours.

- **No changes** at NJ2 except those in this plan or agreed on the 09:00 call.

##### 4.5 People

Everyone will have been up since 02:45. Rest starts on Sunday morning, so that each person has at least six hours off before the next turn.

| **When**                     | **In the cage**                                   | **Resting or away**                                                                                         |
|------------------------------|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Sunday, to 14:00             | Arjun Walker, Jose Morgan                         | Leilani Robinson rests from 08:00. Lucas Ortiz and Terrence Gutierrez visit stores from 08:45, then go home |
| Sunday, 14:00 to 22:00       | Leilani Robinson; Systems on-call by VPN          | Arjun Walker, Jose Morgan                                                                                   |
| Sunday 22:00 to Monday 08:00 | Arjun Walker, Jose Morgan                         | All others                                                                                                  |
| From Monday, 08:00 to 20:00  | Lucas Ortiz, Terrence Gutierrez, Leilani Robinson | Arjun Walker, Jose Morgan                                                                                   |
| From Monday, 20:00 to 08:00  | Arjun Walker, Jose Morgan; Systems on-call by VPN | All others                                                                                                  |

Jose Morgan is the only firewall engineer, so he may be called at any hour. Book six desks and hotel rooms near Piscataway at declaration (Marvin Watson).

##### 4.6 Where we are weak

- **One internet line.** If Tristate or EDGE-1 fails, every service stops. The inter-site link and this line use the same cable into NJ2 (TFN-P-402), so there was never a spare.

- **No second site.** The cloud vault, kept for 35 days, is the only other copy. A loss of NJ2 would mean a rebuild from it. We have no tested time for that. NJ2 itself has 72 hours of standby power.

##### 4.7 Step cards 22 to 26

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

#### 5. Lesser events, and events we can see coming

##### 5.1 Lesser events

| **Event**                                           | **What to do**                                                                                                                                                                | **Differences from the plan**                                                                                                                                                                                        |
|-----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **LIC1 loses power or cooling, but can be entered** | Declare if nobody can promise service within the Tier 1 objective. Start Steps 4 to 8 while deciding who shuts LIC1 down.                                                     | Shut LIC1 down cleanly and let the copies catch up. Loss can be near zero. Turn off its internet lines before Step 11.                                                                                               |
| **LIC1 loses both internet lines; inside works**    | All stores are cut off, so the Tier 1 clock runs. Call the carriers. Declare if there is no firm repair time when the officers decide, at the latest one hour after the loss. | Sign-on servers still answer through the inter-site link, so the 50-minute recoveries fall away. First correct the two lines (Step 5, item 6) on all four NJ2 devices. Only then shut the inter-site link in Step 7. |
| **LIC1 loses the sign-on servers only**             | Do not declare. Change no NJ2 device until they are back.                                                                                                                     | Edison showed this in March 2025.                                                                                                                                                                                    |
| **Inter-site link lost**                            | Do not declare. Call Tristate.                                                                                                                                                | Data at NJ2 grows old by one minute a minute. Pause the data warehouse load when the link returns.                                                                                                                   |
| **NJ2 lost**                                        | Do not declare. LIC1 runs on without a recovery site. Check the cloud backup the same day.                                                                                    | \-                                                                                                                                                                                                                   |
| **False start: LIC1 returns before Step 16**        | The officers may stand down. Discard the NJ2 copy, reverse Steps 7, 9, 10 and 11, and restart replication.                                                                    | After Step 16, NJ2 has live sales. It is then too late: use section 6.                                                                                                                                               |

##### 5.2 A storm or flood with warning

LIC1 is in evacuation zone 1. The street is 9 feet above datum and the base flood level is 11 feet. The generators are on the roof, but their fuel tanks and pumps are in the cellar, where 14 inches of water stopped the pumps for 19 hours in September 2021. We ran through that only because street power held. **In a hurricane we should move before the storm.** A planned move takes about three hours at a time we choose (an estimate) and loses no data.

| **Before the storm**             | **Action**                                                                                                                                                          | **Who**                              |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| **72 hours**                     | Officers meet. Watch the forecast for the harbor. Check that items 1 to 5 in section 8 are done. If they are not, correct the NJ2 switches now, while LIC1 answers. | Sharon Murray                        |
| **60 hours**                     | Place the Tristate Recovery Order. D.6 allows it before the event. Fit the optics.                                                                                  | Larry Petrov                         |
| **48 hours, or hurricane watch** | Decide to move. Set public names to 300 seconds. Send ScriptBridge and NorthPoint the NJ2 addresses. Move any store without an NJ2 path.                            | Two declaring officers; Arjun Walker |
| **36 hours**                     | Staff travel to Piscataway and stay there. Bridges and tunnels may close.                                                                                           | Marvin Watson                        |
| **24 hours, at night**           | Stop applications at LIC1. Wait until all five copies show no lag. Shut the LIC1 ranges and hubs. Then Steps 4, 7, and 9 to 20.                                     | Arjun Walker, Leilani Robinson       |
| **After the storm**              | Inspect LIC1. If it is sound, return by section 6; there is no new link to wait for.                                                                                | Marvin Watson                        |

#### 6. Return to a primary site

**Do not discard the NJ2 copy.** That is how the November exercise ended, but then NJ2 held a test copy. After a real loss NJ2 holds the only live data. It must be copied back.

##### 6.1 The return is longer than the faster line

| **Item**                                                       | **Days**                   | **Source**            |
|----------------------------------------------------------------|----------------------------|-----------------------|
| New inter-site link                                            | 60 to 90                   | Tristate Schedule D.7 |
| Copy 148 TB at 800 Mbps while new data arrives at 2.5 TB a day | 24                         | Replication log       |
| Rehearse and check                                             | 7                          | Estimate              |
| **Earliest return, if the link is ordered Monday 20 July**     | **91: Monday 19 October**  |                       |
| Latest, if the link takes 90 days                              | 121: Wednesday 18 November |                       |
| Raised rate at NJ2 ends                                        | 90: Sunday 18 October      | Tristate Schedule D.5 |

Even the earliest return comes one day after the raised rate ends. So **order a permanent 2 Gbps service for NJ2 by day 30**, and **order the new link at 2 Gbps**, which cuts the copy to about 8 days. Without either, the services in section 4.2 are held back again from 18 October.

##### 6.2 Steps

|        | **Work**                                                                                                                                                                                | **Lead; deputy**                       | **When**                    | **Proved when**                   |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|-----------------------------|-----------------------------------|
| **R1** | Name NJ2 as the primary site. Protect it with the nightly cloud backup.                                                                                                                 | Sharon Murray; Jacob Brown             | Day 1                       | Backup restored in a test         |
| **R2** | Order the link and the permanent line.                                                                                                                                                  | Larry Petrov; Arjun Walker             | Days 1 to 30                | Written dates from Tristate       |

… (the rest is in the original file)

## LIC1 Recovery Schedule and Figures.xlsx

[Open the file](output/LIC1%20Recovery%20Schedule%20and%20Figures.xlsx) · Excel workbook, 148 KB

**Sheet: Read me**

| LIC1 network recovery plan: schedule and figures |   |
|---|---|
| Goes with the plan "LIC1 Network Disaster Recovery Plan". Draft for approval by the Risk Committee on 22 July 2026. Figures describe NJ2 as collected on 6 July 2026. |   |
| Sheet | Use |
| Schedule | The timed recovery, step by step, with room to write actual times |
| Services | All 39 services: when each is back, data lost, and whether its objectives are met today and after the work |
| Store moves | The 47 stores with no tunnel to NJ2, in the order to move them |
| Stores | All stores, with the path each takes to NJ2 |
| Capacity | Hourly traffic against the 80 percent limit, and what is held back |
| Data loss | Age of the NJ2 copy, by group and night |
| After the work | The same schedule once items 1 to 8 are done |
| What to put right | Ten items in order, with the effect of each |
| Start order | What each service needs before it can start; ratings that do not fit |
| Addresses | Public DNS, firewall and partner addresses |
| Staff | Arrival times, badges and deputies |
| Return | How long a return takes, against the 90-day limit |
| Exercise check | Why the November result does not hold |
| Inputs | Every time and limit used; change them here |
| Assumptions | Assumptions, and where records disagree |
| Replication log | The source readings |
| Payments today | Down 4:45 for 139 stores; 14:00 for the last store |
| Colors | Blue text: an input. Amber: an estimate, a held service or a gap to fill. Green and red: objective met or not met. |
| Time down | Shown as hours:minutes from the loss to the owner's confirmation. |

**Sheet: Schedule**

| Timed recovery schedule: NJ2 as it stands today |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loss of LIC1 at 02:30 on Sunday 19 July 2026. Use the last two columns to record actual times. Step numbers match the plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Stage | Work | Lead | Deputy | Where | Cannot start until | Start, min after loss | Minutes | End, min after loss | Start, clock | End, clock | Basis of time | Actual start | Actual end |
| 1 | Call-out | Escalate and call out staff | Duty manager | Next duty manager | Telephone | - | 0 | 15 | 15 | 2026-07-19 02:30 | 2026-07-19 02:45 | Policy |   |   |
| 2 | Call-out | Decide and declare | Two declaring officers | Third declaring officer | Telephone | Step 1 | 15 | 45 | 60 | 2026-07-19 02:45 | 2026-07-19 03:30 | Policy |   |   |
| 3a | Call-out | ScriptBridge emergency form | Larry Petrov | Jose Morgan | Telephone | Step 2 | 60 | 10 | 70 | 2026-07-19 03:30 | 2026-07-19 03:40 | Estimate |   |   |
| 3b | Call-out | Tristate Recovery Order | Larry Petrov | None (Table D-1 names one person) | Telephone | Step 3a | 70 | 10 | 80 | 2026-07-19 03:40 | 2026-07-19 03:50 | Estimate |   |   |
| 3c | Call-out | Anchor DNS, Paylane, Meridian, Raritan | Larry Petrov | Jacob Brown | Telephone | Step 3b | 80 | 10 | 90 | 2026-07-19 03:50 | 2026-07-19 04:00 | Estimate |   |   |
| 4 | Network and storage | Promote the storage copies | Leilani Robinson | Systems on-call (remote only) | Cage | Step 2, Leilani arrives | 60 | 35 | 95 | 2026-07-19 03:30 | 2026-07-19 04:05 | Measured |   |   |
| 5 | Network and storage | Regain control of NJ2-CORE-1 | Terrence Gutierrez | Lucas Ortiz | Cage | Step 2, Terrence arrives | 65 | 50 | 115 | 2026-07-19 03:35 | 2026-07-19 04:25 | Measured |   |   |
| 6 | Network and storage | Regain control of NJ2-EDGE-1 | Lucas Ortiz | Arjun Walker | Cage | Step 2, Lucas arrives | 75 | 50 | 125 | 2026-07-19 03:45 | 2026-07-19 04:35 | Measured |   |   |
| 7 | Network and storage | LIC1 ranges on NJ2-CORE-1 | Arjun Walker | Lucas Ortiz | Cage | Step 5, Arjun arrives | 120 | 25 | 145 | 2026-07-19 04:30 | 2026-07-19 04:55 | Measured |   |   |
| 8a | Network and storage | Regain control of NJ2-CORE-2 | Terrence Gutierrez | Lucas Ortiz | Cage | Step 5 | 115 | 50 | 165 | 2026-07-19 04:25 | 2026-07-19 05:15 | Measured |   |   |
| 8b | Network and storage | LIC1 ranges on NJ2-CORE-2 | Arjun Walker | Lucas Ortiz | Cage | Step 7, Step 8a | 165 | 15 | 180 | 2026-07-19 05:15 | 2026-07-19 05:30 | Estimate |   |   |
| 9 | Network and storage | Firewall: recovery rules | Jose Morgan | None (vacant) | Cage | Step 2, Jose arrives | 125 | 30 | 155 | 2026-07-19 04:35 | 2026-07-19 05:05 | Measured |   |   |
| 10 | Network and storage | Firewall: recovery addresses | Jose Morgan | None (vacant) | Cage | Step 9, Step 6 | 155 | 15 | 170 | 2026-07-19 05:05 | 2026-07-19 05:20 | Estimate |   |   |
| 11 | Network and storage | Store hubs: offer LIC1 ranges | Lucas Ortiz | Terrence Gutierrez | Cage | Step 7, Step 6 | 145 | 20 | 165 | 2026-07-19 04:55 | 2026-07-19 05:15 | Measured |   |   |
| 12 | Common services | Directory, sign-on, DNS, time, RADIUS | Leilani Robinson | Systems on-call (remote only) | Cage | Step 4, Step 7, Step 9 | 155 | 40 | 195 | 2026-07-19 05:05 | 2026-07-19 05:45 | Measured |   |   |
| 13 | Common services | Public DNS: take over and edit | Arjun Walker | Terrence Gutierrez | Cage | Step 12, Step 10, Step 8b | 195 | 45 | 240 | 2026-07-19 05:45 | 2026-07-19 06:30 | Estimate |   |   |
| 14 | Common services | Database cluster A, message bus, keys | Leilani Robinson | Systems on-call | Cage | Step 12 | 195 | 50 | 245 | 2026-07-19 05:45 | 2026-07-19 06:35 | Measured |   |   |
| 15 | Stores | Move 38 stores by SIM | Gutierrez, Ortiz; Walker from 06:30 | Each other | Cage | Step 11 | 165 | 225 | 390 | 2026-07-19 05:15 | 2026-07-19 09:00 | Measured |   |   |
| 16 | Applications | Payment switch | Payments on-call | None named | Remote | Step 14, Step 10 | 245 | 25 | 270 | 2026-07-19 06:35 | 2026-07-19 07:00 | Measured |   |   |
| 17 | Applications | Register central services | Stores on-call | None named | Remote | Step 14, Step 11 | 245 | 25 | 270 | 2026-07-19 06:35 | 2026-07-19 07:00 | Measured |   |   |
| 18a | Applications | Drug file, labels, RxCore, gateway | Pharmacy on-call | None named | Remote | Step 14, Step 11 | 245 | 30 | 275 | 2026-07-19 06:35 | 2026-07-19 07:05 | Measured |   |   |
| 18b | Applications | Certificate services | Systems on-call | Leilani Robinson | Remote | Step 14 | 245 | 20 | 265 | 2026-07-19 06:35 | 2026-07-19 06:55 | Estimate |   |   |
| 18c | Applications | Claims link: start | Pharmacy on-call | None named | Remote | Step 14 | 245 | 10 | 255 | 2026-07-19 06:35 | 2026-07-19 06:45 | Estimate |   |   |
| 18d | Outside parties | ScriptBridge puts the new address in force | ScriptBridge | - | - | Step 3a | 70 | 240 | 310 | 2026-07-19 03:40 | 2026-07-19 07:40 | Record |   |   |
| 19a | Applications | Price file and product catalog | Digital on-call | None named | Remote | Step 14 | 245 | 20 | 265 | 2026-07-19 06:35 | 2026-07-19 06:55 | Estimate |   |   |
| 19b | Applications | Online shop | Digital on-call | None named | Remote | Step 19a, Step 16 | 270 | 10 | 280 | 2026-07-19 07:00 | 2026-07-19 07:10 | Estimate |   |   |
| 20a | Applications | License server, telephony, mail relay, EDI | Systems on-call | Leilani Robinson | Remote | Step 12 | 195 | 30 | 225 | 2026-07-19 05:45 | 2026-07-19 06:15 | Estimate |   |   |
| 20b | Applications | Warehouse management | Distribution on-call | None named | Remote | Step 14 | 245 | 30 | 275 | 2026-07-19 06:35 | 2026-07-19 07:05 | Estimate |   |   |
| 20c | Applications | Loyalty; store ordering; cold-chain | Each on-call team | None named | Remote | Step 14, Step 20a | 245 | 30 | 275 | 2026-07-19 06:35 | 2026-07-19 07:05 | Estimate |   |   |
| 20d | Applications | Voice picking; route planning | Distribution on-call | None named | Remote | Step 20b, Step 20a | 275 | 30 | 305 | 2026-07-19 07:05 | 2026-07-19 07:35 | Estimate |   |   |
| 20e | Applications | Refill portal | Pharmacy on-call | None named | Remote | Step 18a | 275 | 15 | 290 | 2026-07-19 07:05 | 2026-07-19 07:20 | Estimate |   |   |
| 21 | Stores | Visit the 9 stores without a SIM | Lucas Ortiz, Terrence Gutierrez | Arjun Walker | Stores | Step 15 | 375 | 450 | 825 | 2026-07-19 08:45 | 2026-07-19 16:15 | Estimate |   |   |
| 22a | Run from NJ2 | First cloud backup from NJ2 | Systems on-call | Leilani Robinson | Remote | Fixed time | 1170 | 0 | 1170 | 2026-07-19 22:00 | 2026-07-19 22:00 | Fixed time |   |   |
| 22b | Run from NJ2 | Store software images: first night run | Store Systems on-call | None named | Remote | Fixed time | 1230 | 0 | 1230 | 2026-07-19 23:00 | 2026-07-19 23:00 | Fixed time |   |   |
| 23 | Outside parties | NorthPoint puts the new address in force | Larry Petrov sends at 08:00 Monday | Jacob Brown | Telephone | Fixed time | 1770 | 2880 | 4650 | 2026-07-20 08:00 | 2026-07-22 08:00 | Record |   |   |
| 24 | Run from NJ2 | Move to the 10 Gbps hand-off and test | Arjun Walker | Lucas Ortiz | Cage | Fixed time | 3030 | 60 | 3090 | 2026-07-21 05:00 | 2026-07-21 06:00 | Estimate |   |   |
| 25a | Run from NJ2 | Release held services, except payroll | Each on-call team | Systems on-call | Remote | Step 24 | 3090 | 30 | 3120 | 2026-07-21 06:00 | 2026-07-21 06:30 | Estimate |   |   |
| 25b | Run from NJ2 | Release payroll | HR on-call | None named | Remote | Step 25a | 3120 | 30 | 3150 | 2026-07-21 06:30 | 2026-07-21 07:00 | Estimate |   |   |
| 26 | Run from NJ2 | Regain control of NJ2-EDGE-2 (standby router) | Lucas Ortiz | Terrence Gutierrez | Cage | Fixed time | 3150 | 50 | 3200 | 2026-07-21 07:00 | 2026-07-21 07:50 | Measured |   |   |
| Steps in bold red set the time at which payments return. Delay to any of them delays payments by the same amount. Amber: the time is an estimate and has never been measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Services**

| All 39 services: time down and data lost if LIC1 is lost at 02:30 on Sunday |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Time down runs from the loss to the owner's confirmation (BC-02 5.1). "First users" is the earliest any user is served. "All users" adds stores that must be moved and customers whose computers still hold the old address. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Service | Owner | Tier | Time objective, h | Data objective, min | Back for first users | Back for all users | Time down, first users, h:mm | All users, h:mm | Time objective today | Group | Data lost, min | Data objective today | After the work, h:mm | Data lost after, min |
| S01 | Payment authorization switch | Treasury | 1 | 4 | 5 | 2026-07-19 07:15 | 2026-07-19 16:30 | 4:45:00 | 14:00:00 | Not met | RG1 | 25 | Not met | 3:50:00 | 4 |
| S02 | Register central services (totals, lookups, returns) | Store Operations | 1 | 4 | 15 | 2026-07-19 07:15 | 2026-07-19 16:30 | 4:45:00 | 14:00:00 | Not met | RG4 | 25 | Not met | 3:50:00 | 4 |
| S03 | Pharmacy dispensing (RxCore) | Pharmacy | 1 | 4 | 15 | 2026-07-19 07:20 | 2026-07-19 12:00 | 4:50:00 | 9:30:00 | Not met | RG2 | 25 | Not met | 3:55:00 | 4 |
| S04 | E-prescription gateway | Pharmacy | 1 | 4 | 15 | 2026-07-19 07:55 | 2026-07-19 07:55 | 5:25:00 | 5:25:00 | Not met | RG2 | 25 | Not met | 3:55:00 | 4 |
| S05 | Online shop and click-and-collect | Digital | 1 | 4 | 30 | 2026-07-19 07:25 | 2026-07-19 07:25 | 4:55:00 | 4:55:00 | Not met | RG3 | 25 | Met | 4:00:00 | 4 |
| S20 | Directory and single sign-on (ADFS) | Infrastructure | 1 | 4 | 15 | 2026-07-19 06:00 | 2026-07-19 06:00 | 3:30:00 | 3:30:00 | Met | RG5 | 25 | Not met | 2:35:00 | 4 |
| S21 | Database cluster A | Infrastructure | 1 | 4 | 5 | 2026-07-19 06:50 | 2026-07-19 06:50 | 4:20:00 | 4:20:00 | Not met | RG1 | 25 | Not met | 3:25:00 | 4 |
| S28 | Internal DNS and DHCP | Infrastructure | 1 | 4 | 60 | 2026-07-19 06:00 | 2026-07-19 06:00 | 3:30:00 | 3:30:00 | Met | RG5 | 25 | Met | 2:35:00 | 4 |
| S39 | Pharmacy claims link (NorthPoint) | Pharmacy | 1 | 4 | 15 | 2026-07-22 08:15 | 2026-07-22 08:15 | 3 days, 5:45:00 | 3 days, 5:45:00 | Not met | RG2 | 25 | Not met | 3:35:00 | 4 |
| S06 | Refill portal and mobile app | Pharmacy | 2 | 12 | 30 | 2026-07-19 07:35 | 2026-07-20 06:45 | 5:05:00 | 1 day, 4:15:00 | Met at first; not for all | RG2 | 25 | Met | 4:10:00 | 4 |
| S07 | Warehouse management (Bronx and Edison) | Distribution | 2 | 12 | 15 | 2026-07-19 07:20 | 2026-07-19 07:20 | 4:50:00 | 4:50:00 | Met | RG4 | 25 | Not met | 3:55:00 | 4 |
| S08 | Voice picking | Distribution | 2 | 12 | 60 | 2026-07-19 07:50 | 2026-07-19 07:50 | 5:20:00 | 5:20:00 | Met | RG4 | 25 | Met | 4:25:00 | 4 |
| S09 | Store ordering and replenishment | Merchandising | 2 | 12 | 60 | 2026-07-19 07:20 | 2026-07-19 07:20 | 4:50:00 | 4:50:00 | Met | RG4 | 25 | Met | 3:55:00 | 4 |
| S11 | Route planning and delivery tracking | Distribution | 2 | 12 | 60 | 2026-07-19 07:50 | 2026-07-19 07:50 | 5:20:00 | 5:20:00 | Met | RG4 | 25 | Met | 4:25:00 | 4 |
| S16 | CCTV central viewing | Asset Protection | 2 | 12 | 1440 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Not met | None | No data held | - | 1 day, 4:15:00 | - |
| S18 | Store software image distribution | Store Systems | 2 | 12 | 1440 | 2026-07-19 23:15 | 2026-07-19 23:15 | 20:45:00 | 20:45:00 | Not met | RG5 | 25 | Met | 20:45:00 | 4 |
| S19 | Loyalty and digital coupons | Marketing | 2 | 12 | 60 | 2026-07-19 07:20 | 2026-07-19 16:30 | 4:50:00 | 14:00:00 | Met at first; not for all | RG3 | 25 | Met | 3:55:00 | 4 |
| S26 | Product catalog | Merchandising | 2 | 12 | 240 | 2026-07-19 07:10 | 2026-07-19 07:10 | 4:40:00 | 4:40:00 | Met | RG3 | 25 | Met | 3:45:00 | 4 |
| S27 | Message bus | Infrastructure | 2 | 12 | 15 | 2026-07-19 06:50 | 2026-07-19 06:50 | 4:20:00 | 4:20:00 | Met | RG4 | 25 | Not met | 3:25:00 | 4 |
| S29 | Telephony call control (stores and pharmacies) | Infrastructure | 2 | 12 | 1440 | 2026-07-19 06:30 | 2026-07-19 16:30 | 4:00:00 | 14:00:00 | Met at first; not for all | None | No data held | - | 3:05:00 | - |
| S34 | Remote access VPN and MFA | Infrastructure | 2 | 12 | 60 | 2026-07-19 06:00 | 2026-07-19 06:00 | 3:30:00 | 3:30:00 | Met | RG5 | 25 | Met | 2:35:00 | 4 |
| S10 | Cold-chain temperature monitoring | Food Safety | 3 | 72 | 60 | 2026-07-19 07:20 | 2026-07-19 07:20 | 4:50:00 | 4:50:00 | Met | RG4 | 25 | Met | 3:55:00 | 4 |
| S12 | Associate scheduling and time clock | Human Resources | 3 | 72 | 240 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Met | RG5 | 25 | Met | 1 day, 4:15:00 | 4 |
| S13 | Payroll | Human Resources | 3 | 72 | 1440 | 2026-07-21 07:15 | 2026-07-21 07:15 | 2 days, 4:45:00 | 2 days, 4:45:00 | Met | RG5 | 25 | Met | 1 day, 4:45:00 | 4 |
| S14 | Finance ERP | Finance | 3 | 72 | 1440 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Met | RG5 | 25 | Met | 1 day, 4:15:00 | 4 |
| S15 | Price file and shelf-label distribution | Merchandising | 3 | 72 | 240 | 2026-07-19 07:10 | 2026-07-19 07:10 | 4:40:00 | 4:40:00 | Met | RG4 | 25 | Met | 3:45:00 | 4 |
| S22 | Key management (HSM pair) | Information Security | 3 | 72 | 1440 | 2026-07-19 06:50 | 2026-07-19 06:50 | 4:20:00 | 4:20:00 | Met | None | No data held | - | 3:25:00 | - |
| S24 | Clinical drug file and interaction screening | Pharmacy | 3 | 72 | 1440 | 2026-07-19 07:20 | 2026-07-19 07:20 | 4:50:00 | 4:50:00 | Met | RG2 | 25 | Met | 3:55:00 | 4 |
| S25 | Pharmacy label and leaflet service | Pharmacy | 3 | 72 | 1440 | 2026-07-19 07:20 | 2026-07-19 07:20 | 4:50:00 | 4:50:00 | Met | RG2 | 25 | Met | 3:55:00 | 4 |
| S30 | Outbound mail relay | Infrastructure | 3 | 72 | 1440 | 2026-07-19 06:45 | 2026-07-20 06:45 | 4:15:00 | 1 day, 4:15:00 | Met | None | No data held | - | 3:05:00 | - |
| S32 | Data warehouse | Finance | 3 | 72 | 1440 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Met | RG5 | 25 | Met | 1 day, 4:15:00 | 4 |
| S35 | Supplier EDI | Merchandising | 3 | 72 | 240 | 2026-07-19 06:45 | 2026-07-20 06:45 | 4:15:00 | 1 day, 4:15:00 | Met | RG4 | 25 | Met | 3:05:00 | 4 |
| S37 | Certificate services (internal PKI, revocation) | Information Security | 3 | 72 | 1440 | 2026-07-19 07:10 | 2026-07-19 07:10 | 4:40:00 | 4:40:00 | Met | RG5 | 25 | Met | 3:45:00 | 4 |
| S38 | Vendor-managed inventory portal | Merchandising | 3 | 72 | 1440 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Met | RG3 | 25 | Met | 1 day, 4:15:00 | 4 |
| S17 | Digital signage | Marketing | 4 | 336 | 1440 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Met | None | No data held | - | 1 day, 4:15:00 | - |
| S23 | Network time | Infrastructure | 4 | 336 | 1440 | 2026-07-19 06:00 | 2026-07-19 06:00 | 3:30:00 | 3:30:00 | Met | None | No data held | - | 2:35:00 | - |
| S31 | Intranet | Corporate Communications | 4 | 336 | 1440 | 2026-07-21 06:45 | 2026-07-21 06:45 | 2 days, 4:15:00 | 2 days, 4:15:00 | Met | RG5 | 25 | Met | 1 day, 4:15:00 | 4 |
| S33 | Backup copy to cloud vault | Infrastructure | 4 | 336 | 1440 | 2026-07-19 22:15 | 2026-07-19 22:15 | 19:45:00 | 19:45:00 | Met | None | No data held | - | 19:45:00 | - |
| S36 | License server | Infrastructure | 4 | 336 | 1440 | 2026-07-19 06:30 | 2026-07-19 06:30 | 4:00:00 | 4:00:00 | Met | RG5 | 25 | Met | 3:05:00 | 4 |
|   | Tier 1 services |   | 9 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tier 1 meeting the time objective today |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tier 1 meeting the data objective today |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Store moves**

| Stores with no tunnel to NJ2: 47, in the order to be moved |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First 38 by SIM from the cage (Step 15), 15 minutes each. Last 9 have no SIM and must be visited (Step 21). Pharmacies go first, then 24-hour stores, then by opening hour. Until moved, a store has no card authorization beyond offline credit, no PIN debit, EBT or WIC, and no pharmacy system. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Store | Address | Town | County | Pharmacy | Hours | Template | Who | Start, min | End, min | Start, clock | End, clock | Change to make | Done |
| 1 | 111 | 3162 Atlantic Ave | Sheepshead Bay | Brooklyn | Y | 24 h | v3 | Terrence Gutierrez | 165 | 180 | 2026-07-19 05:15 | 2026-07-19 05:30 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 2 | 219 | 3651 Hillside Ave | Long Beach | Nassau | Y | 24 h | v2 | Lucas Ortiz | 165 | 180 | 2026-07-19 05:15 | 2026-07-19 05:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 3 | 239 | 2049 Amboy Rd | Elizabeth | Union | Y | 24 h | v2 | Terrence Gutierrez | 180 | 195 | 2026-07-19 05:30 | 2026-07-19 05:45 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 4 | 272 | 959 Broadway | Hoboken | Hudson | Y | 24 h | v2 | Lucas Ortiz | 180 | 195 | 2026-07-19 05:30 | 2026-07-19 05:45 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 5 | 366 | 3164 Post Rd | Huntington | Suffolk | Y | 24 h | v3 | Terrence Gutierrez | 195 | 210 | 2026-07-19 05:45 | 2026-07-19 06:00 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 6 | 126 | 736 Broadway | Bushwick | Brooklyn | Y | 06:00-24:00 | v3 | Lucas Ortiz | 195 | 210 | 2026-07-19 05:45 | 2026-07-19 06:00 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 7 | 192 | 1196 Merrick Rd | Astoria | Queens | Y | 06:00-24:00 | v2 | Terrence Gutierrez | 210 | 225 | 2026-07-19 06:00 | 2026-07-19 06:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 8 | 211 | 1026 Boston Post Rd | Yorkville | Manhattan | Y | 06:00-24:00 | v2 | Lucas Ortiz | 210 | 225 | 2026-07-19 06:00 | 2026-07-19 06:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 9 | 213 | 489 Boston Post Rd | Babylon | Suffolk | Y | 06:00-24:00 | v3 | Terrence Gutierrez | 225 | 240 | 2026-07-19 06:15 | 2026-07-19 06:30 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 10 | 227 | 1432 Atlantic Ave | White Plains | Westchester | Y | 06:00-24:00 | v2 | Lucas Ortiz | 225 | 240 | 2026-07-19 06:15 | 2026-07-19 06:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 11 | 263 | 439 Main St | Bayside | Queens | Y | 06:00-24:00 | v3 | Terrence Gutierrez | 240 | 255 | 2026-07-19 06:30 | 2026-07-19 06:45 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 12 | 364 | 3473 Hillside Ave | Park Slope | Brooklyn | Y | 06:00-24:00 | v2 | Lucas Ortiz | 240 | 255 | 2026-07-19 06:30 | 2026-07-19 06:45 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 13 | 398 | 658 Broadway | Stamford | Fairfield | Y | 06:00-24:00 | v2 | Arjun Walker | 240 | 255 | 2026-07-19 06:30 | 2026-07-19 06:45 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 14 | 139 | 1184 Boston Post Rd | Hoboken | Hudson | Y | 07:00-23:00 | v3 | Terrence Gutierrez | 255 | 270 | 2026-07-19 06:45 | 2026-07-19 07:00 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 15 | 255 | 109 Bell Blvd | Riverdale | Bronx | Y | 07:00-23:00 | v2 | Lucas Ortiz | 255 | 270 | 2026-07-19 06:45 | 2026-07-19 07:00 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 16 | 268 | 694 Springfield Ave | Yonkers | Westchester | Y | 07:00-23:00 | v3 | Arjun Walker | 255 | 270 | 2026-07-19 06:45 | 2026-07-19 07:00 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 17 | 260 | 691 Central Ave | Huntington | Suffolk | Y | 07:00-22:00 | v2 | Terrence Gutierrez | 270 | 285 | 2026-07-19 07:00 | 2026-07-19 07:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 18 | 281 | 2278 Bell Blvd | Riverdale | Bronx | Y | 07:00-22:00 | v2 | Lucas Ortiz | 270 | 285 | 2026-07-19 07:00 | 2026-07-19 07:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 19 | 321 | 2633 Hillside Ave | Bayside | Queens | Y | 07:00-22:00 | v3 | Arjun Walker | 270 | 285 | 2026-07-19 07:00 | 2026-07-19 07:15 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 20 | 371 | 3826 Merrick Rd | Long Beach | Nassau | Y | 07:00-22:00 | v2 | Terrence Gutierrez | 285 | 300 | 2026-07-19 07:15 | 2026-07-19 07:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 21 | 280 | 1900 Main St | Throgs Neck | Bronx | N | 24 h | v2 | Lucas Ortiz | 285 | 300 | 2026-07-19 07:15 | 2026-07-19 07:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 22 | 327 | 3396 Northern Blvd | Babylon | Suffolk | N | 24 h | v3 | Arjun Walker | 285 | 300 | 2026-07-19 07:15 | 2026-07-19 07:30 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 23 | 104 | 2926 Myrtle Ave | White Plains | Westchester | N | 06:00-24:00 | v3 | Terrence Gutierrez | 300 | 315 | 2026-07-19 07:30 | 2026-07-19 07:45 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 24 | 161 | 3850 Hillside Ave | Throgs Neck | Bronx | N | 06:00-24:00 | v3 | Lucas Ortiz | 300 | 315 | 2026-07-19 07:30 | 2026-07-19 07:45 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 25 | 162 | 1086 Atlantic Ave | Montclair | Essex | N | 06:00-24:00 | v3 | Arjun Walker | 300 | 315 | 2026-07-19 07:30 | 2026-07-19 07:45 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 26 | 173 | 930 Hillside Ave | Huntington | Suffolk | N | 06:00-24:00 | v2 | Terrence Gutierrez | 315 | 330 | 2026-07-19 07:45 | 2026-07-19 08:00 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 27 | 186 | 482 Post Rd | New Dorp | Staten Island | N | 06:00-24:00 | v2 | Lucas Ortiz | 315 | 330 | 2026-07-19 07:45 | 2026-07-19 08:00 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 28 | 205 | 3059 Bell Blvd | Inwood | Manhattan | N | 06:00-24:00 | v2 | Arjun Walker | 315 | 330 | 2026-07-19 07:45 | 2026-07-19 08:00 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 29 | 228 | 3637 Central Ave | Hicksville | Nassau | N | 06:00-24:00 | v2 | Terrence Gutierrez | 330 | 345 | 2026-07-19 08:00 | 2026-07-19 08:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 30 | 230 | 450 Broadway | Stamford | Fairfield | N | 06:00-24:00 | v2 | Lucas Ortiz | 330 | 345 | 2026-07-19 08:00 | 2026-07-19 08:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 31 | 401 | 2524 Myrtle Ave | New Dorp | Staten Island | N | 06:00-24:00 | v2 | Arjun Walker | 330 | 345 | 2026-07-19 08:00 | 2026-07-19 08:15 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 32 | 116 | 3287 Boston Post Rd | Ridgewood | Queens | N | 07:00-23:00 | v2 | Terrence Gutierrez | 345 | 360 | 2026-07-19 08:15 | 2026-07-19 08:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 33 | 147 | 1910 Merrick Rd | New Rochelle | Westchester | N | 07:00-23:00 | v2 | Lucas Ortiz | 345 | 360 | 2026-07-19 08:15 | 2026-07-19 08:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 34 | 212 | 1820 Atlantic Ave | Paramus | Bergen | N | 07:00-23:00 | v2 | Arjun Walker | 345 | 360 | 2026-07-19 08:15 | 2026-07-19 08:30 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 35 | 218 | 2568 Northern Blvd | Massapequa | Nassau | N | 07:00-23:00 | v3 | Terrence Gutierrez | 360 | 375 | 2026-07-19 08:30 | 2026-07-19 08:45 | Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 36 | 221 | 484 Springfield Ave | Ridgewood | Queens | N | 07:00-23:00 | v2 | Lucas Ortiz | 360 | 375 | 2026-07-19 08:30 | 2026-07-19 08:45 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 37 | 390 | 2486 Boston Post Rd | Yorkville | Manhattan | N | 07:00-23:00 | v2 | Arjun Walker | 360 | 375 | 2026-07-19 08:30 | 2026-07-19 08:45 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 38 | 150 | 3268 Hillside Ave | Yonkers | Westchester | N | 07:00-22:00 | v2 | Arjun Walker | 375 | 390 | 2026-07-19 08:45 | 2026-07-19 09:00 | Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 39 | 245 | 3673 Myrtle Ave | Fordham | Bronx | Y | 06:00-24:00 | v2 | Lucas Ortiz | 375 | 465 | 2026-07-19 08:45 | 2026-07-19 10:15 | VISIT. Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 40 | 322 | 1410 Main St | Chelsea | Manhattan | Y | 07:00-22:00 | v2 | Terrence Gutierrez | 375 | 465 | 2026-07-19 08:45 | 2026-07-19 10:15 | VISIT. Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 41 | 241 | 3622 Springfield Ave | Yorkville | Manhattan | Y | 06:00-24:00 | v2 | Lucas Ortiz | 465 | 555 | 2026-07-19 10:15 | 2026-07-19 11:45 | VISIT. Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 42 | 151 | 795 Broadway | Howard Beach | Queens | Y | 06:00-24:00 | v2 | Terrence Gutierrez | 465 | 555 | 2026-07-19 10:15 | 2026-07-19 11:45 | VISIT. Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 43 | 152 | 3378 Merrick Rd | East Harlem | Manhattan | N | 07:00-23:00 | v2 | Lucas Ortiz | 555 | 645 | 2026-07-19 11:45 | 2026-07-19 13:15 | VISIT. Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 44 | 360 | 2993 Atlantic Ave | New Dorp | Staten Island | N | 07:00-23:00 | v2 | Terrence Gutierrez | 555 | 645 | 2026-07-19 11:45 | 2026-07-19 13:15 | VISIT. Peer 1: 198.51.100.10 to 203.0.113.10 |   |
| 45 | 352 | 427 Third Ave | Paramus | Bergen | N | 07:00-22:00 | v3 | Lucas Ortiz | 645 | 735 | 2026-07-19 13:15 | 2026-07-19 14:45 | VISIT. Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 46 | 143 | 1753 Boston Post Rd | Babylon | Suffolk | N | 06:00-24:00 | v3 | Terrence Gutierrez | 645 | 735 | 2026-07-19 13:15 | 2026-07-19 14:45 | VISIT. Peer 2: 198.51.100.11 to 203.0.113.10 |   |
| 47 | 374 | 3843 Boston Post Rd | Elizabeth | Union | N | 07:00-23:00 | v3 | Lucas Ortiz | 735 | 825 | 2026-07-19 14:45 | 2026-07-19 16:15 | VISIT. Peer 2: 198.51.100.11 to 203.0.113.10 |   |

**Sheet: Stores**

| All stores and how each reaches NJ2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the Store WAN Register, 6 July 2026. Path A: has a tunnel to NJ2 and returns with the hubs (Step 11). Path B: moved by SIM (Step 15). Path C: visited (Step 21). Filter on any column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Store | Address | Town | County | State | Status | Pharmacy | Hours | Path | NJ2 hub | Planned back for trading | Router | Template | LAN | SIM | Access carrier |
| 104 | 2926 Myrtle Ave | White Plains | Westchester | NY | Open | N | 06:00-24:00 | B - move by SIM | - | 2026-07-19 08:00 | ISR1121-8PLTEP | v3 | 10.64.104.0/24 | Y | Cable broadband |
| 105 | 1785 Bell Blvd | Great Kills | Staten Island | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.105.0/24 | Y | Tristate Fiber |
| 106 | 3215 Merrick Rd | New Rochelle | Westchester | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.106.0/24 | Y | Local exchange DIA |
| 108 | 213 Springfield Ave | Long Beach | Nassau | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.108.0/24 | Y | Local exchange DIA |
| 110 | 2757 Springfield Ave | Montclair | Essex | NJ | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.110.0/24 | Y | Cable broadband |
| 111 | 3162 Atlantic Ave | Sheepshead Bay | Brooklyn | NY | Open | Y | 24 h | B - move by SIM | - | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.111.0/24 | Y | Tristate Fiber |
| 114 | 801 Central Ave | Montclair | Essex | NJ | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8P | v3 | 10.64.114.0/24 | N | Cable broadband |
| 116 | 3287 Boston Post Rd | Ridgewood | Queens | NY | Open | N | 07:00-23:00 | B - move by SIM | - | 2026-07-19 08:45 | ISR1121-8PLTEP | v2 | 10.64.116.0/24 | Y | Meridian Lightpath |
| 117 | 1334 Post Rd | Massapequa | Nassau | NY | Open | N | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.117.0/24 | Y | Tristate Fiber |
| 119 | 50 Myrtle Ave | Jamaica | Queens | NY | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.119.0/24 | Y | Local exchange DIA |
| 120 | 530 Main St | Long Beach | Nassau | NY | Open | N | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.120.0/24 | Y | Local exchange DIA |
| 121 | 213 Springfield Ave | Metuchen | Middlesex | NJ | Open | Y | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.121.0/24 | Y | Meridian Lightpath |
| 122 | 2752 Hillside Ave | Howard Beach | Queens | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.122.0/24 | Y | Local exchange DIA |
| 124 | 2927 Amboy Rd | Chelsea | Manhattan | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.124.0/24 | Y | Tristate Fiber |
| 126 | 736 Broadway | Bushwick | Brooklyn | NY | Open | Y | 06:00-24:00 | B - move by SIM | - | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.126.0/24 | Y | Local exchange DIA |
| 128 | 329 Springfield Ave | Forest Hills | Queens | NY | Open | Y | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.128.0/24 | Y | Cable broadband |
| 130 | 1141 Union Tpke | Throgs Neck | Bronx | NY | Open | Y | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.130.0/24 | Y | Meridian Lightpath |
| 131 | 1210 Union Tpke | Bayonne | Hudson | NJ | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.131.0/24 | Y | Meridian Lightpath |
| 132 | 2678 Boston Post Rd | Jamaica | Queens | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.132.0/24 | Y | Local exchange DIA |
| 133 | 3772 Main St | Babylon | Suffolk | NY | Open | N | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.133.0/24 | Y | Local exchange DIA |
| 135 | 3575 Central Ave | Throgs Neck | Bronx | NY | Open | N | 07:00-22:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.135.0/24 | Y | Cable broadband |
| 136 | 2079 Jerome Ave | Inwood | Manhattan | NY | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8P | v3 | 10.64.136.0/24 | N | Cable broadband |
| 138 | 1109 Central Ave | East Harlem | Manhattan | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.138.0/24 | Y | Tristate Fiber |
| 139 | 1184 Boston Post Rd | Hoboken | Hudson | NJ | Open | Y | 07:00-23:00 | B - move by SIM | - | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.139.0/24 | Y | Tristate Fiber |
| 140 | 2482 Union Tpke | Bayside | Queens | NY | Open | Y | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.140.0/24 | Y | Cable broadband |
| 143 | 1753 Boston Post Rd | Babylon | Suffolk | NY | Open | N | 06:00-24:00 | C - visit | - | 2026-07-19 15:00 | ISR1121-8P | v3 | 10.64.143.0/24 | N | Tristate Fiber |
| 146 | 3703 Main St | Norwalk | Fairfield | CT | Closed 30 May 2026 | N | 06:00-24:00 | Closed | - | - | ISR1121-8PLTEP | v3 | 10.64.146.0/24 | Y | Local exchange DIA |
| 147 | 1910 Merrick Rd | New Rochelle | Westchester | NY | Open | N | 07:00-23:00 | B - move by SIM | - | 2026-07-19 08:45 | ISR1121-8PLTEP | v2 | 10.64.147.0/24 | Y | Local exchange DIA |
| 150 | 3268 Hillside Ave | Yonkers | Westchester | NY | Open | N | 07:00-22:00 | B - move by SIM | - | 2026-07-19 09:15 | ISR1121-8PLTEP | v2 | 10.64.150.0/24 | Y | Cable broadband |
| 151 | 795 Broadway | Howard Beach | Queens | NY | Open | Y | 06:00-24:00 | C - visit | - | 2026-07-19 12:00 | ISR1121-8P | v2 | 10.64.151.0/24 | N | Tristate Fiber |
| 152 | 3378 Merrick Rd | East Harlem | Manhattan | NY | Open | N | 07:00-23:00 | C - visit | - | 2026-07-19 13:30 | ISR1121-8P | v2 | 10.64.152.0/24 | N | Tristate Fiber |
| 154 | 2127 Northern Blvd | Massapequa | Nassau | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.154.0/24 | Y | Cable broadband |
| 155 | 82 Amboy Rd | Hoboken | Hudson | NJ | Open | N | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.155.0/24 | Y | Meridian Lightpath |
| 157 | 2612 Myrtle Ave | Massapequa | Nassau | NY | Open | N | 24 h | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.157.0/24 | Y | Local exchange DIA |
| 158 | 2282 Amboy Rd | Astoria | Queens | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.158.0/24 | Y | Local exchange DIA |
| 159 | 2596 Central Ave | Ridgewood | Queens | NY | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8P | v3 | 10.64.159.0/24 | N | Meridian Lightpath |
| 161 | 3850 Hillside Ave | Throgs Neck | Bronx | NY | Open | N | 06:00-24:00 | B - move by SIM | - | 2026-07-19 08:00 | ISR1121-8PLTEP | v3 | 10.64.161.0/24 | Y | Cable broadband |
| 162 | 1086 Atlantic Ave | Montclair | Essex | NJ | Open | N | 06:00-24:00 | B - move by SIM | - | 2026-07-19 08:00 | ISR1121-8PLTEP | v3 | 10.64.162.0/24 | Y | Cable broadband |
| 163 | 3682 Post Rd | Yorkville | Manhattan | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8P | v3 | 10.64.163.0/24 | N | Cable broadband |
| 164 | 2196 Central Ave | East Harlem | Manhattan | NY | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.164.0/24 | Y | Meridian Lightpath |
| 165 | 1642 Post Rd | Chelsea | Manhattan | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.165.0/24 | Y | Meridian Lightpath |
| 167 | 11 Northern Blvd | Long Beach | Nassau | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.167.0/24 | Y | Meridian Lightpath |
| 170 | 2404 Flatbush Ave | Babylon | Suffolk | NY | Open | Y | 07:00-23:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.170.0/24 | Y | Cable broadband |
| 171 | 3289 Amsterdam Ave | Norwalk | Fairfield | CT | Closed 30 May 2026 | Y | 06:00-24:00 | Closed | - | - | ISR1121-8PLTEP | v2 | 10.64.171.0/24 | Y | Local exchange DIA |
| 172 | 1741 Northern Blvd | Long Beach | Nassau | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.172.0/24 | Y | Cable broadband |
| 173 | 930 Hillside Ave | Huntington | Suffolk | NY | Open | N | 06:00-24:00 | B - move by SIM | - | 2026-07-19 08:15 | ISR1121-8PLTEP | v2 | 10.64.173.0/24 | Y | Cable broadband |
| 174 | 1548 Flatbush Ave | New Rochelle | Westchester | NY | Open | Y | 07:00-22:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.174.0/24 | Y | Cable broadband |
| 175 | 1894 Boston Post Rd | Yorkville | Manhattan | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.175.0/24 | Y | Local exchange DIA |
| 176 | 2491 Central Ave | New Rochelle | Westchester | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8P | v3 | 10.64.176.0/24 | N | Meridian Lightpath |
| 177 | 2180 Springfield Ave | Riverdale | Bronx | NY | Open | N | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.177.0/24 | Y | Cable broadband |
| 179 | 3972 Central Ave | Riverdale | Bronx | NY | Open | Y | 07:00-22:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.179.0/24 | Y | Cable broadband |
| 180 | 1096 Hillside Ave | Forest Hills | Queens | NY | Open | Y | 07:00-22:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.180.0/24 | Y | Cable broadband |
| 183 | 966 Myrtle Ave | Hicksville | Nassau | NY | Open | Y | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.183.0/24 | Y | Cable broadband |
| 184 | 333 Hillside Ave | Great Kills | Staten Island | NY | Open | Y | 06:00-24:00 | A - tunnel to NJ2 | HUB-2 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.184.0/24 | Y | Tristate Fiber |
| 185 | 2635 Union Tpke | Chelsea | Manhattan | NY | Open | N | 06:00-24:00 | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8P | v3 | 10.64.185.0/24 | N | Tristate Fiber |
| 186 | 482 Post Rd | New Dorp | Staten Island | NY | Open | N | 06:00-24:00 | B - move by SIM | - | 2026-07-19 08:15 | ISR1121-8PLTEP | v2 | 10.64.186.0/24 | Y | Cable broadband |
| 191 | 2465 Central Ave | Paramus | Bergen | NJ | Open | Y | 24 h | A - tunnel to NJ2 | HUB-1 | 2026-07-19 07:15 | ISR1121-8PLTEP | v3 | 10.64.191.0/24 | Y | Local exchange DIA |

… (131 more rows and more columns in the original file)

**Sheet: Capacity**

| Internet traffic at NJ2 by clock hour, Mbps, against the 80 percent limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Measured 95th percentile traffic. "Carry" is 1 if the service runs on the 1 Gbps line and 0 if it is held. Change a 1 or 0 to test another choice. Store software images (S18) are entered again as a night load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Service | Tier | Carry at 1 Gbps | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 |
| S33 | Backup copy to cloud vault | 4 | 1 | 309 | 311 | 301 | 315 | 305 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S05 | Online shop and click-and-collect | 1 | 1 | 43 | 26 | 18 | 13 | 17 | 25 | 51 | 77 | 104 | 119 | 125 | 134 |
| S16 | CCTV central viewing | 2 | 0 | 127 | 131 | 130 | 126 | 125 | 131 | 129 | 130 | 125 | 125 | 129 | 127 |
| S02 | Register central services (totals, lookups, returns) | 1 | 1 | 12 | 9 | 8 | 8 | 12 | 24 | 48 | 64 | 73 | 75 | 80 | 90 |
| S18 | Store software image distribution | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 96 | 96 | 98 |
| S17 | Digital signage | 4 | 0 | 8 | 8 | 9 | 8 | 8 | 8 | 83 | 83 | 84 | 84 | 86 | 84 |
| S15 | Price file and shelf-label distribution | 3 | 1 | 8 | 9 | 72 | 71 | 71 | 9 | 9 | 8 | 9 | 9 | 8 | 9 |
| S32 | Data warehouse | 3 | 0 | 3 | 3 | 3 | 3 | 3 | 3 | 7 | 19 | 45 | 59 | 64 | 66 |
| S03 | Pharmacy dispensing (RxCore) | 1 | 1 | 4 | 4 | 4 | 4 | 4 | 4 | 6 | 22 | 44 | 58 | 62 | 64 |
| S19 | Loyalty and digital coupons | 2 | 1 | 6 | 5 | 4 | 4 | 6 | 13 | 24 | 33 | 37 | 41 | 44 | 49 |
| S09 | Store ordering and replenishment | 2 | 1 | 57 | 57 | 15 | 15 | 15 | 14 | 15 | 15 | 14 | 15 | 15 | 15 |
| S29 | Telephony call control (stores and pharmacies) | 2 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | 18 | 36 | 48 | 51 | 53 |
| S08 | Voice picking | 2 | 1 | 44 | 41 | 27 | 18 | 13 | 11 | 13 | 16 | 15 | 15 | 15 | 15 |
| S26 | Product catalog | 2 | 1 | 10 | 6 | 4 | 3 | 4 | 6 | 12 | 19 | 26 | 29 | 32 | 32 |
| S07 | Warehouse management (Bronx and Edison) | 2 | 1 | 38 | 36 | 22 | 15 | 11 | 9 | 12 | 13 | 13 | 14 | 13 | 13 |
| S14 | Finance ERP | 3 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 11 | 26 | 36 | 39 | 39 |
| S34 | Remote access VPN and MFA | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 11 | 25 | 34 | 35 | 36 |
| S06 | Refill portal and mobile app | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 12 | 24 | 30 | 31 | 33 |
| S20 | Directory and single sign-on (ADFS) | 1 | 1 | 3 | 2 | 2 | 2 | 3 | 6 | 11 | 15 | 17 | 18 | 19 | 22 |
| S01 | Payment authorization switch | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 4 | 9 | 12 | 13 | 14 | 15 | 17 |
| S27 | Message bus | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 5 | 9 | 12 | 13 | 15 | 15 | 17 |
| S24 | Clinical drug file and interaction screening | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 6 | 13 | 17 | 17 | 18 |
| S30 | Outbound mail relay | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 5 | 13 | 17 | 18 | 18 |
| S11 | Route planning and delivery tracking | 2 | 1 | 16 | 15 | 10 | 7 | 5 | 4 | 5 | 6 | 6 | 6 | 5 | 5 |
| S25 | Pharmacy label and leaflet service | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 10 | 13 | 13 | 14 |
| S31 | Intranet | 4 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 10 | 13 | 14 | 14 |
| S12 | Associate scheduling and time clock | 3 | 0 | 1 | 1 | 1 | 1 | 1 | 2 | 5 | 7 | 7 | 8 | 8 | 9 |
| S04 | E-prescription gateway | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 8 | 8 | 9 |
| S38 | Vendor-managed inventory portal | 3 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 8 | 9 | 9 |
| S28 | Internal DNS and DHCP | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 3 | 4 | 5 | 5 | 6 | 6 |
| S35 | Supplier EDI | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 4 | 6 | 6 | 6 |
| S39 | Pharmacy claims link (NorthPoint) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 4 | 6 | 6 | 6 |
| S13 | Payroll | 3 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 4 | 5 | 5 | 5 |
| S10 | Cold-chain temperature monitoring | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| S37 | Certificate services (internal PKI, revocation) | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 3 | 3 | 3 |
| S22 | Key management (HSM pair) | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S23 | Network time | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S36 | License server | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S21 | Database cluster A | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S18n | Store software images, moved to 23:00 to 07:59 | 2 | 1 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 99 | 0 | 0 | 0 | 0 |
|   | All services, as at LIC1 |   |   | 719 | 694 | 659 | 643 | 633 | 305 | 485 | 646 | 937 | 1055 | 1098 | 1141 |
|   | Carried on 1 Gbps |   |   | 674 | 645 | 610 | 599 | 590 | 255 | 353 | 486 | 532 | 621 | 648 | 690 |
|   | Limit: 80% of 1 Gbps |   |   | 800 | 800 | 800 | 800 | 800 | 800 | 800 | 800 | 800 | 800 | 800 | 800 |
|   | Room left at 1 Gbps |   |   | 126 | 155 | 190 | 201 | 210 | 545 | 447 | 314 | 268 | 179 | 152 | 110 |
|   | Limit: 80% of 2 Gbps |   |   | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 |
|   | Room left at 2 Gbps, all services |   |   | 881 | 906 | 941 | 957 | 967 | 1295 | 1115 | 954 | 663 | 545 | 502 | 459 |
|   | CCTV fits in this hour? |   |   | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no |
|   | Highest hour, all services |   | 1219 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Highest hour, carried on 1 Gbps |   | 797 |   |   |   |   |   |   |   |   |   |   |   |   |
| What is held back, and why |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S16 | CCTV central viewing (Tier 2) | Store recorders keep 30 days. 131 Mbps, the largest steady load. Can run 01:00 to 10:59 and 19:00 to 21:59 if Asset Protection asks. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S17 | Digital signage (Tier 4) | Screens loop the last playlist. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S32 | Data warehouse (Tier 3) | Forecast falls back to last week's. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S14 | Finance ERP (Tier 3) | 72-hour objective. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S13 | Payroll (Tier 3) | Runs Tuesday; needs S12 and S14. Bank repeats last week's file on request. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S12 | Scheduling and time clock (Tier 3) | Clocks store punches for 7 days. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S38 | Vendor-managed inventory portal (Tier 3) | 72-hour objective. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (3 more rows and more columns in the original file)

**Sheet: Data loss**

| Age of the NJ2 copy at 02:30, by replication group |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From 14 days of hourly lag readings. The age at 02:30 is the midpoint of the readings at 02:00 and 03:00. Between 01:00 and 05:00 the data warehouse load fills the 800 Mbps inter-site link and every group falls behind. |   |   |   |   |   |   |   |   |   |
| Group | Size, TB | Sunday 28 June, min | Sunday 5 July, min | Highest of 14 nights at 02:30 | Highest reading, any hour | Highest outside 01:00 to 05:00 | Figure to rely on at 02:30, min | Expected after item 6, min | Services |
| RG1 | 4.2 | 20.7 | 23.55 | 23.7 | 44.5 | 3.6 | 25 | 4 | S01, S21 |
| RG2 | 18.6 | 21.95 | 24.25 | 24.35 | 43.4 | 3.6 | 25 | 4 | S03, S04, S06, S24, S25, S39 |
| RG3 | 22.4 | 20.75 | 23.2 | 23.2 | 42.9 | 3.6 | 25 | 4 | S05, S19, S26, S38 |
| RG4 | 31.8 | 20.15 | 24.7 | 24.7 | 44.8 | 3.6 | 25 | 4 | S02, S07, S08, S09, S10, S11, S15, S27, S35 |
| RG5 | 71 | 21.5 | 23.35 | 24.3 | 43.1 | 3.6 | 25 | 4 | S12, S13, S14, S18, S20, S28, S31, S32, S34, S36, S37 |
| Total | 148 |   |   |   |   |   |   |   |   |
| Age at 02:30 on each night, minutes |   |   |   |   |   |   |   |   |   |
| Date | RG1 | RG2 | RG3 | RG4 | RG5 | RG5 data sent 01:00 to 05:00, GB |   |   |   |
| 2026-06-28 | 20.7 | 21.95 | 20.75 | 20.15 | 21.5 | 1380.9 |   |   |   |
| 2026-06-29 | 12.05 | 11.75 | 13.05 | 13.3 | 13.1 | 1326.5 |   |   |   |
| 2026-06-30 | 18.7 | 19.85 | 17.6 | 20.1 | 18.35 | 1379.6 |   |   |   |
| 2026-07-01 | 12.75 | 13.55 | 12.9 | 12.8 | 12.25 | 1349.1 |   |   |   |
| 2026-07-02 | 23.7 | 22.2 | 22.15 | 20.6 | 24.3 | 1381.7 |   |   |   |
| 2026-07-03 | 21.85 | 22.2 | 21.9 | 21.05 | 21.3 | 1370 |   |   |   |
| 2026-07-04 | 12.5 | 11.25 | 12 | 11.55 | 11.7 | 1328.6 |   |   |   |
| 2026-07-05 | 23.55 | 24.25 | 23.2 | 24.7 | 23.35 | 1385.3 |   |   |   |
| 2026-07-06 | 13.35 | 12.45 | 13.6 | 12.6 | 13 | 1347.1 |   |   |   |
| 2026-07-07 | 22.85 | 24.35 | 22.95 | 24.3 | 21.75 | 1382 |   |   |   |
| 2026-07-08 | 20.4 | 20.9 | 19.3 | 19.45 | 18.8 | 1382.8 |   |   |   |
| 2026-07-09 | 19.05 | 20.75 | 19.1 | 18.15 | 18.85 | 1377.2 |   |   |   |
| 2026-07-10 | 21.05 | 18.9 | 20 | 20.8 | 18.2 | 1348.6 |   |   |   |
| 2026-07-11 | 16.55 | 14.85 | 14.65 | 15.65 | 17.8 | 1377 |   |   |   |
| The worst reading is 45 minutes, at 04:00 on Sunday 5 July. A loss between 03:00 and 04:00 would cost more than the planning case. Groups are copied separately, so their ages can differ by a few minutes; owners reconcile at Step 14. |   |   |   |   |   |   |   |   |   |

**Sheet: After the work**

| Timed recovery schedule after items 1 to 8 are done |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected, not proved. To be shown by exercise (item 9). NJ2 switches accept local control, a firewall deputy is trained, all stores have NJ2 tunnels, partners hold the NJ2 addresses and DNS names expire in 300 seconds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Stage | Work | Lead | Deputy | Where | Cannot start until | Start, min after loss | Minutes | End, min after loss | Start, clock | End, clock | Basis of time | Actual start | Actual end |
| 1 | Call-out | Escalate and call out staff | Duty manager | Next duty manager | Telephone | - | 0 | 15 | 15 | 2026-07-19 02:30 | 2026-07-19 02:45 | Policy |   |   |
| 2 | Call-out | Decide and declare | Two declaring officers | Third declaring officer | Telephone | Step 1 | 15 | 45 | 60 | 2026-07-19 02:45 | 2026-07-19 03:30 | Policy |   |   |
| 3b | Call-out | Tristate Recovery Order | Larry Petrov | None (Table D-1 names one person) | Telephone | Step 2 | 60 | 10 | 70 | 2026-07-19 03:30 | 2026-07-19 03:40 | Estimate |   |   |
| 3c | Call-out | Anchor DNS, Paylane, Meridian, Raritan | Larry Petrov | Jacob Brown | Telephone | Step 3b | 70 | 10 | 80 | 2026-07-19 03:40 | 2026-07-19 03:50 | Estimate |   |   |
| 4 | Network and storage | Promote the storage copies | Leilani Robinson | Systems on-call (remote only) | Cage | Step 2, Leilani arrives | 60 | 35 | 95 | 2026-07-19 03:30 | 2026-07-19 04:05 | Measured |   |   |
| 7 | Network and storage | LIC1 ranges on NJ2-CORE-1 | Lucas Ortiz | Arjun Walker | Cage | Step 2, Lucas arrives | 75 | 25 | 100 | 2026-07-19 03:45 | 2026-07-19 04:10 | Measured |   |   |
| 8b | Network and storage | LIC1 ranges on NJ2-CORE-2 | Lucas Ortiz | Arjun Walker | Cage | Step 7 | 100 | 15 | 115 | 2026-07-19 04:10 | 2026-07-19 04:25 | Estimate |   |   |
| 9 | Network and storage | Firewall: recovery rules | Terrence Gutierrez (new deputy) | Jose Morgan | Cage | Step 2, Terrence arrives | 65 | 30 | 95 | 2026-07-19 03:35 | 2026-07-19 04:05 | Measured |   |   |
| 11 | Network and storage | Store hubs: offer LIC1 ranges | Terrence Gutierrez | Lucas Ortiz | Cage | Step 7, Step 9 | 100 | 20 | 120 | 2026-07-19 04:10 | 2026-07-19 04:30 | Measured |   |   |
| 12 | Common services | Directory, sign-on, DNS, time, RADIUS | Leilani Robinson | Systems on-call (remote only) | Cage | Step 4, Step 7, Step 9 | 100 | 40 | 140 | 2026-07-19 04:10 | 2026-07-19 04:50 | Measured |   |   |
| 13 | Common services | Public DNS: take over and edit | Arjun Walker | Terrence Gutierrez | Cage | Step 2, Arjun arrives | 120 | 30 | 150 | 2026-07-19 04:30 | 2026-07-19 05:00 | Estimate |   |   |
| 14 | Common services | Database cluster A, message bus, keys | Leilani Robinson | Systems on-call | Cage | Step 12 | 140 | 50 | 190 | 2026-07-19 04:50 | 2026-07-19 05:40 | Measured |   |   |
| 16 | Applications | Payment switch | Payments on-call | None named | Remote | Step 14, Step 9 | 190 | 25 | 215 | 2026-07-19 05:40 | 2026-07-19 06:05 | Measured |   |   |
| 17 | Applications | Register central services | Stores on-call | None named | Remote | Step 14, Step 11 | 190 | 25 | 215 | 2026-07-19 05:40 | 2026-07-19 06:05 | Measured |   |   |
| 18a | Applications | Drug file, labels, RxCore, gateway | Pharmacy on-call | None named | Remote | Step 14, Step 11 | 190 | 30 | 220 | 2026-07-19 05:40 | 2026-07-19 06:10 | Measured |   |   |
| 18b | Applications | Certificate services | Systems on-call | Leilani Robinson | Remote | Step 14 | 190 | 20 | 210 | 2026-07-19 05:40 | 2026-07-19 06:00 | Estimate |   |   |
| 18c | Applications | Claims link: start | Pharmacy on-call | None named | Remote | Step 14 | 190 | 10 | 200 | 2026-07-19 05:40 | 2026-07-19 05:50 | Estimate |   |   |
| 19a | Applications | Price file and product catalog | Digital on-call | None named | Remote | Step 14 | 190 | 20 | 210 | 2026-07-19 05:40 | 2026-07-19 06:00 | Estimate |   |   |
| 19b | Applications | Online shop | Digital on-call | None named | Remote | Step 19a, Step 16 | 215 | 10 | 225 | 2026-07-19 06:05 | 2026-07-19 06:15 | Estimate |   |   |
| 20a | Applications | License server, telephony, mail relay, EDI | Systems on-call | Leilani Robinson | Remote | Step 12 | 140 | 30 | 170 | 2026-07-19 04:50 | 2026-07-19 05:20 | Estimate |   |   |
| 20b | Applications | Warehouse management | Distribution on-call | None named | Remote | Step 14 | 190 | 30 | 220 | 2026-07-19 05:40 | 2026-07-19 06:10 | Estimate |   |   |
| 20c | Applications | Loyalty; store ordering; cold-chain | Each on-call team | None named | Remote | Step 14, Step 20a | 190 | 30 | 220 | 2026-07-19 05:40 | 2026-07-19 06:10 | Estimate |   |   |
| 20d | Applications | Voice picking; route planning | Distribution on-call | None named | Remote | Step 20b, Step 20a | 220 | 30 | 250 | 2026-07-19 06:10 | 2026-07-19 06:40 | Estimate |   |   |
| 20e | Applications | Refill portal | Pharmacy on-call | None named | Remote | Step 18a | 220 | 15 | 235 | 2026-07-19 06:10 | 2026-07-19 06:25 | Estimate |   |   |
| 22a | Run from NJ2 | First cloud backup from NJ2 | Systems on-call | Leilani Robinson | Remote | Fixed time | 1170 | 0 | 1170 | 2026-07-19 22:00 | 2026-07-19 22:00 | Fixed time |   |   |
| 22b | Run from NJ2 | Store software images: first night run | Store Systems on-call | None named | Remote | Fixed time | 1230 | 0 | 1230 | 2026-07-19 23:00 | 2026-07-19 23:00 | Fixed time |   |   |
| 24 | Run from NJ2 | Move to the 10 Gbps hand-off and test | Arjun Walker | Lucas Ortiz | Cage | Fixed time | 1590 | 60 | 1650 | 2026-07-20 05:00 | 2026-07-20 06:00 | Estimate |   |   |
| 25a | Run from NJ2 | Release held services, except payroll | Each on-call team | Systems on-call | Remote | Step 24 | 1650 | 30 | 1680 | 2026-07-20 06:00 | 2026-07-20 06:30 | Estimate |   |   |
| 25b | Run from NJ2 | Release payroll | HR on-call | None named | Remote | Step 25a | 1680 | 30 | 1710 | 2026-07-20 06:30 | 2026-07-20 07:00 | Estimate |   |   |
| Steps in bold red set the time at which payments return. Delay to any of them delays payments by the same amount. Amber: the time is an estimate and has never been measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What to put right**

| What must be put right, in order |   |   |   |   |   |
|---|---|---|---|---|---|
| Nothing here is done until the plan is approved. Dates are proposals and assume approval on Wednesday 22 July. No costs are given. |   |   |   |   |   |
| No. | Work | Who | Proposed date | Needs | What it changes |
| 1 | Make the plan usable in the cage. Place a printed copy, the telephone list, the NJ2 local passwords (sealed), a console cable and a laptop in cage 14. Renew Lucas Ortiz's badge (expired 30 April) and Terrence Gutierrez's before 30 November. Ask Tristate to add a second person to Table D-1. Add a … | Arjun Walker; Larry Petrov for Tristate; Marvin Watson for badges | Fri 24 July | No equipment change | Removes the risk that staff arrive and cannot start. Removes the untested sign-in on which the shop and e-prescription times depend (fallback: Monday evening). |
| 2 | Have the NJ2 addresses added at ScriptBridge (203.0.113.170) and NorthPoint (203.0.113.171). | Larry Petrov | Send Thu 23 July; in place Thu 30 July | 5 and 2 business days | Claims link: 3 days 6 hours becomes 4 h 30 min, and 3 h 35 min with item 4. E-prescriptions: 5 h 25 min becomes 3 h 55 min with items 3 and 4. |
| 3 | Cut the life of the public DNS names that move (rx, refill, erx, sso, vpn, edi, smtp-out, SPF) to 300 seconds. | Arjun Walker | Fri 24 July | Change at the LIC1 master | Refill portal: 28 hours for all customers becomes about 5, and about 4 with item 4. |
| 4 | Correct the two command authorization lines on NJ2-EDGE-1, EDGE-2, CORE-1 and CORE-2 while the LIC1 sign-on servers are up. In the same window, train and name a firewall deputy who lives near NJ2 and load the recovery addresses on the firewall. | Arjun Walker; Jose Morgan; Terrence Gutierrez proposed as deputy | Fri 31 July | Change window at NJ2 | Takes 55 minutes off every service. Payments fall from 4 h 45 min to 3 h 50 min. Both halves are needed: the switch fix alone saves nothing and the deputy alone saves 5 minutes. |
| 5 | Check that store routers accept a local sign-in when LIC1 is gone, then give the 47 stores a tunnel to NJ2: 38 by SIM, 9 by visit. | Terrence Gutierrez | Fri 14 August; 24 pharmacies first | About 10 hours of SIM work and 9 visits | All 186 stores come back together. Last store: 14 hours becomes under 4 hours. |
| 6 | Take the data warehouse volumes out of replication group RG5 and limit their rate, so that the 01:00 load no longer holds up the other groups. | Leilani Robinson | Fri 14 August | Storage change and re-copy | Data loss at 02:30: about 25 minutes becomes about 4, the level seen outside the load. |
| 7 | Buy and fit 10GBASE-LR optics and a 10 Gbps inside port on NJ2-EDGE-1, then place a test Recovery Order. | Larry Petrov; Arjun Walker | Order by Fri 31 July; test by end August | 10 business days' notice of the test | Services held back for capacity: 52 hours becomes about 28. |
| 8 | Move the Meridian NJ2 port off the LIC1 building (Newark or Manhattan node). | Larry Petrov | Order by Fri 31 July | Carrier lead time not known | NJ2 keeps two internet lines when LIC1 is lost. Today it keeps one. |
| 9 | Exercise the plan as written: night call-out, LIC1 sign-on servers cut off, owners confirming, partners live, public names changed. | Jacob Brown | By 31 October | Items 1 to 5 done | Shows whether the Tier 1 figures can be relied upon. BC-02 section 7.1 requires a 2026 exercise. |
| 10 | Build margin: a directory, sign-on and RADIUS server running at NJ2 at all times; a second storage engineer able to reach NJ2; and the right to announce 198.51.100.0/24 from NJ2 (Tristate Table C-1 and a route authorization for AS64510). | Leilani Robinson; Arjun Walker | Design by end September | Design work | Up to 40 minutes off the directory step, and a deputy for storage. After items 1 to 8, five of the nine Tier 1 services have only 0 to 10 minutes of margin. |
| Effect on payments (S01), tested in the schedule model |   |   |   |   |   |
|   | As it stands | 4:45:00 |   |   |   |
|   | Switch fix only (first half of item 4) | 4:45:00 |   |   |   |
|   | Firewall deputy only (second half of item 4) | 4:40:00 |   |   |   |
|   | Both, with addresses loaded | 3:50:00 |   |   |   |
|   | Rows 2 and 3 are worked results, entered as values. All others are live. |   |   |   |   |

**Sheet: Start order**

| What each service needs, and where ratings do not fit |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A service cannot start until everything in "Must have" is running. Ten services are rated lower than a service that depends on them. Restoring in tier order would fail, so the plan starts them early. |   |   |   |   |   |   |
| ID | Service | Tier | Must have (hard) | Runs better with (soft) | Started at step | Rating problem |
| S01 | Payment authorization switch | 1 | S21 Database cluster A, S22 Key management, S28 Internal DNS and DHCP | - | 16 |   |
| S02 | Register central services (totals, lookups, returns) | 1 | S21 Database cluster A, S27 Message bus, S20 Directory and single sign-on | S15 Price file and shelf-label distribution, S19 Loyalty and digital coupons | 17 |   |
| S03 | Pharmacy dispensing (RxCore) | 1 | S21 Database cluster A, S20 Directory and single sign-on, S24 Clinical drug file and interaction screening, S25 Pharmacy label and leaflet service | S39 Pharmacy claims link, S29 Telephony call control | 18 |   |
| S04 | E-prescription gateway | 1 | S03 Pharmacy dispensing, S37 Certificate services | - | 18 |   |
| S05 | Online shop and click-and-collect | 1 | S20 Directory and single sign-on, S21 Database cluster A, S26 Product catalog, S01 Payment authorization switch | S19 Loyalty and digital coupons, S30 Outbound mail relay | 19 |   |
| S20 | Directory and single sign-on (ADFS) | 1 | S23 Network time, S28 Internal DNS and DHCP | - | 12 |   |
| S21 | Database cluster A | 1 | S28 Internal DNS and DHCP, S20 Directory and single sign-on | - | 14 |   |
| S28 | Internal DNS and DHCP | 1 | - | - | 12 |   |
| S39 | Pharmacy claims link (NorthPoint) | 1 | S28 Internal DNS and DHCP, S21 Database cluster A | - | 18, 23 |   |
| S06 | Refill portal and mobile app | 2 | S03 Pharmacy dispensing, S20 Directory and single sign-on | S30 Outbound mail relay | 20 |   |
| S07 | Warehouse management (Bronx and Edison) | 2 | S21 Database cluster A, S27 Message bus | S11 Route planning and delivery tracking | 20 |   |
| S08 | Voice picking | 2 | S07 Warehouse management, S36 License server | - | 20 |   |
| S09 | Store ordering and replenishment | 2 | S27 Message bus, S21 Database cluster A, S35 Supplier EDI | S32 Data warehouse | 20 |   |
| S11 | Route planning and delivery tracking | 2 | S07 Warehouse management | S34 Remote access VPN and MFA | 20 |   |
| S16 | CCTV central viewing | 2 | S20 Directory and single sign-on | - | 25 |   |
| S18 | Store software image distribution | 2 | S20 Directory and single sign-on | - | 22 |   |
| S19 | Loyalty and digital coupons | 2 | S21 Database cluster A, S27 Message bus | - | 20 |   |
| S26 | Product catalog | 2 | S15 Price file and shelf-label distribution, S21 Database cluster A | - | 19 | Rated 2, but needed by Tier 1: S05 |
| S27 | Message bus | 2 | - | - | 14 | Rated 2, but needed by Tier 1: S02 |
| S29 | Telephony call control (stores and pharmacies) | 2 | S28 Internal DNS and DHCP | - | 20 |   |
| S34 | Remote access VPN and MFA | 2 | S20 Directory and single sign-on | - | 12 |   |
| S10 | Cold-chain temperature monitoring | 3 | S27 Message bus | S30 Outbound mail relay | 20 |   |
| S12 | Associate scheduling and time clock | 3 | S20 Directory and single sign-on | - | 25 |   |
| S13 | Payroll | 3 | S12 Associate scheduling and time clock, S14 Finance ERP | - | 25 |   |
| S14 | Finance ERP | 3 | S21 Database cluster A, S20 Directory and single sign-on | - | 25 |   |
| S15 | Price file and shelf-label distribution | 3 | S21 Database cluster A | S27 Message bus | 19 | Rated 3, but needed by Tier 1: S05 |
| S22 | Key management (HSM pair) | 3 | - | - | 14 | Rated 3, but needed by Tier 1: S01, S04, S05 |
| S24 | Clinical drug file and interaction screening | 3 | S21 Database cluster A | - | 18 | Rated 3, but needed by Tier 1: S03, S04 |
| S25 | Pharmacy label and leaflet service | 3 | - | S20 Directory and single sign-on | 18 | Rated 3, but needed by Tier 1: S03, S04 |
| S30 | Outbound mail relay | 3 | - | - | 20 |   |
| S32 | Data warehouse | 3 | - | S21 Database cluster A | 25 |   |
| S35 | Supplier EDI | 3 | S28 Internal DNS and DHCP | S37 Certificate services | 20 | Rated 3, but needed by Tier 2: S09 |
| S37 | Certificate services (internal PKI, revocation) | 3 | S22 Key management | - | 18 | Rated 3, but needed by Tier 1: S04 |
| S38 | Vendor-managed inventory portal | 3 | S20 Directory and single sign-on, S26 Product catalog | - | 25 |   |
| S17 | Digital signage | 4 | - | S26 Product catalog | 25 |   |
| S23 | Network time | 4 | - | - | 12 | Rated 4, but needed by Tier 1: S01, S02, S03, S04, S05 and others |
| S31 | Intranet | 4 | S20 Directory and single sign-on | - | 25 |   |
| S33 | Backup copy to cloud vault | 4 | S28 Internal DNS and DHCP | - | 22 |   |
| S36 | License server | 4 | S28 Internal DNS and DHCP | - | 20 | Rated 4, but needed by Tier 2: S08 |

**Sheet: Addresses**

| Addresses that change when we run from NJ2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| LIC1 public addresses (198.51.100.x) do not work from NJ2: Tristate accepts only 203.0.113.0/24 there. Each service takes the same last number in 203.0.113.x. |   |   |   |   |   |   |
| Public DNS (Step 13) |   |   |   |   |   |   |
| Name | Type | Now | Change to | DNS life now, seconds | Service | Note |
| @ (bare name) | A | 198.51.100.140 | 203.0.113.140 | 300 | S05 |   |
| www | A | 198.51.100.140 | 203.0.113.140 | 300 | S05 |   |
| shop | A | 198.51.100.140 | 203.0.113.140 | 300 | S05 | img follows it |
| erx | A | 198.51.100.170 | 203.0.113.170 | 3600 | S04 | ScriptBridge calls this name |
| sso | A | 198.51.100.160 | 203.0.113.160 | 3600 | S20 |   |
| vpn | A | 198.51.100.20 | 203.0.113.4 | 3600 | S34 | vpn2 already points to 203.0.113.4 |
| rx | A | 198.51.100.150 | 203.0.113.150 | 86400 | S06 | refill and m.rx follow it |
| edi | A | 198.51.100.147 | 203.0.113.147 | 86400 | S35 | Needs the firewall entry in Step 10 |
| smtp-out | A | 198.51.100.146 | 203.0.113.146 | 86400 | S30 | Needs the firewall entry in Step 10 |
| @ (SPF) | TXT | ip4:198.51.100.0/24 | add ip4:203.0.113.0/24 before -all | 86400 | S30 | Without it our mail fails the sender check |
| vendors | A | 198.51.100.145 | 203.0.113.145 | 86400 | S38 | Held service; needs a firewall entry first |
| Leave ns-master, hub-a, hub-b and hub-nj as they are. Set the life of every changed record to 300. |   |   |   |   |   |   |
| Firewall translations (Step 10) |   |   |   |   |   |   |
| Object | Service | Inside address | Public address now | Public address in recovery |   |   |
| DR-SHOP | S05 | 10.20.30.140 | 198.51.100.140 | 203.0.113.140 |   |   |
| DR-RX-PORTAL | S06 | 10.20.31.150 | 198.51.100.150 | 203.0.113.150 |   |   |
| DR-SSO | S20 | 10.20.8.60 | 198.51.100.160 | 203.0.113.160 |   |   |
| DR-ERX-GW | S04 | 10.20.31.170 | 198.51.100.170 | 203.0.113.170 |   |   |
| DR-CLAIMS | S39 | 10.20.31.171 | 198.51.100.171 | 203.0.113.171 |   |   |
| DR-PAY-SWITCH | S01 | 10.20.32.172 | 198.51.100.172 | 203.0.113.172 |   |   |
| NJ2-PAY-TEST | Test object | 10.40.32.172 | 203.0.113.172 | Remove: it holds the payment address |   |   |
| DR-EDI (new) | S35 | NOT ON FILE - fill in | none | 203.0.113.147 |   |   |
| DR-SMTP-OUT (new) | S30 | NOT ON FILE - fill in | none | 203.0.113.146 |   |   |
| DR-VENDORS (new) | S38 | NOT ON FILE - fill in | none | 203.0.113.145 |   |   |
| DR-INSIDE-OUT (new) | All other outbound | 10.20.0.0/16 | none | 203.0.113.200 |   |   |
| Outside parties |   |   |   |   |   |   |
| Party | Used for | Our address on their list | Address in recovery | To change |   | Out of hours |
| Paylane Merchant Services | S01 payments | 198.51.100.172 and 203.0.113.172 | 203.0.113.172 (already allowed) | None needed. List changes take 5 business days |   | Operations desk, 24 hours |
| ScriptBridge Network | S04 e-prescriptions | 198.51.100.170 | 203.0.113.170 | Emergency form: 4 hours from receipt, any day. Normal: 5 business days |   | 24-hour desk. Holds undelivered scripts 24 hours, then fails them to the prescriber |
| NorthPoint Claims Exchange | S39 claims | 198.51.100.171 | 203.0.113.171 | 2 business days |   | None. Monday to Friday 08:00 to 18:00 |
| OrderWay EDI | S35 supplier EDI | No address check | 203.0.113.147 | None needed |   | Yes |
| Tristate Fiber Networks | Line NJ2-INT-A | - | - | Recovery Order by telephone, any hour; 2 Gbps within 24 hours. Route changes: 3 business days |   | Network Operations Center, 24 hours |
| Meridian Lightpath | Line NJ2-INT-B | - | - | Dead with LIC1: port is in 31-08 Hunters Point Ave |   | - |
| Anchor DNS | Public DNS and registrar | - | - | Role change about 15 minutes once signed in. Account recovery 1 business day |   | Telephone support 24 hours |
| Raritan Colocation | NJ2 cage 14, agreement RCP-2207 | - | - | Remote hands within 30 minutes. New or renewed badge: 2 business days |   | 24 hours |

**Sheet: Staff**

| Recovery staff: arrival at NJ2 and who can do what |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Arrival = escalation + 30 minutes to leave home + night travel. Only people in the cage can work on the network until the VPN is back (Step 12). |   |   |   |   |   |   |   |
| Name | Position | Home | Travel to NJ2, night | Arrives, min after loss | Arrives, clock | NJ2 badge | Part in the recovery |
| Leilani Robinson | Storage and Systems Lead | New Brunswick, NJ | 15 | 60 | 2026-07-19 03:30 | Valid to 31 Mar 2027 | Storage, directory, databases. No deputy can work in the cage. |
| Terrence Gutierrez | Network Engineer | Edison, NJ | 20 | 65 | 2026-07-19 03:35 | Valid to 30 Nov 2026 | CORE-1 and CORE-2 control, store moves, store visits |
| Lucas Ortiz | Senior Network Engineer | Newark, NJ | 30 | 75 | 2026-07-19 03:45 | Expired 30 Apr 2026 | EDGE-1 control, hubs, store moves, store visits. Leilani Robinson must meet him at the desk. |
| Arjun Walker | Principal Network Engineer | Astoria, Queens | 75 | 120 | 2026-07-19 04:30 | Valid to 31 Mar 2027 | Leads in the cage from arrival. Core switches, public DNS |
| Jose Morgan | Network Security Engineer | Yonkers, NY | 80 | 125 | 2026-07-19 04:35 | Valid to 31 Mar 2027 | Firewall. No deputy: position vacant since February |
| Larry Petrov | Manager, Telecommunications | Great Neck, NY |   | Not travelling | - | None | Works by telephone from home. Only person who may place the Tristate order |
| Marvin Watson | Manager, Data Center Facilities | Sunnyside, Queens |   | Not travelling | - | None | LIC1 landlord, insurers and site access, by telephone |
| Who can do what (staff list, July 2026) |   |   |   |   |   |   |   |
| Work | Lead | Deputy | Can a deputy act on the night? |   |   |   |   |
| Core switching and routing | Arjun Walker | Lucas Ortiz | Yes |   |   |   |   |
| Console work, password recovery | Arjun Walker | Lucas Ortiz, Terrence Gutierrez | Yes |   |   |   |   |
| Store tunnels and hubs | Terrence Gutierrez | Lucas Ortiz, Arjun Walker | Yes |   |   |   |   |
| Firewalls | Jose Morgan | Vacant | No |   |   |   |   |
| Public DNS and numbering | Arjun Walker | Terrence Gutierrez | Yes |   |   |   |   |
| Storage, directory, databases | Leilani Robinson | Systems on-call (rota of 4) | No, not before Step 12: they work by VPN only |   |   |   |   |
| Application start and checks | Application on-call teams | None named | Remote only, after Step 12 |   |   |   |   |
| Carrier orders and faults | Larry Petrov | None | No: Tristate Table D-1 names him alone |   |   |   |   |

… (5 more sheets in the original file: Return, Exercise check, Inputs, Assumptions, Replication log)
