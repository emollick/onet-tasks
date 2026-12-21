# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Finance\_Committee\_Memo\_Incident\_Desk\_Tools.docx

[Open the file](output/Finance_Committee_Memo_Incident_Desk_Tools.docx) · Word document, 40 KB

**To:** Finance Committee, Jorge Padilla, chair **Meeting:** 22 January 2026  
**From:** Ruth Papadakis, Director of Security Operations (prepared by Ethan Drummond) **Date:** 16 January 2026

#### Recommendation

Approve an award of **\$282,495 over 36 months** to Merrowin, Tarnfield Networks and Keelhaven Forensics. Once everything is installed, the incident desk can keep seven of its eight Service Commitments to the members, including all six mandatory ones. The eighth, recording all internet traffic at every member (SC-5), is a target. It does not fit the Board's limits, and Aaron Montgomery is being asked to waive it.

| **Vendor**  | **What we buy**                                                                                                                              | **Year 1**    | **Year 2**   | **Year 3**   | **36 months** |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------|---------------|--------------|--------------|---------------|
| Merrowin    | Monitoring software on 565 business and control-system computers. Staff who watch around the clock and cut off an infected business computer | \$62,053      | \$48,703     | \$48,703     | \$159,459     |
| Tarnfield   | Recorders on all seven links between business and control networks. One locked store for 400 days of logs                                    | \$65,838      | \$8,729      | \$8,729      | \$83,296      |
| Keelhaven   | Two field kits for copying computer drives as evidence                                                                                       | \$39,740      | \$0          | \$0          | \$39,740      |
| **Total**   |                                                                                                                                              | **\$167,631** | **\$57,432** | **\$57,432** | **\$282,495** |
| Board limit | \$330,000 less the 10% the Treasurer holds                                                                                                   | none          | \$62,000     | \$62,000     | \$297,000     |

That leaves \$14,505 uncommitted, besides the Treasurer's \$33,000, and adds no staff. Two other monitoring bids were cheaper. Halvane scored best in our test, but it cannot cut off nine of our older servers, and its control-network connection breaks the rules agreed with the members' integrators. Ridgeback has nobody watching at night. Last year our own on-call analyst cut off a machine within 30 minutes on only 4 of 18 after-hours alerts.

#### How this answers the Bryant Fork report

| **The report recommended**                                        | **Our answer**     | **Why**                                                                                                                                                                                                                   |
|-------------------------------------------------------------------|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Record internet traffic at every member, before anything else | **No**             | The 412 GB left encrypted. A recording would show how much went and where, which the firewall already told us, but not what it was. About 90% of members' internet traffic is encrypted. Doing it properly adds \$67,196. |
| 2\. Software that undoes ransomware on every server               | **No**             | It undoes damage done on a Windows computer. At Bryant Fork the encryption ran one level below, on the host machines that run the virtual servers. No vendor's software runs there.                                       |
| 3\. Record 30 days at every business-to-control link              | **Yes**, all seven | Without a record, proving the control network clean took four days of manual dispatch and about \$46,000 in crew cost. Bryant Fork's camera video is left out because its own recorder keeps it 45 days.                  |
| 4\. A log store an intruder cannot reach                          | **Yes**            | No member's administrator, and no one using a stolen administrator password, can erase it.                                                                                                                                |
| 5\. A faster drive copier and more storage                        | **Yes**, two kits  | Sixteen drives took 61 hours. We calculate 22 at worst. Twice in two years a second member needed the kit while it was out.                                                                                               |
| 6\. Watch alerts around the clock                                 | **Yes**            | Merrowin confirms the alert and acts. Its median in 2025 was 11 minutes. At Bryant Fork it took us 53 minutes just to answer.                                                                                             |

These tools would not have stopped the final step at Bryant Fork. But the intruder was inside for 23 days first. In our December test Merrowin's software alerted on the password theft, the new administrator account and the copying tool used there. Those are the points at which we expect to catch the next one.

#### What we will still not be able to do

- **Stop an attack on the virtual server hosts themselves.** We will have their logs and an alert to the on-call phone, but no automatic cut-off.

- **Say exactly what was stolen** when it leaves encrypted.

- **Cut off a control-system computer ourselves.** Merrowin telephones, and the dispatcher or plant operator on duty decides. This is deliberate.

- **Cover 15 older servers after 30 June 2027.** Merrowin's software for Windows Server 2012 R2 stops that day. Every member has at least one.

- **Copy the drives of 29 field tablets and Mac laptops.** Their storage is soldered in. We need the running machine and its password.

#### What has to happen on our side

Buying the tools does not meet the commitments. These jobs do. The dates are proposed, and the mandatory commitments stay unmet until the work is done.

1.  **Member managers, by 27 February:** agree in writing that Merrowin may cut off any business computer without asking first.

2.  **Member IT, by 31 March:** keep disk recovery keys somewhere outside the member's own network directory. For 353 computers the only key is there, and 63 have no key on record. Without the key we can copy a drive but not read it.

3.  **Member IT, by 30 April:** send firewall, sign-in and virtual host logs to the new store. Take the virtual server controls out of the Windows domain and require a second factor on every VPN account. Those two gaps let the Bryant Fork intruder in, and then through to the virtual servers.

4.  **Members and their control-system integrators, by 29 May:** allow our relay software on one existing server at each control network, and a short outage on each of the seven links to fit the recorder.

5.  **Members, by 30 June 2027:** replace the 15 older servers. The cost is not in this award and has not been estimated. If they stay, up to three mandatory commitments fail at that member, and only a vote of the members can change those.

6.  **Incident desk, before we accept delivery:** run an overnight cut-off drill, a trial on one control network and a timed drive-copying run. We have not yet tested these. Merrowin's 11 minutes is its own figure, not a guarantee.

#### The waiver: SC-5, internet edge recording, all seven members, twelve months

**Reason for Mr. Montgomery's signature.** Meeting SC-5 would take the award to \$349,691 against \$297,000, and second-year charges to \$64,754 against \$62,000. Giving up the second field kit would not close the gap. About 90% of the traffic is encrypted, so a recording would mostly show how much left and where it went, not what it was. **What members are left without:** a full recording of their internet traffic, so after a theft we may not be able to tell customers which files left. They will have 400 days of firewall logs instead. The waiver cannot run past twelve months, and the Board takes no new request before the 2029 budget, so SC-5 should go to the members' annual meeting in October 2026.

## Incident\_Desk\_Tools\_Award\_Workbook.xlsx

[Open the file](output/Incident_Desk_Tools_Award_Workbook.xlsx) · Excel workbook, 161 KB

**Sheet: Summary**

| Incident desk tools, 2026 to 2028: recommended award |   |   |   |   |   |
|---|---|---|---|---|---|
| Prepared for Ruth Papadakis, Director of Security Operations. 16 January 2026. Sources: files in the purchase folder as of 9 January 2026. |   |   |   |   |   |
| Decision |   |   |   |   |   |
| Buy endpoint software with 24-hour managed response from Merrowin, boundary recorders and a log store from Tarnfield, and two field kits from Keelhaven. |   |   |   |   |   |
| Buy nothing from Halvane or Ridgeback. Waive one target, SC-5 (internet edge capture). |   |   |   |   |   |
| Vendor | Year 1 | Year 2 | Year 3 | 36 months | What it is for |
| Merrowin | 62053 | 48703 | 48703 | 159459 | Watch and isolate (SC-1, SC-2), watch control systems (SC-3) |
| Tarnfield Networks | 65838 | 8729 | 8729 | 83296 | Boundary recording (SC-4), 400-day logs (SC-6) |
| Keelhaven Forensics | 39740 | 0 | 0 | 39740 | Copying drives on site, at two members at once (SC-7, SC-8) |
| Award total | 167631 | 57432 | 57432 | 282495 |   |
| Resolution limit | No limit | 62000 | 62000 | 297000 | \$330,000 less the ten percent the Treasurer holds |
| Left |   | 4568 | 4568 | 14505 | Stays in the capital fund |
| Commitment | Class | Result | One line |   |   |
| SC-1 Business endpoints | Mandatory | MET | Agent on all 530 business machines |   |   |
| SC-2 Containment | Mandatory | MET | Merrowin isolates, day and night |   |   |
| SC-3 Control-system endpoints | Mandatory | MET | Seven relays, notify only |   |   |
| SC-4 Boundary capture | Mandatory | MET | Seven taps and recorders, 30 days or more |   |   |
| SC-5 Edge capture | Target | NOT MET | Not affordable within the resolution. Waiver drafted |   |   |
| SC-6 Log retention | Mandatory | MET | 400 days, locked store |   |   |
| SC-7 On-site acquisition | Mandatory | MET | 16 drives in two copies within 24 hours |   |   |
| SC-8 Second site | Target | MET | Two complete kits |   |   |
| Workbook checks | OK |   | Counts agree, placed equals purchased, resolution limits hold |   |   |
| What I assumed. Please read before you use the numbers |   |   |   |   |   |
| Assumption |   |   |   |   | If it is wrong |
| "Met" is as of completed installation. The mandatory commitments have been in force since 1 January and stay unmet until then. No vendor gave a delivery time. |   |   |   |   | Dates on "Our side" are my proposals. |
| Windows Server 2012 R2 (15 machines) is replaced by 30 June 2027, when Merrowin's agent for it stops. The award runs about 19 months beyond that. |   |   |   |   | SC-1, SC-2 and SC-3 fail at the members that still run it. No quoted product covers those machines within the rules. |
| One license for each serial number in service on 7 January. Where two lines share a serial I kept the one seen last (12 dropped). Spares are not licensed. Sequiota's own office computers are not in the register and are not counted. |   |   |   |   | Each extra workstation costs \$77 a year, each server \$123. Year 2 has room for about 37 more servers. |
| The relay runs on each member's existing OT-DMZ server. All seven have one on Windows Server 2019. |   |   |   |   | A separate new server at all seven would add \$861 a year. It fits. |
| Merrowin isolates within 30 minutes of confirming. Its figure is a median of 11 minutes across customers. It is not guaranteed, and we did not test it. |   |   |   |   | SC-2 is not met. Get the term in the order and run the overnight drill first. |
| The relay, the older Windows agent and managed response work as described. The December pilot tried none of them. |   |   |   |   | Found in acceptance testing, before we sign off. |
| No compression on any capture. Tarnfield plans on 3 to 1. |   |   |   |   | If traffic does compress, we simply keep more days. |
| Bryant Fork's recorder will keep holding 30 days. It held 45 on one visit, 10 December. |   |   |   |   | One EX-24 shelf cures it: \$3,400 plus support, \$4,352 in all. |
| Virtualization host and vCenter logs run at Tarnfield's planning figures. Nobody has measured them. |   |   |   |   | The store has 8.5 GB a day to spare, about two thirds more than the estimate for these logs. |
| The surveyed firewall logs include the boundary firewalls (FW2, FW3), not only the internet ones. |   |   |   |   | Their logs would draw on the same 8.5 GB a day. |
| Imaging hours use our bench rates and charge all handling on top. The worst case leaves 1.6 hours. |   |   |   |   | SSD destination drives would cut it to under 17 hours for \$7,600 more. |
| SC-8 is done by all three analysts: two at one site, one at the other. The commitment does not set a team size. |   |   |   |   | If you want two people at each site, SC-8 is not met at today's staffing. |
| Nothing is left from the old Kit 1 that counts toward a complete kit. |   |   |   |   | Any usable drives are a spare set. |
| Patch cords, racking and installation labor are not in any quote. Members supply space and power under section 4. I assumed the rest comes from existing budgets. |   |   |   |   | It would come out of what is left uncommitted. |
| Year 1 starts at award. Keelhaven will sell in these quantities at the listed prices; its quote does not say so, the others do. |   |   |   |   | Confirm before ordering. |
| Yellow cells on the sizing sheets and the purchase list are inputs. Everything else is calculated. Tabs: green = results, amber = sizing, gray = register data. |   |   |   |   |   |

**Sheet: Purchase list**

| Purchase list by vendor |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities come from the sizing sheets. Change an input there and the cost here follows. Yellow cells are inputs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Vendor | Part | Description | For | Quantity | Unit price | Billed | Year 1 | Year 2 | Year 3 | 36 months | Quoted quantity | Where the quantity comes from |
| Merrowin, Inc. Quote MQ-20931-B, 6 January 2026, good through 28 February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Merrowin | MER-WS-1Y | Endpoint Response, workstation, per year | SC-1, 2, 3 | 452 | 46 | Yearly | 20792 | 20792 | 20792 | 62376 | 500 | Register count, one for each serial number in service. Size-Endpoints, table 2 |
| Merrowin | MER-SV-1Y | Endpoint Response, server operating system, per year | SC-1, 2, 3 | 113 | 92 | Yearly | 10396 | 10396 | 10396 | 31188 | 140 | Same. Physical and virtual, Windows and Linux |
| Merrowin | MER-MR-1Y | Managed Response, 24 x 7, per endpoint per year | SC-2 | 565 | 31 | Yearly | 17515 | 17515 | 17515 | 52545 | 640 | Must equal all endpoint licenses in the tenant (Merrowin, 8 January) |
| Merrowin | MER-ONB | Managed Response setup | SC-2 | 1 | 3200 | Once | 3200 | 0 | 0 | 3200 | 1 | One tenant |
| Merrowin | MER-RLY | Merrowin Relay, software, support included | SC-3 | 7 | 1450 | Once | 10150 | 0 | 0 | 10150 | 0 | One for each control network. Size-Endpoints, table 4 |
| Merrowin total |   |   |   |   |   |   | 62053 | 48703 | 48703 | 159459 |   |   |
| Tarnfield Networks. Quotation TQ-2291 revision 2, 5 January 2026, valid to 28 February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Tarnfield | PC-210 | Packet capture appliance, 10.8 TB | SC-4 | 7 | 6450 | Once | 45150 | 0 | 0 | 45150 | 7 | One for each boundary link |
| Tarnfield | EX-24 | Expansion shelf, 24 TB | SC-4 | 1 | 3400 | Once | 3400 | 0 | 0 | 3400 | 0 | Niangua Prairie only. Size-Capture |
| Tarnfield | TP-C1 | Copper tap, 1G, RJ45 | SC-4 | 2 | 390 | Once | 780 | 0 | 0 | 780 | 0 | Links B1, B5 |
| Tarnfield | TP-M50 | Optical tap, 1G, multimode 50/125, LC | SC-4 | 2 | 420 | Once | 840 | 0 | 0 | 840 | 7 | Links B4, B6 |
| Tarnfield | TP-S09 | Optical tap, 1G, single-mode 9/125, LC | SC-4 | 3 | 420 | Once | 1260 | 0 | 0 | 1260 | 0 | Links B2, B3, B7 |
| Tarnfield | SFP-T | 1000BASE-T module, RJ45 | SC-4 | 4 | 42 | Once | 168 | 0 | 0 | 168 | 0 | Two for each copper tap |
| Tarnfield | SFP-SX | 1000BASE-SX module, multimode | SC-4 | 4 | 38 | Once | 152 | 0 | 0 | 152 | 0 | Two for each multimode tap |
| Tarnfield | SFP-LX | 1000BASE-LX module, single-mode | SC-4 | 6 | 48 | Once | 288 | 0 | 0 | 288 | 0 | Two for each single-mode tap |
| Tarnfield | LK-24 | LogKeep retention-locked log store, 24 TB | SC-6 | 1 | 13800 | Once | 13800 | 0 | 0 | 13800 | 1 | Size-Logs |
| Tarnfield | SUP-14 | Support, years 2 and 3. Unit price is for one year | SC-4, 6 | 1 | 8729 | Years 2 and 3 | 0 | 8729 | 8729 | 17458 | 1 | 14% of appliance, shelf and LogKeep price. Year 1 is included; taps and modules carry none |
| Tarnfield total |   |   |   |   |   |   | 65838 | 8729 | 8729 | 83296 |   |   |
| Keelhaven Forensics. Quote KQ-7730, 22 December 2025, valid to 27 February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Keelhaven | KF-4S | Forensic imaging unit, four lanes, SATA and SAS | SC-7, 8 | 2 | 9850 | Once | 19700 | 0 | 0 | 19700 | 0 | One for each kit |
| Keelhaven | KA-SAS | SAS cable for KF-4S, one per lane | SC-7, 8 | 8 | 85 | Once | 680 | 0 | 0 | 680 | 0 | Four for each kit. Size-Imaging |
| Keelhaven | KA-M2 | M.2 NVMe adapter, one per lane | SC-7, 8 | 8 | 145 | Once | 1160 | 0 | 0 | 1160 | 1 | Four for each kit. Size-Imaging |
| Keelhaven | KD-8H | Destination drive, 8 TB SATA hard drive | SC-7, 8 | 16 | 215 | Once | 3440 | 0 | 0 | 3440 | 4 | Eight for each kit: a pair for each lane |
| Keelhaven | KL-36 | Field laptop with Examine and Collector, licensed 36 months | SC-7, 8 | 2 | 6900 | Once | 13800 | 0 | 0 | 13800 | 1 | One for each kit (Appendix B) |
| Keelhaven | KC-1 | Transit case, foam cut to order | SC-7, 8 | 2 | 480 | Once | 960 | 0 | 0 | 960 | 1 | One for each kit (Appendix B) |
| Keelhaven total |   |   |   |   |   |   | 39740 | 0 | 0 | 39740 |   |   |
| Award total |   |   |   |   |   |   | 167631 | 57432 | 57432 | 282495 |   |   |
| Check against Board Resolution 2025-31 |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Limit | Rule |   | This award | Left | Result |   |   |   |   |   |   |
| Authorized | 330000 | Item 1. All costs for 36 months |   | 282495 | 47505 | OK |   |   |   |   |   |   |
| Treasurer's hold | 33000 | Item 2. Ten percent, not to be committed |   | 0 | 33000 | OK |   |   |   |   |   |   |
| Most we may commit | 297000 | Items 1 and 2 together |   | 282495 | 14505 | OK |   |   |   |   |   |   |
| Year 2 recurring | 62000 | Item 3. Subscriptions, maintenance, support |   | 57432 | 4568 | OK |   |   |   |   |   |   |
| Year 3 recurring | 62000 | Item 3. Same |   | 57432 | 4568 | OK |   |   |   |   |   |   |
| Positions added | 0 | Item 4. Desk stays at three analysts |   | 0 | 0 | OK |   |   |   |   |   |   |
| Sales tax | 0 | Item 6. Exempt, certificate on file |   | 0 | 0 | OK |   |   |   |   |   |   |
| Support rate | 0.14 | Tarnfield SUP-14, per year |   |   |   |   |   |   |   |   |   |   |
| How the award differs from the vendors' own quotes, 36 months |   |   |   |   |   |   |   |   |   |   |   |   |
| Vendor | As quoted | Main reasons |   | This award | Change |   |   |   |   |   |   |   |
| Merrowin | 170360 | 75 fewer endpoints; seven relays added |   | 159459 | -10901 |   |   |   |   |   |   |   |
| Tarnfield | 78396 | Shelf for Niangua Prairie, correct taps, 14 modules |   | 83296 | 4900 |   |   |   |   |   |   |   |
| Keelhaven | 13045 | Four-lane imager, drives for two full copies, two kits |   | 39740 | 26695 |   |   |   |   |   |   |   |
| Total | 261801 |   |   | 282495 | 20694 |   |   |   |   |   |   |   |

**Sheet: Placement**

| Where each item goes, and the setting it must have |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Placed quantities are checked against the purchase list at the foot of this sheet. |   |   |   |   |   |   |   |
| 1. Endpoint software, by member and site |   |   |   |   |   |   |   |
| Member | Site | Group to create in the console | Workstation licenses | Server licenses | Managed Response | Setting it must have | How it connects |
| FFE | Headquarters | FFE Business | 39 | 14 | 53 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| FFE | East district | FFE Business | 49 | 0 | 49 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| NPE | Headquarters | NPE Business | 38 | 12 | 50 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| NPE | Line shop | NPE Business | 36 | 0 | 36 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| GRE | Headquarters | GRE Business | 46 | 17 | 63 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| GRE | West district | GRE Business | 51 | 0 | 51 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| TCW | Plant and office | TCW Business | 24 | 5 | 29 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| BFE | Headquarters | BFE Business | 38 | 13 | 51 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| BFE | South district | BFE Business | 31 | 0 | 31 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| UJW | Plant and office | UJW Business | 27 | 5 | 32 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| OCT | Central office | OCT Business | 26 | 19 | 45 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| OCT | Retail store | OCT Business | 40 | 0 | 40 | Managed Response authority: FULL. Analysts isolate first, then tell us. Not "Ask First": it waits 15 minutes for an answer. | Agent to the Merrowin service, outbound TCP 443 |
| FFE | Headquarters | FFE Control (OT-L3 and OT-DMZ) | 1 | 4 | 5 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| NPE | Headquarters | NPE Control (OT-L3 and OT-DMZ) | 1 | 4 | 5 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| GRE | Headquarters | GRE Control HQ (OT-L3 and OT-DMZ) | 2 | 6 | 8 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| GRE | Backup control center | GRE Control Backup (OT-L3 and OT-DMZ) | 0 | 3 | 3 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| TCW | Plant and office | TCW Control (OT-L3 and OT-DMZ) | 1 | 3 | 4 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| BFE | Headquarters | BFE Control (OT-L3 and OT-DMZ) | 1 | 5 | 6 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| UJW | Plant and office | UJW Control (OT-L3 and OT-DMZ) | 1 | 3 | 4 | Managed Response authority: NOTIFY ONLY, set before the first agent is installed. New groups start at Full. They call; nobody isolates or stops anything until the dispatcher or plant operator on duty agrees (C-5). | Agent to that network's own relay on TCP 8443, and to nothing else |
| Total |   |   | 452 | 113 | 565 |   |   |
| No agent goes on OT-L2 operator panels (C-4), virtualization hosts or vCenter. The 17 spare machines get a license only when they replace one in service. |   |   |   |   |   |   |   |
| 2. Equipment and relay software, by member and site |   |   |   |   |   |   |   |
| Member | Site | Exact place | Part | Quantity | Link | Setting it must have | Note |
| FFE | Headquarters | On FFE-OT-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B1 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| FFE | Headquarters | FFE-FW2 to SCADA core switch | TP-C1 | 1 | B1 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | Shelf space in rack 3. Tap needs power. |
| FFE | Headquarters | In capture ports 1 and 2 of the PC-210 | SFP-T | 2 | B1 | One for each direction. |   |
| FFE | Headquarters | Rack beside the tap, managed from the business side | PC-210 | 1 | B1 | No filter. Record everything, both directions. Port 1 = into OT, port 2 = out of OT. Desk accounts only. | See Size-Capture |
| NPE | Headquarters | On NPE-OT-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B2 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| NPE | Headquarters | NPE-FW2 to SCADA core switch | TP-S09 | 1 | B2 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | One mirror session looks free. Do not use it (C-3). |
| NPE | Headquarters | In capture ports 1 and 2 of the PC-210 | SFP-LX | 2 | B2 | One for each direction. |   |
| NPE | Headquarters | Rack beside the tap, managed from the business side | PC-210 | 1 | B2 | NO FILTER. Video on VLAN 61 must be recorded: the recorder NPE-NVR1 held only 14 days. Port 1 = into OT, port 2 = out of OT. Desk accounts only. | See Size-Capture |
| NPE | Headquarters | Attached to the NPE PC-210 | EX-24 | 1 | B2 | Join to the same capture store as the PC-210. | Raises retention from 18 days to 57, video included |
| GRE | Headquarters | On GRE-OT-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B3 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| GRE | Headquarters | GRE-FW2 to SCADA core switch | TP-S09 | 1 | B3 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | Fiber runs 340 m between buildings. |
| GRE | Headquarters | In capture ports 1 and 2 of the PC-210 | SFP-LX | 2 | B3 | One for each direction. |   |
| GRE | Headquarters | Rack beside the tap, managed from the business side | PC-210 | 1 | B3 | No filter. Record everything, both directions. Port 1 = into OT, port 2 = out of OT. Desk accounts only. | See Size-Capture |
| GRE | Backup control center | On GRE-OTB-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B4 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| GRE | Backup control center | GRE-FW3 to backup SCADA switch | TP-M50 | 1 | B4 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | Own control network. Own relay, own capture (C-6). |
| GRE | Backup control center | In capture ports 1 and 2 of the PC-210 | SFP-SX | 2 | B4 | One for each direction. |   |
| GRE | Backup control center | Rack beside the tap, managed from the business side | PC-210 | 1 | B4 | No filter. Record everything, both directions. Port 1 = into OT, port 2 = out of OT. Desk accounts only. | See Size-Capture |
| TCW | Plant and office | On TCW-OT-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B5 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| TCW | Plant and office | TCW-FW2 to plant switch | TP-C1 | 1 | B5 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | Tap needs power. Plant switch has no mirror port. |
| TCW | Plant and office | In capture ports 1 and 2 of the PC-210 | SFP-T | 2 | B5 | One for each direction. |   |
| TCW | Plant and office | Rack beside the tap, managed from the business side | PC-210 | 1 | B5 | No filter. Record everything, both directions. Port 1 = into OT, port 2 = out of OT. Desk accounts only. | See Size-Capture |
| BFE | Headquarters | On BFE-OT-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B6 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| BFE | Headquarters | BFE-FW2 to SCADA core switch | TP-M50 | 1 | B6 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | One mirror session looks free. Do not use it (C-3). |
| BFE | Headquarters | In capture ports 1 and 2 of the PC-210 | SFP-SX | 2 | B6 | One for each direction. |   |
| BFE | Headquarters | Rack beside the tap, managed from the business side | PC-210 | 1 | B6 | FILTER OUT VLAN 240 (video) on BOTH capture ports, and nothing else. Write the exclusion into the Bryant Fork capture plan first (SC-4). Desk accounts only. | See Size-Capture |
| UJW | Plant and office | On UJW-OT-DMZ1, Windows Server 2019, in the OT-DMZ | MER-RLY | 1 | B7 | Firewall: OT-L3 and OT-DMZ agents to relay on TCP 8443. Relay out to named Merrowin addresses on TCP 443. No inbound rule of any kind (C-1, C-2). | Existing server. The member and its integrator must agree. |
| UJW | Plant and office | UJW-FW2 to plant switch | TP-S09 | 1 | B7 | In line on this link. Fit in a planned outage agreed with the dispatcher or operator. | Plant building is across the road. |
| UJW | Plant and office | In capture ports 1 and 2 of the PC-210 | SFP-LX | 2 | B7 | One for each direction. |   |
| UJW | Plant and office | Rack beside the tap, managed from the business side | PC-210 | 1 | B7 | No filter. Record everything, both directions. Port 1 = into OT, port 2 = out of OT. Desk accounts only. | See Size-Capture |
| OCT | Central office | - | None | 0 | - | No control network, so no tap, recorder or relay. Covered by endpoint licenses and the log store. |   |
| Desk | Springfield | Sequiota office, rack | LK-24 | 1 | - | Retention 400 days on every source. It cannot be shortened later, so check before saving. Local accounts and hardware tokens for desk staff only. No account for any member administrator. Never joined to a domain. Alert rules for: SSH turned on at a virtualization host, root sign-in there, vCenter … |   |
| Desk | Springfield | Kit 1 and Kit 2 | KF-4S | 2 | - | Write two copies at once. Compression off. SHA-256 on both copies. One destination pair for each lane, never shared. |   |
| Desk | Springfield | Four in each kit | KA-SAS | 8 | - |   |   |

… (28 more rows in the original file)

**Sheet: Commitments**

| Service Commitments, Revision 3: met or not met by this purchase |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Status cells are formulas. "Met" means met once the items are installed and the jobs on the "Our side" sheet are done. |   |   |   |   |   |   |
| No. | Class | What it asks | Result | How this purchase meets it, or why not | The numbers (live) | Holds only if |
| SC-1 | Mandatory | Every business workstation and server in service sends telemetry. The desk can collect files remotely, and memory on Windows and Linux. | MET | Merrowin agent on every business workstation and server. All systems we run are supported, including Windows Server 2012 R2. Macs give files but not memory, which is all SC-1 asks. | 530 business endpoints, 0 that the agent cannot fully cover | Every machine is enrolled and stays on the register. The 9 business servers on Windows Server 2012 R2 are replaced by 30 June 2027, when their agent stops. |
| SC-2 | Mandatory | Any SC-1 endpoint can be isolated, and is, within 30 minutes of a confirmed high-severity alert, any hour, any day. | MET | Merrowin Managed Response confirms the alert and isolates the host itself, day and night, with authority set to Full on business groups. The desk alone cannot do it after hours. | Merrowin median 11 minutes from alert to isolation in 2025 (its figure). Our desk after hours in 2025: 4 of 18 pages isolated within 30 minutes | Members accept in writing that Merrowin may isolate a business machine without asking. The overnight drill is passed. 11 minutes is a median, not a guarantee. The same 30 June 2027 limit applies. |
| SC-3 | Mandatory | Every host in OT-L3 and OT-DMZ sends telemetry, following Appendix C. | MET | Agents talk only to a relay in their own OT-DMZ. The relay ends that connection and opens a separate one outward on 443, so no control host has a session outside (C-1, C-2). Groups set to Notify Only (C-5). Nothing on OT-L2 (C-4). | 35 control-system hosts, 7 relays for 7 control networks | Members and integrators allow the relay on the existing OT-DMZ servers. Groups are set before agents are installed. The 6 historians on Windows Server 2012 R2 are replaced by 30 June 2027. |
| SC-4 | Mandatory | Every packet across each business-to-control link, both directions, continuous, kept 30 days. | MET | A tap and a recorder on all seven links, with the right tap for each cable and two modules each. Extra shelf at Niangua Prairie, where video must be recorded. Video left out at Bryant Fork, where the camera recorder keeps it longer than 30 days. | Shortest retention on any link: 45 days. Niangua Prairie 57, Bryant Fork 59 | The Bryant Fork exclusion is written into its capture plan, and its recorder is checked monthly to hold 30 days. Nobody filters video at Niangua Prairie. |
| SC-5 | Target | Every packet across each internet edge, both directions, continuous, kept 14 days. | NOT MET | Not bought. Sized honestly it breaks both the total and the yearly limit in the resolution. Waiver drafted on the "SC-5 waiver" sheet. | Would add \$67,196 and put the award \$52,691 over. About 90% of the traffic is encrypted | Aaron Montgomery signs the waiver. It lasts twelve months at most. |
| SC-6 | Mandatory | Firewall, VPN, authentication, hypervisor and vCenter logs from every member, 400 days, where no member administrator can alter or delete them. | MET | One LogKeep LK-24 in Springfield. Retention cannot be shortened by anyone. It has its own accounts with hardware tokens and cannot join a domain, so a stolen domain administrator account cannot clear it. | 51.5 GB a day x 400 days = 20.6 TB of 24 TB | Every member turns on forwarding, including the 25 virtualization hosts and 5 vCenters that forward nothing today. |
| SC-7 | Mandatory | Within 24 hours of arriving, one team images the 16-drive reference load, two copies, both verified. | MET | A four-lane imager that takes SAS drives on every lane, with eight 8 TB drives, all adapters, field laptop and case. | Worst case 22.4 hours; 64 TB of drives for 46.8 TB of copies | A timed practice run confirms it before we accept the kit. Destination drives are replaced or released after each job. |
| SC-8 | Target | SC-7 at two members at the same time. | MET | Two complete kits, both kept in Springfield. It happened twice in two years: May 2024 (NPE and TCW) and September 2025 (BFE and UJW). | 2 complete kits | All three analysts go out, two at one site and one at the other. Merrowin watches alerts meanwhile. |
|   |   | Met | 7 of 8 |   |   |   |
| By member |   |   |   |   |   |   |
| Member |   | Member name | Meets all except | What is particular to this member |   |   |
| FFE |   | Finley Fork Electric | SC-5 | Copper tap. Two business servers and the historian are on Windows Server 2012 R2. |   |   |
| NPE |   | Niangua Prairie Electric | SC-5 | Records substation video because its recorder kept only 14 days. One business server and the historian on 2012 R2. |   |   |
| GRE |   | Gasconade Ridge Electric | SC-5 | Two control networks: two relays, two taps, two recorders. Two business servers and the headquarters historian on 2012 R2. |   |   |
| TCW |   | Turnback Creek Water | SC-5 | Copper tap. No vCenter. One business server and the historian on 2012 R2. |   |   |
| BFE |   | Bryant Fork Electric | SC-5 | Video (VLAN 240) left out of boundary capture, in writing. One business server and the historian on 2012 R2. |   |   |
| UJW |   | Upper James Water | SC-5 | No vCenter. One business server and the historian on 2012 R2. |   |   |
| OCT |   | Osage Crossing Telephone | SC-5 | No control network, so SC-3 and SC-4 do not apply. One business server on 2012 R2. |   |   |

**Sheet: Turned down**

| Products and configurations turned down |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 36-month costs use the quoted unit prices at the quantities needed here, unless marked "as quoted". |   |   |   |   |   |   |
|   | Turned down | Vendor and part | 36-month cost | Would break | Reason | What we do instead |
| 1 | Halvane Sentry Complete with Halvane Watch, all endpoints | Halvane HV-SENTRY-C, HV-WATCH-247 | 152550 | SC-1, SC-2, SC-3 | It scored best in our December pilot (17 of 20 steps alerted, Merrowin 15) and costs a little less. But on Windows Server 2012 R2 it only sends telemetry: no isolation, no remote collection. We have 9 such business servers. On control networks it needs a proxy that passes one encrypted session from … | Merrowin |
| 2 | Halvane rollback as the answer to ransomware (Bryant Fork report, recommendation 2) | Halvane | Included above | - | Rollback restores files changed on a protected Windows host. At Bryant Fork the encryption ran on the virtualization hosts underneath, where no vendor offers an agent. In our pilot Halvane did not alert on file encryption on a Windows server (step 18), and had no agent for steps 19 and 20. | Catch the intruder in the days before; send host logs to the log store; see "Our side" jobs 8 and 10 |
| 3 | Halvane on business machines, a second product on control networks | Halvane plus another | Not costed | SC-1, SC-2 | The 2012 R2 gap on business servers remains. Merrowin's minimum is 250 endpoints and we have 35 control hosts, so a second product would cost more and give two consoles to three analysts. | One product everywhere |
| 4 | Ridgeback OnPrem | Ridgeback RB-AG-P, RB-CON-P, RB-MNT | 92722 | SC-2, SC-3 | Cheapest, and it covers old Windows. But nobody at Ridgeback watches alerts. Our own on-call isolated within 30 minutes on only 4 of 18 after-hours pages in 2025, and the Board added no staff. Each control network would need its own console that shares no data, so telemetry would stay there and not … | Merrowin with Managed Response |
| 5 | Ridgeback with automatic isolation turned on | Ridgeback | Same | SC-2 | Customers report about 1 in 6 automatic isolations was a false alarm. It acts only on alerts a rule foresees, and no person has confirmed them. | A person at Merrowin confirms, then isolates |
| 6 | Merrowin at the quoted 640 endpoints | Merrowin MQ-20931-B | 180510 | - | The 640 is from March 2025. The January register supports 565 (452 workstations, 113 servers). | Buy the counted number |
| 7 | Merrowin second tenant for control systems, without Managed Response | Merrowin | 34500 | - | There is a 250-endpoint minimum for each tenant and we have 35 control hosts. Cost shown is the minimum at workstation price. Notify Only gives the same protection at no extra cost. | One tenant, Control groups on Notify Only |
| 8 | Merrowin authority "Full" or "Ask First" on control groups | Merrowin setting | 0 | C-5 | Both end with an analyst isolating the host without the dispatcher's agreement. Ask First does so after 15 minutes with no answer. | Notify Only |
| 9 | Merrowin authority "Ask First" on business groups | Merrowin setting | 0 | SC-2 at risk | Waits up to 15 minutes for us to answer, then acts. Added to an 11-minute median that leaves almost nothing. | Full |
| 10 | Merrowin Log Lake as the log store | Merrowin MER-LL-1Y | 61027.5 | SC-6 | Longest period offered is 365 days. SC-6 asks 400. It would also break the \$62,000 yearly limit. | LogKeep LK-24 |
| 11 | Log Lake as well, for virtualization host and vCenter logs only | Merrowin MER-LL-1Y | 15405 | Year 2 and 3 limit | Would let Merrowin see those logs at night. It adds \$5,135 a year, taking year 2 to \$62,567 against the \$62,000 limit. No commitment asks for it, and Merrowin has no agent to act with on those hosts. | Alert rules in LogKeep, sent to the on-call phone |
| 12 | Tarnfield base quotation as written | Tarnfield TQ-2291 r2 | 78396 | SC-4 | Multimode taps for all seven links; only two links are multimode fiber. No modules, and the recorders ship without any. No shelf at Niangua Prairie, where the bare recorder would keep 18 days. The 3 to 1 compression behind the planner is a lab average for office traffic. | Same recorders, correct taps and modules, one shelf |
| 13 | Free mirror ports for boundary capture | No purchase | 0 | C-3, SC-4 | Mirror sessions on control switches belong to the integrators, including any that look free. At Bryant Fork a mirror port on a busy switch dropped 31% of packets. | Taps |
| 14 | Leaving video out at Niangua Prairie | Tarnfield setting | -4352 | SC-4 | Allowed only where the recorder itself holds 30 days. On 11 December NPE-NVR1 went back 14 days. | Record it: one EX-24 |
| 15 | Recording video at Bryant Fork too | Tarnfield EX-24 | 4352 | - | Not needed. On 10 December BFE-NVR1 held 45 days, so SC-4 lets us leave it out. | Filter VLAN 240, check the recorder monthly |
| 16 | Tarnfield Option B, internet edge capture | Tarnfield EX-24, PC-210, SUP-14 | 30016 | SC-5, resolution | Sized at 3 to 1 on traffic that is about 90% encrypted. With no compression it keeps 14 days at 2 of 7 members, one of them only because we are buying it a shelf. Osage Crossing's busiest minute (1,490 Mbps) is above what its recorder can write. It takes the award to \$312,511, over the \$297,000 we … | Waive SC-5 |
| 17 | Edge capture sized correctly | Tarnfield PC-420, EX-24 | 67196 | Resolution | Puts the award \$52,691 over, and year 2 at \$64,754. Even with one field kit it is still \$32,821 over. | Waive SC-5 |
| 18 | PC-420 recorders at the boundaries | Tarnfield PC-420 | 75712 | - | Busiest boundary minute is 207 Mbps. The PC-210 writes 1,000. Cost shown is the extra over seven PC-210. | PC-210 |
| 19 | Keelhaven suggested kit | Keelhaven KF-2, KF-2-SAS, 4 x KD-8H | 13045 | SC-7 | The SAS module images one drive at a time and stops the other bay. Acquiring alone takes 29.1 hours at our bench rates, before verifying or handling. Its 32 TB holds two copies only if they shrink 2 to 1; we need 46.8 TB. | KF-4S with eight drives |
| 20 | KF-2 with faster SSD destination drives | Keelhaven KF-2, KD-7S | 14945 | SC-7 | SAS drives still go one at a time: 26.2 hours before verifying or handling. Two KF-2 units in a kit would cost \$22,800, more than the \$19,870 kit we chose. | KF-4S |
| 21 | SSD destination drives for the KF-4S | Keelhaven KD-7S | 7600 | - | Would cut the worst case from 22.4 to 16.7 hours. Hard drives already meet 24 hours. Cost shown is the extra for two kits. If the timed practice run goes over 24 hours, this is the first thing to buy. | KD-8H hard drives |
| 22 | One field kit | Keelhaven | -19870 | SC-8 | Two of our activations in 2024 and 2025 found the kit already at another member, and evidence was lost both times. The saving does not pay for edge capture. | Two kits |
| 23 | Spending what is left on more equipment | Any | 14505 | - | No affordable item would turn the one unmet commitment into a met one. The Board said unspent money stays in the capital fund. Treasurer's hold is separate. | Leave it uncommitted |
| A negative cost is a saving we chose not to take. |   |   |   |   |   |   |

**Sheet: Our side**

| What has to happen on our side |   |   |   |   |   |
|---|---|---|---|---|---|
| The dates are proposed, not agreed. No vendor stated a delivery time. |   |   |   |   |   |
|   | Job | Who | By when (proposed) | Protects | If it is not done |
| 1 | Place the three orders before the quotes lapse: Keelhaven 27 February, Merrowin and Tarnfield 28 February. The Board meets on 29 January. | Ruth Papadakis | 2026-02-20 | All | Prices have to be requested again. |
| 2 | Each member's manager agrees in writing that Merrowin may isolate any business computer or server without asking first, including billing and outage management. | Seven member managers | 2026-02-27 | SC-2 | We cannot set authority to Full, and SC-2 is not met at that member. |
| 3 | Create the 14 groups and set authority (7 Business = Full, 7 Control = Notify Only) before any agent is installed. Give Merrowin the desk on-call number and each control room or plant duty number. | Incident desk | 2026-03-13 | SC-2, C-5 | New groups start at Full. A vendor analyst could cut off a SCADA server. |
| 4 | Install agents on all 530 business endpoints. Match the console count to the register every month. | Member IT, incident desk | 2026-04-30 | SC-1, SC-2 | Any machine missed is invisible. Twelve register lines were duplicates, so the register needs the clean-up too. |
| 5 | Install a relay in each of the seven OT-DMZs, open the two firewall rules, then install agents on the 35 control hosts. Dispatcher or operator on duty agrees each time. Do one water plant first as the test. | Members and their integrators, incident desk | 2026-05-29 | SC-3 | No view of the control networks. |
| 6 | Book a short outage on each of the seven links to fit the tap. Provide rack space and power. Confirm patch cords. | Members and their integrators | 2026-05-29 | SC-4 | No boundary record, as at Bryant Fork. |
| 7 | Write the Bryant Fork capture plan with VLAN 240 left out. Check BFE-NVR1 monthly for at least 30 days of footage. | Danielle Wilson, incident desk | 2026-05-29 | SC-4 | If the recorder drops below 30 days, SC-4 is broken there. Cure is one EX-24. |
| 8 | Forward firewall, VPN, domain controller, virtualization host and vCenter logs to LogKeep. Measure the host logs in the first month. | Member IT, incident desk | 2026-04-30 | SC-6 | The host logs that Bryant Fork lost would be lost again. |
| 9 | Copy every disk recovery key to a place outside the member's domain, and find the missing ones. Counts are below. | Member IT | 2026-03-31 | Use of SC-7 | We can copy the drive but not read it. Bryant Fork waited until the directory was rebuilt. |
| 10 | Take vCenter out of the Windows domain, keep SSH off on virtualization hosts, require a second factor on every VPN account, and keep one backup copy the domain cannot delete. | Member IT | 2026-04-30 | The gap no tool covers | The Bryant Fork attack can be repeated. Nothing on the purchase list stops it at the last step. |
| 11 | Replace or retire the 15 Windows Server 2012 R2 machines named below. Where the software vendor will not certify a newer release, change the software. | Members. Start the six historians with the integrators | 2027-06-30 | SC-1, SC-2, SC-3 | The agent stops reporting that day. These are mandatory commitments that only a vote of the members can change. The last annual meeting before then is October 2026. |
| 12 | Test before we sign acceptance: an overnight isolation drill on a business machine, one control network through its relay, an agent on Windows Server 2012 R2, and a timed 16-drive practice run. None of these was tried in December. | Incident desk | 2026-05-29 | SC-2, 3, 7 | We would be relying on vendor statements. |
| 13 | Ask Merrowin to put "isolated within 30 minutes of a confirmed alert" in the order. | Ruth Papadakis | 2026-02-20 | SC-2 | We hold only a median, with no remedy when they miss it. |
| 14 | Budget about \$1,720 to refill a kit (eight KD-8H) whenever a full job's drives are held as evidence. | Incident desk budget | As needed | SC-7, SC-8 | The kit is incomplete until refilled. Keelhaven takes no drives back. |
| 15 | Sign the SC-5 waiver now. Put SC-5 on the October 2026 annual meeting agenda: keep, change or drop it. | Aaron Montgomery, Ruth Papadakis | 2026-01-29 | SC-5 | The waiver ends within twelve months, and the Board takes no new request before the 2029 budget. |
| Windows Server 2012 R2 machines whose agent stops on 30 June 2027 |   |   |   |   |   |
|   | Machine and role | Member and site | Zone | Asset tag | Note |
| 1 | FFE-OT-SVR2, Historian | FFE, Headquarters | OT-L3 | SQ-10612 | Control-system host: change only with the integrator and dispatcher |
| 2 | FFE-SRV-13, Document imaging | FFE, Headquarters | IT | SQ-10641 | Vendor will not certify a newer release of this application |
| 3 | FFE-SRV-14, Time clock | FFE, Headquarters | IT | SQ-10642 | Vendor will not certify a newer release of this application |
| 4 | NPE-OT-SVR2, Historian | NPE, Headquarters | OT-L3 | SQ-10840 | Control-system host: change only with the integrator and dispatcher |
| 5 | NPE-SRV-12, Patch server | NPE, Headquarters | IT | SQ-10866 | Vendor will not certify a newer release of this application |
| 6 | GRE-OT-SVR2, Historian | GRE, Headquarters | OT-L3 | SQ-11136 | Control-system host: change only with the integrator and dispatcher |
| 7 | GRE-SRV-16, Provisioning | GRE, Headquarters | IT | SQ-11178 | Vendor will not certify a newer release of this application |
| 8 | GRE-SRV-17, Provisioning DB | GRE, Headquarters | IT | SQ-11181 | Vendor will not certify a newer release of this application |
| 9 | TCW-OT-SVR2, Historian | TCW, Plant and office | OT-L3 | SQ-11280 | Control-system host: change only with the integrator and dispatcher |
| 10 | TCW-SRV-05, Print and scan | TCW, Plant and office | IT | SQ-11290 | Vendor will not certify a newer release of this application |
| 11 | BFE-OT-SVR2, Historian | BFE, Headquarters | OT-L3 | SQ-11458 | Control-system host: change only with the integrator and dispatcher |
| 12 | BFE-SRV-13, Document imaging | BFE, Headquarters | IT | SQ-11487 | Vendor will not certify a newer release of this application |
| 13 | UJW-OT-SVR2, Historian | UJW, Plant and office | OT-L3 | SQ-11583 | Control-system host: change only with the integrator and dispatcher |
| 14 | UJW-SRV-05, Laboratory records | UJW, Plant and office | IT | SQ-11592 | Vendor will not certify a newer release of this application |
| 15 | OCT-SRV-19, Monitoring | OCT, Central office | IT | SQ-11793 | Vendor will not certify a newer release of this application |
| Recovery keys, licensed machines |   |   |   |   |   |
|   | BitLocker, key only in the member's own Active Directory | 353 |   |   |   |
|   | BitLocker, no key recorded | 63 |   |   |   |
|   | Mac FileVault, no key recorded | 5 |   |   |   |
| 29 machines (20 field tablets, 9 Macs) have storage soldered to the board. The kit cannot copy those drives. Evidence comes from the running machine, with a password. |   |   |   |   |   |

**Sheet: SC-5 waiver**

| Draft waiver of SC-5 for Aaron Montgomery to sign |   |
|---|---|
| Section 2 of the Service Commitments: a target may be waived for up to twelve months, in writing, giving the reason and what the members are left without. |   |
| Commitment | SC-5, Edge capture (target). Every packet crossing each member's internet edge is recorded, both directions, continuously, and kept 14 days. |
| Waived for | All seven members. |
| Period | From the date of signature, for twelve months. Any renewal needs a new signed waiver. |
| Reason | Recording every packet at all seven internet edges for 14 days would add \$67,196 over 36 months. The award would reach \$349,691 against the \$297,000 that Resolution 2025-31 allows us to commit, and second-year charges would be \$64,754 against a limit of \$62,000. The vendor's cheaper option … |
| What the members are left without | A full recording of traffic to and from the internet. After a theft of data we will know when, how much and to which address, from firewall logs. We will not be able to replay the small unencrypted part, or look back at traffic no other tool noticed. We may not be able to tell customers exactly … |
| What they have instead | Firewall and VPN logs kept 400 days, against 7 to 90 days now, where an intruder cannot erase them. Endpoint software that alerted on the same copying tool (rclone) in our December test and can retrieve its settings and file lists. Full recording at every link between business and control networks. |
| What happens next | SC-5 goes to the members at the annual meeting in October 2026 to be kept, changed or dropped. The Board will not consider a further request for this purpose before the 2029 budget, so without a change the waiver would have to be renewed each year. |
| Signed | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br>Aaron Montgomery |
| No other waiver is needed. SC-8, the other target, is met. The mandatory commitments cannot be waived. |   |

**Sheet: Size-Endpoints**

| Sizing: endpoint licenses, managed response and relays |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counts are live formulas over the Register sheet. |   |   |   |   |   |   |   |   |   |
| 1. From register lines to licenses |   |   |   |   |   |   |   |   |   |
| Step |   | Count |   |   |   |   |   |   |   |
| Lines in the register |   | 698 |   |   |   |   |   |   |   |
| less retired or spare (not in service) |   | -39 |   |   |   |   |   |   |   |
| less older record of a machine re-imaged under a new name (same serial) |   | -12 |   |   |   |   |   |   |   |
| less firewalls, storage boxes and camera recorders (SC-6 covers logs, no agent) |   | -21 |   |   |   |   |   |   |   |
| less virtualization hosts and vCenter (SC-6, no agent exists) |   | -30 |   |   |   |   |   |   |   |
| less operator panels in OT-L2 (Appendix C, rule C-4) |   | -31 |   |   |   |   |   |   |   |
| Endpoints to license |   | 565 |   |   |   |   |   |   |   |
| Vendors were told (March 2025 register) |   | 640 |   |   |   |   |   |   |   |
| Licenses we avoid buying |   | 75 |   |   |   |   |   |   |   |
| 2. Licenses by member and site |   |   |   |   |   |   |   |   |   |
| Member | Site | Business workstation | Business server | OT-L3 workstation | OT-L3 server | OT-DMZ server | Workstation licenses | Server licenses | All |
| FFE | Headquarters | 39 | 14 | 1 | 3 | 1 | 40 | 18 | 58 |
| FFE | East district | 49 | 0 | 0 | 0 | 0 | 49 | 0 | 49 |
| NPE | Headquarters | 38 | 12 | 1 | 3 | 1 | 39 | 16 | 55 |
| NPE | Line shop | 36 | 0 | 0 | 0 | 0 | 36 | 0 | 36 |
| GRE | Headquarters | 46 | 17 | 2 | 4 | 2 | 48 | 23 | 71 |
| GRE | West district | 51 | 0 | 0 | 0 | 0 | 51 | 0 | 51 |
| GRE | Backup control center | 0 | 0 | 0 | 2 | 1 | 0 | 3 | 3 |
| TCW | Plant and office | 24 | 5 | 1 | 2 | 1 | 25 | 8 | 33 |
| BFE | Headquarters | 38 | 13 | 1 | 3 | 2 | 39 | 18 | 57 |
| BFE | South district | 31 | 0 | 0 | 0 | 0 | 31 | 0 | 31 |
| UJW | Plant and office | 27 | 5 | 1 | 2 | 1 | 28 | 8 | 36 |
| OCT | Central office | 26 | 19 | 0 | 0 | 0 | 26 | 19 | 45 |
| OCT | Retail store | 40 | 0 | 0 | 0 | 0 | 40 | 0 | 40 |
| Total |   | 445 | 85 | 7 | 19 | 9 | 452 | 113 | 565 |
| Extra licenses to add by hand |   |   |   |   |   |   | 0 | 0 | 0 |
| To buy |   |   |   |   |   |   | 452 | 113 | 565 |
| Check: total here equals the count in table 1: |   |   |   |   |   |   | OK |   |   |
| 3. Can the product do the job on each system we run? |   |   |   |   |   |   |   |   |   |
| Operating system |   | Business hosts | Control hosts (OT-L3, OT-DMZ) | Merrowin agent | Merrowin: isolate and collect files and memory? | Agent support ends | Halvane: isolate and collect? | Ridgeback: isolate and collect? | Merrowin does what SC-1 to SC-3 ask? |
| Windows 11 Pro |   | 361 | 0 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Windows 10 Pro |   | 75 | 0 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Windows 10 Enterprise LTSC 2019 |   | 0 | 7 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| macOS |   | 9 | 0 | 8.4 | Yes, files only (SC-1 asks no more) | None stated | Yes | Yes, files only | Yes |
| Windows Server 2022 |   | 20 | 0 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Windows Server 2019 |   | 33 | 16 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Windows Server 2016 |   | 18 | 6 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Windows Server 2012 R2 |   | 9 | 6 | 7.9 Long Life | Yes | 2027-06-30 | No, telemetry only | Yes | Yes |
| Ubuntu Server |   | 4 | 0 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Red Hat Enterprise Linux |   | 1 | 0 | 8.4 | Yes | None stated | Yes | Yes | Yes |
| Total |   | 530 | 35 |   |   |   |   |   |   |
| Hosts the product cannot fully cover today |   |   |   |   | 0 |   | 9 | 0 | Halvane and Ridgeback: business hosts |
| Hosts whose Merrowin agent stops reporting 30 June 2027 |   | 9 | 6 |   | 15 |   |   |   | Named on "Our side" |
| 4. Relays: one for each control network (rule C-6; "one relay serves one network") |   |   |   |   |   |   |   |   |   |
| Control networks with hosts to cover |   | 7 |   |   |   |   |   |   |   |
| Gasconade Ridge has two. Osage Crossing has none. All seven already have a Windows Server 2019 machine in the OT-DMZ, counted above, that can run the relay software. |   |   |   |   |   |   |   |   |   |
| 5. Three endpoint products on the same counts, 36 months |   |   |   |   |   |   |   |   |   |
| Product |   | Per year | Once | 36 months | SC-1 | SC-2 | SC-3 | Pilot alerts (20 steps) | Result |
| Merrowin with Managed Response and relays |   | 48703 | 13350 | 159459 | Yes | Yes | Yes | 15 | Buy |
| Halvane Sentry Complete with Watch (\$54 + \$36) |   | 50850 | 0 | 152550 | No | No | No | 17 | Turned down |
| Ridgeback OnPrem, 1 + 7 consoles, 20% maintenance years 2 and 3 |   | 13246 | 66230 | 92722 | Yes | No | No | 13 | Turned down |
| No product alerts on steps 19 and 20, the attack on the virtualization hosts themselves. That is what encrypted Bryant Fork. |   |   |   |   |   |   |   |   |   |
| 6. Disk recovery keys (not a purchase, but it decides whether an image can be read) |   |   |   |   |   |   |   |   |   |
| BitLocker machines whose key is only in the member's own Active Directory |   | 353 |   |   |   |   |   |   |   |
| BitLocker machines with no key recorded |   | 63 |   |   |   |   |   |   |   |
| FileVault (Mac) machines with no key recorded |   | 5 |   |   |   |   |   |   |   |

**Sheet: Size-Capture**

| Sizing: boundary capture (SC-4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per link between a business network and a control network. Source: Member Link Survey, December 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Member | Site | Where | Cable found | Into OT, Mbps | Out of OT, Mbps | of which video, Mbps | Recorder visited | Oldest footage then | Recorder holds, days | Leave video out? | Recorded, Mbps | TB needed | EX-24 shelves | TB fitted |
| B1 | FFE | Headquarters | FFE-FW2 to SCADA core switch | Copper | 3.1 | 10.9 | 0 |   |   | - | No video | 14 | 4.536 | 0 | 10.8 |
| B2 | NPE | Headquarters | NPE-FW2 to SCADA core switch | OS2 | 4.4 | 52.6 | 38 | 2025-12-11 | 2025-11-27 | 14 | No | 57 | 18.468 | 1 | 34.8 |
| B3 | GRE | Headquarters | GRE-FW2 to SCADA core switch | OS2 | 6.2 | 15.8 | 0 |   |   | - | No video | 22 | 7.128 | 0 | 10.8 |
| B4 | GRE | Backup control center | GRE-FW3 to backup SCADA switch | OM3 | 2.3 | 3.7 | 0 |   |   | - | No video | 6 | 1.944 | 0 | 10.8 |
| B5 | TCW | Plant and office | TCW-FW2 to plant switch | Copper | 2.6 | 6.4 | 0 |   |   | - | No video | 9 | 2.916 | 0 | 10.8 |
| B6 | BFE | Headquarters | BFE-FW2 to SCADA core switch | OM3 | 5.5 | 82.5 | 71 | 2025-12-10 | 2025-10-26 | 45 | Yes | 17 | 5.508 | 0 | 10.8 |
| B7 | UJW | Plant and office | UJW-FW2 to plant switch | OS2 | 3 | 8 | 0 |   |   | - | No video | 11 | 3.564 | 0 | 10.8 |
| Total |   |   |   |   |   |   |   |   |   |   |   | 136 | 44.064 | 1 | 99.6 |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days to keep (SC-4) |   |   |   | 30 |   |   |   |   |   |   |   |   |   |   |   |
| Compression we count on (1 = none) |   |   |   | 1 | Tarnfield plans on 3. That is its lab average for office traffic. Compressed video and encrypted sessions will not shrink, and no one has tested our links, so we count on none. |   |   |   |   |   |   |   |   |   |   |
| PC-210 usable, TB |   |   |   | 10.8 | Data sheet |   |   |   |   |   |   |   |   |   |   |
| EX-24 usable, TB |   |   |   | 24 | Data sheet. Up to four for each appliance |   |   |   |   |   |   |   |   |   |   |
| 1 Mbps held for one day = 0.0108 TB (1,000,000 bits x 86,400 seconds / 8 / 1,000,000,000,000). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Taps and modules, by cable type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cable |   | Tap | Module | Taps | Modules |   |   |   |   |   |   |   |   |   |   |
| Copper |   | TP-C1 | SFP-T | 2 | 4 | Copper, RJ45. Tap needs power, but the link stays up if power fails. |   |   |   |   |   |   |   |   |   |
| OM3 |   | TP-M50 | SFP-SX | 2 | 4 | Multimode 50/125 fiber, aqua jacket. No power needed. |   |   |   |   |   |   |   |   |   |
| OS2 |   | TP-S09 | SFP-LX | 3 | 6 | Single-mode 9/125 fiber, yellow jacket. The quoted multimode tap does not match this fiber. |   |   |   |   |   |   |   |   |   |
| Two modules for each tap: a tap has two monitor outputs, one for each direction, and each needs its own capture port. The PC-210 ships with no modules. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Busiest minute on any link, Mbps |   |   |   | 207 | Well under the PC-210 write limit of 1,000 Mbps. |   |   |   |   |   |   |   |   |   |   |
| Bryant Fork if video were recorded on the bare PC-210, days kept |   |   |   | 11.3636 | Below 30, so the video exclusion must be written into the capture plan and stay valid (recorder must keep holding 30 days). |   |   |   |   |   |   |   |   |   |   |
| Niangua Prairie on the bare PC-210 as quoted, days kept |   |   |   | 17.5439 | Below 30, and its recorder held only 14 days of footage, so the video may not be left out. Hence one EX-24. |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Size-Logs**

| Sizing: log store (SC-6) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: Log volume sheet of the link survey; host counts from the Register. |   |   |   |   |   |   |   |   |
| Member | Firewall, GB/day | Authentication, GB/day | VPN, GB/day | ESXi hosts | vCenters | Hypervisor and vCenter, GB/day (estimate) | Total, GB/day | Kept now |
| FFE | 4.6 | 1.6 | 0.2 | 4 | 1 | 2.2 | 8.6 | 30 days |
| NPE | 3.7 | 1.3 | 0.2 | 3 | 1 | 1.8 | 7 | 14 days |
| GRE | 5.7 | 2.1 | 0.3 | 6 | 1 | 3 | 11.1 | 60 days |
| TCW | 1.4 | 0.4 | 0.1 | 2 | 0 | 0.8 | 2.7 | 7 days |
| BFE | 3.5 | 1.3 | 0.2 | 3 | 1 | 1.8 | 6.8 | 9 days |
| UJW | 1.5 | 0.5 | 0.1 | 2 | 0 | 0.8 | 2.9 | 7 days |
| OCT | 7.4 | 2.1 | 0.3 | 5 | 1 | 2.6 | 12.4 | 90 days |
| Total | 27.8 | 9.3 | 1.4 | 25 | 5 | 13 | 51.5 |   |
| Inputs and result |   |   |   |   |   |   |   |   |
| Days to keep (SC-6) |   |   | 400 |   |   |   |   |   |
| GB per day for each ESXi host |   |   | 0.4 | Tarnfield planning figure. Not measured, because no member forwards these logs today |   |   |   |   |
| GB per day for each vCenter |   |   | 0.6 | Same |   |   |   |   |
| LK-24 usable, TB |   |   | 24 | Measured on logs as received, before compression |   |   |   |   |
| TB needed |   |   | 20.6 |   |   |   |   |   |
| LK-24 units |   |   | 1 |   |   |   |   |   |
| Full at 400 days |   |   | 0.8583 |   |   |   |   |   |
| Days the store could hold |   |   | 466.019 |   |   |   |   |   |
| Room left, GB per day |   |   | 8.5 | What log growth, or an underestimate of hypervisor logs, can use before a second unit is needed |   |   |   |   |

**Sheet: Size-Imaging**

| Sizing: field kits (SC-7 and SC-8) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rates are from our own bench, 8 to 18 December 2025. Load is Appendix B. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. The reference load, drive by drive, on a KF-4S with one pair of destination drives to each lane |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive | Machine | Type | TB | Lane | Acquire, MB/s | Verify, MB/s | Acquire, h | Verify, h | Total, h | On SSD: acquire, MB/s | On SSD: verify, MB/s | On SSD: total, h |
| 1 | Virtualization host | SAS | 2.4 | A | 178 | 205 | 3.7453 | 3.252 | 6.9974 | 178 | 500 | 5.0787 |
| 2 | Virtualization host | SAS | 2.4 | A | 178 | 205 | 3.7453 | 3.252 | 6.9974 | 178 | 500 | 5.0787 |
| 3 | Virtualization host | SAS | 2.4 | B | 178 | 205 | 3.7453 | 3.252 | 6.9974 | 178 | 500 | 5.0787 |
| 4 | Virtualization host | SAS | 2.4 | B | 178 | 205 | 3.7453 | 3.252 | 6.9974 | 178 | 500 | 5.0787 |
| 5 | Virtualization host | SAS | 2.4 | C | 178 | 205 | 3.7453 | 3.252 | 6.9974 | 178 | 500 | 5.0787 |
| 6 | Virtualization host | SAS | 2.4 | D | 178 | 205 | 3.7453 | 3.252 | 6.9974 | 178 | 500 | 5.0787 |
| 7 | Business laptop | NVMe | 1 | A | 205 | 205 | 1.355 | 1.355 | 2.71 | 455 | 500 | 1.1661 |
| 8 | Business laptop | NVMe | 1 | B | 205 | 205 | 1.355 | 1.355 | 2.71 | 455 | 500 | 1.1661 |
| 9 | Business laptop | NVMe | 1 | C | 205 | 205 | 1.355 | 1.355 | 2.71 | 455 | 500 | 1.1661 |
| 10 | Business laptop | NVMe | 1 | C | 205 | 205 | 1.355 | 1.355 | 2.71 | 455 | 500 | 1.1661 |
| 11 | Business laptop | NVMe | 1 | C | 205 | 205 | 1.355 | 1.355 | 2.71 | 455 | 500 | 1.1661 |
| 12 | Business laptop | NVMe | 1 | D | 205 | 205 | 1.355 | 1.355 | 2.71 | 455 | 500 | 1.1661 |
| 13 | Business desktop | SATA SSD | 1 | D | 205 | 205 | 1.355 | 1.355 | 2.71 | 440 | 500 | 1.1869 |
| 14 | Business desktop | SATA SSD | 1 | D | 205 | 205 | 1.355 | 1.355 | 2.71 | 440 | 500 | 1.1869 |
| 15 | Operator HMI | SATA HDD | 0.5 | C | 112 | 205 | 1.2401 | 0.6775 | 1.9176 | 112 | 500 | 1.5179 |
| 16 | Operator HMI | SATA HDD | 0.5 | D | 112 | 205 | 1.2401 | 0.6775 | 1.9176 | 112 | 500 | 1.5179 |
|   | Total |   | 23.4 |   |   |   | 35.7922 | 31.7073 | 67.4995 |   |   | 42.8777 |
| 2. Lanes |   |   |   |   |   |   |   |   |   |   |   |   |
| Lane |   | Drives | TB on each of its 2 drives | Fits 8 TB? | Machine hours | Hours on SSD |   |   |   |   |   |   |
| A |   | 3 | 5.8 | Yes | 16.7047 | 11.3234 |   |   |   |   |   |   |
| B |   | 3 | 5.8 | Yes | 16.7047 | 11.3234 |   |   |   |   |   |   |
| C |   | 5 | 5.9 | Yes | 17.045 | 10.0947 |   |   |   |   |   |   |
| D |   | 5 | 5.9 | Yes | 17.045 | 10.1363 |   |   |   |   |   |   |
| Each lane writes both copies at once to its own pair, so the two copies of a source are never on the same drive. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Bench rates (MB/s, whole-drive averages, compression off) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Type | Destination | HDD acquire | HDD verify | SSD acquire | SSD verify |   |   |   |   |   |   |
|   | SAS | 8 TB HDD / 7.68 TB SSD | 178 | 205 | 178 | 500 |   |   |   |   |   |   |
|   | NVMe | 8 TB HDD / 7.68 TB SSD | 205 | 205 | 455 | 500 |   |   |   |   |   |   |
|   | SATA SSD | 8 TB HDD / 7.68 TB SSD | 205 | 205 | 440 | 500 |   |   |   |   |   |   |
|   | SATA HDD | 8 TB HDD / 7.68 TB SSD | 112 | 205 | 112 | 500 |   |   |   |   |   |   |
| 4. Inputs and result |   |   |   |   |   |   |   |   |   |   |   |   |
| Hands-on minutes for each drive |   |   | 20 | Bench note |   |   |   |   |   |   |   |   |
| Destination drive, TB (KD-8H) |   |   | 8 |   |   |   |   |   |   |   |   |   |
| Lanes on the imager |   |   | 4 | KF-4S |   |   |   |   |   |   |   |   |
| Hours allowed (SC-7) |   |   | 24 | From the first sign-in at the site |   |   |   |   |   |   |   |   |
| Field kits |   |   | 2 | SC-7 needs one, SC-8 needs two |   |   |   |   |   |   |   |   |
| Longest lane, machine hours |   |   | 17.045 |   |   |   |   |   |   |   |   |   |
| Hands-on hours, all drives |   |   | 5.3333 |   |   |   |   |   |   |   |   |   |
| Worst case, hours |   |   | 22.3784 | Adds all handling to the longest lane, as if nothing ran while the team handled drives |   |   |   |   |   |   |   |   |
| Best case, hours |   |   | 18.7117 | Each lane waits only for its own drives |   |   |   |   |   |   |   |   |
| Margin in the worst case, hours |   |   | 1.6216 |   |   |   |   |   |   |   |   |   |
| Destination space needed for two copies, TB |   |   | 46.8 | No compression. Encrypted laptop drives will not shrink |   |   |   |   |   |   |   |   |
| Destination drives for each kit |   |   | 8 | Two for each lane. Sharing a pair between lanes cut the rate from 205 to 74 MB/s on the bench |   |   |   |   |   |   |   |   |
| Destination space in each kit, TB |   |   | 64 |   |   |   |   |   |   |   |   |   |
| SAS cables for each kit (KA-SAS) |   |   | 4 | One for each lane that images a SAS drive |   |   |   |   |   |   |   |   |
| M.2 adapters for each kit (KA-M2) |   |   | 4 | One for each lane that images an M.2 drive |   |   |   |   |   |   |   |   |
| 5. Imager options against the 24 hours |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Configuration |   | Hours | Space, TB | Equipment, one kit | Meets SC-7? | How the hours are counted |   |   |   |   |   |
|   | KF-4S, 8 x 8 TB hard drive (bought) |   | 22.3784 | 64 | 19870 | Yes | Worst case, with all handling |   |   |   |   |   |
|   | KF-4S, 8 x 7.68 TB SSD |   | 16.6567 | 61.44 | 23670 | Yes | Worst case, with all handling |   |   |   |   |   |
|   | KF-2 with SAS module, 4 x 8 TB hard drive (as quoted) |   | 29.132 | 32 | 13045 | No | Acquiring only: no verify, no handling. SAS drives go one at a time and block the other bay |   |   |   |   |   |
|   | KF-2 with SAS module, 4 x 7.68 TB SSD |   | 26.1748 | 30.72 | 14945 | No | Same |   |   |   |   |   |
|   | Two KF-2 with SAS modules, 8 x 7.68 TB SSD |   | Not timed | 61.44 | 22800 | Not tested | Dearer than the KF-4S kit we buy |   |   |   |   |   |

**Sheet: Edge test (SC-5)**

| Cost test: internet edge capture (SC-5), not bought |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shows what it would really take, and why it does not fit the resolution. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member | In, Mbps | Out, Mbps | Encrypted share | Busiest minute, Mbps | Boundary TB on same box | Edge TB for 14 days | Total TB | Appliance | Shelves needed | Shelves in award | Shelves to add | Option B added to this award: TB fitted | Option B: days kept | Option B meets 14 days? |
| FFE | 196 | 44 | 0.89 | 540 | 4.536 | 36.288 | 40.824 | PC-210 (shared) | 2 | 0 | 2 | 34.8 | 11.6759 | No |
| NPE | 171 | 39 | 0.88 | 498 | 18.468 | 31.752 | 50.22 | PC-210 (shared) | 2 | 1 | 1 | 58.8 | 17.7831 | Yes |
| GRE | 268 | 62 | 0.91 | 810 | 7.128 | 49.896 | 57.024 | PC-210 (shared) | 2 | 0 | 2 | 34.8 | 7.7643 | No |
| TCW | 49 | 11 | 0.86 | 186 | 2.916 | 9.072 | 11.988 | PC-210 (shared) | 1 | 0 | 1 | 10.8 | 12.1667 | No |
| BFE | 152 | 38 | 0.9 | 473 | 5.508 | 28.728 | 34.236 | PC-210 (shared) | 1 | 0 | 1 | 34.8 | 14.2749 | Yes |
| UJW | 57 | 13 | 0.87 | 192 | 3.564 | 10.584 | 14.148 | PC-210 (shared) | 1 | 0 | 1 | 10.8 | 9.5714 | No |
| OCT | 505 | 135 | 0.92 | 1490 | 0 | 96.768 | 96.768 | PC-420 (new) | 3 | 0 | 3 | 34.8 | 5.0347 | No |
| Total | 1398 | 342 | 0.9029 |   |   | 263.088 |   |   |   |   | 11 |   |   | 2 of 7 |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days to keep (SC-5) |   |   | 14 |   |   |   |   |   |   |   |   |   |   |   |
| Compression we count on (1 = none) |   |   | 1 | About 90% of these bytes are already encrypted and will not shrink. If the other 10% shrank 3 to 1, the overall ratio would be 1.07. |   |   |   |   |   |   |   |   |   |   |
| What it would cost to meet SC-5, and the resolution |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shelves, EX-24 |   |   | 37400 |   |   |   |   |   |   |   |   |   |   |   |
| PC-420 for Osage Crossing |   |   | 14900 | Busiest minute is above the PC-210 write limit |   |   |   |   |   |   |   |   |   |   |
| Modules, one for each shared PC-210 |   |   | 252 | Priced as copper. 10G module for Osage Crossing is not on the quote and is left out |   |   |   |   |   |   |   |   |   |   |
| Support, years 2 and 3 |   |   | 14644 |   |   |   |   |   |   |   |   |   |   |   |
| Added 36-month cost |   |   | 67196 |   |   |   |   |   |   |   |   |   |   |   |
| Award with edge capture |   |   | 349691 |   |   |   |   |   |   |   |   |   |   |   |
| Most we may commit |   |   | 297000 |   |   |   |   |   |   |   |   |   |   |   |
| Over by |   |   | 52691 |   |   |   |   |   |   |   |   |   |   |   |
| Over by, even with only one field kit |   |   | 32821 | Dropping SC-8 would not pay for SC-5 |   |   |   |   |   |   |   |   |   |   |
| Year 2 recurring with edge capture |   |   | 64754 | Limit is \$62,000 |   |   |   |   |   |   |   |   |   |   |
| Award with Tarnfield Option B as quoted |   |   | 312511 | Also over the most we may commit, and it keeps 14 days at two members of seven |   |   |   |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Response times, Register)
