# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRP-SAT1\_v1.0\_Recovery\_Plan.docx

[Open the file](output/DRP-SAT1_v1.0_Recovery_Plan.docx) · Word document, 329 KB

DRP-SAT1, version 1.0. For the loss of SAT1, San Antonio, or the loss of its use. Recovery site: DFW2, Carrollton.

#### 1 Control page

| **Plan**           | DRP-SAT1, version 1.0. Issued for approval 24 July 2026. Takes effect 1 August 2026         |
|--------------------|---------------------------------------------------------------------------------------------|
| **Owner**          | Brian Ivanova, Manager, Infrastructure Operations                                           |
| **Standard**       | IT-STD-07.4, version 3.0. Sections 1 to 14 of this plan answer 5.1 to 5.14 of the standard  |
| **Companion file** | DRP-SAT1_v1.0_Recovery_Sequence.xlsx. Same tasks, same times, with columns for actual times |
| **Class**          | Restricted. Numbered copies only. No passwords or keys are written in this plan             |
| **Next review**    | Within 30 days of the November 2026 exercise. Annual review July 2027                       |

[TABLE]

##### What this plan delivers

| **Tier** | **Systems** | **RTO** | **Last release** | **Result**                                           |
|----------|-------------|---------|------------------|------------------------------------------------------|
| **1**    | 5           | 4:00    | 3:50 (ORD-01)    | All five met. Least margin 10 minutes                |
| **2**    | 8           | 8:00    | 9:15 (MES-01)    | Seven met, the last at 7:25. **MES-01 is 1:15 late** |
| **3**    | 7           | 48:00   | 42:55 (BIW-01)   | All seven met. Least margin 5:05                     |

**Four approved objectives are not met today:** MES-01 RTO (short by 1:15), MES-01 RPO (short by 26:40), WMS-01 RPO (short by 0:07) and FIL-01 RPO (short by 14:35). After the loss of the building, the Tier 4 RTO is not assured either. Section 8 gives the detail, the remedies and the dates.

All recovery times in this plan are hours and minutes after declaration. Times marked “clock” are central time.

Change record

| **Version** | **Date**     | **Change**                                                                                                                                       |
|-------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **1.0**     | 24 July 2026 | First issue. Replaces the plan withdrawn in April 2026. Recovery site is DFW2. SQL Server is recovered before Oracle (exercise 2026-1, action 5) |

Distribution

| **Copy** | **Holder**                                       | **Copy** | **Holder**                                   |
|----------|--------------------------------------------------|----------|----------------------------------------------|
| **1**    | Deborah Reid, Chief Information Officer          | 7        | Gloria Bishop, Database                      |
| **2**    | Janet Howard, Chief Information Security Officer | 8        | Anita Ross, Corporate Applications           |
| **3**    | Brian Ivanova, Recovery Manager                  | 9        | Oscar Mendez, Restaurant Applications        |
| **4**    | Sven Foster, Network & Security                  | 10       | Command post, Selma Distribution Center      |
| **5**    | Frank Wong, Storage & Backup                     | 11       | DFW2 cage safe (replaces the copy there now) |
| **6**    | Kai Garcia, Systems                              |          |                                              |

Contents

1 Control page 1

2 Scope and assumptions 2

3 Declaration and the first hour 2

4 Recovery organization 4

5 Systems covered 5

6 Recovery sequence 6

7 Recovery point achieved 10

8 Exceptions 11

9 Recovery site capacity 12

10 Security and control during recovery 12

11 Release of systems 13

12 Communications 14

13 Return to SAT1 14

14 Testing and maintenance 15

#### 2 Scope and assumptions

This plan covers the loss of the SAT1 data center, or the loss of its use. It brings up the foundation services and every Tier 1, 2 and 3 system at DFW2: 20 business systems on 10 foundation services.

- **Not brought up at DFW2:** the four Tier 4 systems (LRN-01, DEV-01, CAM-01, CRA-01). They are rebuilt at the home site, or on added capacity, from the weekly copy.

- **Vendor hosted:** email and collaboration (SAA-01) and HR core (SAA-02) are recovered by their vendors. Our part is sign-in, IDN-02, planned for 2:15.

- **Security incidents** run under IT-PLN-03. If compromise is suspected when a site is lost, section 10.1 applies before anything is promoted or restored.

The times hold if these are true:

- DFW2 is undamaged and at least five of its six hosts run. The SAT1 link is not needed for recovery, only for the return.

- Task times are the working times from the exercise of 16 May 2026, holds taken out, rounded up to 5 minutes. Tier 3 uses the times agreed with team leads on 28 May. The four causes of hold in May have been closed (actions 1 to 4).

- The finish of a system's “bring up and check” task is its release to users. The business owner's first check is inside that task, so the owner must be on the bridge before it starts.

- **The order in section 6 has not been run end to end.** In May, Oracle was started before SQL Server. The November exercise is the first test of the new order.

- Nobody has to travel. All tasks are done remotely. Trinity Mills remote hands cover anything physical.

#### 3 Declaration and the first hour

##### 3.1 Who declares, and when

**Deborah Reid declares (210-555-0101). In her absence, Janet Howard declares (210-555-0102). Nobody else may.**

Brian Ivanova gives an assessment and a recommendation within 45 minutes of the first alarm. Declare when any one of these holds:

- Power, cooling or network at SAT1 will be out for more than 4 hours.

- The SAT1 primary storage array is lost.

- The building is closed and no return is expected within 4 hours.

Do not use the 45 minutes if the answer is already clear. Manual workarounds start to run down at the outage, not at declaration. With a 45-minute assessment, online ordering returns 4:35 after the alarm, and its workaround is good for 4 hours.

##### 3.2 The first hour

[TABLE]

##### 3.3 Suppliers

Table 3.1 Supplier lines. Quote the contract number

| **Supplier**                       | **Provides**                    | **Contract**   | **24-hour line** | **Response**        |
|------------------------------------|---------------------------------|----------------|------------------|---------------------|
| **Trinity Mills Colocation**       | DFW2 cage, power, remote hands  | TMC-40718      | 972-555-0150     | Remote hands 30 min |
| **Lone Star Fiber Networks**       | SAT1–DFW2 link, restaurant WAN  | LSF-2291-B     | 800-555-0151     | 4 h                 |
| **Corvane Storage**                | Arrays at both sites            | CV-88-30412    | 800-555-0152     | Severity 1, 1 h     |
| **Brightwater Data Protection**    | Backup software                 | BDP-11873      | 800-555-0153     | Severity 1, 1 h     |
| **Meridian Merchant Services**     | Card processing                 | MID group 7702 | 800-555-0154     | Immediate           |
| **Hill Country Generator & Power** | SAT1 generator and UPS          | HC-5560        | 210-555-0155     | 2 h on site         |
| **Sabal Mutual Insurance**         | Property, business interruption | SM-449021      | 800-555-0156     | Notify within 24 h  |

#### 4 Recovery organization

Table 4.1 Roles, teams and alternates (checked by telephone 8 July 2026)

[TABLE]

##### Shifts

Nobody works more than 12 hours in a shift. The first shift starts at the alarm, up to 45 minutes before declaration, so shifts change at **11:00, 22:00 and 33:00**. Each new shift joins 30 minutes early for handover. No bring-up task crosses a change; only the FIL-01, DOC-01 and BIW-01 restores do, and they are handed over running.

Table 4.2 Shift roster

| **Role or team**            | **First, to 11:00** | **Second, 11:00–22:00** | **Third, 22:00–33:00** | **Fourth, 33:00 to end** |
|-----------------------------|---------------------|-------------------------|------------------------|--------------------------|
| **Recovery Manager**        | Brian Ivanova       | Kai Garcia              | Brian Ivanova          | Kai Garcia               |
| **Security and compliance** | Janet Howard        | Sven Foster             | Janet Howard           | Sven Foster              |
| **Network & Security**      | Sven Foster to 2:25 | On-call engineer        | On-call engineer       | On-call engineer         |
| **Systems**                 | Kai Garcia to 2:15  | On-call engineer        | On-call engineer       | On-call engineer         |
| **Other four teams**        | Lead                | Alternate               | Lead                   | Alternate                |

Kai Garcia and Sven Foster each hold two roles. They lead their own teams through the critical first hours, hand over to the on-call engineer, and rest until 10:30. The on-call phone passes to a different engineer at each change. If Kai Garcia is Recovery Manager from the start, the on-call systems engineer leads Systems and Deborah Reid names the second-shift Recovery Manager before 10:30.

#### 5 Systems covered

Objectives are from BIA-2026, approved 18 June 2026. Foundation services have no objective of their own. Runbook numbers include the revision in force.

Table 5.1 Foundation, then business systems by tier and rank. F = foundation. Tier 4 is not brought up at DFW2. \* business days

| **ID**     | **System**                                 | **Tier. rank** | **RTO**   | **RPO** | **Protection**                 | **Depends on**         | **Runbook**  | **Data class**           | **Team**                |
|------------|--------------------------------------------|----------------|-----------|---------|--------------------------------|------------------------|--------------|--------------------------|-------------------------|
| **NET-01** | WAN and SD-WAN hub, recovery site routing  | F              | –         | –       | Standby appliances at DFW2     | None                   | RB-NET-01 r1 | Internal                 | Network & Security      |
| **NET-02** | Firewalls, internet edge and remote access | F              | –         | –       | Standby appliances at DFW2     | NET-01                 | RB-NET-02 r3 | Internal                 | Network & Security      |
| **STO-01** | Primary storage array and replica volumes  | F              | –         | –       | Array replication              | None                   | RB-STO-01 r5 | Internal                 | Storage & Backup        |
| **IDN-01** | Active Directory, DNS and DHCP             | F              | –         | –       | Live controllers at DFW2       | None                   | RB-IDN-01 r2 | Restricted (credentials) | Systems                 |
| **VMW-01** | Virtual server platform                    | F              | –         | –       | Standby cluster at DFW2        | STO-01; IDN-01         | RB-VMW-01 r4 | Internal                 | Systems                 |
| **IDN-02** | Single sign-on and multi-factor            | F              | –         | –       | Array replication, 5 min       | IDN-01; VMW-01; NET-02 | RB-IDN-02 r1 | Internal                 | Systems                 |
| **SEC-01** | Privileged access vault                    | F              | –         | –       | Array replication, 5 min       | IDN-01; VMW-01         | RB-SEC-01 r3 | Restricted (credentials) | Network & Security      |
| **SEC-02** | Security log collection                    | F              | –         | –       | Array replication, 15 min      | VMW-01; NET-02         | RB-SEC-02 r5 | Internal                 | Network & Security      |
| **DBA-01** | SQL Server cluster (shared)                | F              | –         | –       | Asynchronous replica           | IDN-01; VMW-01         | RB-DBA-01 r2 | Restricted (mixed)       | Database                |
| **DBA-02** | Oracle database (ERP)                      | F              | –         | –       | Standby database, log shipping | VMW-01                 | RB-DBA-02 r4 | Confidential             | Database                |
| **INT-01** | Integration broker                         | 1.1            | 4 h       | 15 min  | Array replication, 10 min      | DBA-01                 | RB-INT-01 r1 | Internal                 | Corporate Applications  |
| **PAY-01** | Payment gateway and token vault            | 1.2            | 4 h       | 15 min  | Array replication, 5 min       | NET-02; DBA-01         | RB-PAY-01 r3 | Restricted (card data)   | Restaurant Applications |
| **POS-01** | Point of sale enterprise                   | 1.3            | 4 h       | 15 min  | Array replication, 10 min      | DBA-01; INT-01; IDN-02 | RB-POS-01 r5 | Internal                 | Restaurant Applications |
| **WMS-01** | Warehouse management, Selma DC             | 1.4            | 4 h       | 15 min  | Array replication, 15 min      | DBA-01; INT-01; IDN-02 | RB-WMS-01 r4 | Internal                 | Corporate Applications  |
| **ORD-01** | Online and drive-thru order hub            | 1.5            | 4 h       | 15 min  | Array replication, 10 min      | PAY-01; POS-01; INT-01 | RB-ORD-01 r2 | Internal                 | Restaurant Applications |
| **SUP-01** | Restaurant ordering and replenishment      | 2.1            | 8 h       | 1 h     | Array replication, 15 min      | ERP-01; WMS-01; INT-01 | RB-SUP-01 r3 | Internal                 | Corporate Applications  |
| **MES-01** | Commissary production and batch records    | 2.2            | 8 h       | 1 h     | Nightly backup at DFW2         | DBA-01; INT-01; IDN-02 | RB-MES-01 r5 | Internal                 | Corporate Applications  |
| **ERP-01** | ERP finance and purchasing                 | 2.3            | 8 h       | 1 h     | Array replication, 15 min      | DBA-02; INT-01; IDN-02 | RB-ERP-01 r1 | Internal                 | Corporate Applications  |
| **TMS-01** | Delivery routing                           | 2.4            | 8 h       | 1 h     | Array replication, 15 min      | WMS-01                 | RB-TMS-01 r2 | Internal                 | Corporate Applications  |
| **FSM-01** | Food safety and cold-chain monitoring      | 2.5            | 8 h       | 1 h     | Array replication, 30 min      | DBA-01; INT-01         | RB-FSM-01 r4 | Internal                 | Restaurant Applications |
| **TLA-01** | Time, attendance and crew scheduling       | 2.6            | 8 h       | 1 h     | Array replication, 30 min      | DBA-01; IDN-02         | RB-TLA-01 r1 | Restricted (personal)    | Restaurant Applications |
| **GFT-01** | Gift card and loyalty                      | 2.7            | 8 h       | 1 h     | Array replication, 10 min      | PAY-01; DBA-01         | RB-GFT-01 r3 | Confidential             | Restaurant Applications |
| **EDI-01** | Supplier EDI gateway                       | 2.8            | 8 h       | 1 h     | Array replication, 15 min      | ERP-01; INT-01         | RB-EDI-01 r5 | Internal                 | Corporate Applications  |
| **PYR-01** | Payroll                                    | 3.1            | 48 h      | 36 h    | Nightly backup at DFW2         | ERP-01; TLA-01         | RB-PYR-01 r2 | Restricted (personal)    | Corporate Applications  |
| **FIL-01** | File services                              | 3.2            | 48 h      | 36 h    | Nightly backup at DFW2         | IDN-01                 | RB-FIL-01 r4 | Restricted (mixed)       | Systems                 |
| **DOC-01** | Intranet and document management           | 3.3            | 48 h      | 36 h    | Nightly backup at DFW2         | IDN-02; DBA-01         | RB-DOC-01 r1 | Internal                 | Systems                 |
| **RPT-01** | Financial consolidation and reporting      | 3.4            | 48 h      | 36 h    | Nightly backup at DFW2         | ERP-01                 | RB-RPT-01 r3 | Internal                 | Corporate Applications  |
| **QAS-01** | Supplier quality and guest complaints      | 3.5            | 48 h      | 36 h    | Nightly backup at DFW2         | DBA-01; IDN-02         | RB-QAS-01 r5 | Internal                 | Corporate Applications  |
| **FMW-01** | Facilities maintenance work orders         | 3.6            | 48 h      | 36 h    | Nightly backup at DFW2         | DBA-01; IDN-02         | RB-FMW-01 r2 | Internal                 | Restaurant Applications |
| **BIW-01** | Data warehouse and sales reporting         | 3.7            | 48 h      | 36 h    | Nightly backup at DFW2         | ERP-01; POS-01; DBA-01 | RB-BIW-01 r4 | Internal                 | Database                |
| **LRN-01** | Crew training (learning management)        | 4.1            | 10 days\* | 14 days | Weekly backup at DFW2          | IDN-02; DBA-01         | None         | Internal                 | Restaurant Applications |
| **DEV-01** | Development and test                       | 4.2            | 10 days\* | 14 days | Weekly backup at DFW2          | VMW-01                 | None         | Internal                 | Systems                 |
| **CAM-01** | Restaurant camera archive                  | 4.3            | 10 days\* | 14 days | Weekly backup at DFW2          | NET-01                 | None         | Internal                 | Network & Security      |
| **CRA-01** | Guest line call recording archive          | 4.4            | 10 days\* | 14 days | Weekly backup at DFW2          | IDN-01                 | None         | Internal                 | Restaurant Applications |

Both vendor-hosted services, SAA-01 and SAA-02, depend on IDN-02 for sign-in. Business systems also wait for SEC-01 and SEC-02 (standard, 4.5).

#### 6 Recovery sequence

This is the order that brings the business back soonest under section 4 of the standard. Table 6.1 sets each release against its RTO; Table 7.1 repeats it by tier. Every Tier 1 system is inside 4 hours, the last at 3:50. No order of work improves on that: no business system can start before the vault and log collection finish at 2:25, and PAY-01, POS-01 and ORD-01 then take one team 85 minutes.

- **SQL Server before Oracle.** All Tier 1 systems need SQL Server; none needs Oracle. Oracle first, as in May, would put ORD-01 at 4:45 and POS-01 and WMS-01 at 4:25, even with no holds. Oracle second finishes at 3:20, before ERP-01 can use it.

- **The MES-01 restore starts at 1:45,** the minute the platform is up. It is still the one task chain that ends past its RTO.

- **Critical tasks:** CMD-00, STO-01, VMW-01, DBA-01, SEC-01, SEC-02, PAY-01, POS-01, ORD-01. A minute lost on any of them is a minute lost on ORD-01. NET-01 and NET-02 can slip 5 minutes between them, IDN-01 10. If a critical task runs more than 10 minutes late, tell Deborah Reid that ORD-01 will miss 4:00.

- **If a task is late,** keep the order. Start each task when its predecessors are finished and the team is free. Do not start a lower tier where it would delay a higher one.

Figure 6.1 Planned work by team

(picture: Bar chart of planned tasks by team. Tier 1 finishes by 3:50. Tier 2 finishes by 7:25 except MES-01 at 9:15. Tier 3 finishes at 42:55.)

Table 6.1 Every task, in order of planned start. ● = critical. ID ending in R = restore from backup. Start is the later of the last predecessor and the team coming free

[TABLE]

#### 7 Recovery point achieved

The recovery point is the worst age reported in June 2026, the latest full month. Averages are not used. Release times are repeated from Table 6.1 so that each system can be read on one line.

Table 7.1 Release time and recovery point against objective, by tier and rank

| **Tier** | **ID** | **System**                              | **Planned release** | **RTO**      | **RTO margin** | **Worst age, June** | **RPO** | **RPO margin**  | **RPO met** |
|----------|--------|-----------------------------------------|---------------------|--------------|----------------|---------------------|---------|-----------------|-------------|
| **1**    | INT-01 | Integration broker                      | 2:45                | 4:00         | 1:15           | 0:11                | 0:15    | 0:04            | Yes         |
| **1**    | PAY-01 | Payment gateway and token vault         | 2:55                | 4:00         | 1:05           | 0:06                | 0:15    | 0:09            | Yes         |
| **1**    | POS-01 | Point of sale enterprise                | 3:30                | 4:00         | 0:30           | 0:12                | 0:15    | 0:03            | Yes         |
| **1**    | WMS-01 | Warehouse management, Selma DC          | 3:30                | 4:00         | 0:30           | 0:22                | 0:15    | **SHORT 0:07**  | **NO**      |
| **1**    | ORD-01 | Online and drive-thru order hub         | 3:50                | 4:00         | 0:10           | 0:11                | 0:15    | 0:04            | Yes         |
| **2**    | SUP-01 | Restaurant ordering and replenishment   | 6:20                | 8:00         | 1:40           | 0:18                | 1:00    | 0:42            | Yes         |
| **2**    | MES-01 | Commissary production and batch records | 9:15                | 8:00         | **SHORT 1:15** | 27:40               | 1:00    | **SHORT 26:40** | **NO**      |
| **2**    | ERP-01 | ERP finance and purchasing              | 5:30                | 8:00         | 2:30           | 0:19                | 1:00    | 0:41            | Yes         |
| **2**    | TMS-01 | Delivery routing                        | 6:55                | 8:00         | 1:05           | 0:17                | 1:00    | 0:43            | Yes         |
| **2**    | FSM-01 | Food safety and cold-chain monitoring   | 4:25                | 8:00         | 3:35           | 0:34                | 1:00    | 0:26            | Yes         |
| **2**    | TLA-01 | Time, attendance and crew scheduling    | 5:15                | 8:00         | 2:45           | 0:37                | 1:00    | 0:23            | Yes         |
| **2**    | GFT-01 | Gift card and loyalty                   | 5:55                | 8:00         | 2:05           | 0:12                | 1:00    | 0:48            | Yes         |
| **2**    | EDI-01 | Supplier EDI gateway                    | 7:25                | 8:00         | 0:35           | 0:16                | 1:00    | 0:44            | Yes         |
| **3**    | PYR-01 | Payroll                                 | 10:35               | 48:00        | 37:25          | 26:10               | 36:00   | 9:50            | Yes         |
| **3**    | FIL-01 | File services                           | 20:10               | 48:00        | 27:50          | 50:35               | 36:00   | **SHORT 14:35** | **NO**      |
| **3**    | DOC-01 | Intranet and document management        | 23:05               | 48:00        | 24:55          | 26:50               | 36:00   | 9:10            | Yes         |
| **3**    | RPT-01 | Financial consolidation and reporting   | 24:50               | 48:00        | 23:10          | 26:25               | 36:00   | 9:35            | Yes         |
| **3**    | QAS-01 | Supplier quality and guest complaints   | 25:20               | 48:00        | 22:40          | 25:55               | 36:00   | 10:05           | Yes         |
| **3**    | FMW-01 | Facilities maintenance work orders      | 26:25               | 48:00        | 21:35          | 26:05               | 36:00   | 9:55            | Yes         |
| **3**    | BIW-01 | Data warehouse and sales reporting      | 42:55               | 48:00        | 5:05           | 30:15               | 36:00   | 5:45            | Yes         |
| **4**    | LRN-01 | Crew training (learning management)     | Not at DFW2         | 10 bus. days | See 8.2        | 171:30              | 336:00  | 164:30          | Yes         |
| **4**    | DEV-01 | Development and test                    | Not at DFW2         | 10 bus. days | See 8.2        | 174:10              | 336:00  | 161:50          | Yes         |
| **4**    | CAM-01 | Restaurant camera archive               | Not at DFW2         | 10 bus. days | See 8.2        | 181:45              | 336:00  | 154:15          | Yes         |
| **4**    | CRA-01 | Guest line call recording archive       | Not at DFW2         | 10 bus. days | See 8.2        | 172:05              | 336:00  | 163:55          | Yes         |

On 1 August the latest full month becomes July. Frank Wong's July report then replaces these figures.

#### 8 Exceptions

##### 8.1 Objectives this plan does not meet

[TABLE]

##### 8.2 Not assured: Tier 4 after loss of the building

The Tier 4 RTO is 10 business days. After a temporary outage these systems come back with SAT1. If the building is lost, they need added capacity, and none is arranged in the site sheet or supplier list. DFW2 cannot hold them: they need 976 GB of memory and 88.3 TB of disk, and DFW2 has 116 GB and 14.9 TB to spare. The restores alone take 60:55 and cannot start before the last Tier 3 restore ends at 41:25. No Tier 4 system has a runbook or an agreed bring-up time. The shortfall therefore cannot be given as a figure. Meanwhile crew training is signed off on paper, restaurant recorders keep 30 days of video, and project work stops. **Remedy:** a costed source of added capacity, and runbooks. **Owner:** Brian Ivanova. **Date:** 30 October 2026.

##### 8.3 Close to the limit, and what the MES-01 remedy will change

- ORD-01 meets its RTO by 10 minutes, on an order not yet exercised. POS-01 meets its RPO by 3 minutes.

- Once MES-01 is replicated there is no restore to wait for. It would be released at 7:20. Corporate Applications would then have 4:55 of Tier 2 work from 3:30, and EDI-01, last in rank, would finish at **8:25, 25 minutes late**. Before the license goes live, Brian Ivanova and Anita Ross must split that team's Tier 2 work between two crews and reissue the sequence.

#### 9 Recovery site capacity

Everything brought up at DFW2 fits with one of the six hosts out of service. Memory is the tight item.

|                            | **vCPU** | **Memory (GB)** | **Array (TB)** |
|----------------------------|----------|-----------------|----------------|
| **Foundation**             | 248      | 1,376           | 15.0           |
| **Tier 1**                 | 216      | 704             | 8.1            |
| **Tier 2**                 | 264      | 840             | 19.7           |
| **Tier 3**                 | 196      | 496             | 44.3           |
| **Total demand**           | 924      | 3,416           | 87.1           |
| **Limit, five hosts**      | 1,280    | 3,532           | 102.0          |
| **Left over**              | 356      | 116             | 14.9           |
| **Share of limit used**    | 72%      | 97%             | 85%            |
| **Tier 4, not brought up** | 272      | 976             | 88.3           |

- **Limits:** 5 hosts × 64 cores × 4 vCPU to a core. 5 × 768 GB less 8% for the hypervisor, with no overcommit. 120 TB array filled to 85%.

- **Do not add a machine at DFW2** without the Recovery Manager's agreement. Starting DEV-01 or any other Tier 4 system to help a team would break the memory limit.

- **Power:** cage load at full recovery is 71% of contract. The generator holds 48 hours of fuel.

- **Backups:** nightly backups of the recovered systems start on the first night, to the DFW2 repository (420 TB, 61% used). That puts live data and its only backup in one cage. When the last restore ends at 41:25, Frank Wong starts a third copy to the cloud object storage account. At 1.1 TB an hour, 87.1 TB takes about 79 hours.

#### 10 Security and control during recovery

##### 10.1 If compromise is suspected

**No replica is promoted and no backup is restored until Janet Howard has cleared that copy in writing.** The incident runs under IT-PLN-03. STO-01 and every restore wait for her clearance. The clock does not stop. Brian Ivanova records the wait as a hold and tells Deborah Reid the new expected times. STO-01 is critical: a wait of more than 10 minutes puts ORD-01 past its RTO.

##### 10.2 Access and custody

- **Break-glass credentials.** Envelope 2 of 2 is in the DFW2 cage safe, sealed. Two people open it and the opening is recorded. San Antonio is about 4 h 30 min away, so the two are Trinity Mills remote hands. They act on a call from Sven Foster or Janet Howard, who are on the cage access list. Both names and the time go in the log. Sven Foster changes the credentials within 24 hours of opening. Treat any envelope left at SAT1 as exposed.

- **Management access.** Hosts, array and vault sit in 10.64.4.0/24. Once SEC-01 is up at 2:05, they are reached only through the vault.

- **Remote access** uses multi-factor sign-in at all times, for staff and suppliers. No exception is made to save time.

- **Backup encryption.** Either key card opens the repository: card A with Janet Howard, card B in the cage safe. Record any use of card B and reseal it.

- **ERP standby license key** is in the vault and in the cage safe.

- **Cage access:** Brian Ivanova, Kai Garcia, Sven Foster, Frank Wong, Janet Howard. Photo ID and badge. Anyone else is escorted, after a call from one of the five.

##### 10.3 Card data

- PAY-01 runs only in 10.64.20.0/25, in its own firewall zone, with no route from user segments. Sven Foster confirms this to Janet Howard before PAY-01 is released at 2:55.

- Restaurants on store and forward take cards through the terminal only. Card numbers are never written down, sent by message or read out on the bridge.

##### 10.4 Logging and restricted data

- No business system starts at DFW2 until SEC-01 and SEC-02 are both running, planned for 2:25. Restores may run before that. If log collection stops later, stop starting new systems and tell Janet Howard.

- PYR-01, TLA-01 and FIL-01 hold personal or mixed restricted data. Check that access groups came across before release.

- Janet Howard arranges custody of equipment and media left at SAT1. Nothing leaves the site without her agreement.

#### 11 Release of systems

1.  The team lead finishes the runbook checks and tells the bridge the system is ready. Logs are arriving in SEC-02.

2.  The team lead tells the owner the age of the data: the last good copy, and what must be re-entered.

3.  The business owner makes the first check in Table 11.1 and says “accepted” or “not accepted” on the bridge.

4.  The Recovery Manager records the time and the owner's name in the Releases sheet. **That minute is the recovery time.**

5.  If the check fails, the system stays closed. The Recovery Manager decides whether the team fixes it or starts its next task. If an owner cannot be reached, Deborah Reid decides.

Table 11.1 Owner checks

| **ID**     | **Business owner**                | **First check on release**                                                       | **Release** |
|------------|-----------------------------------|----------------------------------------------------------------------------------|-------------|
| **INT-01** | Director, Enterprise Applications | Test message passes POS to WMS and is acknowledged                               | 2:45        |
| **PAY-01** | VP Treasury                       | One live authorization and void from restaurant 014, then settlement queue count | 2:55        |
| **POS-01** | SVP Restaurant Operations         | Poll restaurants 014, 088 and 152; totals agree with register Z reports          | 3:30        |
| **WMS-01** | VP Supply Chain                   | Release one wave and print labels on dock 6                                      | 3:30        |
| **ORD-01** | VP Digital                        | Place and cancel one app order at restaurant 014                                 | 3:50        |
| **SUP-01** | VP Supply Chain                   | Open order count by delivery route matches 15:00 cut-off report                  | 6:20        |
| **MES-01** | Plant Manager, Schertz Commissary | Open batches and last lot number agree with floor sheets                         | 9:15        |
| **ERP-01** | VP Controller                     | Trial balance total agrees with last nightly report                              | 5:30        |
| **TMS-01** | Director, Transportation          | Build route 12 and print manifest                                                | 6:55        |
| **FSM-01** | Director, Food Safety             | Live readings from Selma freezer 2 and 5 restaurants                             | 4:25        |
| **TLA-01** | VP Human Resources                | Punches collected from 3 restaurants and Selma DC                                | 5:15        |
| **GFT-01** | VP Marketing                      | Balance inquiry and \$1 redeem and reverse on test card                          | 5:55        |
| **EDI-01** | VP Supply Chain                   | Acknowledgment received from one supplier                                        | 7:25        |
| **PYR-01** | VP Human Resources                | Employee count and year-to-date gross agree with last register                   | 10:35       |
| **FIL-01** | Director, IT Infrastructure       | Open 1 file in each of Finance, Legal and HR shares                              | 20:10       |
| **DOC-01** | VP General Counsel                | Search and open one lease and one policy                                         | 23:05       |
| **RPT-01** | VP Controller                     | Prior month consolidated revenue agrees with issued statements                   | 24:50       |
| **QAS-01** | Director, Food Safety             | Open holds list agrees with last daily email                                     | 25:20       |
| **FMW-01** | Director, Facilities              | Create and close one work order                                                  | 26:25       |
| **BIW-01** | VP Finance Planning               | Prior day sales by region agree with POS enterprise                              | 42:55       |

#### 12 Communications

| **By**    | **Who**                                  | **How**                        | **Sent by**   | **What they need to know**                                            |
|-----------|------------------------------------------|--------------------------------|---------------|-----------------------------------------------------------------------|
| **0:30**  | Executive Risk Committee                 | Text group, then call          | Deborah Reid  | Declared. Expected order of recovery                                  |
| **0:30**  | Restaurant Support Desk, 187 restaurants | 210-555-0160, register message | Oscar Mendez  | Store and forward limits, app ordering off, expected times            |
| **0:30**  | Selma DC shift office                    | 210-555-0161                   | Anita Ross    | Finish the printed wave, then hold. WMS-01 expected 3:30              |
| **0:30**  | Schertz Commissary shift office          | 210-555-0162                   | Anita Ross    | Go to printed batch sheets and hand lot numbers. MES-01 expected 9:15 |
| **1:00**  | Business system owners                   | Text group, and email          | Brian Ivanova | When they are needed to check and accept (Table 11.1)                 |
| **1:00**  | Meridian Merchant Services               | 800-555-0154                   | Janet Howard  | Card traffic now comes from DFW2 addresses                            |
| **1:00**  | Corporate Communications                 | 210-555-0163                   | Deborah Reid  | Agreed holding statement. Nobody else speaks to the press             |
| **24:00** | Sabal Mutual Insurance                   | 800-555-0156                   | Deborah Reid  | Notice of loss, policy SM-449021                                      |

**Status** goes to the same list every 2 hours after the first notice until Tier 2 is released: 2:30, 4:30, 6:30 and 8:30, then on the MES-01 release at 9:15. After that it goes every 8 hours: 17:15, 25:15, 33:15 and 41:15, with a closing notice at 42:55. Each status gives systems released, the next release, and any change to expected times.

**Register message for restaurants:** “Central systems are down. Keep trading. Cards: card present only, up to \$75 a ticket; the terminal stores and sends later. App, web and kiosk orders are off. Gift cards: managers may honor up to \$25 and write it on the log. Log cooler temperatures on paper every 2 hours. Support Desk: 210-555-0160.” Oscar Mendez adds the clock times for cards (2:55 after declaration) and online orders (3:50).

#### 13 Return to SAT1

##### 13.1 Conditions

Deborah Reid approves the return when **all** of these are true: power, cooling and network stable for 72 hours; array healthy, and the copy from DFW2 complete and verified; backups running at SAT1; Janet Howard satisfied with controls; a permitted window on the business calendar.

##### 13.2 Time needed

|                                           | **Temporary outage, SAT1 array intact**                                                           | **Loss of the building or the array**                                                                                            |
|-------------------------------------------|---------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **What is copied back**                   | Changed data only, about 2.1 TB for each day at DFW2                                              | Everything brought up at DFW2, 87.1 TB                                                                                           |
| **Copy time at 2.7 TB an hour**           | About 47 minutes for each day away. One week: 5 h 27 min                                          | 32 h 16 min. About 33 h 20 min with the changes made while it runs                                                               |
| **Before the copy can start**             | Link and array up at SAT1                                                                         | A working data center with power, cooling, network, hosts and a healthy array. No estimate is possible until the damage is known |
| **Shortest wait after the site is sound** | 72 hours stable. The copy runs inside it                                                          | 72 hours stable. The copy and its checks run inside it                                                                           |
| **Then**                                  | The next permitted Tuesday: up to 7 days, or up to 14 if a Tuesday falls on days 1–4 of the month | The same                                                                                                                         |
| **Cutover, systems down**                 | 3 h 10 min (measured 16 May 2026)                                                                 | 3 h 10 min                                                                                                                       |
| **Tier 4**                                | Comes back with SAT1                                                                              | Restored from the weekly copy, 88.3 TB, about 61 hours, plus bring-up                                                            |

##### 13.3 Window


… (the rest is in the original file)

## DRP-SAT1\_v1.0\_Recovery\_Sequence.xlsx

[Open the file](output/DRP-SAT1_v1.0_Recovery_Sequence.xlsx) · Excel workbook, 290 KB

**Sheet: Sequence**

| SAT1 recovery sequence |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start a task when every predecessor is finished and the team is free. Record actual times and holds as they happen. Finish of a "Bring up and check" task for a business system is its release to users, after the owner's first check. |   |   |   |   |   |   |   |   |   | Declared (date and clock time) |   |   |   |   |   |
| Heavy outline on the ID = critical: every minute lost delays ORD-01, the last Tier 1 system, which has 10 minutes in hand. Shift changes at 11:00, 22:00 and 33:00. ID ending in R = restore from backup. |   |   |   |   |   |   |   |   |   |   | Found. | Tier 1 | Tier 2 | Tier 3 |   |
| No. | ID | Task | Team | Predecessors (all must be finished) | Team comes from | Min | Planned start | Planned finish | RTO | Margin to RTO | Clock start | Clock finish | ACTUAL start | ACTUAL finish | Hold (min) |
| 1 | CMD-00 | Mobilize teams, open bridge, confirm roll call | Recovery Manager | Declaration | - | 30 | 0:00:00 | 0:30:00 |   |   |   |   |   |   |   |
| 2 | IDN-01 | Bring up and check: Active Directory, DNS and DHCP | Systems | CMD-00 | - | 25 | 0:30:00 | 0:55:00 |   |   |   |   |   |   |   |
| 3 | STO-01 | Promote replica volumes at DFW2 | Storage &amp; Backup | CMD-00 | - | 35 | 0:30:00 | 1:05:00 |   |   |   |   |   |   |   |
| 4 | NET-01 | Cut over: WAN and SD-WAN hub, recovery site routing | Network &amp; Security | CMD-00 | - | 40 | 0:30:00 | 1:10:00 |   |   |   |   |   |   |   |
| 5 | VMW-01 | Bring up and check: Virtual server platform | Systems | STO-01; IDN-01 | IDN-01 | 40 | 1:05:00 | 1:45:00 |   |   |   |   |   |   |   |
| 6 | NET-02 | Cut over: Firewalls, internet edge and remote access | Network &amp; Security | NET-01 | NET-01 | 30 | 1:10:00 | 1:40:00 |   |   |   |   |   |   |   |
| 7 | SEC-01 | Bring up and check: Privileged access vault | Network &amp; Security | IDN-01; VMW-01 | NET-02 | 20 | 1:45:00 | 2:05:00 |   |   |   |   |   |   |   |
| 8 | IDN-02 | Bring up and check: Single sign-on and multi-factor | Systems | IDN-01; VMW-01;<br>NET-02 | VMW-01 | 30 | 1:45:00 | 2:15:00 |   |   |   |   |   |   |   |
| 9 | DBA-01 | Fail over: SQL Server cluster (shared) | Database | IDN-01; VMW-01 | - | 40 | 1:45:00 | 2:25:00 |   |   |   |   |   |   |   |
| 10 | MES-01R | Restore from backup: Commissary production and batch records | Storage &amp; Backup | VMW-01 | STO-01 | 390 | 1:45:00 | 8:15:00 |   |   |   |   |   |   |   |
| 11 | SEC-02 | Bring up and check: Security log collection | Network &amp; Security | VMW-01; NET-02 | SEC-01 | 20 | 2:05:00 | 2:25:00 |   |   |   |   |   |   |   |
| 12 | INT-01 | Bring up and check: Integration broker | Corporate Applications | DBA-01; SEC-01;<br>SEC-02 | - | 20 | 2:25:00 | 2:45:00 | 4:00:00 | 1:15 |   |   |   |   |   |
| 13 | PAY-01 | Bring up and check: Payment gateway and token vault | Restaurant Applications | NET-02; DBA-01;<br>SEC-01; SEC-02 | - | 30 | 2:25:00 | 2:55:00 | 4:00:00 | 1:05 |   |   |   |   |   |
| 14 | DBA-02 | Activate standby: Oracle database (ERP) | Database | VMW-01 | DBA-01 | 55 | 2:25:00 | 3:20:00 |   |   |   |   |   |   |   |
| 15 | WMS-01 | Bring up and check: Warehouse management, Selma DC | Corporate Applications | DBA-01; INT-01;<br>IDN-02; SEC-01;<br>SEC-02 | INT-01 | 45 | 2:45:00 | 3:30:00 | 4:00:00 | 0:30 |   |   |   |   |   |
| 16 | POS-01 | Bring up and check: Point of sale enterprise | Restaurant Applications | DBA-01; INT-01;<br>IDN-02; SEC-01;<br>SEC-02 | PAY-01 | 35 | 2:55:00 | 3:30:00 | 4:00:00 | 0:30 |   |   |   |   |   |
| 17 | ORD-01 | Bring up and check: Online and drive-thru order hub | Restaurant Applications | PAY-01; POS-01;<br>INT-01; SEC-01;<br>SEC-02 | POS-01 | 20 | 3:30:00 | 3:50:00 | 4:00:00 | 0:10 |   |   |   |   |   |
| 18 | ERP-01 | Bring up and check: ERP finance and purchasing | Corporate Applications | DBA-02; INT-01;<br>IDN-02; SEC-01;<br>SEC-02 | WMS-01 | 120 | 3:30:00 | 5:30:00 | 8:00:00 | 2:30 |   |   |   |   |   |
| 19 | FSM-01 | Bring up and check: Food safety and cold-chain monitoring | Restaurant Applications | DBA-01; INT-01;<br>SEC-01; SEC-02 | ORD-01 | 35 | 3:50:00 | 4:25:00 | 8:00:00 | 3:35 |   |   |   |   |   |
| 20 | TLA-01 | Bring up and check: Time, attendance and crew scheduling | Restaurant Applications | DBA-01; IDN-02;<br>SEC-01; SEC-02 | FSM-01 | 50 | 4:25:00 | 5:15:00 | 8:00:00 | 2:45 |   |   |   |   |   |
| 21 | GFT-01 | Bring up and check: Gift card and loyalty | Restaurant Applications | PAY-01; DBA-01;<br>SEC-01; SEC-02 | TLA-01 | 40 | 5:15:00 | 5:55:00 | 8:00:00 | 2:05 |   |   |   |   |   |
| 22 | SUP-01 | Bring up and check: Restaurant ordering and replenishment | Corporate Applications | ERP-01; WMS-01;<br>INT-01; SEC-01;<br>SEC-02 | ERP-01 | 50 | 5:30:00 | 6:20:00 | 8:00:00 | 1:40 |   |   |   |   |   |
| 23 | TMS-01 | Bring up and check: Delivery routing | Corporate Applications | WMS-01; SEC-01;<br>SEC-02 | SUP-01 | 35 | 6:20:00 | 6:55:00 | 8:00:00 | 1:05 |   |   |   |   |   |
| 24 | EDI-01 | Bring up and check: Supplier EDI gateway | Corporate Applications | ERP-01; INT-01;<br>SEC-01; SEC-02 | TMS-01 | 30 | 6:55:00 | 7:25:00 | 8:00:00 | 0:35 |   |   |   |   |   |
| 25 | MES-01 | Bring up and check: Commissary production and batch records | Corporate Applications | MES-01R; DBA-01;<br>INT-01; IDN-02;<br>SEC-01; SEC-02 | EDI-01 | 60 | 8:15:00 | 9:15:00 | 8:00:00 | SHORT 1:15 |   |   |   |   |   |
| 26 | PYR-01R | Restore from backup: Payroll | Storage &amp; Backup | VMW-01 | MES-01R | 80 | 8:15:00 | 9:35:00 |   |   |   |   |   |   |   |
| 27 | PYR-01 | Bring up and check: Payroll | Corporate Applications | PYR-01R; ERP-01;<br>TLA-01; SEC-01;<br>SEC-02 | MES-01 | 60 | 9:35:00 | 10:35:00 | 2 days, 0:00:00 | 37:25 |   |   |   |   |   |
| 28 | FIL-01R | Restore from backup: File services | Storage &amp; Backup | VMW-01 | PYR-01R | 590 | 9:35:00 | 19:25:00 |   |   |   |   |   |   |   |
| 29 | FIL-01 | Bring up and check: File services | Systems | FIL-01R; IDN-01;<br>SEC-01; SEC-02 | IDN-02 | 45 | 19:25:00 | 20:10:00 | 2 days, 0:00:00 | 27:50 |   |   |   |   |   |
| 30 | DOC-01R | Restore from backup: Intranet and document management | Storage &amp; Backup | VMW-01 | FIL-01R | 175 | 19:25:00 | 22:20:00 |   |   |   |   |   |   |   |
| 31 | DOC-01 | Bring up and check: Intranet and document management | Systems | DOC-01R; IDN-02;<br>DBA-01; SEC-01;<br>SEC-02 | FIL-01 | 45 | 22:20:00 | 23:05:00 | 2 days, 0:00:00 | 24:55 |   |   |   |   |   |
| 32 | RPT-01R | Restore from backup: Financial consolidation and reporting | Storage &amp; Backup | VMW-01 | DOC-01R | 90 | 22:20:00 | 23:50:00 |   |   |   |   |   |   |   |
| 33 | QAS-01R | Restore from backup: Supplier quality and guest complaints | Storage &amp; Backup | VMW-01 | RPT-01R | 55 | 23:50:00 | 1 day, 0:45:00 |   |   |   |   |   |   |   |
| 34 | RPT-01 | Bring up and check: Financial consolidation and reporting | Corporate Applications | RPT-01R; ERP-01;<br>SEC-01; SEC-02 | PYR-01 | 60 | 23:50:00 | 1 day, 0:50:00 | 2 days, 0:00:00 | 23:10 |   |   |   |   |   |
| 35 | FMW-01R | Restore from backup: Facilities maintenance work orders | Storage &amp; Backup | VMW-01 | QAS-01R | 70 | 1 day, 0:45:00 | 1 day, 1:55:00 |   |   |   |   |   |   |   |
| 36 | QAS-01 | Bring up and check: Supplier quality and guest complaints | Corporate Applications | QAS-01R; DBA-01;<br>IDN-02; SEC-01;<br>SEC-02 | RPT-01 | 30 | 1 day, 0:50:00 | 1 day, 1:20:00 | 2 days, 0:00:00 | 22:40 |   |   |   |   |   |
| 37 | FMW-01 | Bring up and check: Facilities maintenance work orders | Restaurant Applications | FMW-01R; DBA-01;<br>IDN-02; SEC-01;<br>SEC-02 | GFT-01 | 30 | 1 day, 1:55:00 | 1 day, 2:25:00 | 2 days, 0:00:00 | 21:35 |   |   |   |   |   |
| 38 | BIW-01R | Restore from backup: Data warehouse and sales reporting | Storage &amp; Backup | VMW-01 | FMW-01R | 930 | 1 day, 1:55:00 | 1 day, 17:25:00 |   |   |   |   |   |   |   |
| 39 | BIW-01 | Bring up and check: Data warehouse and sales reporting | Database | BIW-01R; ERP-01;<br>POS-01; DBA-01;<br>SEC-01; SEC-02 | DBA-02 | 90 | 1 day, 17:25:00 | 1 day, 18:55:00 | 2 days, 0:00:00 | 5:05 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Team chart**

- Who is working on what, and when

**Sheet: By team**

| Task list by team |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Work down your own list, one task at a time. Wait for the tasks in the fifth column. Times are read from the Sequence sheet. |   |   |   |   |   |   |   |   |   |   |
| No. | ID | Task | Runbook | Wait for | Minutes | Planned start | Planned finish | Clock start | Clock finish | Done (initials) |
| Recovery Manager: Brian Ivanova 210-555-0103. Alternate Kai Garcia 210-555-0104 |   |   |   |   |   |   |   |   |   |   |
| 1 | CMD-00 | Mobilize teams, open bridge, confirm roll call | DRP-SAT1 s. 3 | Declaration | 30 | 0:00:00 | 0:30:00 |   |   |   |
| Network &amp; Security: Sven Foster 210-555-0105. Alternate on-call network engineer 210-555-0121 |   |   |   |   |   |   |   |   |   |   |
| 4 | NET-01 | Cut over: WAN and SD-WAN hub, recovery site routing | RB-NET-01 r1 | CMD-00 | 40 | 0:30:00 | 1:10:00 |   |   |   |
| 6 | NET-02 | Cut over: Firewalls, internet edge and remote access | RB-NET-02 r3 | NET-01 | 30 | 1:10:00 | 1:40:00 |   |   |   |
| 7 | SEC-01 | Bring up and check: Privileged access vault | RB-SEC-01 r3 | IDN-01; VMW-01 | 20 | 1:45:00 | 2:05:00 |   |   |   |
| 11 | SEC-02 | Bring up and check: Security log collection | RB-SEC-02 r5 | VMW-01; NET-02 | 20 | 2:05:00 | 2:25:00 |   |   |   |
| Storage &amp; Backup: Frank Wong 210-555-0106. Alternate on-call storage engineer 210-555-0122 |   |   |   |   |   |   |   |   |   |   |
| 3 | STO-01 | Promote replica volumes at DFW2 | RB-STO-01 r5 | CMD-00 | 35 | 0:30:00 | 1:05:00 |   |   |   |
| 10 | MES-01R | Restore from backup: Commissary production and batch records | RB-MES-01 r5 | VMW-01 | 390 | 1:45:00 | 8:15:00 |   |   |   |
| 26 | PYR-01R | Restore from backup: Payroll | RB-PYR-01 r2 | VMW-01 | 80 | 8:15:00 | 9:35:00 |   |   |   |
| 28 | FIL-01R | Restore from backup: File services | RB-FIL-01 r4 | VMW-01 | 590 | 9:35:00 | 19:25:00 |   |   |   |
| 30 | DOC-01R | Restore from backup: Intranet and document management | RB-DOC-01 r1 | VMW-01 | 175 | 19:25:00 | 22:20:00 |   |   |   |
| 32 | RPT-01R | Restore from backup: Financial consolidation and reporting | RB-RPT-01 r3 | VMW-01 | 90 | 22:20:00 | 23:50:00 |   |   |   |
| 33 | QAS-01R | Restore from backup: Supplier quality and guest complaints | RB-QAS-01 r5 | VMW-01 | 55 | 23:50:00 | 1 day, 0:45:00 |   |   |   |
| 35 | FMW-01R | Restore from backup: Facilities maintenance work orders | RB-FMW-01 r2 | VMW-01 | 70 | 1 day, 0:45:00 | 1 day, 1:55:00 |   |   |   |
| 38 | BIW-01R | Restore from backup: Data warehouse and sales reporting | RB-BIW-01 r4 | VMW-01 | 930 | 1 day, 1:55:00 | 1 day, 17:25:00 |   |   |   |
| Systems: Kai Garcia 210-555-0104. Alternate on-call systems engineer 210-555-0123 |   |   |   |   |   |   |   |   |   |   |
| 2 | IDN-01 | Bring up and check: Active Directory, DNS and DHCP | RB-IDN-01 r2 | CMD-00 | 25 | 0:30:00 | 0:55:00 |   |   |   |
| 5 | VMW-01 | Bring up and check: Virtual server platform | RB-VMW-01 r4 | STO-01; IDN-01 | 40 | 1:05:00 | 1:45:00 |   |   |   |
| 8 | IDN-02 | Bring up and check: Single sign-on and multi-factor | RB-IDN-02 r1 | IDN-01; VMW-01; NET-02 | 30 | 1:45:00 | 2:15:00 |   |   |   |
| 29 | FIL-01 | Bring up and check: File services | RB-FIL-01 r4 | FIL-01R; IDN-01; SEC-01;<br>SEC-02 | 45 | 19:25:00 | 20:10:00 |   |   |   |
| 31 | DOC-01 | Bring up and check: Intranet and document management | RB-DOC-01 r1 | DOC-01R; IDN-02; DBA-01;<br>SEC-01; SEC-02 | 45 | 22:20:00 | 23:05:00 |   |   |   |
| Database: Gloria Bishop 210-555-0107. Alternate on-call database administrator 210-555-0124 |   |   |   |   |   |   |   |   |   |   |
| 9 | DBA-01 | Fail over: SQL Server cluster (shared) | RB-DBA-01 r2 | IDN-01; VMW-01 | 40 | 1:45:00 | 2:25:00 |   |   |   |
| 14 | DBA-02 | Activate standby: Oracle database (ERP) | RB-DBA-02 r4 | VMW-01 | 55 | 2:25:00 | 3:20:00 |   |   |   |
| 39 | BIW-01 | Bring up and check: Data warehouse and sales reporting | RB-BIW-01 r4 | BIW-01R; ERP-01; POS-01;<br>DBA-01; SEC-01; SEC-02 | 90 | 1 day, 17:25:00 | 1 day, 18:55:00 |   |   |   |
| Corporate Applications: Anita Ross 210-555-0108. Alternate on-call corporate applications analyst 210-555-0125 |   |   |   |   |   |   |   |   |   |   |
| 12 | INT-01 | Bring up and check: Integration broker | RB-INT-01 r1 | DBA-01; SEC-01; SEC-02 | 20 | 2:25:00 | 2:45:00 |   |   |   |
| 15 | WMS-01 | Bring up and check: Warehouse management, Selma DC | RB-WMS-01 r4 | DBA-01; INT-01; IDN-02;<br>SEC-01; SEC-02 | 45 | 2:45:00 | 3:30:00 |   |   |   |
| 18 | ERP-01 | Bring up and check: ERP finance and purchasing | RB-ERP-01 r1 | DBA-02; INT-01; IDN-02;<br>SEC-01; SEC-02 | 120 | 3:30:00 | 5:30:00 |   |   |   |
| 22 | SUP-01 | Bring up and check: Restaurant ordering and replenishment | RB-SUP-01 r3 | ERP-01; WMS-01; INT-01;<br>SEC-01; SEC-02 | 50 | 5:30:00 | 6:20:00 |   |   |   |
| 23 | TMS-01 | Bring up and check: Delivery routing | RB-TMS-01 r2 | WMS-01; SEC-01; SEC-02 | 35 | 6:20:00 | 6:55:00 |   |   |   |
| 24 | EDI-01 | Bring up and check: Supplier EDI gateway | RB-EDI-01 r5 | ERP-01; INT-01; SEC-01;<br>SEC-02 | 30 | 6:55:00 | 7:25:00 |   |   |   |
| 25 | MES-01 | Bring up and check: Commissary production and batch records | RB-MES-01 r5 | MES-01R; DBA-01; INT-01;<br>IDN-02; SEC-01; SEC-02 | 60 | 8:15:00 | 9:15:00 |   |   |   |
| 27 | PYR-01 | Bring up and check: Payroll | RB-PYR-01 r2 | PYR-01R; ERP-01; TLA-01;<br>SEC-01; SEC-02 | 60 | 9:35:00 | 10:35:00 |   |   |   |
| 34 | RPT-01 | Bring up and check: Financial consolidation and reporting | RB-RPT-01 r3 | RPT-01R; ERP-01; SEC-01;<br>SEC-02 | 60 | 23:50:00 | 1 day, 0:50:00 |   |   |   |
| 36 | QAS-01 | Bring up and check: Supplier quality and guest complaints | RB-QAS-01 r5 | QAS-01R; DBA-01; IDN-02;<br>SEC-01; SEC-02 | 30 | 1 day, 0:50:00 | 1 day, 1:20:00 |   |   |   |
| Restaurant Applications: Oscar Mendez 210-555-0109. Alternate on-call restaurant applications analyst 210-555-0126 |   |   |   |   |   |   |   |   |   |   |
| 13 | PAY-01 | Bring up and check: Payment gateway and token vault | RB-PAY-01 r3 | NET-02; DBA-01; SEC-01;<br>SEC-02 | 30 | 2:25:00 | 2:55:00 |   |   |   |
| 16 | POS-01 | Bring up and check: Point of sale enterprise | RB-POS-01 r5 | DBA-01; INT-01; IDN-02;<br>SEC-01; SEC-02 | 35 | 2:55:00 | 3:30:00 |   |   |   |
| 17 | ORD-01 | Bring up and check: Online and drive-thru order hub | RB-ORD-01 r2 | PAY-01; POS-01; INT-01;<br>SEC-01; SEC-02 | 20 | 3:30:00 | 3:50:00 |   |   |   |
| 19 | FSM-01 | Bring up and check: Food safety and cold-chain monitoring | RB-FSM-01 r4 | DBA-01; INT-01; SEC-01;<br>SEC-02 | 35 | 3:50:00 | 4:25:00 |   |   |   |
| 20 | TLA-01 | Bring up and check: Time, attendance and crew scheduling | RB-TLA-01 r1 | DBA-01; IDN-02; SEC-01;<br>SEC-02 | 50 | 4:25:00 | 5:15:00 |   |   |   |
| 21 | GFT-01 | Bring up and check: Gift card and loyalty | RB-GFT-01 r3 | PAY-01; DBA-01; SEC-01;<br>SEC-02 | 40 | 5:15:00 | 5:55:00 |   |   |   |
| 37 | FMW-01 | Bring up and check: Facilities maintenance work orders | RB-FMW-01 r2 | FMW-01R; DBA-01; IDN-02;<br>SEC-01; SEC-02 | 30 | 1 day, 1:55:00 | 1 day, 2:25:00 |   |   |   |

**Sheet: Releases**

| Release and acceptance record |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A system is released when its business owner has made the first check and accepted it on the bridge, 210-555-0140. The Recovery Manager records the time and the name. Order is tier, then rank. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tier | Rank | ID | System | Business owner | Owner's first check | Planned release | RTO | Margin to RTO | Clock release | ACTUAL release | RTO met? | Accepted by (name) |
| 1 | 1 | INT-01 | Integration broker | Director, Enterprise Applications | Test message passes POS to WMS and is acknowledged | 2:45:00 | 4:00:00 | 1:15 |   |   |   |   |
| 1 | 2 | PAY-01 | Payment gateway and token vault | VP Treasury | One live authorization and void from restaurant 014, then settlement queue count | 2:55:00 | 4:00:00 | 1:05 |   |   |   |   |
| 1 | 3 | POS-01 | Point of sale enterprise | SVP Restaurant Operations | Poll restaurants 014, 088 and 152; totals agree with register Z reports | 3:30:00 | 4:00:00 | 0:30 |   |   |   |   |
| 1 | 4 | WMS-01 | Warehouse management, Selma DC | VP Supply Chain | Release one wave and print labels on dock 6 | 3:30:00 | 4:00:00 | 0:30 |   |   |   |   |
| 1 | 5 | ORD-01 | Online and drive-thru order hub | VP Digital | Place and cancel one app order at restaurant 014 | 3:50:00 | 4:00:00 | 0:10 |   |   |   |   |
| 2 | 1 | SUP-01 | Restaurant ordering and replenishment | VP Supply Chain | Open order count by delivery route matches 15:00 cut-off report | 6:20:00 | 8:00:00 | 1:40 |   |   |   |   |
| 2 | 2 | MES-01 | Commissary production and batch records | Plant Manager, Schertz Commissary | Open batches and last lot number agree with floor sheets | 9:15:00 | 8:00:00 | SHORT 1:15 |   |   |   |   |
| 2 | 3 | ERP-01 | ERP finance and purchasing | VP Controller | Trial balance total agrees with last nightly report | 5:30:00 | 8:00:00 | 2:30 |   |   |   |   |
| 2 | 4 | TMS-01 | Delivery routing | Director, Transportation | Build route 12 and print manifest | 6:55:00 | 8:00:00 | 1:05 |   |   |   |   |
| 2 | 5 | FSM-01 | Food safety and cold-chain monitoring | Director, Food Safety | Live readings from Selma freezer 2 and 5 restaurants | 4:25:00 | 8:00:00 | 3:35 |   |   |   |   |
| 2 | 6 | TLA-01 | Time, attendance and crew scheduling | VP Human Resources | Punches collected from 3 restaurants and Selma DC | 5:15:00 | 8:00:00 | 2:45 |   |   |   |   |
| 2 | 7 | GFT-01 | Gift card and loyalty | VP Marketing | Balance inquiry and \$1 redeem and reverse on test card | 5:55:00 | 8:00:00 | 2:05 |   |   |   |   |
| 2 | 8 | EDI-01 | Supplier EDI gateway | VP Supply Chain | Acknowledgment received from one supplier | 7:25:00 | 8:00:00 | 0:35 |   |   |   |   |
| 3 | 1 | PYR-01 | Payroll | VP Human Resources | Employee count and year-to-date gross agree with last register | 10:35:00 | 2 days, 0:00:00 | 37:25 |   |   |   |   |
| 3 | 2 | FIL-01 | File services | Director, IT Infrastructure | Open 1 file in each of Finance, Legal and HR shares | 20:10:00 | 2 days, 0:00:00 | 27:50 |   |   |   |   |
| 3 | 3 | DOC-01 | Intranet and document management | VP General Counsel | Search and open one lease and one policy | 23:05:00 | 2 days, 0:00:00 | 24:55 |   |   |   |   |
| 3 | 4 | RPT-01 | Financial consolidation and reporting | VP Controller | Prior month consolidated revenue agrees with issued statements | 1 day, 0:50:00 | 2 days, 0:00:00 | 23:10 |   |   |   |   |
| 3 | 5 | QAS-01 | Supplier quality and guest complaints | Director, Food Safety | Open holds list agrees with last daily email | 1 day, 1:20:00 | 2 days, 0:00:00 | 22:40 |   |   |   |   |
| 3 | 6 | FMW-01 | Facilities maintenance work orders | Director, Facilities | Create and close one work order | 1 day, 2:25:00 | 2 days, 0:00:00 | 21:35 |   |   |   |   |
| 3 | 7 | BIW-01 | Data warehouse and sales reporting | VP Finance Planning | Prior day sales by region agree with POS enterprise | 1 day, 18:55:00 | 2 days, 0:00:00 | 5:05 |   |   |   |   |

**Sheet: Basis**

| Basis of task times |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IT-STD-07.4, 4.1: working time from the latest exercise, holds taken out, rounded up to the next 5 minutes. Agreed planning times, rounded the same way, where a system was not exercised. The Minutes column on the Sequence sheet reads from here. |   |   |   |   |   |   |   |
| Exercised 16 May 2026 (exercise 2026-1) |   |   |   |   |   |   |   |
| ID | Task | Team | Start (clock) | Finish (clock) | Hold (min) | Working (min) | Planned (min) |
| CMD-00 | Mobilize teams, open bridge, confirm roll call | Recovery Manager | 2026-05-16 06:00 | 2026-05-16 06:27 | 0 | 27 | 30 |
| IDN-01 | Bring up and check: Active Directory, DNS and DHCP | Systems | 2026-05-16 06:27 | 2026-05-16 06:51 | 0 | 24 | 25 |
| STO-01 | Promote replica volumes at DFW2 | Storage &amp; Backup | 2026-05-16 06:28 | 2026-05-16 07:01 | 0 | 33 | 35 |
| NET-01 | Cut over: WAN and SD-WAN hub, recovery site routing | Network &amp; Security | 2026-05-16 06:30 | 2026-05-16 07:08 | 0 | 38 | 40 |
| VMW-01 | Bring up and check: Virtual server platform | Systems | 2026-05-16 07:04 | 2026-05-16 07:42 | 0 | 38 | 40 |
| NET-02 | Cut over: Firewalls, internet edge and remote access | Network &amp; Security | 2026-05-16 07:10 | 2026-05-16 08:14 | 35 | 29 | 30 |
| DBA-02 | Activate standby: Oracle database (ERP) | Database | 2026-05-16 07:44 | 2026-05-16 08:37 | 0 | 53 | 55 |
| MES-01R | Restore from backup: Commissary production and batch records | Storage &amp; Backup | 2026-05-16 07:44 | 2026-05-16 14:12 | 0 | 388 | 390 |
| SEC-01 | Bring up and check: Privileged access vault | Network &amp; Security | 2026-05-16 08:15 | 2026-05-16 08:56 | 22 | 19 | 20 |
| IDN-02 | Bring up and check: Single sign-on and multi-factor | Systems | 2026-05-16 08:16 | 2026-05-16 08:44 | 0 | 28 | 30 |
| DBA-01 | Fail over: SQL Server cluster (shared) | Database | 2026-05-16 08:40 | 2026-05-16 09:17 | 0 | 37 | 40 |
| SEC-02 | Bring up and check: Security log collection | Network &amp; Security | 2026-05-16 08:56 | 2026-05-16 09:14 | 0 | 18 | 20 |
| PAY-01 | Bring up and check: Payment gateway and token vault | Restaurant Applications | 2026-05-16 09:17 | 2026-05-16 09:45 | 0 | 28 | 30 |
| INT-01 | Bring up and check: Integration broker | Corporate Applications | 2026-05-16 09:18 | 2026-05-16 09:35 | 0 | 17 | 20 |
| WMS-01 | Bring up and check: Warehouse management, Selma DC | Corporate Applications | 2026-05-16 09:36 | 2026-05-16 10:34 | 15 | 43 | 45 |
| POS-01 | Bring up and check: Point of sale enterprise | Restaurant Applications | 2026-05-16 09:48 | 2026-05-16 10:22 | 0 | 34 | 35 |
| ORD-01 | Bring up and check: Online and drive-thru order hub | Restaurant Applications | 2026-05-16 10:24 | 2026-05-16 10:42 | 0 | 18 | 20 |
| ERP-01 | Bring up and check: ERP finance and purchasing | Corporate Applications | 2026-05-16 10:34 | 2026-05-16 12:43 | 12 | 117 | 120 |
| GFT-01 | Bring up and check: Gift card and loyalty | Restaurant Applications | 2026-05-16 10:43 | 2026-05-16 11:19 | 0 | 36 | 40 |
| FSM-01 | Bring up and check: Food safety and cold-chain monitoring | Restaurant Applications | 2026-05-16 11:22 | 2026-05-16 11:54 | 0 | 32 | 35 |
| TLA-01 | Bring up and check: Time, attendance and crew scheduling | Restaurant Applications | 2026-05-16 11:56 | 2026-05-16 12:44 | 0 | 48 | 50 |
| EDI-01 | Bring up and check: Supplier EDI gateway | Corporate Applications | 2026-05-16 12:43 | 2026-05-16 13:09 | 0 | 26 | 30 |
| SUP-01 | Bring up and check: Restaurant ordering and replenishment | Corporate Applications | 2026-05-16 13:12 | 2026-05-16 13:59 | 0 | 47 | 50 |
| TMS-01 | Bring up and check: Delivery routing | Corporate Applications | 2026-05-16 13:59 | 2026-05-16 14:32 | 0 | 33 | 35 |
| MES-01 | Bring up and check: Commissary production and batch records | Corporate Applications | 2026-05-16 14:33 | 2026-05-16 15:30 | 0 | 57 | 60 |
| Not exercised: planning times agreed with team leads, 28 May 2026 |   |   |   |   |   |   |   |
|   | Restore rate (TB an hour) | 1.5 |   |   |   |   |   |
|   | Mount and checks (minutes) | 30 |   |   |   |   |   |
| ID | Task | Team | To restore (TB) | Agreed bring-up (min) |   | Working (min) | Planned (min) |
| PYR-01R | Restore from backup: Payroll | Storage &amp; Backup | 1.2 |   |   | 78 | 80 |
| PYR-01 | Bring up and check: Payroll | Corporate Applications |   | 60 |   | 60 | 60 |
| FIL-01R | Restore from backup: File services | Storage &amp; Backup | 14 |   |   | 590 | 590 |
| FIL-01 | Bring up and check: File services | Systems |   | 45 |   | 45 | 45 |
| DOC-01R | Restore from backup: Intranet and document management | Storage &amp; Backup | 3.6 |   |   | 174 | 175 |
| DOC-01 | Bring up and check: Intranet and document management | Systems |   | 45 |   | 45 | 45 |
| RPT-01R | Restore from backup: Financial consolidation and reporting | Storage &amp; Backup | 1.5 |   |   | 90 | 90 |
| RPT-01 | Bring up and check: Financial consolidation and reporting | Corporate Applications |   | 60 |   | 60 | 60 |
| QAS-01R | Restore from backup: Supplier quality and guest complaints | Storage &amp; Backup | 0.6 |   |   | 54 | 55 |
| QAS-01 | Bring up and check: Supplier quality and guest complaints | Corporate Applications |   | 30 |   | 30 | 30 |
| FMW-01R | Restore from backup: Facilities maintenance work orders | Storage &amp; Backup | 0.9 |   |   | 66 | 70 |
| FMW-01 | Bring up and check: Facilities maintenance work orders | Restaurant Applications |   | 30 |   | 30 | 30 |
| BIW-01R | Restore from backup: Data warehouse and sales reporting | Storage &amp; Backup | 22.5 |   |   | 930 | 930 |
| BIW-01 | Bring up and check: Data warehouse and sales reporting | Database |   | 90 |   | 90 | 90 |
