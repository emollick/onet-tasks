# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Data\_Center\_Recovery\_Plan\_2026.docx

[Open the file](output/Data_Center_Recovery_Plan_2026.docx) · Word document, 57 KB

For the Audit and Risk Committee, July 28, 2026. Replaces the plan of June 2022. All hours count from the moment the Ashwaubenon building is lost.

**If the building were lost today, we could not bring back any of the 29 systems it holds.** Our backups are copied to the Yahara recovery site in Madison, but the passwords that open them are kept only in Ashwaubenon. We will seal copies in Yahara's vault on Friday, July 24, at no charge. The hours below hold from that day and not before.

##### What we can promise once the passwords are sealed

| **System**                                                                 | **Promise**  | **Calculated**     | **Most entries we could lose** | **Calculated after the August changes** |
|----------------------------------------------------------------------------|--------------|--------------------|--------------------------------|-----------------------------------------|
| **DockMaster**: loading at the three fluid plants                          | **18 hours** | 14.5 hours         | 31 hours                       | 14.6 hours. Under 1 hour lost           |
| **Lab results, customer orders (EDI), batch records**                      | **24 hours** | 15.3 to 18.3 hours | 26 to 30 hours                 | 15.5 to 18.5 hours. Under 1 hour lost   |
| **ERP**: invoices, payables, ledger                                        | **48 hours** | 34.1 hours         | 36 hours                       | 15.9 hours. About 40 minutes lost       |
| **Member milk payments** and the smaller systems                           | **48 hours** | up to 34.6 hours   | 25 to 28 hours                 | up to 21.6 hours. Loss unchanged        |
| **Signing in to mail, Teams, milk pickup routes** and other vendor systems | **12 hours** | 11.1 hours         | None                           | Never stops                             |

The promise is the calculated time plus one complete failed restore, rounded up. If the last nightly copy to Madison had failed, as DockMaster's did on June 18, add a day to the entries lost.

**For the lenders: ERP within 48 hours, with up to 36 hours of entries to key again.** The credit line covers about six days without invoicing. The 4 hours promised in 2022 counted from the moment Yahara handed over its machines, and relied on a live copy of ERP that has been missing two essential parts since February 21. The repair is planned for August 8. Please quote nothing shorter than 48 until the October exercise passes. If it does, 24 is within reach.

##### What we cannot promise

- **Five systems stay off while we are in Madison, up to 90 days:** InsightHub dashboards, DemandSight planning, virtual desktops, SpecBook and DocuShelf. Development and test is not backed up and would be lost.

- **EDI orders from Lakeland, NorthStar and Value Barn, 61% of fluid orders,** for two to three business days after a loss. They do not accept our Madison address. We expect to close this by July 31.

- **An unbroken run at Green Bay.** In July its cooler is full at hour 13.5, so the fillers stop for about an hour, or up to five if we need the full 18.

- **Proof.** The 2025 exercise passed with Ashwaubenon still switched on and helping. Nothing here has been run from end to end without it.

##### What we decided where everything would not fit

- **DockMaster comes before ERP.** Green Bay starts turning milk tankers away at hour 21.5. Putting ERP first would return it about 8 hours sooner, but DockMaster would then open at hour 25.7. Late invoices are collected later. Dumped milk and cut orders are gone.

- **Lab, orders and batch records also come before ERP,** because paper carries the plants for about a day and the credit line carries ERP for six.

- **The five systems above were left off for lack of memory.** Everything would need 5,408 GB; our contract gives 3,369 GB. None of the five moves product or pays anyone. Four have a workaround; DocuShelf has none, but Legal can wait 14 days.

**What happens next.** July 24: passwords sealed. July 31: the three grocers accept our Madison address. August 8: ERP copy repaired. August 15: mail and vendor sign-in no longer depend on the building. October 17 and 18: exercise with Ashwaubenon cut off. None of it needs new money. Section 10 has the names.

#### 1. The first two hours

| **The building is gone? Start here.** Use mobile phones. Do not count on Teams, mail, SharePoint or ServicePoint: new sign-ins to them go through servers in the building. Nobody goes into the building for anything. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

1.  **On-duty manager:** call Graciela Miller, 920-555-0114, then Beverly Stone, 920-555-0110. Keep calling both. Only they can declare. If neither answers in 10 minutes, send someone to each door and call Svetlana Mason, 920-555-0121.

2.  **Graciela, by 0:15:** confirm with the fire or police commander that the building cannot be used. Write down the time of loss. That is hour 0.

3.  **Graciela, by 0:30:** text everyone in section 3: "Ashwaubenon data center lost at \[time\]. Not a drill. Reply with your name. Do not go to the building. Your start time is in section 3 of your printed plan. Sleep until then."

4.  **Adaeze Jordan, by 0:30:** call the Green Bay, Fond du Lac and Wausau plant managers. They start on paper now (section 5).

5.  **Beverly, as soon as the loss is confirmed and no later than 2:00:** phone Yahara's operations desk and declare. Desk number: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ (not in our files; write it in before printing). Say: agreement YRS-2023-0418; disaster at the primary site; full contracted configuration; Graciela Miller will collect our sealed items. Write down the time. Yahara's four hours start there, and subscribers are served in the order they call.

6.  **Graciela and Ethan Stallworth, by 2:00:** drive to Yahara, 4410 Femrite Court, Madison, in one car. Ethan drives; Graciela works the phone. Bring photo ID and hardware tokens. Yahara releases the packet only to Graciela or Beverly.

7.  **Kelly Vandenberg and NET-ENG-2 travel separately,** at the times in section 3. Never put Kelly and Ethan in the same car.

**If in doubt, declare.** Withdrawing within six hours costs half the declaration fee, about \$45,000. Every hour of waiting moves every later hour in this plan.

##### Write the times here

Time of loss (hour 0): \_\_\_\_\_\_\_\_\_\_\_\_ Declared: \_\_\_\_\_\_\_\_\_\_\_\_ Hosts due, four hours later: \_\_\_\_\_\_\_\_\_\_\_\_

| **Hour** | **If lost Sunday 9 p.m.** | **Today** | **What should be true**                                |
|----------|---------------------------|-----------|--------------------------------------------------------|
| 2        | Sunday 11 p.m.            |           | Declared. First car on the road                        |
| 6        | Monday 3 a.m.             |           | Yahara has handed over the hosts                       |
| 7.5      | Monday 4:30 a.m.          |           | Restores running, deletion off, plants connected       |
| 11.1     | Monday 8 a.m.             |           | Sign-in and remote access back                         |
| 13.5     | Monday 10:30 a.m.         |           | Green Bay cooler full (worst July case)                |
| **14.5** | **Monday 11:30 a.m.**     |           | **DockMaster open**                                    |
| 18       | Monday 3 p.m.             |           | DockMaster at the latest, as promised                  |
| 21.5     | Monday 6:30 p.m.          |           | Green Bay turns tankers away if DockMaster is not open |
| 34.1     | Tuesday 7 a.m.            |           | ERP open in Plan A (Plan B: 15.9, Monday 1 p.m.)       |
| 48       | Tuesday 9 p.m.            |           | Everything that runs at Madison is open, as promised   |

#### 2. The order of work

Two versions. **Plan A** applies from the day the packet is sealed. **Plan B** applies once the changes in section 10 are done. They differ in how ERP comes back (below) and by a few minutes elsewhere. Clock times assume a loss at 9 p.m. on a Sunday. The workbook holds the full arithmetic.

##### Foundation

| **Hour**     | **Clock**     | **Step**                                                                                                                                      | **Who**                    | **Done when**                                                                                                  |
|--------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------------------------------------------------------------------------------------------------------------|
| 0 to 2       | 9 p.m.        | Assess, call, declare                                                                                                                         | Graciela, Beverly          | Yahara has logged our call                                                                                     |
| 2 to 6       | 11 p.m.       | Yahara readies seven hosts. Collect the packet and open the cage                                                                              | Graciela, Ethan            | Hosts answer. Packet opened, two people present                                                                |
| 6 to 7.5     | 3 a.m.        | Firewall, plant network hub, public addresses. Point outside DNS at Madison                                                                   | NET-ENG-2                  | Each fluid plant reaches Madison. DNS takes an hour to spread                                                  |
| 6 to 7       | 3 a.m.        | Install a new backup server from the media in the packet                                                                                      | Ethan                      | Console opens with a local account. Domain accounts will not work in the cage until hour 10                    |
| 7 to 7.5     | 4 a.m.        | Attach the repository with the sealed passphrase. Read the catalog                                                                            | Ethan                      | Last good restore point of each system is listed                                                               |
| **7.5**      | **4:30 a.m.** | **Switch off the repository's daily deletion**                                                                                                | **Ethan, Graciela checks** | **Off before noon. Otherwise it deletes our oldest copies every day at 12:00, and all of them within 30 days** |
| 7.5          | 4:30 a.m.     | Start the restore queue below. One at a time: two together take just as long                                                                  | Ethan                      | Directory restore is running                                                                                   |
| 7.5 to 10    | 4:30 a.m.     | Restore one domain controller, seize the five roles, remove the lost controllers, repair DNS. Do not try to promote MSN-DC03; it is read-only | Kelly                      | A domain account signs in at the cage                                                                          |
| 10 to 10.5   | 7 a.m.        | VaultKeeper                                                                                                                                   | Kelly                      | Svetlana opens it with her token                                                                               |
| 10.6 to 11.1 | 7:35 a.m.     | Sign-in agents, directory sync, remote access                                                                                                 | Kelly                      | Mail opens from outside. In Plan A this brings back all vendor systems                                         |
| 10.9 to 11.4 | 7:50 a.m.     | Logging and endpoint protection                                                                                                               | SEC-ENG-2                  | Every running server reports. Nothing opens to users before this                                               |

##### Systems, in restore order

| **No.** | **System**                                   | **Restore, hours** | **Database work from** | **Start from**  | **Open, Plan A** | **Open, Plan B** | **Says it can open** |
|---------|----------------------------------------------|--------------------|------------------------|-----------------|------------------|------------------|----------------------|
| 1       | Active Directory / DNS                       | 7.5 to 7.6         | —                      | 7.5, Kelly      | **10.0**         | 10.0             | Graciela             |
| 2       | VaultKeeper                                  | 7.6 to 7.7         | —                      | 10.0, Kelly     | **10.5**         | 10.5             | Svetlana             |
| 3       | **DockMaster WMS**                           | 7.7 to 10.5        | 10.5, DBA-3            | 12.0, APP-ENG-3 | **14.5**         | 14.6             | Distribution Mgr     |
| 4       | Sign-in services                             | 10.5 to 10.6       | —                      | 10.6, Kelly     | **11.1**         | 11.2             | Svetlana             |
| 5       | Logging, endpoint relay                      | 10.6 to 10.9       | —                      | 10.9, SEC-ENG-2 | **11.4**         | 11.5             | Svetlana             |
| 6       | LabelPoint                                   | 10.9 to 11.1       | —                      | 11.1, APP-ENG-3 | **12.1**         | 12.2             | Distribution Mgr     |
| 7       | ChronoBatch                                  | 11.1 to 11.3       | —                      | 11.3, Ama       | **12.3**         | 12.4             | Ama Valdez           |
| 8       | Certificate services                         | 11.3 to 11.3       | —                      | 11.3, SYS-ENG-5 | **11.8**         | 11.9             | Graciela             |
| 9       | LabLedger LIMS                               | 11.3 to 12.5       | 12.5, DBA-3            | 13.5, APP-ENG-5 | **15.5**         | 15.7             | Quality Director     |
| 10      | BusLink                                      | 12.5 to 12.8       | —                      | 12.8, APP-ENG-2 | **13.8**         | 13.9             | Ama Valdez           |
| 11      | TradeGate EDI                                | 12.8 to 13.3       | 13.3, DBA-2            | 13.8, APP-ENG-6 | **15.3**         | 15.5             | Customer Svc Mgr     |
| 12      | LineSight MES                                | 13.3 to 15.3       | 15.3, DBA-3            | 16.3, APP-ENG-5 | **18.3**         | 18.5             | Adaeze Jordan        |
| 13      | RouteWise TMS                                | 15.3 to 16.1       | 16.1, DBA-2            | 16.6, APP-ENG-3 | **18.1**         | 18.3             | Distribution Mgr     |
| 14      | **ERP** (Plan A)                             | 16.1 to 27.1       | 27.1, Igor             | 30.1, Ama       | **34.1**         | 15.9             | Jonathan Carlson     |
| 15      | MilkLedger                                   | 27.1 to 28.1       | 30.1, Igor             | 32.1, APP-ENG-2 | **34.6**         | 20.8             | Member Acctg Mgr     |
| 16      | TraceLot                                     | 28.1 to 28.8       | 28.8, DBA-3            | 29.3, APP-ENG-5 | **30.8**         | 20.1             | Quality Director     |
| 17      | ColdWatch                                    | 28.8 to 29.2       | 29.3, DBA-3            | 29.8, SYS-ENG-5 | **30.8**         | 20.1             | Refrigeration Mgr    |
| 18      | AssetKeeper                                  | 29.2 to 29.7       | 29.8, DBA-3            | 30.3, SYS-ENG-5 | **31.3**         | 20.6             | Maintenance Planning |
| 19      | TimeGate                                     | 29.7 to 30.2       | 30.3, DBA-3            | 30.8, SYS-ENG-5 | **31.8**         | 21.1             | HR Operations        |
| 20      | Member Portal                                | 30.2 to 30.5       | 30.8, DBA-3            | 33.1, APP-ENG-6 | **34.6**         | 21.6             | Member Services      |
| 21      | Intranet                                     | 30.5 to 30.8       | —                      | 31.3, SYS-ENG-5 | **32.3**         | 21.6             | Communications       |
| —       | File and print (Madison replica, no restore) | —                  | —                      | 10.0, Ethan     | **11.4**         | 11.5             | Graciela             |

**ERP in Plan B.** Ethan checks that ERP-REDO01 and ERP-REDO02 are in the replica group and opens the replica. Igor Moore opens the database from hour 10.5 to 11.5. Ama Valdez starts ERP at hour 11.9, once ChronoBatch runs. Open at 15.9. If the database is not open by hour 12.5, stop and put ERP back in the queue at number 14, as in Plan A.

Numbers 1 to 13 run as in Plan A, at most 15 minutes later. The rest no longer wait behind ERP:

| **Plan B**                | **Restore, hours** | **Database work from** | **Start from**  | **Open** |
|---------------------------|--------------------|------------------------|-----------------|----------|
| **ERP**, from the replica | None               | 10.5, Igor             | 11.9, Ama       | **15.9** |
| MilkLedger                | 16.3 to 17.3       | 17.3, Igor             | 18.3, APP-ENG-2 | **20.8** |
| TraceLot                  | 17.3 to 18.1       | 18.1, DBA-3            | 18.6, APP-ENG-5 | **20.1** |
| ColdWatch                 | 18.1 to 18.4       | 18.6, DBA-3            | 19.1, SYS-ENG-5 | **20.1** |
| AssetKeeper               | 18.4 to 18.9       | 19.1, DBA-3            | 19.6, SYS-ENG-5 | **20.6** |
| TimeGate                  | 18.9 to 19.4       | 19.6, DBA-3            | 20.1, SYS-ENG-5 | **21.1** |
| Member Portal             | 19.4 to 19.7       | 20.1, DBA-3            | 20.6, APP-ENG-6 | **21.6** |
| Intranet                  | 19.7 to 20.0       | —                      | 20.6, SYS-ENG-5 | **21.6** |

**If a recall is open,** TraceLot moves up to follow MES. It cannot run before DockMaster and MES.

#### 3. Who works when

Nobody works more than 12 hours, and everyone gets 10 hours off before coming back (HR-207). Driving counts. Remote access is down until hour 11, so the first people work from Yahara: seven in Plan A, eight in Plan B, of 14 seats. From then on, work from home or from a plant. A plant is safer: it reaches Madison without using a remote seat. First shifts below include the drive.

| **Name**                | **Mobile**   | **On, hours**            | **First start, if lost Sun 9 p.m.** | **Next shift**         | **Where first**      | **Job**                                                              | **Stand-in**   |
|-------------------------|--------------|--------------------------|-------------------------------------|------------------------|----------------------|----------------------------------------------------------------------|----------------|
| Graciela Miller         | 920-555-0114 | 0 to 12                  | Sun 9 p.m.                          | 24 to 36               | Yahara               | Runs the recovery. May declare. Collects the packet                  | Beverly        |
| Beverly Stone           | 920-555-0110 | 0 to 2, 12 to 24         | Sun 9 p.m., Mon 9 a.m.              | 36 to 48               | Phone, plant         | Declares. Relieves Graciela                                          | Graciela       |
| Ethan Stallworth        | 920-555-0132 | 0.5 to 12.5              | Sun 9:30 p.m.                       | 24 to 36               | Yahara               | Backup server, restores, replicas                                    | SYS-ENG-4      |
| SYS-ENG-4               | 920-555-0135 | 12 to 24                 | Mon 9 a.m.                          | 36 to 48               | Remote               | Restore queue. Goes to Madison at once if Ethan cannot               | SYS-ENG-5      |
| NET-ENG-2               | 920-555-0139 | 3.5 to 7.5               | Mon 12:30 a.m.                      | 17.5 to 29.5           | Yahara               | Firewall, plant hub, DNS                                             | Kelly          |
| Kelly Vandenberg        | 920-555-0138 | 4.5 to 16.5              | Mon 1:30 a.m.                       | 29 to 41               | Yahara               | Directory, VaultKeeper, sign-in                                      | **None yet**   |
| SEC-ENG-2               | 920-555-0123 | 8 to 20                  | Mon 5 a.m.                          | 32 to 44               | Yahara               | Logging, endpoint protection                                         | Svetlana       |
| Svetlana Mason          | 920-555-0121 | 9 to 21                  | Mon 6 a.m.                          | 33 to 45               | Phone                | Security sign-off. VaultKeeper                                       | SEC-ENG-2      |
| DBA-3                   | 608-555-0171 | 9.5 to 17 (B: to 21.5)   | Mon 6:30 a.m.                       | 27.5 to 39.5 (B: none) | Yahara               | DockMaster, LIMS, MES; then the small systems                        | DBA-2          |
| APP-ENG-3               | 920-555-0152 | 8 to 20                  | Mon 5 a.m.                          | 30 to 42               | Yahara               | LabelPoint, DockMaster, RouteWise                                    | Ama            |
| DBA-2                   | 920-555-0144 | 12.5 to 24.5             | Mon 9:30 a.m.                       | 36 to 48               | Remote               | EDI, RouteWise; SQL Server cover                                     | DBA-3          |
| Ama Valdez              | 920-555-0150 | 11 to 16 (B: to 23)      | Mon 8 a.m.                          | 28 to 40 (B: none)     | Remote               | ChronoBatch, ERP                                                     | APP-ENG-2      |
| APP-ENG-2               | 920-555-0151 | 12 to 16 (B: to 24)      | Mon 9 a.m.                          | 28 to 40 (B: none)     | Remote               | BusLink, MilkLedger                                                  | Ama            |
| APP-ENG-5               | 920-555-0154 | 13 to 18 (B: to 25)      | Mon 10 a.m.                         | 28.5 to 40.5 (B: none) | Remote               | LIMS, MES, TraceLot                                                  | APP-ENG-3      |
| APP-ENG-6               | 920-555-0155 | 13 to 18 (B: to 25)      | Mon 10 a.m.                         | 28.5 to 40.5 (B: none) | Remote               | EDI, Member Portal                                                   | APP-ENG-5      |
| SYS-ENG-5               | 920-555-0136 | 11 to 16 (B: to 23)      | Mon 8 a.m.                          | 28 to 40 (B: none)     | Remote               | Certificates and the small systems                                   | SYS-ENG-4      |
| Igor Moore              | 920-555-0143 | A: 27 to 39. B: 8 to 20  | A: Tue 12 a.m. B: Mon 5 a.m.        | Set after first shift  | A: remote. B: Yahara | ERP and MilkLedger databases. In Plan A he sleeps while ERP restores | **None yet**   |
| Adaeze Jordan           | 920-555-0160 | 0 to 2, 12 to 24         | Sun 9 p.m., Mon 9 a.m.              | 36 to 48               | Phone, plant         | Plant decisions. MES sign-off                                        | Plant managers |
| Distribution Mgr, Fluid | 920-555-0168 | 10 to 22                 | Mon 7 a.m.                          | 32 to 44               | Green Bay plant      | LabelPoint, DockMaster, RouteWise sign-off                           | Adaeze         |
| Jonathan Carlson        | 920-555-0164 | A: 30 to 38. B: 12 to 20 | A: Tue 3 a.m. B: Mon 9 a.m.         | —                      | Phone                | ERP sign-off                                                         | Beverly        |

**Handovers are at hours 12, 24 and 36.** The one leaving reads the log aloud, the one arriving repeats what is running, what is late and who is asleep. One network gap remains, from hour 16.5 to 17.5; make no network changes then.

#### 4. How we talk

- **Until sign-in is back (hour 11.1 in Plan A):** mobile calls and group text. Plant desk phones work, because the carrier hosts them. Yahara's work area has telephones at our 14 seats. Desk phones in Ashwaubenon are lost.

- **After that:** the Teams channel "Recovery" as well. Texts continue until ERP is open.

- **Status text on every even hour, from whoever runs the recovery,** even when nothing has changed. Form: "Hour 8, 5 a.m. Restoring DockMaster, done at 10.5. On time. Next text hour 10."

- **Log:** one paper log at Yahara. Time, step, name, result. Every "it can open" is written there with a name.

| **Who hears**                                                                                                                   | **From**                   | **When**                                                         | **What**                                                                                                                  |
|---------------------------------------------------------------------------------------------------------------------------------|----------------------------|------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Fluid plant managers: Green Bay \_\_\_\_\_\_\_\_\_\_\_\_, Fond du Lac \_\_\_\_\_\_\_\_\_\_\_\_, Wausau \_\_\_\_\_\_\_\_\_\_\_\_ | Adaeze Jordan              | Hours 0.5, 4, 8, 12, then every two hours until DockMaster opens | DockMaster's expected hour. They report free pallet slots and silo levels                                                 |
| Six cheese plants, two whey and powder plants                                                                                   | Adaeze's office            | Hour 1, then each shift                                          | Write batch records by hand. They have nine days of warehouse space                                                       |
| Executive team, insurer, committee chair                                                                                        | Beverly Stone              | Hours 1, 8, 16, then daily                                       | What is open, what is next                                                                                                |
| Lenders, bank, large vendors                                                                                                    | Jonathan Carlson           | Morning of day 1                                                 | The bold sentence for lenders on page 1, word for word                                                                    |
| Grocers and other customers                                                                                                     | Customer Service Manager   | Before 8 a.m. on day 1                                           | Orders by phone and e-mail, about 40 an hour. Ask Lakeland, NorthStar and Value Barn to add 203.0.113.84 if they have not |
| Haulers and member farms                                                                                                        | Milk Procurement Manager   | By hour 8                                                        | Run from printed route sheets. Which plants are taking milk                                                               |
| All staff                                                                                                                       | Human Resources Operations | Day 1, by text or phone tree                                     | Where to work. Who gets one of the 300 remote seats (section 8)                                                           |

#### 5. The three fluid plants

These hours assume the worst point of a July week, Sunday 9 p.m., with every plant loading from paper. The managers' own estimate was "about a day". Green Bay has a little over half of that.

|                                                              | **Green Bay**             | **Fond du Lac**      | **Wausau**            |
|--------------------------------------------------------------|---------------------------|----------------------|-----------------------|
| Cooler full, fillers stop                                    | **13.5** (Mon 10:30 a.m.) | 19.1 (Mon 4:05 p.m.) | 16.9 (Mon 1:50 p.m.)  |
| Silos full, tankers turned away                              | **21.5** (Mon 6:30 p.m.)  | 29.6 (Tue 2:35 a.m.) | 27.9 (Tue 12:55 a.m.) |
| Cost of each hour after that                                 | \$18,400                  | \$12,200             | \$9,200               |
| Fillers stand still if DockMaster opens at 14.5 (calculated) | 1 hour                    | None                 | None                  |
| The same if it opens at 18 (promised)                        | 4.5 hours                 | None                 | 1.1 hours             |

1.  **Hour 0.5, all three.** Load from paper, same-day orders first. Write down every pallet move. Quality keeps one paper list of every lot put on hold; DockMaster will need both before it opens.

2.  **Hour 4, all three.** Count free slots and recalculate: free slots ÷ (pallets filled − pallets shipped per hour). Report it to Adaeze.

3.  **Hour 8, all three.** Start counting the cooler, aisle by aisle, so slots can be corrected at hour 13.5.

4.  **Hour 12, Green Bay.** Stop filling anything without an order for that day. Send tankers to Fond du Lac or Wausau where the haul allows, after checking that plant's own clock.

5.  **Hour 13.5, Green Bay.** Fillers stop. Milk goes to the silos, which take eight more hours.

6.  **Hour 17, Adaeze decides.** If DockMaster will not be open by hour 20, the Milk Procurement Manager delays the pickups that can wait (farm tanks hold 48 hours) and moves Green Bay's tankers.

7.  **Hour 21.5.** If DockMaster is still not open, Green Bay turns tankers away. The member is paid either way.

Do not count on the cheese plants or outside plants from April through July. They are full.

#### 6. When something goes wrong

| **If**                                         | **Then**                                                                                                                                                                          |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Neither Graciela nor Beverly can reach Madison | Nobody else can open the packet until the change to Exhibit B is signed (section 10, item 2). Beverly calls Yahara and asks; Svetlana brings the second set                       |
| Another subscriber has declared first          | Yahara may send us to another of its sites. Our cage and backups stay in Madison. Ask for the link from that site to the cage before accepting                                    |
| Yahara is late                                 | Every hour below moves by the same amount. Tell Adaeze at once: Green Bay's hour 21.5 does not move                                                                               |
| The repository refuses the passphrase          | Try the second set. After that there is no way in. This is why item 1 is checked every time a password changes                                                                    |
| The directory restore fails                    | Start it again, from the night before if needed: 2.5 hours. DockMaster then opens at about 17                                                                                     |
| Kelly or Igor cannot be reached                | Until item 10 is done there is no trained stand-in. Use the printed lab notes and the vendor's support line. Do not promise an hour                                               |
| DockMaster's restore fails                     | Start it again ahead of everything else: 2.8 hours. It opens at about 17.3                                                                                                        |
| The ERP replica will not open (Plan B)         | At hour 12.5 go back to the backup; ERP then opens at about 34.4. Igor goes off at once and returns at hour 27, Ama by hour 18 and returns at 28. The 48-hour promise still holds |
| A host fails                                   | Yahara replaces it within 30 minutes. Restart what was on it. There is no spare room elsewhere                                                                                    |
| The cause looks like an attack                 | Stop. Call Svetlana. Her playbook applies, not this one                                                                                                                           |

#### 7. Before a system is opened to users

Each system restarts from a different moment, up to a day and a half before the loss. The gap is the danger: a lot on hold that looks released, a payment that goes twice. **All five must be true for every system:**

1.  Endpoint protection reports from each of its servers. Svetlana or SEC-ENG-2 says yes.

2.  The restore point is written in the log, and the owner has been told the date and time.

3.  Its service accounts work with passwords from VaultKeeper.

4.  Its BusLink queues are still held.

5.  The checks below are done and the owner has said yes by phone. Whoever runs the recovery then opens it.

| **System**          | **Also true before it opens**                                                                                                                                                                                                        | **Says yes**                                            |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| DockMaster          | **Quality's paper hold list is keyed and those lots are blocked.** Open one plant at a time, counted aisles first. Orders since the restore point are keyed. At each plant, one pallet is picked, labelled and gets a bill of lading | Distribution Manager, Fluid; Quality Director for holds |
| LabelPoint          | One pallet label, one case label and one bill of lading print at each plant                                                                                                                                                          | Distribution Manager, Fluid                             |
| LIMS                | Holds are entered first, then results from the bench sheets since the restore point. No lot is released until its results are in                                                                                                     | Quality Director                                        |
| BusLink             | Opens with every queue held. Release one queue at a time, when the owners at both ends agree on what was already sent                                                                                                                | Ama Valdez                                              |
| EDI                 | Certificates are valid. Each partner passes a test message. Orders and ship notices already exchanged are marked so that none goes twice. Open partner by partner                                                                    | Customer Service Manager                                |
| MES                 | Recipe versions match the line controllers; where they differ, the controller is right. Paper batch records are keyed                                                                                                                | Adaeze Jordan                                           |
| ERP                 | The ledger balances to the last posted batch. Payments in BankPort since the restore point are matched. Invoice, order and check numbers start past the gap. ChronoBatch jobs are held and released one at a time                    | Jonathan Carlson                                        |
| MilkLedger          | ERP and LIMS are open. Component tests are complete for the pay period. The last payment file at the bank is matched. A trial run agrees with last month                                                                             | Member Accounting Manager                               |
| RouteWise, TraceLot | Loads tendered by phone are keyed. TraceLot is marked "incomplete" until lots shipped from paper are entered                                                                                                                         | Distribution Manager; Quality Director                  |
| All others          | The owner signs on, finds a record from the day before the loss and changes one                                                                                                                                                      | Owner in section 2                                      |

#### 8. Running at Madison

- **What runs:** 23 systems on seven hosts, using 3,360 of 3,369 GB of memory and at most 35 of 60 TB of disk. File and print stays on our own array. The host placement is in the workbook, Capacity sheet. Nothing is added unless something is switched off. The intranet goes first.

- **ERP runs at two-thirds of its normal memory.** Normal work passed in 2025 with 380 people. Month-end close has never been tried at this size: run its jobs one after another and keep reports for the evening.

- **Backups start the night DockMaster opens,** to the Madison repository: log copies every half hour for DockMaster, LIMS, MES and EDI, and nightly for all. Production and its only backup are then in one building. Graciela brings Beverly a way to keep a second copy elsewhere by day 7; it will need money.

- **Deletion stays off.** The repository holds 238 of 320 TB. Ethan reports its level every Monday. The last copies of InsightHub, DemandSight, virtual desktops, SpecBook and DocuShelf are the only ones that exist. Nobody deletes them until those systems run at the new site.

- **Documents Research or Legal must have:** SpecBook by day 10, DocuShelf by day 14. Switch off the intranet and TimeGate for a day (clocks hold seven days of punches), start the system read-only, save what is needed to file and print, switch back.

- **Security:** other subscribers share the floor. Escort everyone, keep the cage locked, and build a second domain controller on day 2.

- **Member payments** are due by the 17th and the 26th. If MilkLedger is not open two days before, pay an advance based on last month's check.

##### The 300 remote seats

Anyone who can work from a plant does, and uses no seat. Microsoft 365, HaulTrack and the other vendor systems need no seat.

| **Group**                               | **Seats** | **Note**                                                |
|-----------------------------------------|-----------|---------------------------------------------------------|

… (the rest is in the original file)

## Recovery\_Schedule\_2026.xlsx

[Open the file](output/Recovery_Schedule_2026.xlsx) · Excel workbook, 136 KB

**Sheet: Schedule**

| Recovery schedule: every system in the application inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours are counted from the moment the Ashwaubenon building is lost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Today nothing in the building can be recovered (column F). Plan A = the sealed packet is in the Yahara vault, nothing else changed. Plan B = every change in section 10 of the plan is done. All hours are calculated; neither plan has been run end to end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | PLAN A: passwords sealed at Yahara |   |   |   | PLAN B: all changes made |   |   |   | What the owner asked for |   |
| Order it comes back | ID | System | Runs at Madison | How it comes back | Today, July 22 | Starts, hour | Open to users, hour | Clock time, Sunday 9 p.m. loss | Data we could lose, hours | Starts, hour | Open to users, hour | Clock time | Data we could lose, hours | Back within, hours | Longest they could stand, hours |
| Comes back at Madison: 23 systems |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | INF-05 | Backup management server | Yes | Installed from media | Cannot recover | 6 | 7.5 | 2026-07-27 04:30 | No user data | 6 | 7.5 | 2026-07-27 04:30 | No user data |   |   |
| 2 | INF-01 | Active Directory / DNS | Yes | Nightly backup, Madison copy | Cannot recover | 7.5 | 10 | 2026-07-27 07:00 | 24.9 | 7.5 | 10 | 2026-07-27 07:00 | 24.9 |   |   |
| 3 | INF-02 | VaultKeeper | Yes | Nightly backup, Madison copy | Cannot recover | 7.6 | 10.5 | 2026-07-27 07:30 | 25.0167 | 7.6 | 10.5 | 2026-07-27 07:30 | 25.0167 |   |   |
| 4 | INF-03 | Sign-in services | Yes | Nightly backup, Madison copy | Cannot recover | 10.5 | 11.0667 | 2026-07-27 08:04 | 24.9167 | 10.6333 | 11.2 | 2026-07-27 08:12 | 24.9167 |   |   |
| 5 | APP-15 | File and print | Yes | Madison replica | Cannot recover | 10 | 11.3667 | 2026-07-27 08:22 | 0.8667 | 10 | 11.5 | 2026-07-27 08:30 | 0.8667 | 24 | 96 |
| 6 | INF-04 | Security logging and endpoint relay | Yes | Nightly backup, Madison copy | Cannot recover | 10.5667 | 11.3667 | 2026-07-27 08:22 | 25.9 | 10.7 | 11.5 | 2026-07-27 08:30 | 25.9 |   |   |
| 7 | INF-06 | Certificate services | Yes | Nightly backup, Madison copy | Cannot recover | 11.2667 | 11.8 | 2026-07-27 08:48 | 24.6167 | 11.4 | 11.9333 | 2026-07-27 08:56 | 24.6167 |   |   |
| 8 | APP-03 | LabelPoint | Yes | Nightly backup, Madison copy | Cannot recover | 10.8667 | 12.0667 | 2026-07-27 09:04 | 25.3833 | 11 | 12.2 | 2026-07-27 09:12 | 25.3833 | 24 | 36 |
| 9 | APP-08 | ChronoBatch | Yes | Nightly backup, Madison copy | Cannot recover | 11.0667 | 12.2667 | 2026-07-27 09:16 | 24.9333 | 11.2 | 12.4 | 2026-07-27 09:24 | 24.9333 | 8 | 72 |
| 10 | APP-05 | BusLink | Yes | Nightly backup, Madison copy | Cannot recover | 12.5 | 13.7667 | 2026-07-27 10:46 | 24.9 | 12.6533 | 13.92 | 2026-07-27 10:55 | 24.9 | 8 | 48 |
| 11 | APP-02 | DockMaster WMS | Yes | A: nightly backup. B: plus log copies | Cannot recover | 7.7 | 14.5 | 2026-07-27 11:30 | 30.55 | 7.7 | 14.6333 | 2026-07-27 11:38 | 0.7 | 24 | 36 |
| 12 | APP-04 | TradeGate EDI | Yes | A: nightly backup. B: plus log copies | Cannot recover | 12.7667 | 15.3 | 2026-07-27 12:18 | 25.5167 | 12.92 | 15.4733 | 2026-07-27 12:28 | 0.7 | 8 | 48 |
| 13 | APP-06 | LabLedger LIMS | Yes | A: nightly backup. B: plus log copies | Cannot recover | 11.3 | 15.5 | 2026-07-27 12:30 | 28.5833 | 11.4333 | 15.6533 | 2026-07-27 12:39 | 0.7 | 12 | 48 |
| 14 | APP-10 | RouteWise TMS | Yes | Nightly backup, Madison copy | Cannot recover | 15.3 | 18.1 | 2026-07-27 15:06 | 27.5 | 15.5467 | 18.3467 | 2026-07-27 15:20 | 27.5 | 24 | 72 |
| 15 | APP-07 | LineSight MES | Yes | A: nightly backup. B: plus log copies | Cannot recover | 13.3 | 18.3 | 2026-07-27 15:18 | 30.0833 | 13.4733 | 18.5467 | 2026-07-27 15:32 | 0.7 | 12 | 72 |
| 16 | APP-11 | TraceLot | Yes | Nightly backup, Madison copy | Cannot recover | 28.1 | 30.8333 | 2026-07-28 03:50 | 27.3167 | 17.3467 | 20.08 | 2026-07-27 17:04 | 27.3167 | 24 | 72 |
| 17 | APP-13 | ColdWatch | Yes | Nightly backup, Madison copy | Cannot recover | 28.8333 | 30.8333 | 2026-07-28 03:50 | 25.7833 | 18.08 | 20.08 | 2026-07-27 17:04 | 25.7833 | 4 | 48 |
| 18 | APP-12 | AssetKeeper | Yes | Nightly backup, Madison copy | Cannot recover | 29.1667 | 31.3333 | 2026-07-28 04:20 | 26.4833 | 18.4133 | 20.58 | 2026-07-27 17:34 | 26.4833 | 48 | 168 |
| 19 | APP-14 | TimeGate | Yes | Nightly backup, Madison copy | Cannot recover | 29.7 | 31.8333 | 2026-07-28 04:50 | 26.3167 | 18.9467 | 21.08 | 2026-07-27 18:04 | 26.3167 | 72 | 168 |
| 20 | APP-22 | Intranet | Yes | Nightly backup, Madison copy | Cannot recover | 30.5 | 32.3333 | 2026-07-28 05:20 | 25.4 | 19.7467 | 21.58 | 2026-07-27 18:34 | 25.4 | 120 |   |
| 21 | APP-01 | ERP | Yes | A: nightly backup. B: replica | Cannot recover | 16.1 | 34.1 | 2026-07-28 07:06 | 36.2 | 10.5 | 15.9 | 2026-07-27 12:54 | 0.6333 | 8 | 72 |
| 22 | APP-09 | MilkLedger | Yes | Nightly backup, Madison copy | Cannot recover | 27.1 | 34.6 | 2026-07-28 07:36 | 28.3167 | 16.3467 | 20.8467 | 2026-07-27 17:50 | 28.3167 | 48 | 120 |
| 23 | APP-21 | Member Portal | Yes | Nightly backup, Madison copy | Cannot recover | 30.1667 | 34.6 | 2026-07-28 07:36 | 25.7167 | 19.4133 | 21.58 | 2026-07-27 18:34 | 25.7167 | 48 | 168 |
| Run by a vendor: 7 systems. The system stays up; our sign-in to it does not |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| With sign-in | SAS-01 | Microsoft 365 | No, vendor | A: with INF-03. B: sign-in never stops | No new sign-ins | 10.5 | 11.0667 | 2026-07-27 08:04 | 0 | 0 | 0 | Stays up | 0 | 4 | 24 |
| With sign-in | SAS-02 | HaulTrack | No, vendor | A: with INF-03. B: sign-in never stops | No new sign-ins | 10.5 | 11.0667 | 2026-07-27 08:04 | 0 | 0 | 0 | Stays up | 0 | 4 | 24 |
| With sign-in | SAS-03 | PeopleBridge | No, vendor | A: with INF-03. B: sign-in never stops | No new sign-ins | 10.5 | 11.0667 | 2026-07-27 08:04 | 0 | 0 | 0 | Stays up | 0 | 48 | 120 |
| With sign-in | SAS-04 | ServicePoint | No, vendor | A: with INF-03. B: sign-in never stops | No new sign-ins | 10.5 | 11.0667 | 2026-07-27 08:04 | 0 | 0 | 0 | Stays up | 0 | 8 | 72 |
| With sign-in | SAS-05 | ClientLine | No, vendor | A: with INF-03. B: sign-in never stops | No new sign-ins | 10.5 | 11.0667 | 2026-07-27 08:04 | 0 | 0 | 0 | Stays up | 0 | 8 | 72 |
| With sign-in | SAS-06 | ReeferEye | No, vendor | A: with INF-03. B: sign-in never stops | No new sign-ins | 10.5 | 11.0667 | 2026-07-27 08:04 | 0 | 0 | 0 | Stays up | 0 | 24 | 96 |
| Stays up | SAS-07 | BankPort | No, vendor | No action | Not affected | 0 | 0 | Stays up | 0 | 0 | 0 | Stays up | 0 | 4 | 24 |
| Run inside the plants: 3 systems |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stays up | PLT-01 | Pasteurizer and filler controls | No, plant | No action | Not affected | 0 | 0 | Stays up | 0 | 0 | 0 | Stays up | 0 |   |   |
| Stays up | PLT-02 | Refrigeration controls | No, plant | No action | Not affected | 0 | 0 | Stays up | 0 | 0 | 0 | Stays up | 0 |   |   |
| Stays up | PLT-03 | Truck scales | No, plant | No action | Not affected | 0 | 0 | Stays up | 0 | 0 | 0 | Stays up | 0 |   |   |
| Does not run at Madison: 6 systems. Back at the new site |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| — | APP-16 | Virtual desktops | No | Madison copy kept; restored at the new site | Cannot recover | — | New site | — | 28.35 | — | New site | — | 28.35 | 4 | 24 |
| — | APP-17 | InsightHub | No | Madison copy kept; restored at the new site | Cannot recover | — | New site | — | 44.6667 | — | New site | — | 44.6667 | 8 | 96 |
| — | APP-18 | DemandSight | No | Madison copy kept; restored at the new site | Cannot recover | — | New site | — | 31.5667 | — | New site | — | 31.5667 | 24 | 120 |
| — | APP-19 | SpecBook | No | Madison copy kept; restored at the new site | Cannot recover | — | New site | — | 29.7667 | — | New site | — | 29.7667 | 72 | 240 |
| — | APP-20 | DocuShelf | No | Madison copy kept; restored at the new site | Cannot recover | — | New site | — | 33.6 | — | New site | — | 33.6 | 72 | 336 |
| — | APP-23 | Development and test | No | Not protected | Cannot recover | — | New site | — | All of it | — | New site | — | All of it |   |   |
| Model checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every step starts after what it needs and inside its person's shift, Plan A |   |   |   |   | OK |   |   |   |   |   |   |   |   |   |   |
| The same, Plan B |   |   |   |   | OK |   |   |   |   |   |   |   |   |   |   |
| Everything set to run fits in memory and storage |   |   |   |   | OK |   |   |   |   |   |   |   |   |   |   |
| Nobody works past 12 hours or returns in under 10 |   |   |   |   | OK |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs: switches, step times and rates |   |   |   |   |
|---|---|---|---|---|
| Yellow cells can be changed. Everything else in the workbook follows. |   |   |   |   |
| Switch (1 = yes, 0 = no) | Today, July 22 | Plan A: passwords sealed | Plan B: all changes made | What it does |
| Madison passwords can be reached without Ashwaubenon | 0 | 1 | 1 | 0 = the repository, firewall and array cannot be opened, so nothing in the building can be recovered. 1 after the sealed packet is in the Yahara vault. |
| ERP replica holds the redo, control file and archive log volumes | 0 | 0 | 1 | 0 = the replica cannot be opened and ERP is restored from backup. ERP-REDO01 and 02 were created Feb 21 and never joined ERP-CG. |
| Log backups of DockMaster, LIMS, MES and EDI are copied to Madison | 0 | 0 | 1 | 0 = nightly backup only. 1 = logs copied every half hour. Adds the log files (Systems, last column) to each restore. |
| Vendor systems can be signed in to without our servers | 0 | 0 | 1 | 1 when password hash sync is the sign-in method. 0 = new sign-ins stop until INF-03 is running. |
| Trading partners accept our current Madison address | 0 | 0 | 1 | Changes which partners EDI reaches, not the hour it starts. |
| A writable domain controller already runs at Madison | 0 | 0 | 0 | Considered and not chosen. Set to 1 to see the effect: step F6 drops out. |
| Foundation step | Hours | Starts at hour | Ends at hour | Who, and where the time comes from |
| F1 Assess, call the team, declare | 2 | 0 | 2 | Graciela Miller; Beverly Stone makes the call. Tabletop 2026-03-11, 1 h 50 min. The task sheet says "service continuity lead"; the roster has no such post. |
| F2 Yahara hands over the hosts | 4 | 2 | 6 | Agreement 3.2: within 4 hours of the declaration. The 2025 exercise took 3 h 10 min; the plan uses the contract figure. |
| F3 Firewall, plant network hub, public addresses | 1.5 | 6 | 7.5 | NET-ENG-2, in the cage. 2025 exercise. |
| F4 Install a backup management server | 1 | 6 | 7 | Ethan Stallworth. Lab, 2024-11-19. |
| F5 Attach the Madison repository, read its catalog | 0.5 | 7 | 7.5 | Ethan Stallworth. Needs the repository passphrase. Lab, 2024-11-19. |
| F6 Directory: restore, seize roles, clean up, DNS | 2.5 | 7.5 | 10 | Kelly Vandenberg. Lab, 2024-11-20. Start and end shown for Plan A. |
| F7 VaultKeeper back in service | 0.5 | 10 | 10.5 | Kelly Vandenberg. Lab, 2024-11-20. Shown for Plan A. |
| F8 Sign-in agents, directory sync, RADIUS/MFA | 0.5 | 10.5667 | 11.0667 | Kelly Vandenberg. Estimate, 2026-06. Shown for Plan A. |
| F9 Log collection and endpoint protection relay | 0.5 | 10.8667 | 11.3667 | SEC-ENG-2. Estimate, 2026-06. Shown for Plan A. |
| Other inputs | Value |   |   | Source |
| Restore rate from the Madison repository, TB per hour, all streams together | 1.5 |   |   | Exercise report: one stream 1.50 to 1.51; two or three streams share the same total. Running restores side by side gains nothing. |
| ERP: open the database from a complete replica, hours | 1 |   |   | Task times, note 5; exercise 1 h 00. |
| DockMaster logs in the fullest 31-hour window in June, TB | 0.22 |   |   | For reference: basis of the 0.20 on Systems. The LIMS, MES and EDI figures there are estimates from daily change. |
| Log copies: time between copies, hours | 0.5 |   |   | Plan B setting. Today only DockMaster has a log job. It is hourly and stays at Ashwaubenon. |
| Log copies: time for the job and the copy to finish, hours | 0.2 |   |   | June: the job took 6 minutes at most. The copy is an estimate at the busiest hour on the private line. |
| ERP replica delay, longest in 30 days, hours | 0.6333 |   |   | Storage report, 2026-06-30 23:40. Average 11 minutes. |
| File replica delay, longest in 30 days, hours | 0.8667 |   |   | Storage report, 2026-06-12. Average 16 minutes. |
| Certificate services: start and configure, hours | 0.5 |   |   | ASSUMED. The task sheet has no time for INF-06, and EDI cannot start without it. |
| Moment the building is lost (planning case) | 2026-07-26 21:00 |   |   | A Sunday in July at 9 p.m., when the coolers are fullest. Clock times in the workbook follow this cell. |

**Sheet: Systems**

| Systems: what each one needs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change an order, a size, a time or a name here. To bring a system to Madison set "Runs" to Y, then look at the Capacity sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | System | Runs at Madison (Y/N) | Restore order | Start order | Data TB | Database work, hours | Start and configure, hours | Owner checks, hours | Memory GB | vCPU | Database work by | Start and configure by | Needs | Needs | Needs |
| INF-05 | Backup management server | Y |   |   |   |   |   |   | 32 | 5 |   | Ethan Stallworth |   |   |   |
| INF-01 | Active Directory / DNS | Y | 1 | 1 | 0.15 | 0 | 2.5 | 0 | 32 | 5 |   | Kelly Vandenberg |   |   |   |
| INF-02 | VaultKeeper | Y | 2 | 2 | 0.15 | 0 | 0.5 | 0 | 24 | 4 |   | Kelly Vandenberg | INF-01 |   |   |
| INF-03 | Sign-in services | Y | 4 | 3 | 0.1 | 0 | 0.5 | 0 | 24 | 4 |   | Kelly Vandenberg | INF-01 | INF-02 |   |
| INF-04 | Security logging and endpoint relay | Y | 5 | 4 | 0.45 | 0 | 0.5 | 0 | 64 | 10 |   | SEC-ENG-2 | INF-01 | INF-02 |   |
| APP-15 | File and print | Y | 22 | 5 | 14 | 0 | 0.5 | 0.5 | 128 | 21 |   | Ethan Stallworth | INF-01 |   |   |
| APP-03 | LabelPoint | Y | 6 | 6 | 0.3 | 0 | 0.5 | 0.5 | 48 | 8 |   | APP-ENG-3 | INF-01 |   |   |
| APP-02 | DockMaster WMS | Y | 3 | 7 | 4.2 | 1.5 | 1.5 | 1 | 384 | 64 | DBA-3 | APP-ENG-3 | INF-01 | INF-02 | APP-03 |
| APP-08 | ChronoBatch | Y | 7 | 8 | 0.3 | 0 | 0.5 | 0.5 | 32 | 5 |   | Ama Valdez | INF-01 |   |   |
| INF-06 | Certificate services | Y | 8 | 9 | 0.05 | 0 | 0.5 | 0 | 16 | 4 |   | SYS-ENG-5 | INF-01 |   |   |
| APP-05 | BusLink | Y | 10 | 10 | 0.4 | 0 | 0.5 | 0.5 | 128 | 21 |   | APP-ENG-2 | INF-01 | INF-02 |   |
| APP-06 | LabLedger LIMS | Y | 9 | 11 | 1.8 | 1 | 1 | 1 | 160 | 26 | DBA-3 | APP-ENG-5 | INF-01 | INF-02 |   |
| APP-04 | TradeGate EDI | Y | 11 | 12 | 0.8 | 0.5 | 1 | 0.5 | 96 | 16 | DBA-2 | APP-ENG-6 | APP-05 | INF-06 | INF-02 |
| APP-07 | LineSight MES | Y | 12 | 13 | 3 | 1 | 1 | 1 | 320 | 72 | DBA-3 | APP-ENG-5 | INF-01 | INF-02 |   |
| APP-10 | RouteWise TMS | Y | 13 | 14 | 1.2 | 0.5 | 1 | 0.5 | 160 | 26 | DBA-2 | APP-ENG-3 | APP-02 | APP-05 | INF-02 |
| APP-01 | ERP | Y | 14 | 15 | 16.5 | 3 | 2 | 2 | 1024 | 160 | Igor Moore | Ama Valdez | INF-01 | INF-02 | APP-08 |
| APP-09 | MilkLedger | Y | 15 | 16 | 1.5 | 1 | 1 | 1.5 | 192 | 32 | Igor Moore | APP-ENG-2 | APP-01 | APP-06 | APP-08 |
| APP-11 | TraceLot | Y | 16 | 17 | 1.1 | 0.5 | 0.5 | 1 | 128 | 21 | DBA-3 | APP-ENG-5 | APP-02 | APP-07 | INF-02 |
| APP-13 | ColdWatch | Y | 17 | 18 | 0.5 | 0.5 | 0.5 | 0.5 | 64 | 10 | DBA-3 | SYS-ENG-5 | INF-01 | INF-02 |   |
| APP-12 | AssetKeeper | Y | 18 | 19 | 0.8 | 0.5 | 0.5 | 0.5 | 96 | 16 | DBA-3 | SYS-ENG-5 | INF-01 | INF-02 |   |
| APP-14 | TimeGate | Y | 19 | 20 | 0.7 | 0.5 | 0.5 | 0.5 | 96 | 16 | DBA-3 | SYS-ENG-5 | INF-01 | INF-02 |   |
| APP-21 | Member Portal | Y | 20 | 21 | 0.5 | 0.5 | 0.5 | 0.5 | 64 | 10 | DBA-3 | APP-ENG-6 | APP-09 | APP-06 | INF-02 |
| APP-22 | Intranet | Y | 21 | 22 | 0.4 | 0 | 0.5 | 0.5 | 48 | 8 |   | SYS-ENG-5 | INF-01 |   |   |
| APP-19 | SpecBook | N | 23 | 23 | 2.6 | 0.5 | 1 | 0.5 | 128 | 21 | DBA-3 | SYS-ENG-5 | INF-01 | INF-02 |   |
| APP-20 | DocuShelf | N | 24 | 24 | 6 | 0.5 | 1 | 0.5 | 128 | 21 | DBA-3 | SYS-ENG-5 | INF-01 | INF-02 |   |
| APP-16 | Virtual desktops | N | 25 | 25 | 2 | 0 | 3 | 1 | 640 | 208 |   | SYS-ENG-5 | INF-01 | APP-15 |   |
| APP-17 | InsightHub | N | 26 | 26 | 22 | 3 | 2 | 2 | 768 | 96 | DBA-2 | APP-ENG-2 | APP-01 | INF-02 | INF-01 |
| APP-18 | DemandSight | N | 27 | 27 | 3.5 | 1 | 1.5 | 1 | 384 | 48 | Igor Moore | APP-ENG-2 | APP-17 | APP-01 | INF-02 |
| APP-23 | Development and test | N |   |   | 19.5 |   |   |   | 1120 | 190 |   |   |   |   |   |
| ERP memory is 1,024 GB, the size run in the October 2025 exercise. Database work needs the directory and VaultKeeper (task times, note 4), so both are listed even where the inventory lists one. Development and test has no task times and no backup. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Working A**

| Working, Plan A: passwords sealed at Yahara, nothing else changed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read down: the repository restores one thing at a time in restore order; people start things in start order, once what each needs is running and they are free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Backup server ready at hour |   |   |   |   | 7.5 |   | Plant network up at hour |   |   |   | 7.5 |   | Logging and endpoint relay running at hour |   |   |
| Start order | ID | System | Runs | Restore order | Restore TB | Restore starts | Restore ends | Data-base work, h | Data-base starts | Data-base ends | Start and config., h | Start begins | Running | Owner checks, h | Open to users |
| 1 | INF-01 | Active Directory / DNS | Y | 1 | 0.15 | 7.5 | 7.6 | 0 |   |   | 2.5 | 7.5 | 10 | 0 | 10 |
| 2 | INF-02 | VaultKeeper | Y | 2 | 0.15 | 7.6 | 7.7 | 0 |   |   | 0.5 | 10 | 10.5 | 0 | 10.5 |
| 3 | INF-03 | Sign-in services | Y | 4 | 0.1 | 10.5 | 10.5667 | 0 |   |   | 0.5 | 10.5667 | 11.0667 | 0 | 11.0667 |
| 4 | INF-04 | Security logging and endpoint relay | Y | 5 | 0.45 | 10.5667 | 10.8667 | 0 |   |   | 0.5 | 10.8667 | 11.3667 | 0 | 11.3667 |
| 5 | APP-15 | File and print | Y | 22 | 0 |   |   | 0 |   |   | 0.5 | 10 | 10.5 | 0.5 | 11.3667 |
| 6 | APP-03 | LabelPoint | Y | 6 | 0.3 | 10.8667 | 11.0667 | 0 |   |   | 0.5 | 11.0667 | 11.5667 | 0.5 | 12.0667 |
| 7 | APP-02 | DockMaster WMS | Y | 3 | 4.2 | 7.7 | 10.5 | 1.5 | 10.5 | 12 | 1.5 | 12 | 13.5 | 1 | 14.5 |
| 8 | APP-08 | ChronoBatch | Y | 7 | 0.3 | 11.0667 | 11.2667 | 0 |   |   | 0.5 | 11.2667 | 11.7667 | 0.5 | 12.2667 |
| 9 | INF-06 | Certificate services | Y | 8 | 0.05 | 11.2667 | 11.3 | 0 |   |   | 0.5 | 11.3 | 11.8 | 0 | 11.8 |
| 10 | APP-05 | BusLink | Y | 10 | 0.4 | 12.5 | 12.7667 | 0 |   |   | 0.5 | 12.7667 | 13.2667 | 0.5 | 13.7667 |
| 11 | APP-06 | LabLedger LIMS | Y | 9 | 1.8 | 11.3 | 12.5 | 1 | 12.5 | 13.5 | 1 | 13.5 | 14.5 | 1 | 15.5 |
| 12 | APP-04 | TradeGate EDI | Y | 11 | 0.8 | 12.7667 | 13.3 | 0.5 | 13.3 | 13.8 | 1 | 13.8 | 14.8 | 0.5 | 15.3 |
| 13 | APP-07 | LineSight MES | Y | 12 | 3 | 13.3 | 15.3 | 1 | 15.3 | 16.3 | 1 | 16.3 | 17.3 | 1 | 18.3 |
| 14 | APP-10 | RouteWise TMS | Y | 13 | 1.2 | 15.3 | 16.1 | 0.5 | 16.1 | 16.6 | 1 | 16.6 | 17.6 | 0.5 | 18.1 |
| 15 | APP-01 | ERP | Y | 14 | 16.5 | 16.1 | 27.1 | 3 | 27.1 | 30.1 | 2 | 30.1 | 32.1 | 2 | 34.1 |
| 16 | APP-09 | MilkLedger | Y | 15 | 1.5 | 27.1 | 28.1 | 1 | 30.1 | 31.1 | 1 | 32.1 | 33.1 | 1.5 | 34.6 |
| 17 | APP-11 | TraceLot | Y | 16 | 1.1 | 28.1 | 28.8333 | 0.5 | 28.8333 | 29.3333 | 0.5 | 29.3333 | 29.8333 | 1 | 30.8333 |
| 18 | APP-13 | ColdWatch | Y | 17 | 0.5 | 28.8333 | 29.1667 | 0.5 | 29.3333 | 29.8333 | 0.5 | 29.8333 | 30.3333 | 0.5 | 30.8333 |
| 19 | APP-12 | AssetKeeper | Y | 18 | 0.8 | 29.1667 | 29.7 | 0.5 | 29.8333 | 30.3333 | 0.5 | 30.3333 | 30.8333 | 0.5 | 31.3333 |
| 20 | APP-14 | TimeGate | Y | 19 | 0.7 | 29.7 | 30.1667 | 0.5 | 30.3333 | 30.8333 | 0.5 | 30.8333 | 31.3333 | 0.5 | 31.8333 |
| 21 | APP-21 | Member Portal | Y | 20 | 0.5 | 30.1667 | 30.5 | 0.5 | 30.8333 | 31.3333 | 0.5 | 33.1 | 33.6 | 0.5 | 34.6 |
| 22 | APP-22 | Intranet | Y | 21 | 0.4 | 30.5 | 30.7667 | 0 |   |   | 0.5 | 31.3333 | 31.8333 | 0.5 | 32.3333 |
| 23 | APP-19 | SpecBook | N | 23 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 24 | APP-20 | DocuShelf | N | 24 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 25 | APP-16 | Virtual desktops | N | 25 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 26 | APP-17 | InsightHub | N | 26 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 27 | APP-18 | DemandSight | N | 27 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| Restore starts = hour the backup server is ready + terabytes ahead in the queue ÷ restore rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Database starts = latest of: restore finished, directory and VaultKeeper running, the database administrator free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start begins = latest of: database work finished, every hard dependency running, the engineer free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open to users = running + owner checks, and never before the systems it needs are open, the plant network is up and endpoint protection is reporting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The directory step (2.5 hours) already includes its own restore. File and print comes from the Madison replica and has no restore. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Open if its restore fails once" adds one complete repeat of that system's own restore. It is the basis for the hours promised to the committee. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Working B**

| Working, Plan B: all changes made |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read down: the repository restores one thing at a time in restore order; people start things in start order, once what each needs is running and they are free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Backup server ready at hour |   |   |   |   | 7.5 |   | Plant network up at hour |   |   |   | 7.5 |   | Logging and endpoint relay running at hour |   |   |
| Start order | ID | System | Runs | Restore order | Restore TB | Restore starts | Restore ends | Data-base work, h | Data-base starts | Data-base ends | Start and config., h | Start begins | Running | Owner checks, h | Open to users |
| 1 | INF-01 | Active Directory / DNS | Y | 1 | 0.15 | 7.5 | 7.6 | 0 |   |   | 2.5 | 7.5 | 10 | 0 | 10 |
| 2 | INF-02 | VaultKeeper | Y | 2 | 0.15 | 7.6 | 7.7 | 0 |   |   | 0.5 | 10 | 10.5 | 0 | 10.5 |
| 3 | INF-03 | Sign-in services | Y | 4 | 0.1 | 10.6333 | 10.7 | 0 |   |   | 0.5 | 10.7 | 11.2 | 0 | 11.2 |
| 4 | INF-04 | Security logging and endpoint relay | Y | 5 | 0.45 | 10.7 | 11 | 0 |   |   | 0.5 | 11 | 11.5 | 0 | 11.5 |
| 5 | APP-15 | File and print | Y | 22 | 0 |   |   | 0 |   |   | 0.5 | 10 | 10.5 | 0.5 | 11.5 |
| 6 | APP-03 | LabelPoint | Y | 6 | 0.3 | 11 | 11.2 | 0 |   |   | 0.5 | 11.2 | 11.7 | 0.5 | 12.2 |
| 7 | APP-02 | DockMaster WMS | Y | 3 | 4.4 | 7.7 | 10.6333 | 1.5 | 10.6333 | 12.1333 | 1.5 | 12.1333 | 13.6333 | 1 | 14.6333 |
| 8 | APP-08 | ChronoBatch | Y | 7 | 0.3 | 11.2 | 11.4 | 0 |   |   | 0.5 | 11.4 | 11.9 | 0.5 | 12.4 |
| 9 | INF-06 | Certificate services | Y | 8 | 0.05 | 11.4 | 11.4333 | 0 |   |   | 0.5 | 11.4333 | 11.9333 | 0 | 11.9333 |
| 10 | APP-05 | BusLink | Y | 10 | 0.4 | 12.6533 | 12.92 | 0 |   |   | 0.5 | 12.92 | 13.42 | 0.5 | 13.92 |
| 11 | APP-06 | LabLedger LIMS | Y | 9 | 1.83 | 11.4333 | 12.6533 | 1 | 12.6533 | 13.6533 | 1 | 13.6533 | 14.6533 | 1 | 15.6533 |
| 12 | APP-04 | TradeGate EDI | Y | 11 | 0.83 | 12.92 | 13.4733 | 0.5 | 13.4733 | 13.9733 | 1 | 13.9733 | 14.9733 | 0.5 | 15.4733 |
| 13 | APP-07 | LineSight MES | Y | 12 | 3.11 | 13.4733 | 15.5467 | 1 | 15.5467 | 16.5467 | 1 | 16.5467 | 17.5467 | 1 | 18.5467 |
| 14 | APP-10 | RouteWise TMS | Y | 13 | 1.2 | 15.5467 | 16.3467 | 0.5 | 16.3467 | 16.8467 | 1 | 16.8467 | 17.8467 | 0.5 | 18.3467 |
| 15 | APP-01 | ERP | Y | 14 | 0 |   |   | 1 | 10.5 | 11.5 | 2 | 11.9 | 13.9 | 2 | 15.9 |
| 16 | APP-09 | MilkLedger | Y | 15 | 1.5 | 16.3467 | 17.3467 | 1 | 17.3467 | 18.3467 | 1 | 18.3467 | 19.3467 | 1.5 | 20.8467 |
| 17 | APP-11 | TraceLot | Y | 16 | 1.1 | 17.3467 | 18.08 | 0.5 | 18.08 | 18.58 | 0.5 | 18.58 | 19.08 | 1 | 20.08 |
| 18 | APP-13 | ColdWatch | Y | 17 | 0.5 | 18.08 | 18.4133 | 0.5 | 18.58 | 19.08 | 0.5 | 19.08 | 19.58 | 0.5 | 20.08 |
| 19 | APP-12 | AssetKeeper | Y | 18 | 0.8 | 18.4133 | 18.9467 | 0.5 | 19.08 | 19.58 | 0.5 | 19.58 | 20.08 | 0.5 | 20.58 |
| 20 | APP-14 | TimeGate | Y | 19 | 0.7 | 18.9467 | 19.4133 | 0.5 | 19.58 | 20.08 | 0.5 | 20.08 | 20.58 | 0.5 | 21.08 |
| 21 | APP-21 | Member Portal | Y | 20 | 0.5 | 19.4133 | 19.7467 | 0.5 | 20.08 | 20.58 | 0.5 | 20.58 | 21.08 | 0.5 | 21.58 |
| 22 | APP-22 | Intranet | Y | 21 | 0.4 | 19.7467 | 20.0133 | 0 |   |   | 0.5 | 20.58 | 21.08 | 0.5 | 21.58 |
| 23 | APP-19 | SpecBook | N | 23 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 24 | APP-20 | DocuShelf | N | 24 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 25 | APP-16 | Virtual desktops | N | 25 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 26 | APP-17 | InsightHub | N | 26 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| 27 | APP-18 | DemandSight | N | 27 | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |
| Restore starts = hour the backup server is ready + terabytes ahead in the queue ÷ restore rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Database starts = latest of: restore finished, directory and VaultKeeper running, the database administrator free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start begins = latest of: database work finished, every hard dependency running, the engineer free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open to users = running + owner checks, and never before the systems it needs are open, the plant network is up and endpoint protection is reporting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The directory step (2.5 hours) already includes its own restore. File and print comes from the Madison replica and has no restore. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Open if its restore fails once" adds one complete repeat of that system's own restore. It is the basis for the hours promised to the committee. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Data loss**

| Data loss: how old the newest usable copy at Madison could be |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Worst case is a loss just before the next copy finishes. The failed-copy column is what June would have cost if the building had gone that night. |   |   |   |   |   |   |   |   |   |   |
| ID | System | What we recover from (Plan A) | Worst in June, copies good, hours | Worst in June, any night, hours | If lost Sunday 9 p.m., hours (June 28) | Plan A: could lose, hours | Plan B: could lose, hours | Owner asked, hours | Plan B meets the ask? | Note |
| INF-05 | Backup management server | Rebuilt from media; catalog is read from the repository |   |   |   | No user data | No user data |   |   | The only configuration export is on the same server. |
| INF-01 | Active Directory / DNS | Nightly backup, Madison copy | 24.9 | 24.9 | 2 | 24.9 | 24.9 |   | Not asked |   |
| INF-02 | VaultKeeper | Nightly backup, Madison copy | 25.0167 | 25.0167 | 1.8 | 25.0167 | 25.0167 |   | Not asked |   |
| INF-03 | Sign-in services | Nightly backup, Madison copy | 24.9167 | 24.9167 | 1.4 | 24.9167 | 24.9167 |   | Not asked |   |
| INF-04 | Security logging and endpoint relay | Nightly backup, Madison copy | 25.9 | 25.9 | 25.5 | 25.9 | 25.9 |   | Not asked |   |
| APP-15 | File and print | File replica (FILES-CG) | 32.9167 | 32.9167 | 0.9 | 0.8667 | 0.8667 | 4 | Meets | Delay reached 71 minutes once in the past 12 months. |
| APP-03 | LabelPoint | Nightly backup, Madison copy | 25.3833 | 25.3833 | 23.9 | 25.3833 | 25.3833 | 24 | Over by 1.4 |   |
| APP-02 | DockMaster WMS | Nightly backup, Madison copy | 30.55 | 54.4167 | 24 | 30.55 | 0.7 | 1 | Meets | The June 18 copy failed. A loss the next night would have cost 54 hours. |
| APP-08 | ChronoBatch | Nightly backup, Madison copy | 24.9333 | 24.9333 | 23.4 | 24.9333 | 24.9333 | 24 | Over by 0.9 |   |
| INF-06 | Certificate services | Nightly backup, Madison copy | 24.6167 | 24.6167 | 1.2 | 24.6167 | 24.6167 |   | Not asked |   |
| APP-05 | BusLink | Nightly backup, Madison copy | 24.9 | 24.9 | 22 | 24.9 | 24.9 | 4 | Over by 20.9 |   |
| APP-06 | LabLedger LIMS | Nightly backup, Madison copy | 28.5833 | 28.5833 | 24.5 | 28.5833 | 0.7 | 4 | Meets |   |
| APP-04 | TradeGate EDI | Nightly backup, Madison copy | 25.5167 | 25.5167 | 22 | 25.5167 | 0.7 | 4 | Meets |   |
| APP-07 | LineSight MES | Nightly backup, Madison copy | 30.0833 | 30.0833 | 25 | 30.0833 | 0.7 | 4 | Meets |   |
| APP-10 | RouteWise TMS | Nightly backup, Madison copy | 27.5 | 27.5 | 22.5 | 27.5 | 27.5 | 24 | Over by 3.5 |   |
| APP-01 | ERP | Nightly backup, Madison copy | 36.2 | 36.2 | 23 | 36.2 | 0.6333 | 0.5 | Over by 0.1 | In Plan B the worst night in June was 38 minutes against 30 asked; the average is 11 minutes. If the replica will not open, the Plan A figure applies. |
| APP-09 | MilkLedger | Nightly backup, Madison copy | 28.3167 | 28.3167 | 23.4 | 28.3167 | 28.3167 | 24 | Over by 4.3 |   |
| APP-11 | TraceLot | Nightly backup, Madison copy | 27.3167 | 27.3167 | 22.5 | 27.3167 | 27.3167 | 24 | Over by 3.3 |   |
| APP-13 | ColdWatch | Nightly backup, Madison copy | 25.7833 | 25.7833 | 21.4 | 25.7833 | 25.7833 | 24 | Over by 1.8 |   |
| APP-12 | AssetKeeper | Nightly backup, Madison copy | 26.4833 | 26.4833 | 21.5 | 26.4833 | 26.4833 | 24 | Over by 2.5 |   |
| APP-14 | TimeGate | Nightly backup, Madison copy | 26.3167 | 26.3167 | 21.5 | 26.3167 | 26.3167 | 24 | Over by 2.3 |   |
| APP-21 | Member Portal | Nightly backup, Madison copy | 25.7167 | 25.7167 | 21.5 | 25.7167 | 25.7167 | 24 | Over by 1.7 |   |
| APP-22 | Intranet | Nightly backup, Madison copy | 25.4 | 25.4 | 21.2 | 25.4 | 25.4 | 72 | Meets |   |
| APP-19 | SpecBook | Nightly backup, Madison copy | 29.7667 | 29.7667 | 19.9 | 29.7667 | 29.7667 | 24 | Over by 5.8 |   |
| APP-20 | DocuShelf | Nightly backup, Madison copy | 33.6 | 33.6 | 19 | 33.6 | 33.6 | 24 | Over by 9.6 |   |
| APP-16 | Virtual desktops | Nightly backup, Madison copy | 28.35 | 28.35 | 20 | 28.35 | 28.35 | 24 | Over by 4.4 |   |
| APP-17 | InsightHub | Nightly backup, Madison copy | 44.6667 | 67.75 | 42 | 44.6667 | 44.6667 | 24 | Over by 20.7 | Two copies failed in June. The job finishes late in the evening on a good day. |
| APP-18 | DemandSight | Nightly backup, Madison copy | 31.5667 | 31.5667 | 19 | 31.5667 | 31.5667 | 24 | Over by 7.6 |   |
| APP-23 | Development and test | Nothing. Not protected |   |   |   | All of it | All of it |   |   | Rebuild from production copies at the new site. |
| A 24-hour limit cannot be met by a once-a-night backup: the next copy always lands an hour or more after the day is up. Most "over by 1 to 4 hours" results are that gap. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capacity**

| Capacity: what fits at Madison |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreement YRS-2023-0418, Exhibit A. Memory decides it. |   |   |   |   |   |
| Yahara gives us | Value |   |   |   | Source |
| Hosts | 7 |   |   |   | Exhibit A |
| Memory on each host, GB | 512 |   |   |   | Exhibit A |
| Kept by the hypervisor | 0.06 |   |   |   | Exhibit A |
| Cores on each host | 48 |   |   |   | Exhibit A |
| Virtual processors per core | 5 |   |   |   | Exhibit A, up to five |
| Storage, TB | 60 |   |   |   | Exhibit A |
| Largest single virtual machine, GB | 480 |   |   |   | Exhibit A. The ERP database runs at exactly this size |
| Test | Available | Needed, systems set to Y | Left over | Result | How |
| Memory, GB | 3368.96 | 3360 | 8.96 | Fits | All hosts together. Needed includes both domain controllers; only one is needed on day 1 |
| Virtual processors | 1680 | 564 | 1116 | Fits | Not a limit |
| Storage on the recovery floor, TB | 60 | 34.9 | 25.1 | Fits | Files (14 TB) stay on our own array in the cage. Counts ERP as restored from backup, the larger case |
| Memory if every hosted system except development ran, GB | 3368.96 | 5408 | -2039.04 | DOES NOT FIT | Why something has to stay off |
| Left off | Memory GB | Memory left if it came back alone |   |   | Why, and what its users do instead |
| APP-16 Virtual desktops | 640 | -631.04 |   |   | ERP, DockMaster and LIMS open in a browser on a company laptop. 71 of the 260 users need a laptop assigned now. |
| APP-17 InsightHub | 768 | -759.04 |   |   | Reports on the business; does not move product or money. Takes nearly a quarter of all the memory. Plants e-mail the daily sheet. |
| APP-18 DemandSight | 384 | -375.04 |   |   | Cannot run without InsightHub. Reuse last week's plan. |
| APP-19 SpecBook | 128 | -119.04 |   |   | PDF copies are at every plant. |
| APP-20 DocuShelf | 128 | -119.04 |   |   | No daily operating use. A document Legal must have: see plan, section 8. |
| APP-23 Development and test | 1120 | -1111.04 |   |   | Not backed up and never in scope. |
| Host placement (one that works) | Memory used, GB | Usable, GB | vCPU used | Result |   |
| Host 1 | 480 | 481.28 | 64 | Fits |   |
| Host 2 | 480 | 481.28 | 78 | Fits |   |
| Host 3 | 480 | 481.28 | 88 | Fits |   |
| Host 4 | 480 | 481.28 | 88 | Fits |   |
| Host 5 | 480 | 481.28 | 88 | Fits |   |
| Host 6 | 480 | 481.28 | 94 | Fits |   |
| Host 7 | 480 | 481.28 | 86 | Fits |   |
| Every host is full. A failed host is replaced by Yahara within 30 minutes (2.4), so none is held idle. Switch off the intranet first if room is needed. |   |   |   |   |   |
| Virtual machine | ID | Memory GB | vCPU | Host | Note |
| ASH-ERPDB01 | APP-01 | 480 | 64 | 1 | 480 in the 2025 exercise; 768 in production |
| ASH-ERPAPP07 | APP-01 | 52 | 10 | 2 | 52 each: ASSUMED split of the 544 GB run in the exercise |
| ASH-WMSAPP01 | APP-02 | 32 | 8 | 2 |   |
| ASH-WMSDB01 | APP-02 | 192 | 24 | 2 |   |
| ASH-LBL02 | APP-03 | 24 | 4 | 2 |   |
| ASH-EDI01 | APP-04 | 32 | 5 | 2 |   |
| ASH-EDI03 | APP-04 | 32 | 5 | 2 |   |
| ASH-LIMAPP01 | APP-06 | 32 | 6 | 2 |   |
| ASH-CMM01 | APP-12 | 48 | 8 | 2 |   |
| ASH-FS01 | APP-15 | 28 | 4 | 2 |   |
| ASH-NPS01 | INF-03 | 4 | 2 | 2 |   |
| ASH-PTA03 | INF-03 | 4 | 2 | 2 |   |
| ASH-ERPAPP01 | APP-01 | 52 | 10 | 3 | 52 each: ASSUMED split of the 544 GB run in the exercise |
| ASH-ERPAPP02 | APP-01 | 52 | 10 | 3 | 52 each: ASSUMED split of the 544 GB run in the exercise |
| ASH-ERPAPP04 | APP-01 | 52 | 10 | 3 | 52 each: ASSUMED split of the 544 GB run in the exercise |
| ASH-ERPAPP08 | APP-01 | 52 | 10 | 3 | 52 each: ASSUMED split of the 544 GB run in the exercise |
| ASH-ERPWEB01 | APP-01 | 32 | 4 | 3 |   |
| ASH-ERPWEB03 | APP-01 | 32 | 4 | 3 |   |
| ASH-WMSAPP03 | APP-02 | 32 | 8 | 3 |   |
| ASH-WMSRF01 | APP-02 | 16 | 2 | 3 |   |
| ASH-BUS01 | APP-05 | 32 | 5 | 3 |   |
| ASH-TMSAPP02 | APP-10 | 32 | 6 | 3 |   |
| ASH-CLD02 | APP-13 | 32 | 5 | 3 |   |
| ASH-PRN01 | APP-15 | 16 | 5 | 3 |   |
| ASH-PTL01 | APP-21 | 32 | 5 | 3 |   |
| ASH-DC02 | INF-01 | 16 | 4 | 3 | Built on day 2 |
| ASH-ERPAPP03 | APP-01 | 52 | 10 | 4 | 52 each: ASSUMED split of the 544 GB run in the exercise |
| ASH-WMSAPP02 | APP-02 | 32 | 8 | 4 |   |

… (50 more rows in the original file)

**Sheet: Plants**

| Fluid plants: how long they last without DockMaster |   |   |   |   |   |
|---|---|---|---|---|---|
| From the plant figures of June 18, 2026: worst point of a July week, Sunday 9 p.m., shipping from paper. |   |   |   |   |   |
|   | Green Bay | Fond du Lac | Wausau | All three | How |
| Pallet slots we can use | 8400 | 6200 | 5000 |   |   |
| Pallets in the cooler at the start | 6050 | 4100 | 3650 |   |   |
| Pallets filled per hour | 240 | 150 | 118 |   |   |
| Pallets shipped per hour, paper only | 66 | 40 | 38 |   |   |
| Raw silo space we can use, lb | 2400000 | 1800000 | 1500000 |   |   |
| Raw milk on hand at the start, lb | 1650000 | 1150000 | 980000 |   |   |
| Raw milk arriving, lb per hour | 94000 | 62000 | 47000 | 203000 |   |
| Milk price, \$ per hundredweight | 19.6 |   |   |   | Paid to the member whether we use it or not |
| Cooler full, fillers stop: hour | 13.5057 | 19.0909 | 16.875 | 13.5057 | Free slots ÷ (filled − shipped) |
| clock time | 2026-07-27 10:30 | 2026-07-27 16:05 | 2026-07-27 13:52 |   |   |
| Silos full, tankers turned away: hour | 21.4845 | 29.5748 | 27.9388 | 21.4845 | Fillers stop + free silo space ÷ milk arriving |
| clock time | 2026-07-27 18:29 | 2026-07-28 02:34 | 2026-07-28 00:56 |   |   |
| Plan A: DockMaster open at hour | 14.5 | 14.5 | 14.5 |   | From Working A |
| Hours the fillers stand still | 0.9943 | 0 | 0 |   | DockMaster open − cooler full |
| Hours to spare before tankers are turned away | 6.9845 | 15.0748 | 13.4388 | 6.9845 | Negative = milk is being turned away |
| Milk turned away, lb | 0 | 0 | 0 | 0 |   |
| Plan B: DockMaster open at hour | 14.6333 | 14.6333 | 14.6333 |   | From Working B |
| Hours the fillers stand still | 1.1276 | 0 | 0 |   | DockMaster open − cooler full |
| Hours to spare before tankers are turned away | 6.8511 | 14.9414 | 13.3055 | 6.8511 | Negative = milk is being turned away |
| Milk turned away, lb | 0 | 0 | 0 | 0 |   |
| Cost of each hour of turning tankers away, \$ | 18424 | 12152 | 9212 | 39788 | Pounds per hour ÷ 100 × price |
| To see DockMaster after ERP: on Systems, set the restore order to ChronoBatch 3, ERP 4, DockMaster 5 (and the rest after). DockMaster then opens at hour 25.7 and Green Bay turns away about 396,000 lb. |   |   |   |   |   |
| All three managers said "about a day". The figures say Green Bay stops filling in just over half a day. |   |   |   |   |   |

**Sheet: People**

| People: shifts and the 12-hour rule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| HR-207: 12 hours on at most, at least 10 hours off. Driving counts. Change a shift and the Checks column on the Working sheets follows. |   |   |   |   |   |   |   |   |
| Person | Plan | On at hour | Off at hour | Length | Hours off before | Rule | Where | Doing |
| Beverly Stone | A | 0 | 2 | 2 |   | OK | Phone | Declares to Yahara, tells the executive team |
| Beverly Stone | A | 12 | 24 | 12 | 10 | OK | Phone, then a plant | Runs the recovery |
| Beverly Stone | A | 36 | 48 | 12 | 12 | OK | Phone, then a plant | Runs the recovery |
| Graciela Miller | A | 0 | 12 | 12 |   | OK | At Yahara | Runs the recovery; collects the sealed packet (photo ID) |
| Graciela Miller | A | 24 | 36 | 12 | 12 | OK | At Yahara | Runs the recovery |
| Ethan Stallworth | A | 0.5 | 12.5 | 12 |   | OK | At Yahara | Backup server, deletion off, restore queue, file and print |
| Ethan Stallworth | A | 24 | 36 | 12 | 11.5 | OK | Remote | Restore queue, first new backups |
| SYS-ENG-4 | A | 12 | 24 | 12 |   | OK | Remote | Restore queue. Goes to Madison at hour 2 if Ethan cannot |
| SYS-ENG-4 | A | 36 | 48 | 12 | 12 | OK | Remote | Restore queue |
| NET-ENG-2 | A | 3.5 | 7.5 | 4 |   | OK | At Yahara | Firewall, plant hub, public addresses |
| NET-ENG-2 | A | 17.5 | 29.5 | 12 | 10 | OK | Remote | Network cover |
| Kelly Vandenberg | A | 4.5 | 16.5 | 12 |   | OK | At Yahara | Directory, VaultKeeper, sign-in; then network cover |
| Kelly Vandenberg | A | 29 | 41 | 12 | 12.5 | OK | Remote | Network and directory cover, second domain controller |
| SEC-ENG-2 | A | 8 | 20 | 12 |   | OK | At Yahara | Logging, endpoint protection |
| SEC-ENG-2 | A | 32 | 44 | 12 | 12 | OK | Remote | Security watch |
| Svetlana Mason | A | 9 | 21 | 12 |   | OK | Phone, then remote | Security sign-off |
| SYS-ENG-5 | A | 11 | 16 | 5 |   | OK | Remote or plant | Certificates, virtual machines |
| SYS-ENG-5 | A | 28 | 40 | 12 | 12 | OK | Remote or plant | ColdWatch, AssetKeeper, TimeGate, intranet |
| APP-ENG-3 | A | 8 | 20 | 12 |   | OK | At Yahara | LabelPoint, DockMaster, RouteWise |
| APP-ENG-3 | A | 30 | 42 | 12 | 10 | OK | Remote or plant | DockMaster cover |
| DBA-3 | A | 9.5 | 17 | 7.5 |   | OK | At Yahara | DockMaster, LIMS, MES databases |
| DBA-3 | A | 27.5 | 39.5 | 12 | 10.5 | OK | Remote | TraceLot and the smaller databases |
| DBA-2 | A | 12.5 | 24.5 | 12 |   | OK | Remote or plant | EDI and RouteWise databases; SQL cover |
| DBA-2 | A | 36 | 48 | 12 | 11.5 | OK | Remote or plant | SQL cover |
| Ama Valdez | A | 11 | 16 | 5 |   | OK | Remote or plant | ChronoBatch |
| Ama Valdez | A | 28 | 40 | 12 | 12 | OK | Remote or plant | ERP start and configure |
| APP-ENG-2 | A | 12 | 16 | 4 |   | OK | Remote or plant | BusLink |
| APP-ENG-2 | A | 28 | 40 | 12 | 12 | OK | Remote or plant | MilkLedger; helps with ERP |
| APP-ENG-5 | A | 13 | 18 | 5 |   | OK | Remote or plant | LIMS, MES |
| APP-ENG-5 | A | 28.5 | 40.5 | 12 | 10.5 | OK | Remote or plant | TraceLot |
| APP-ENG-6 | A | 13 | 18 | 5 |   | OK | Remote or plant | EDI, partner tests |
| APP-ENG-6 | A | 28.5 | 40.5 | 12 | 10.5 | OK | Remote or plant | Member Portal |
| Igor Moore | A | 27 | 39 | 12 |   | OK | Remote or plant | ERP and MilkLedger databases. Sleeps while ERP restores |
| Adaeze Jordan | A | 0 | 2 | 2 |   | OK | Phone | Starts the three plants on paper |
| Adaeze Jordan | A | 12 | 24 | 12 | 10 | OK | Phone, plant | Plant decisions at hours 13 and 17; MES sign-off |
| Adaeze Jordan | A | 36 | 48 | 12 | 12 | OK | Phone, plant | Plant decisions |
| Svetlana Mason | A | 33 | 45 | 12 | 12 | OK | Remote | Security sign-off |
| Distribution Manager, Fluid | A | 10 | 22 | 12 |   | OK | Green Bay plant | LabelPoint, DockMaster, RouteWise sign-off |
| Distribution Manager, Fluid | A | 32 | 44 | 12 | 10 | OK | Green Bay plant | DockMaster cover |
| Jonathan Carlson | A | 30 | 38 | 8 |   | OK | Phone | ERP sign-off |
| Beverly Stone | B | 0 | 2 | 2 |   | OK | Phone | Declares to Yahara, tells the executive team |
| Beverly Stone | B | 12 | 24 | 12 | 10 | OK | Phone, then a plant | Runs the recovery |
| Beverly Stone | B | 36 | 48 | 12 | 12 | OK | Phone, then a plant | Runs the recovery |
| Graciela Miller | B | 0 | 12 | 12 |   | OK | At Yahara | Runs the recovery; collects the sealed packet (photo ID) |
| Graciela Miller | B | 24 | 36 | 12 | 12 | OK | At Yahara | Runs the recovery |
| Ethan Stallworth | B | 0.5 | 12.5 | 12 |   | OK | At Yahara | Backup server, deletion off, restore queue, file and print |
| Ethan Stallworth | B | 24 | 36 | 12 | 11.5 | OK | Remote | Restore queue, first new backups |
| SYS-ENG-4 | B | 12 | 24 | 12 |   | OK | Remote | Restore queue. Goes to Madison at hour 2 if Ethan cannot |
| SYS-ENG-4 | B | 36 | 48 | 12 | 12 | OK | Remote | Restore queue |
| NET-ENG-2 | B | 3.5 | 7.5 | 4 |   | OK | At Yahara | Firewall, plant hub, public addresses |
| NET-ENG-2 | B | 17.5 | 29.5 | 12 | 10 | OK | Remote | Network cover |
| Kelly Vandenberg | B | 4.5 | 16.5 | 12 |   | OK | At Yahara | Directory, VaultKeeper, sign-in; then network cover |
| Kelly Vandenberg | B | 29 | 41 | 12 | 12.5 | OK | Remote | Network and directory cover, second domain controller |
| SEC-ENG-2 | B | 8 | 20 | 12 |   | OK | At Yahara | Logging, endpoint protection |
| SEC-ENG-2 | B | 32 | 44 | 12 | 12 | OK | Remote | Security watch |
| Svetlana Mason | B | 9 | 21 | 12 |   | OK | Phone, then remote | Security sign-off |
| SYS-ENG-5 | B | 11 | 23 | 12 |   | OK | Remote or plant | Certificates, ColdWatch, AssetKeeper, TimeGate, intranet |

… (18 more rows in the original file)

**Sheet: Notes**

| How to use this workbook, and what was assumed |   |
|---|---|
| HOW TO USE |   |
|   | Change a yellow cell on Inputs, Systems, Capacity, Plants or People. Schedule, Working A and Working B recalculate. Needs Excel 2019 or later. |
|   | To move a system up or down, change its restore order (what the repository copies next) and, if needed, its start order (who picks it up next). Each number is used once: swap two. A system must sit below everything it needs in start order; the Checks column says so if not. |
|   | To bring a system to Madison, set it to Y on Systems. Times appear on Schedule. Capacity turns red if it does not fit. |
| WHAT THE TWO PLANS MEAN |   |
|   | Plan A is the position once the sealed packet is in the Yahara vault. Plan B is the position once every change in section 10 of the Word plan is done. Until the packet is in the vault, the column "Today" is the true one. |
|   | Neither plan has been run end to end. The 2025 exercise left the link to Ashwaubenon up and used its directory, its backup server and its password vault. |
| ASSUMPTIONS |   |
|   | Yahara takes the full four hours the agreement allows. Nobody else has declared first. |
|   | The team can reach Madison: roads open, cage key in the packet. |
|   | Certificate services takes 0.5 hours to start; no time is on file. |
|   | BusLink, LabelPoint, ChronoBatch, the intranet and file services need no separate database work, as the task sheet shows. |
|   | A dependency is satisfied for starting when the other system is running, and for opening when the other system is open. |
|   | ERP application servers run at 52 GB and web servers at 32 GB, which adds to the 544 GB run in the exercise. The split is assumed. |
|   | Restores use the terabytes in the inventory of July 8. |
|   | If the repaired ERP replica will not open, ERP goes back to the Plan A method, behind whatever is restoring. |
| THINGS IN THE FILES THAT DISAGREE |   |
|   | The storage report shows ERP-CG healthy with 7 of 7 members. The volume list shows nine ERP volumes. The two missing ones hold the redo, control file and archive logs. |
|   | The 2022 plan says the Madison domain controller can take over. It was rebuilt read-only on Jan 24, 2026. |
|   | The 2022 plan says the passwords are in envelope 22-03. It was shredded on Mar 19, 2026. |
|   | The survey says no action is needed on our side for Microsoft 365. Sign-in to it has gone through servers in the building since Nov 15, 2025. |
|   | The task sheet gives step F1 to a "service continuity lead". No such post is on the roster; Graciela Miller has it here. |
| SOURCES |   |
|   | Application inventory 2026-07-08; business impact survey, spring 2026; recovery task times 2026-06-26; backup job history, June 2026; storage protection report 2026-07-10; change log; exercise report 2025-11-03; network and sign-in reference, revision 14; Yahara agreement YRS-2023-0418; team roster … |

**Sheet: June copies**

| Nightly jobs and their Madison copies, June 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the backup job history. Gap = this backup's start to the moment the next good copy reached Madison: the most that could be lost while this was the newest point there. |   |   |   |   |   |   |
| ID | Backup started | Copy to Madison ended | Copy result | Next good copy ended | Gap, hours | A copy failed in between? |
| APP-01 | 2026-06-01 22:02 | 2026-06-02 08:52 | Success | 2026-06-03 09:31 | 35.4833 | 0 |
| APP-01 | 2026-06-02 22:00 | 2026-06-03 09:31 | Success | 2026-06-04 09:45 | 35.75 | 0 |
| APP-01 | 2026-06-03 22:02 | 2026-06-04 09:45 | Success | 2026-06-05 09:28 | 35.4333 | 0 |
| APP-01 | 2026-06-04 22:01 | 2026-06-05 09:28 | Success | 2026-06-06 10:07 | 36.1 | 0 |
| APP-01 | 2026-06-05 22:02 | 2026-06-06 10:07 | Success | 2026-06-07 10:14 | 36.2 | 0 |
| APP-01 | 2026-06-06 22:03 | 2026-06-07 10:14 | Success | 2026-06-08 09:22 | 35.3167 | 0 |
| APP-01 | 2026-06-07 22:01 | 2026-06-08 09:22 | Success | 2026-06-09 08:51 | 34.8333 | 0 |
| APP-01 | 2026-06-08 22:03 | 2026-06-09 08:51 | Success | 2026-06-10 08:48 | 34.75 | 0 |
| APP-01 | 2026-06-09 22:01 | 2026-06-10 08:48 | Success | 2026-06-11 09:10 | 35.15 | 0 |
| APP-01 | 2026-06-10 22:03 | 2026-06-11 09:10 | Success | 2026-06-12 09:00 | 34.95 | 0 |
| APP-01 | 2026-06-11 22:03 | 2026-06-12 09:00 | Success | 2026-06-13 09:05 | 35.0333 | 0 |
| APP-01 | 2026-06-12 22:03 | 2026-06-13 09:05 | Success | 2026-06-14 09:57 | 35.9 | 0 |
| APP-01 | 2026-06-13 22:03 | 2026-06-14 09:57 | Success | 2026-06-15 09:09 | 35.1 | 0 |
| APP-01 | 2026-06-14 22:03 | 2026-06-15 09:09 | Success | 2026-06-16 09:36 | 35.55 | 0 |
| APP-01 | 2026-06-15 22:03 | 2026-06-16 09:36 | Success | 2026-06-17 09:47 | 35.7333 | 0 |
| APP-01 | 2026-06-16 22:00 | 2026-06-17 09:47 | Success | 2026-06-18 09:22 | 35.3667 | 0 |
| APP-01 | 2026-06-17 22:00 | 2026-06-18 09:22 | Success | 2026-06-19 09:53 | 35.8833 | 0 |
| APP-01 | 2026-06-18 22:03 | 2026-06-19 09:53 | Success | 2026-06-20 09:28 | 35.4167 | 0 |
| APP-01 | 2026-06-19 22:00 | 2026-06-20 09:28 | Success | 2026-06-21 09:34 | 35.5667 | 0 |
| APP-01 | 2026-06-20 22:00 | 2026-06-21 09:34 | Success | 2026-06-22 10:00 | 36 | 0 |
| APP-01 | 2026-06-21 22:00 | 2026-06-22 10:00 | Success | 2026-06-23 09:31 | 35.5167 | 0 |
| APP-01 | 2026-06-22 22:02 | 2026-06-23 09:31 | Success | 2026-06-24 09:19 | 35.2833 | 0 |
| APP-01 | 2026-06-23 22:03 | 2026-06-24 09:19 | Success | 2026-06-25 09:26 | 35.3833 | 0 |
| APP-01 | 2026-06-24 22:01 | 2026-06-25 09:26 | Success | 2026-06-26 09:00 | 34.9833 | 0 |
| APP-01 | 2026-06-25 22:01 | 2026-06-26 09:00 | Success | 2026-06-27 09:41 | 35.6667 | 0 |
| APP-01 | 2026-06-26 22:00 | 2026-06-27 09:41 | Success | 2026-06-28 09:09 | 35.15 | 0 |
| APP-01 | 2026-06-27 22:01 | 2026-06-28 09:09 | Success | 2026-06-29 09:58 | 35.95 | 0 |
| APP-01 | 2026-06-28 22:02 | 2026-06-29 09:58 | Success | 2026-06-30 09:41 | 35.65 | 0 |
| APP-01 | 2026-06-29 22:01 | 2026-06-30 09:41 | Success | 2026-07-01 08:49 | 34.8 | 0 |
| APP-01 | 2026-06-30 22:00 | 2026-07-01 08:49 | Success |   |   |   |
| APP-02 | 2026-06-01 21:00 | 2026-06-02 02:39 | Success | 2026-06-03 02:45 | 29.75 | 0 |
| APP-02 | 2026-06-02 21:00 | 2026-06-03 02:45 | Success | 2026-06-04 03:08 | 30.1333 | 0 |
| APP-02 | 2026-06-03 21:02 | 2026-06-04 03:08 | Success | 2026-06-05 03:25 | 30.3833 | 0 |
| APP-02 | 2026-06-04 21:03 | 2026-06-05 03:25 | Success | 2026-06-06 03:00 | 29.95 | 0 |
| APP-02 | 2026-06-05 21:03 | 2026-06-06 03:00 | Success | 2026-06-07 03:08 | 30.0833 | 0 |
| APP-02 | 2026-06-06 21:03 | 2026-06-07 03:08 | Success | 2026-06-08 03:36 | 30.55 | 0 |
| APP-02 | 2026-06-07 21:03 | 2026-06-08 03:36 | Success | 2026-06-09 02:40 | 29.6167 | 0 |
| APP-02 | 2026-06-08 21:02 | 2026-06-09 02:40 | Success | 2026-06-10 03:19 | 30.2833 | 0 |
| APP-02 | 2026-06-09 21:01 | 2026-06-10 03:19 | Success | 2026-06-11 03:11 | 30.1667 | 0 |
| APP-02 | 2026-06-10 21:03 | 2026-06-11 03:11 | Success | 2026-06-12 02:45 | 29.7 | 0 |
| APP-02 | 2026-06-11 21:02 | 2026-06-12 02:45 | Success | 2026-06-13 03:00 | 29.9667 | 0 |
| APP-02 | 2026-06-12 21:00 | 2026-06-13 03:00 | Success | 2026-06-14 03:08 | 30.1333 | 0 |
| APP-02 | 2026-06-13 21:03 | 2026-06-14 03:08 | Success | 2026-06-15 03:13 | 30.1667 | 0 |
| APP-02 | 2026-06-14 21:02 | 2026-06-15 03:13 | Success | 2026-06-16 03:18 | 30.2667 | 0 |
| APP-02 | 2026-06-15 21:02 | 2026-06-16 03:18 | Success | 2026-06-17 03:34 | 30.5333 | 0 |
| APP-02 | 2026-06-16 21:03 | 2026-06-17 03:34 | Success | 2026-06-18 03:15 | 30.2 | 0 |
| APP-02 | 2026-06-17 21:02 | 2026-06-18 03:15 | Success | 2026-06-20 03:27 | 54.4167 | 1 |
| APP-02 | 2026-06-18 21:03 | 2026-06-19 01:02 | Failed |   |   |   |
| APP-02 | 2026-06-19 21:02 | 2026-06-20 03:27 | Success | 2026-06-21 02:43 | 29.6833 | 0 |
| APP-02 | 2026-06-20 21:03 | 2026-06-21 02:43 | Success | 2026-06-22 03:31 | 30.4667 | 0 |
| APP-02 | 2026-06-21 21:02 | 2026-06-22 03:31 | Success | 2026-06-23 03:00 | 29.9667 | 0 |
| APP-02 | 2026-06-22 21:00 | 2026-06-23 03:00 | Success | 2026-06-24 03:01 | 30.0167 | 0 |
| APP-02 | 2026-06-23 21:00 | 2026-06-24 03:01 | Success | 2026-06-25 03:05 | 30.0833 | 0 |
| APP-02 | 2026-06-24 21:00 | 2026-06-25 03:05 | Success | 2026-06-26 03:13 | 30.2167 | 0 |
| APP-02 | 2026-06-25 21:02 | 2026-06-26 03:13 | Success | 2026-06-27 03:04 | 30.0333 | 0 |
| APP-02 | 2026-06-26 21:01 | 2026-06-27 03:04 | Success | 2026-06-28 03:15 | 30.2333 | 0 |
| APP-02 | 2026-06-27 21:01 | 2026-06-28 03:15 | Success | 2026-06-29 02:40 | 29.65 | 0 |

… (753 more rows in the original file)
