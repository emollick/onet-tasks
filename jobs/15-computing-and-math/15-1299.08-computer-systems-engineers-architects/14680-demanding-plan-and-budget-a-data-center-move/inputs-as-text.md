# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2021\_suite\_move\_writeup.docx

[Open the file](inputs/2021_suite_move_writeup.docx) · Word document, 38 KB

Written up by Anthony Gordon, September 14, 2021, from the ticket history and the bridge notes. For whoever does the next one.

#### Short version

Franklinton needed Suite 110 back, so in August 2021 we moved everything across the hall to Suite 240. We got there, but on the second try. The first attempt (started 8:40 a.m. Sunday, August 15) was backed out at hour 17 when the ILS index rebuild was still running and nobody could say when it would finish. The second attempt (August 29) worked.

Same building and same provider, so our address block and the internet handoff came with us. As far as anyone outside could tell nothing had moved, and no member or partner had to do anything.

#### Cutover hours, plan and actual

| **Step**                                  | **Planned** | **Actual (2nd attempt)** | **Comment**                                                   |
|-------------------------------------------|-------------|--------------------------|---------------------------------------------------------------|
| Stop services, last sync, checks          | 1.0         | 2.0                      | Waited on two SIP2 sessions that would not close              |
| Bring up ILS database, consistency check  | 1.5         | 2.5                      |                                                               |
| Full index rebuild                        | 4.0         | 10.5                     | 2.10 million bib and item records. Cannot be split or skipped |
| Circulation, self-check and partner tests | 2.0         | 4.0                      | Found the holds printer mapping problem here                  |
| Total with everything going right         | 8.5         | 19.0                     |                                                               |

Backing out on the first attempt took 5 hours from the decision to members being back on the old system. We had not planned for that at all, and it was 6:40 a.m. on Monday when the old system came up.

#### Getting the data across

The two suites had a 1 Gbps link between them. We planned on 1 Gbps. Sustained over the whole copy we saw about 580 Mbps, because of small files, snapshot pauses and the old array. 31 TB took just under five days. The plan said three.

#### Effort

|                   | **Estimated hours** | **Actual hours** |
|-------------------|---------------------|------------------|
| Systems           | 96                  | 148              |
| Network           | 38                  | 51               |
| ILS / application | 46                  | 71               |
| Project lead      | 30                  | 35               |
| Total             | 210                 | 305              |

#### If I did it again

- Rehearse the index rebuild on the real hardware with the real data, and time it.

- Book the second weekend before starting the first.

- Write down the time at which we turn back, and who says so.

- We upgraded the reports server and moved it on the same night. When it broke we did not know which change did it. One thing at a time.

- I was also on call that week. Do not do that.

- We were 11% over on money, nearly all of it extra vendor hours.

## Alum\_Creek\_DC\_service\_order\_Q-26-0318.pdf

[Open the file](inputs/Alum_Creek_DC_service_order_Q-26-0318.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Alum Creek Data Center LLC  |  Service Order Q-26-0318
Page 1
Alum Creek Data Center
Alum Creek Data Center LLC, 2950 Refugee Road, Columbus, OH 43232  |  sales@alumcreekdc.com
Service Order Q-26-0318
Prepared for
Order details
Scioto Trail Library Cooperative
1180 Chambers Road, Columbus, OH 43212
Attn: Diane Howard
Issued March 5, 2026. Pricing held for signature through April
30, 2026.
Initial Term: 36 months from the Service Commencement
Date.
Location: Hall 2, Cage 2-14
Line
Service
Monthly
One-time
1
Private cage with three 48U cabinets, A+B 208V/30A, metered, up to 12 kW
total
$5,150.00
$4,200.00
2
Blended internet (four upstream carriers, BGP), 500 Mbps committed on a 1
Gbps port, burst to port speed at no charge for the first 90 days, with a /27
IPv4 block
$950.00
$700.00
3
Cage security and badge set-up, up to 10 people
included
$500.00
Total
$6,100.00
$5,400.00
Terms that apply to this Order
1. Delivery. The cage is built to order. It is handed over 35 to 45 calendar days after the Order is signed by both parties.
Customer may place equipment in the cage from hand-over once it has accepted the space.
2. Service Commencement Date. The earlier of (a) the date Customer signs the acceptance form and (b) the 60th
calendar day after the Order is signed. Monthly charges start on the Service Commencement Date for all lines and are
pro-rated by day in the first month.
3. Price changes. Monthly charges rise 3% on each anniversary of the Service Commencement Date.
4. Invoicing. One-time charges are invoiced at signature. Monthly charges are invoiced in advance. All invoices are net
30.
5. Early termination. If Customer ends the Order before the end of the Initial Term, the remaining monthly charges are
due in full.
6. Addresses. The /27 is assigned and confirmed by email within five business days of signature and stays with Customer
for as long as line 2 is in service. Reverse DNS is set by request to the operations desk.
7. Other carriers. The building is carrier-neutral. If Customer orders a circuit from another carrier, Alum Creek issues the
Letter of Authorization and Connecting Facility Assignment (LOA-CFA) within ten business days after the Order is signed.
A fiber cross-connect is $180.00 per month.
8. Access and help. Access is 24 x 7 for badged staff. Remote hands are $140.00 per hour, one-hour minimum. The dock
takes freight on business days, 7:00 a.m. to 4:00 p.m.; lift-gate trucks only. Freight arriving before acceptance is refused.
9. Maintenance. Planned utility and generator work is announced 30 days ahead. Dates already set for Hall 2 in 2026:
May 12, October 13. Both are A-side only.

--- page 2 of 2 ---
Alum Creek Data Center LLC  |  Service Order Q-26-0318
Page 2
For Scioto Trail Library Cooperative
For Alum Creek Data Center LLC
Signature: ______________________
Name, title, date: __________________
Signature: ______________________
Name, title, date: __________________
```

## Franklinton\_Telehouse\_closing\_letter\_and\_agreement.pdf

[Open the file](inputs/Franklinton_Telehouse_closing_letter_and_agreement.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Franklinton Telehouse LLC  |  FT-2019-0447
Page 1
Franklinton Telehouse LLC
577 West Rich Street, Columbus, OH 43215  |  contracts@franklintontelehouse.com
February 23, 2026
Diane Howard, Executive Director
Scioto Trail Library Cooperative
1180 Chambers Road, Columbus, OH 43212
Re: Colocation Services Agreement FT-2019-0447, Suite 240, Cabinets B07 to B09. Closing of facility
Dear Ms. Howard:
The owner of 577 West Rich Street has accepted an offer to redevelop the property. We will not be renewing
any customer agreements, and Suite 240 will be taken out of service at the end of your current term. Under
Section 3.2 this letter is notice that Agreement FT-2019-0447 ends at 11:59 p.m. on Wednesday, September
30, 2026.
Power, cooling and network service will continue at the contracted level until then. Because several customers
have asked, we are able to offer one extension, for the calendar month of October 2026 only, on these terms:
1
The extension must be elected in writing by Friday, July 31, 2026. We cannot accept later requests, as the
demolition contractor needs a final tenant list.
2
The charge is 175% of the monthly recurring charge in Schedule 1, invoiced on election and not
refundable, whether or not the space is used.
3
No part-month or second extension is available. Building power is disconnected on November 2, 2026.
Please schedule equipment removal early. September will be busy at the dock, and Section 9 of the Agreement
still applies. I have attached the sections most customers are asking about.
We have enjoyed having the Cooperative here since 2019 and are sorry to see the building go.
Sincerely,
Customer Contracts
Franklinton Telehouse LLC

--- page 2 of 2 ---
Franklinton Telehouse LLC  |  FT-2019-0447
Page 2
Colocation Services Agreement FT-2019-0447 (extract)
As amended by Amendment 1 (August 2021, relocation from Suite 110 to Suite 240) and Amendment 2
(October 2023, renewal through September 30, 2026).
3.2 Expiry and non-renewal. Either party may decline to renew by written notice at least 180 days before the
end of the then-current Term. No holdover tenancy is created by Customer Equipment remaining in the Space.
5.1 Access. Customer’s listed personnel have access to the Space 24 hours a day, 7 days a week. Visitors must
be escorted by listed personnel.
5.4 Power density. Customer’s draw may not exceed 80% of rated circuit capacity. At the last reading
(January 2026) the cabinets drew 71%, 74% and 78%.
6.3 Network service. Provider supplies a single blended internet handoff at the committed rate in Schedule 1.
Burst above the committed rate is not available on this service class.
6.5 Addresses. Internet protocol addresses are allocated from Provider’s registered space for use with the
Services during the Term and revert to Provider when the Services end.
7.2 Charges. Monthly recurring charges are invoiced in advance on the first of the month, net 30.
9.1 Removal of equipment. Equipment may be removed on business days between 8:00 a.m. and 5:00 p.m.
through the Rich Street dock, on at least ten (10) business days’ written notice and once all invoices then due
are paid.
9.2 Condition of Space. By the end of the Term Customer will remove all Customer Equipment, cabling
installed by Customer, and packing material, and leave the Space broom-clean. Provider will countersign a
hand-back form.
9.3 Equipment left behind. Equipment remaining after the end of the Term is deemed abandoned. Provider
may dispose of it as it sees fit and charge Customer a removal fee of $5,000 per cabinet.
Schedule 1: Charges in effect (from October 1, 2023)
Item
Qty
Monthly
Full cabinet, 208V/30A A+B feeds
3
$5,085.00
Blended internet, 500 Mbps committed, with /26 address block (203.0.113.0/26)
1
$1,150.00
Remote hands retainer, 2 hours
1
$245.00
Monthly recurring charge
$6,480.00
```

## Halvorsen\_SOW\_HNS-2026-041\_revB.docx

[Open the file](inputs/Halvorsen_SOW_HNS-2026-041_revB.docx) · Word document, 40 KB

Data center relocation for Scioto Trail Library Cooperative  
Revision B, March 6, 2026. Prepared by Brenda Wheeler, Project Manager, Halvorsen Network Services, 5115 Tuttle Crossing Blvd, Dublin, OH 43016. Prices held through April 30, 2026.

#### 1. What we will do

Halvorsen will help the Cooperative move its production systems from Franklinton Telehouse, Suite 240 to a new cage at Alum Creek Data Center. The work is a build-new-and-migrate: new hosts, storage and network equipment are installed at Alum Creek, virtual machines are copied across and started there, and the old equipment is retired.

##### Phase 1. Design and build

- Cage layout, power plan, rack elevations, addressing and firewall design

- Rack and cable hosts, array, switches and firewalls (with Cooperative staff)

- Base configuration of switches, firewalls and the virtualization cluster

- Build acceptance test and as-built drawings

##### Phase 2. Migration, cutover and close-out

- Install the backup repository

- Initial copy and ongoing replication of virtual machines

- Movement of non-ILS virtual machines in groups

- Two engineers on site and one remote for the ILS cutover weekend

- De-racking support and project close-out

#### 2. Price

| **Item**                                          | **Price**       | **Invoiced**                                       |
|---------------------------------------------------|-----------------|----------------------------------------------------|
| Phase 1, fixed fee                                | \$36,500.00     | 50% on signature; 50% on build acceptance          |
| Phase 2, fixed fee                                | \$21,900.00     | 60% on completion of ILS cutover; 40% on close-out |
| Option: bulk copy appliance, 96 TB, 4-week rental | \$2,900.00      | On delivery                                        |
| Additional hours, either phase                    | \$165.00 / hour | Monthly, as used                                   |

Phase 1 and Phase 2 can be released together or under separate work orders. Phase 2 may be released at the price shown on or before July 17, 2026. All invoices are net 30. Phase 2 covers one cutover weekend; a second, if it is needed, is charged at the hourly rate for the people on site, normally 50 hours.

#### 3. Assumptions

- The Cooperative orders all hardware, data center space and circuits. Hardware is on site before build work starts.

- Internet service at Alum Creek is the Midstate 1 Gbps circuit, live before migration starts. The existing 500 Mbps service at Suite 240 is used as the source end.

- Cooperative staff carry out the tasks in Appendix B. The fixed fees depend on those tasks being done on time.

- Tasks marked Y in Appendix B can be done by Halvorsen instead, at the hourly rate, if added to a work order at least two weeks ahead. Hours are the same whoever does them.

- Bulk copy appliance, if taken: we see about 6 TB per day coming off a disk array of this age without users noticing, and about 20 TB per day going on to a new flash array. It is delivered and collected by us. It can be loaded before the new array arrives.

#### 4. Not included

- Coordination with the Cooperative’s software vendors, service partners or member libraries

- Changes to equipment or settings at member libraries

- Operating system or database upgrades

- Removal, recycling or destruction of retired equipment and media

- Licenses, freight, permits and taxes

#### Appendix A. Proposed schedule

Hardware is ordered on July 1 so that it falls inside the Cooperative’s grant period, as discussed with Peter Walker on February 26. Labor Day weekend gives the longest quiet period of the year.

| **\#** | **Activity**                                                   | **Start** | **Finish** | **Notes**                                       |
|--------|----------------------------------------------------------------|-----------|------------|-------------------------------------------------|
| 1      | Work order signed, kickoff                                     | Apr 20    | Apr 20     |                                                 |
| 2      | Midstate circuit ordered and installed                         | Apr 20    | Jun 19     | Allow 60 days                                   |
| 3      | Design                                                         | Apr 27    | May 22     |                                                 |
| 4      | Cage hand-over                                                 | Jun 1     | Jun 1      |                                                 |
| 5      | Hardware ordered and delivered (array, hosts, network, backup) | Jul 1     | Aug 12     | Allow 6 weeks                                   |
| 6      | Rack, cable, base configuration                                | Aug 13    | Aug 21     |                                                 |
| 7      | Build acceptance                                               | Aug 24    | Aug 24     |                                                 |
| 8      | Initial replication of all virtual machines                    | Aug 25    | Aug 27     | 3 days over 500 Mbps                            |
| 9      | Failover test                                                  | Aug 28    | Aug 28     | 1 day                                           |
| 10     | Move non-ILS virtual machines                                  | Aug 31    | Sep 4      |                                                 |
| 11     | ILS cutover                                                    | Sep 5     | Sep 7      | About 16 hours of downtime; the rest is cushion |
| 12     | Stabilize                                                      | Sep 8     | Sep 11     |                                                 |
| 13     | De-rack and leave Suite 240                                    | Sep 14    | Sep 25     |                                                 |
| 14     | Close-out                                                      | Sep 30    | Sep 30     |                                                 |

#### Appendix B. Work for Cooperative staff

Hours are our estimate for a site of this size. “Between” shows what has to come before and after each task.

| **Ref** | **Task**                                                    | **Who**                       | **Hours** | **Between**                               | **Halvorsen can do?** |
|---------|-------------------------------------------------------------|-------------------------------|-----------|-------------------------------------------|-----------------------|
| B1      | Design reviews and approvals                                | Systems Architect             | 28        | Signature and cage hand-over              | N                     |
| B2      | Core network build: switches, uplinks, VLANs                | L. Miller                     | 24        | Cage acceptance and array install         | N                     |
| B3      | Firewall rule review and load                               | L. Miller                     | 20        | Cage acceptance and array install         | N                     |
| B4      | Help rack and cable hosts and array                         | A. Gordon                     | 16        | Array delivery and cluster build          | Y                     |
| B5      | Cluster build, storage presentation, acceptance test        | A. Gordon                     | 24        | Array install and initial copy complete   | Y                     |
| B6      | Backup repository build and first full backup               | A. Gordon                     | 20        | Repository delivery and ILS rehearsal     | N                     |
| B7      | Initial copy: start, watch, fix and reconcile               | A. Gordon                     | 28        | Cluster build and ILS rehearsal           | Y                     |
| B8      | Non-ILS virtual machine groups: move and check with owners  | A. Gordon                     | 30        | Initial copy and ILS rehearsal            | Y                     |
| B9      | ILS rehearsal: systems side                                 | A. Gordon                     | 24        | During rehearsal week                     | N                     |
| B10     | ILS test scripts: circulation, holds, acquisitions, reports | W. Soto                       | 24        | Any time before rehearsal                 | N                     |
| B11     | ILS rehearsal: application side and sign-off                | W. Soto                       | 28        | During rehearsal week                     | N                     |
| B12     | Cutover runbook, go/no-go meeting, cutover lead             | Systems Architect             | 46        | Rehearsal and cutover                     | N                     |
| B13     | Cutover weekend: systems, network, application              | A. Gordon, L. Miller, W. Soto | 20 each   | Cutover weekend (time off in lieu agreed) | N                     |
| B14     | De-rack, inventory and hand-back of Suite 240               | A. Gordon                     | 32        | After stabilization                       | Y                     |

## Marrowstone\_Folium\_move\_email\_thread.eml

[Open the file](inputs/Marrowstone_Folium_move_email_thread.eml) · email, 4 KB

```
From: Susan Espinoza <s.espinoza@marrowstonelibrary.com>
To: Wanda Soto <wsoto@sciototraillibraries.org>
Cc: Diane Howard <dhoward@sciototraillibraries.org>
Date: Tue, 10 Mar 2026 15:42:18 -0400
Subject: RE: Moving Folium ILS to a new data center

Hi Wanda,

Answers below, and yes, you can share this with whoever is building the plan.

Index: it is a full rebuild on any move to new hardware. I know everyone asks, but we do not support copying the index across. Time goes up in line with the number of records, so your own history is the best guide. You told me you are at 2.94 million now. New hardware may be quicker. We have been surprised both ways, which is one of the reasons we want the rehearsal.

Holiday weekends: we can staff them, but it is extra. $4,200 for the weekend, only if you actually use it. I can put a no-cost hold on a holiday weekend as a second date if you ask when you sign the order.

Do let me know about November too. Today you are down for the 2026.2 upgrade on November 7-8. Release 2026.1 stays supported until September 2027, so there is no rush from our side if you would like to move that one.

Susan

Susan Espinoza
Project Manager, Migrations
Marrowstone Library Systems


From: Wanda Soto
Sent: Monday, March 9, 2026 10:17 AM
To: Susan Espinoza
Cc: Diane Howard
Subject: RE: Moving Folium ILS to a new data center

Thanks Susan, that is really helpful. Three quick ones.

1. Do we have to redo the whole search index, or can we carry it across with the data? Last time it was the long part of the night. We had 2.1 million records then and we are at 2.94 million as of last week.
2. Could you do a holiday weekend if it came to that?
3. Is the fall upgrade still on your calendar?

On my side, the week of a rehearsal would need to be mostly clear for me. I can write the test scripts well before. I have a long weekend in early September that I have not booked anything for yet.

Wanda


From: Susan Espinoza
Sent: Thursday, March 5, 2026 4:55 PM
To: Wanda Soto
Subject: RE: Moving Folium ILS to a new data center

Hi Wanda,

Good to hear from you, and sorry about the building. We do about twenty of these a year. Here is how it works.

Fee: $14,500 fixed. It covers one rehearsal, one cutover weekend, and remote help for a week afterwards. We invoice once, the Monday after cutover, net 30.

Order: we book people when we have a signed order, not before. A cutover weekend needs a signed order at least 45 calendar days ahead. The rehearsal needs one at least 30 calendar days ahead. I am happy to pencil dates in now so you can see what is open, and I will tell you if somebody else asks for them.

Rehearsal: we need one full run on the hardware you will live on, with a full copy of production. It is Monday to Friday, five days, business hours except for the index, which runs overnight. It has to be finished at least 14 calendar days before cutover so we can fix what we find. I send a written sign-off within five business days.

Dates we cannot do: our users' conference is in Denver August 13-16, and nobody is available for cutovers that weekend. Otherwise August and September are open today, rehearsal weeks of July 20, July 27 and August 3 included.

On the night: two of us on the bridge from shutdown until you say go. Your folks do the servers and the network. Before anything else on the new side we run the consistency check on the database, then the index, then you test.

Access for our support staff comes over the VPN, so please keep me posted on that as well.

Susan


From: Wanda Soto
Sent: Tuesday, March 3, 2026 9:08 AM
To: Susan Espinoza
Subject: Moving Folium ILS to a new data center

Hi Susan,

Our data center is closing at the end of September, so we have to move all our servers, Folium included, to another site in Columbus. What do you need from us, what does it cost, and when are you free? We would be on new hosts and new storage, same version of Folium.

Our last extended outage was the 2026.1 upgrade in January, and that went fine.

Wanda
```

## Member\_Services\_Agreement\_extract.docx

[Open the file](inputs/Member_Services_Agreement_extract.docx) · Word document, 39 KB

Extract: Articles 5 and 6, Schedule C (hours) and Schedule D (extended outage log). Full agreement is on the member portal.

#### Article 5. Members’ Council

5.1 The Council is made up of the director of each Member, or a named alternate. Each Member has one vote.

5.2 Regular meetings in 2026 are Wednesday, February 11; Wednesday, May 13; Wednesday, September 9; and Wednesday, November 11, at 10:00 a.m. at the Cooperative’s office or by video.

5.3 An item that needs a vote must reach the Member Services Coordinator, in writing, at least 21 days before the meeting. Items may not be added from the floor.

5.4 Unless this Agreement says otherwise, votes pass by a simple majority of Members present. There is no voting by email.

#### Article 6. Availability of the integrated library system (ILS)

6.1 The Cooperative will keep the ILS available to Members at all times except during routine maintenance and Extended Outages.

6.2 Routine maintenance takes place on Sundays between midnight and 4:00 a.m.

6.3 An Extended Outage is any planned period longer than four hours when Members cannot use the ILS. An Extended Outage (a) may begin no earlier than one hour after the last Member location closes and must end no later than one hour before the first Member location opens; (b) may not fall on any day of Summer Reading; and (c) needs written notice to every Member director at least 60 calendar days before it begins, giving the start and end times.

6.4 Summer Reading in 2026 runs from Monday, June 1 through Saturday, August 8, both days included.

6.5 There will be no more than two Extended Outages in a calendar year. The Council may allow more by a vote of two-thirds of all Members.

6.6 A notice under 6.3 may name an alternate date. If the Cooperative starts an Extended Outage and has to use the alternate date as well, each counts as an Extended Outage.

6.7 Offline circulation is available for emergencies. Members agree that it is not a substitute for a planned outage under 6.3, because holds, fines and patron registration do not work offline.

#### Schedule C. Member hours, 2026

Longest hours at any location of each Member. Collected by Adaeze Ortega, Member Services Coordinator, January 2026. All Members are closed Labor Day weekend Sunday and Monday (September 6 and 7), and their locations are closed on Sundays outside the Sunday season shown.

| **Member**                      | **Mon-Thu** | **Fri** | **Sat** | **Sunday** | **Sunday season** |
|---------------------------------|-------------|---------|---------|------------|-------------------|
| Ashbrook Community Library      | 9:30-8      | 9:30-6  | 10-4    | None       |                   |
| Big Darby Public Library        | 9-8         | 9-6     | 9-5     | 1-5        | Sep 13 - May 17   |
| Canal Lockport Public Library   | 9-8         | 9-5:30  | 9-4     | None       |                   |
| Chestnut Ridge District Library | 10-8        | 10-6    | 10-5    | 1-5        | Sep 13 - May 24   |
| Deer Creek Memorial Library     | 9-7         | 9-5     | 9-1     | None       |                   |
| Elm Fork Free Public Library    | 9-8         | 9-6     | 9-5     | 1-5        | Sep 13 - May 17   |
| Fairmont Township Library       | 9-8:30      | 9-6     | 9-6     | 12-5       | Sep 13 - May 24   |
| Hargus Valley Library           | 10-8        | 10-5    | 10-2    | None       |                   |
| Kinnikinnick Public Library     | 9-8         | 9-6     | 9-5     | 1-5        | Sep 20 - May 3    |
| Kokosing Heights Public Library | 8-9         | 8-6     | 9-6     | 1-5        | Aug 30 - May 31   |
| Marble Cliff Run Library        | 9-8         | 9-6     | 9-5     | 1-5        | Sep 13 - May 17   |
| Olive Branch Carnegie Library   | 10-7        | 10-5    | 10-3    | None       |                   |
| Paint Valley Public Library     | 9-8         | 9-5:30  | 9-4     | None       |                   |
| Salt Creek District Library     | 9-8         | 9-6     | 9-5     | 1-4        | Sep 13 - Apr 26   |
| Sugar Grove Memorial Library    | 9:30-7:30   | 9:30-5  | 9:30-1  | None       |                   |
| Walnut Fork Public Library      | 9-9         | 9-6     | 9-5:30  | 1-5        | Sep 13 - May 24   |
| Yellowbud Community Library     | 10-8        | 10-5    | 10-2    | None       |                   |

#### Schedule D. Extended outage log, 2026

| **No.** | **Date**                                         | **Purpose**                   | **Length** | **Status**                        |
|---------|--------------------------------------------------|-------------------------------|------------|-----------------------------------|
| 2026-1  | Sat Jan 17, 7 p.m. to Sun Jan 18, 4 a.m.         | ILS upgrade to release 2026.1 | 9 hours    | Completed                         |
| 2026-2  | Sat Nov 7, 8 p.m. to Sun Nov 8, 6 a.m. (planned) | ILS upgrade to release 2026.2 | 10 hours   | Pencilled in, notice not yet sent |

## STLC\_budget\_and\_capital\_reserve\_2026.xlsx

[Open the file](inputs/STLC_budget_and_capital_reserve_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Operating budget 2026**

| Scioto Trail Library Cooperative: operating budget 2026 (adopted December 10, 2025) |   |   |   |   |   |
|---|---|---|---|---|---|
| Account | Line | 2025 actual | 2026 budget | Feb 28 year to date | Notes |
| 4010 | Member assessments | 1986400 | 2016400 | 1008200 | Half invoiced January |
| 4020 | State and federal support | 288000 | 281000 | 0 |   |
| 4030 | Services to members, e-content pass-through | 204100 | 218600 | 31250 |   |
|   | Total revenue | 2478500 | 2516000 | 1039450 |   |
| 5010 | Salaries | 1182300 | 1229600 | 200400 | 21 staff |
| 5020 | Payroll taxes and benefits | 371800 | 389100 | 63900 |   |
| 5110 | Folium ILS subscription and hosting support | 236400 | 243500 | 243500 | Paid annually, January |
| 5120 | E-content and databases, shared | 198700 | 206300 | 81200 |   |
| 5130 | Colocation, Suite 240 | 77760 | 77760 | 12960 | \$6,480 a month, 12 months budgeted |
| 5140 | Server and storage maintenance | 17100 | 17640 | 0 | Renews August 1, paid a year ahead. Provider also sells a 90-day term at 30% of the annual price |
| 5150 | Software subscriptions | 48200 | 51900 | 22600 |   |
| 5160 | Internet and phones, Chambers Road office | 14100 | 14400 | 2380 |   |
| 5170 | Staff computers | 11900 | 12500 | 0 |   |
| 5210 | Delivery service contract | 96400 | 99800 | 16600 |   |
| 5310 | Rent, Chambers Road | 61200 | 63000 | 10500 |   |
| 5320 | Utilities and cleaning | 15100 | 15700 | 2900 |   |
| 5410 | Insurance | 24800 | 27100 | 27100 | Cyber policy renews January |
| 5420 | Audit and legal | 17400 | 18200 | 0 |   |
| 5430 | Professional development | 9300 | 9800 | 1700 |   |
| 5440 | Travel and meetings | 6400 | 6900 | 600 |   |
| 5510 | Supplies and printing | 2850 | 2800 | 410 |   |
|   | Total expenditure | 2391710 | 2486000 | 686750 |   |
|   | Net | 86790 | 30000 | 352700 |   |
|   | Transfers to Capital Reserve (June 30, December 31) | 30000 | 30000 | 0 |   |
|   | Net after transfers | 56790 | 0 | 352700 |   |

**Sheet: Capital reserve**

| Capital Reserve |   |   |   |
|---|---|---|---|
| Date | Item | Amount | Balance |
| 2025-01-01 | Opening balance |   | 703960 |
| 2025-03-18 | Delivery van, replacement | -38900 | 665060 |
| 2025-06-30 | Transfer from operations | 15000 | 680060 |
| 2025-09-05 | Chambers Road roof share | -11650 | 668410 |
| 2025-10-22 | Sale of old van | 4200 | 672610 |
| 2025-12-31 | Transfer from operations | 15000 | 687610 |
| 2025-12-31 | Interest for year | 21930 | 709540 |
| 2026-01-29 | 2025 operating surplus, after transfers, by Board vote | 56790 | 766330 |
| 2026-02-12 | Conference room equipment | -3930 | 762400 |
|   | Balance, February 28, 2026 |   | 762400 |
|   | Already committed, not yet paid |   |   |
|   | Catalog discovery layer, final payment (Board, October 2025), due May 2026 | -41500 |   |

## STLC\_environment\_export\_2026-03-10.xlsx

[Open the file](inputs/STLC_environment_export_2026-03-10.xlsx) · Excel workbook, 19 KB

**Sheet: VMs**

| VM | Power state | Application | Owner | Guest OS | Database | vCPU | RAM GB | Provisioned GB | In use GB | Daily change GB | Private IP | Public IP (NAT) | Disposition | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ILS-DB01 | poweredOn | Folium ILS database | W. Soto | Red Hat Enterprise Linux 8 | PostgreSQL 15 | 16 | 256 | 3600 | 2840 | 38 | 10.40.10.20 |   | Migrate | Vendor-managed DB; 2.94M bib+item records |
| ILS-APP01 | poweredOn | Folium ILS application | W. Soto | Red Hat Enterprise Linux 8 |   | 8 | 64 | 400 | 212 | 3 | 10.40.10.27 | 203.0.113.10 | Migrate |   |
| ILS-APP02 | poweredOn | Folium ILS application | W. Soto | Red Hat Enterprise Linux 8 |   | 8 | 64 | 400 | 208 | 3 | 10.40.10.34 | 203.0.113.11 | Migrate |   |
| ILS-SIP01 | poweredOn | SIP2 gateway (self-check, e-content) | W. Soto | Red Hat Enterprise Linux 8 |   | 4 | 16 | 120 | 44 | 1 | 10.40.10.41 | 203.0.113.14 | Migrate |   |
| ILS-API01 | poweredOn | Patron API gateway | W. Soto | Red Hat Enterprise Linux 8 |   | 4 | 16 | 120 | 51 | 1 | 10.40.10.48 | 203.0.113.15 | Migrate |   |
| ILS-IDX01 | poweredOn | Search index | W. Soto | Red Hat Enterprise Linux 8 |   | 12 | 128 | 1200 | 760 | 22 | 10.40.10.55 |   | Migrate | Rebuilt by the ILS index job |
| ILS-TST01 | poweredOn | Folium ILS test | W. Soto | Red Hat Enterprise Linux 8 | PostgreSQL 15 | 8 | 64 | 3600 | 2610 | 2 | 10.40.10.62 | 203.0.113.18 | Migrate | Refreshed quarterly |
| ILS-Z3950 | poweredOn | Z39.50 target | W. Soto | Ubuntu 22.04 LTS |   | 2 | 8 | 80 | 22 | 0.2 | 10.40.10.69 | 203.0.113.16 | Migrate |   |
| CAT-WEB01 | poweredOn | Public catalog front end | W. Soto | Ubuntu 22.04 LTS |   | 4 | 16 | 120 | 48 | 1 | 10.40.10.76 | 203.0.113.20 | Migrate |   |
| CAT-WEB02 | poweredOn | Public catalog front end | W. Soto | Ubuntu 22.04 LTS |   | 4 | 16 | 120 | 47 | 1 | 10.40.10.83 | 203.0.113.21 | Migrate |   |
| LB-01 | poweredOn | Load balancer | L. Miller | Appliance |   | 4 | 8 | 60 | 18 | 0.2 | 10.40.10.90 | 203.0.113.5 | Migrate |   |
| LB-02 | poweredOn | Load balancer | L. Miller | Appliance |   | 4 | 8 | 60 | 18 | 0.2 | 10.40.10.97 | 203.0.113.6 | Migrate |   |
| PROXY01 | poweredOn | Remote database proxy | W. Soto | Ubuntu 22.04 LTS |   | 4 | 16 | 120 | 66 | 2 | 10.40.10.104 | 203.0.113.24 | Migrate | In-library and at-home access to subscription databases |
| MAIL-RLY01 | poweredOn | Outbound mail relay (holds, overdues) | A. Gordon | Ubuntu 22.04 LTS |   | 2 | 8 | 80 | 31 | 1 | 10.40.10.111 | 203.0.113.30 | Migrate | About 21,000 notices per day |
| SMS-GW01 | poweredOn | Text notice gateway | A. Gordon | Ubuntu 22.04 LTS |   | 2 | 8 | 60 | 20 | 0.3 | 10.40.10.118 | 203.0.113.31 | Migrate |   |
| RPT-SQL01 | poweredOn | Member reports and statistics database | W. Soto | Windows Server 2016 Standard | SQL Server 2016 Standard SP3 | 8 | 96 | 2400 | 1690 | 14 | 10.40.10.125 |   | Migrate | State report runs from here each January; nightly load from ILS |
| RPT-WEB01 | poweredOn | Member reports portal | W. Soto | Windows Server 2019 Standard |   | 4 | 16 | 160 | 74 | 1 | 10.40.10.132 | 203.0.113.33 | Migrate |   |
| DC01 | poweredOn | Directory services | A. Gordon | Windows Server 2019 Standard |   | 4 | 16 | 120 | 58 | 1 | 10.40.10.139 |   | Migrate |   |
| DC02 | poweredOn | Directory services | A. Gordon | Windows Server 2019 Standard |   | 4 | 16 | 120 | 57 | 1 | 10.40.10.146 |   | Migrate |   |
| RADIUS01 | poweredOn | Wireless authentication for members | L. Miller | Windows Server 2019 Standard |   | 2 | 8 | 100 | 39 | 0.4 | 10.40.10.153 | 203.0.113.35 | Migrate |   |
| VPN-MGT01 | poweredOn | Tunnel monitoring | L. Miller | Ubuntu 22.04 LTS |   | 2 | 8 | 60 | 17 | 0.3 | 10.40.11.160 |   | Migrate |   |
| DHCP-LOG01 | poweredOn | Firewall and tunnel logs | L. Miller | Ubuntu 22.04 LTS |   | 4 | 16 | 2000 | 1420 | 11 | 10.40.11.167 |   | Migrate | 13-month retention |
| DIG-REP01 | poweredOn | Ohio Valley digital collections repository | W. Soto | Ubuntu 22.04 LTS | PostgreSQL 15 | 12 | 96 | 30000 | 26150 | 31 | 10.40.11.174 | 203.0.113.40 | Migrate | Newspapers, yearbooks, oral history |
| DIG-REP02 | poweredOn | Digital collections, access copies | W. Soto | Ubuntu 22.04 LTS |   | 8 | 64 | 9000 | 6380 | 12 | 10.40.11.181 | 203.0.113.41 | Migrate |   |
| DIG-ING01 | poweredOn | Digitization ingest | W. Soto | Windows Server 2019 Standard |   | 8 | 64 | 6000 | 2950 | 24 | 10.40.11.188 |   | Migrate | Scanning vendor drops here |
| FS01 | poweredOn | Staff file server | A. Gordon | Windows Server 2019 Standard |   | 4 | 32 | 4000 | 2780 | 9 | 10.40.11.195 |   | Migrate |   |
| FS02 | poweredOn | Member shared files | A. Gordon | Windows Server 2016 Standard |   | 4 | 32 | 4000 | 2240 | 6 | 10.40.11.202 | 203.0.113.44 | Migrate |   |
| PRT01 | poweredOn | Print server | A. Gordon | Windows Server 2019 Standard |   | 2 | 8 | 100 | 41 | 0.2 | 10.40.11.209 |   | Migrate |   |
| PCRES01 | poweredOn | PC reservation and print release | A. Gordon | Windows Server 2016 Standard |   | 4 | 16 | 200 | 88 | 1 | 10.40.11.216 | 203.0.113.46 | Migrate | 9 members use it |
| WEB-MEM01 | poweredOn | Member websites (11 sites) | Adaeze Ortega | Ubuntu 22.04 LTS | MariaDB 10.11 | 4 | 16 | 400 | 236 | 3 | 10.40.11.23 | 203.0.113.48 | Migrate |   |
| WEB-STLC01 | poweredOn | Cooperative website and member portal | Adaeze Ortega | Ubuntu 22.04 LTS | MariaDB 10.11 | 4 | 16 | 200 | 97 | 1 | 10.40.11.30 | 203.0.113.49 | Migrate |   |
| WIKI01 | poweredOn | Staff wiki | A. Gordon | Ubuntu 22.04 LTS |   | 2 | 8 | 80 | 29 | 0.2 | 10.40.11.37 |   | Migrate |   |
| TICKET01 | poweredOn | Help desk | A. Gordon | Ubuntu 22.04 LTS | MariaDB 10.11 | 4 | 16 | 200 | 112 | 2 | 10.40.11.44 | 203.0.113.50 | Migrate |   |
| MON01 | poweredOn | Monitoring | A. Gordon | Ubuntu 22.04 LTS |   | 4 | 16 | 600 | 382 | 8 | 10.40.11.51 |   | Migrate |   |
| BKP-SRV01 | poweredOn | Backup server | A. Gordon | Windows Server 2022 Standard |   | 8 | 32 | 300 | 118 | 2 | 10.40.11.58 |   | Migrate | Repository is separate hardware |
| MGMT01 | poweredOn | Admin jump host | A. Gordon | Windows Server 2022 Standard |   | 2 | 8 | 120 | 63 | 0.3 | 10.40.11.65 | 203.0.113.55 | Migrate |   |
| VCSA01 | poweredOn | vCenter | A. Gordon | Appliance |   | 4 | 24 | 700 | 310 | 4 | 10.40.11.72 |   | Build new | New instance at destination; do not copy |
| DELIV01 | poweredOn | Delivery routing and manifests | Adaeze Ortega | Windows Server 2019 Standard |   | 4 | 16 | 200 | 84 | 1 | 10.40.11.79 | 203.0.113.52 | Migrate |   |
| ILLREQ01 | poweredOn | Interlibrary loan requests | W. Soto | Ubuntu 22.04 LTS | MariaDB 10.11 | 4 | 16 | 200 | 93 | 1 | 10.40.11.86 | 203.0.113.53 | Migrate |   |
| ACQ-EDI01 | poweredOn | Acquisitions EDI | W. Soto | Windows Server 2019 Standard |   | 2 | 8 | 120 | 52 | 0.5 | 10.40.11.93 | 203.0.113.54 | Migrate |   |
| COLLHQ01 | poweredOn | Collection analysis extract | W. Soto | Ubuntu 22.04 LTS |   | 2 | 8 | 300 | 164 | 3 | 10.40.12.100 |   | Migrate |   |
| EVT01 | poweredOn | Event and room booking | Adaeze Ortega | Ubuntu 22.04 LTS | MariaDB 10.11 | 2 | 8 | 120 | 46 | 0.6 | 10.40.12.107 | 203.0.113.57 | Migrate |   |
| CRT01 | poweredOn | Certificate automation | A. Gordon | Ubuntu 22.04 LTS |   | 1 | 4 | 40 | 11 | 0.1 | 10.40.12.114 |   | Migrate |   |
| SYSLOG01 | poweredOn | System logs | A. Gordon | Ubuntu 22.04 LTS |   | 4 | 16 | 1500 | 1040 | 10 | 10.40.12.121 |   | Migrate |   |
| TS01 | poweredOn | Remote desktop, finance | A. Gordon | Windows Server 2022 Standard |   | 4 | 32 | 240 | 131 | 1 | 10.40.12.128 |   | Migrate |   |
| FIN01 | poweredOn | Accounting | A. Gordon | Windows Server 2019 Standard | SQL Server 2019 Standard | 4 | 32 | 400 | 188 | 2 | 10.40.12.135 |   | Migrate |   |
| OLDILS-ARC | poweredOn | Previous ILS, read-only | W. Soto | Windows Server 2012 R2 | SQL Server 2012 | 4 | 32 | 2600 | 1940 | 0 | 10.40.12.142 |   | Retire | Retention ended Dec 2025 |
| DIG-OLD01 | poweredOn | Old digital repository | W. Soto | CentOS 7 |   | 8 | 32 | 12000 | 7350 | 0 | 10.40.12.149 |   | Retire | Content confirmed in DIG-REP01, Nov 2025 |
| FS-ARC01 | poweredOn | File archive 2012-2018 | A. Gordon | Windows Server 2012 R2 |   | 4 | 16 | 2000 | 1410 | 0 | 10.40.12.156 |   | Retire | Owner sign-off received |
| WEB-OLD01 | poweredOff | Old member sites | Adaeze Ortega | CentOS 7 |   | 2 | 8 | 200 | 88 | 0 | 10.40.12.163 |   | Retire |   |
| SIP-OLD01 | poweredOff | Old SIP gateway | W. Soto | CentOS 7 |   | 2 | 8 | 80 | 27 | 0 | 10.40.12.170 |   | Retire | Off since 2023 |
| TEST-W01 | poweredOn | Lab | A. Gordon | Windows Server 2016 Standard |   | 2 | 8 | 120 | 49 | 0 | 10.40.12.177 |   | Retire |   |
| TEST-W02 | poweredOff | Lab | A. Gordon | Windows Server 2016 Standard |   | 2 | 8 | 120 | 52 | 0 | 10.40.12.184 |   | Retire |   |
| KIOSK01 | poweredOff | Kiosk manager | A. Gordon | Windows Server 2012 R2 |   | 2 | 8 | 100 | 36 | 0 | 10.40.12.191 |   | Retire | Replaced by cloud service |
| PBX01 | poweredOff | Phone system | A. Gordon | Appliance |   | 2 | 8 | 120 | 61 | 0 | 10.40.12.198 |   | Retire | Hosted phones since Jan 2025 |

**Sheet: Physical**

| Cabinet | Device | Model | Bought | Drives | Support ends | Notes |
|---|---|---|---|---|---|---|
| B07 | esx01 | Rack server, 2 x 14-core, 512 GB | 2018-06 | 2 | 2026-07-31 |   |
| B07 | esx02 | Rack server, 2 x 14-core, 512 GB | 2018-06 | 2 | 2026-07-31 |   |
| B07 | esx03 | Rack server, 2 x 14-core, 512 GB | 2018-06 | 2 | 2026-07-31 |   |
| B07 | util01 | Utility server | 2017-02 | 2 |   | Off |
| B08 | array-a (2 chassis) | SAS hybrid array, controller + shelf | 2018-06 | 48 | 2026-07-31 | ILS and servers |
| B08 | array-b (2 chassis) | NL-SAS array, controller + shelf | 2019-11 | 24 | 2026-07-31 | Digital collections, 84% full |
| B09 | bkp-repo1 | Backup repository | 2018-06 | 16 | 2026-07-31 | Writes slow above 70% |
| B09 | tape01 | LTO-7 library | 2018-06 | 0 | 2026-07-31 | 84 tapes: 30 in library, 54 in cabinet drawer |
| B09 | fw-a, fw-b | Firewall pair | 2019-01 | 0 | 2026-12-31 | 17 member tunnels end here |
| B09 | sw-1, sw-2 | 10 GbE switches | 2018-06 | 0 |   |   |

**Sheet: DNS**

| Name | Type | TTL (s) | Value | Used by |
|---|---|---|---|---|
| ils.sciototraillibraries.org | A | 86400 | 203.0.113.10 | Staff client, all members |
| ils2.sciototraillibraries.org | A | 86400 | 203.0.113.11 | Staff client, failover |
| sip.sciototraillibraries.org | A | 86400 | 203.0.113.14 | Self-check, partners |
| api.sciototraillibraries.org | A | 86400 | 203.0.113.15 | Catalog, app, partners |
| z3950.sciototraillibraries.org | A | 86400 | 203.0.113.16 | Interlibrary loan |
| catalog.sciototraillibraries.org | A | 43200 | 203.0.113.20 | Public |
| proxy.sciototraillibraries.org | A | 43200 | 203.0.113.24 | Public |
| mail-out.sciototraillibraries.org | A | 86400 | 203.0.113.30 | Notices |
| reports.sciototraillibraries.org | A | 86400 | 203.0.113.33 | Members |
| digital.sciototraillibraries.org | A | 86400 | 203.0.113.40 | Public |
| reserve.sciototraillibraries.org | A | 86400 | 203.0.113.46 | PC reservation |
| portal.sciototraillibraries.org | A | 86400 | 203.0.113.49 | Members |
| help.sciototraillibraries.org | A | 86400 | 203.0.113.50 | Members |
| vpn.sciototraillibraries.org | A | 86400 | 203.0.113.2 | Member tunnels |
| sciototraillibraries.org | TXT | 86400 | v=spf1 ip4:203.0.113.30 ip4:203.0.113.31 include:\_spf.mailhostone.com -all | Mail |
| 30.113.0.203.in-addr.arpa | PTR | 86400 | mail-out.sciototraillibraries.org | Zone held by Franklinton |

**Sheet: Internet use Feb 2026**

| Hour starting | Average out, Mbps | 95th percentile out, Mbps | Average in, Mbps |   |
|---|---|---|---|---|
| 00:00 | 58 | 78 | 24 | Suite 240 handoff. Committed rate 500 Mbps, no burst. Source: firewall counters, Feb 1-28, 2026. |
| 01:00 | 52 | 68 | 25 |   |
| 02:00 | 47 | 65 | 22 |   |
| 03:00 | 44 | 60 | 19 |   |
| 04:00 | 49 | 69 | 22 |   |
| 05:00 | 55 | 78 | 25 |   |
| 06:00 | 70 | 100 | 30 |   |
| 07:00 | 118 | 154 | 47 |   |
| 08:00 | 196 | 275 | 78 |   |
| 09:00 | 252 | 351 | 115 |   |
| 10:00 | 281 | 363 | 133 |   |
| 11:00 | 294 | 378 | 142 |   |
| 12:00 | 301 | 428 | 122 |   |
| 13:00 | 298 | 418 | 139 |   |
| 14:00 | 305 | 397 | 140 |   |
| 15:00 | 312 | 406 | 153 |   |
| 16:00 | 308 | 430 | 153 |   |
| 17:00 | 287 | 370 | 120 |   |
| 18:00 | 262 | 363 | 119 |   |
| 19:00 | 231 | 303 | 112 |   |
| 20:00 | 182 | 259 | 76 |   |
| 21:00 | 127 | 166 | 58 |   |
| 22:00 | 92 | 124 | 42 |   |
| 23:00 | 71 | 97 | 30 |   |

**Sheet: Licenses**

| Product | Quantity | Bought | Coverage | Runs to | Notes |
|---|---|---|---|---|---|
| VMware vSphere Standard subscription | 96 cores | 2024-05 | Subscription | 2027-05-14 |   |
| Windows Server Datacenter, 2-core packs | 48 packs | 2023-10 | Software Assurance | 2026-10-31 |   |
| SQL Server Standard, 2-core packs | 6 packs | 2017-12, renewed | Software Assurance | 2026-11-30 | RPT-SQL01 (8 cores), FIN01 (4 cores) |
| Backup software | 60 workloads | 2025-01 | Subscription | 2028-01-14 |   |
| Red Hat Enterprise Linux | 8 servers | 2025-03 | Subscription | 2028-03-09 | With Folium ILS contract |
| Public certificates | 14 names | Automated |   |   | 90-day renewal |

**Sheet: Partner connections**

| ID | Partner | What it does | Protocol | Connects to | How the partner recognizes us | Change notice (business days) | Fee | Accepts old and new address together? | Contact | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | Bramble e-books and audio | E-book checkout | SIP2 | sip | Source and destination address | 45 | 0 | Yes | support form | Change board meets every other week |
| P02 | Reelhouse Streaming | Film streaming | SIP2 | sip | Source and destination address | 30 | 0 | Yes | support form |   |
| P03 | Pressroom Digital | Newspapers | Proxy | proxy | Source address | 15 | 0 | Yes | account manager |   |
| P04 | AtlasFacts Reference | Reference database | Proxy | proxy | Source address | 10 | 0 | Yes | web admin page | Self-service |
| P05 | Genealogy Trunk | Family history | Proxy | proxy | Source address | 20 | 0 | Yes | support form |   |
| P06 | LinguaPath | Language learning | Proxy | proxy | Source address | 10 | 0 | Yes | web admin page | Self-service |
| P07 | AutoBay Repair Guides | Repair manuals | Proxy | proxy | Source address | 15 | 0 | Yes | email |   |
| P08 | TutorBridge | Homework help | Proxy | proxy | Source address | 15 | 0 | Yes | email |   |
| P09 | Lanternfish Children’s | Children’s e-books | SIP2 | sip | Source and destination address | 20 | 0 | Yes | email |   |
| P10 | PayLedger | Fines and fees by card | HTTPS API | api | Source address | 30 | 450 | No | merchant services | Swap is done on a booked date |
| P11 | CheckMate Self-Service | Self-check, 13 members | SIP2 over TLS | sip | Destination address set in each unit | 30 | 600 | No | project desk | 212 units; pushed from their console |
| P12 | SortLogic | Automated returns, 4 members | SIP2 | sip | Destination address set in controller | 25 | 300 | No | field service | Vendor dials in to change |
| P13 | TextMinder | Text notices | SMPP | SMS-GW01 | Source address | 10 | 0 | Yes | support form |   |
| P14 | MailHostOne | Staff email | SMTP | none | Not tied to our systems | 0 | 0 | n/a |   |   |
| P15 | PageTurner Books | Book vendor | EDI over SFTP | ACQ-EDI01 | Source address | 10 | 0 | Yes | EDI desk |   |
| P16 | Midwest Media Supply | AV vendor | EDI over SFTP | ACQ-EDI01 | Source address | 10 | 0 | Yes | EDI desk |   |
| P17 | ShelfSight Analytics | Collection analysis | SFTP push | COLLHQ01 | Key file | 0 | 0 | n/a |   |   |
| P18 | LoanLink Ohio | Interlibrary loan | Z39.50 | z3950 | Destination address | 20 | 0 | No | operations list |   |
| P19 | CoverArt Cloud | Book covers | HTTPS | catalog | API key | 0 | 0 | n/a |   |   |
| P20 | MyBranch App | Mobile app | HTTPS API | api | Host name and API key | 0 | 0 | n/a | support form |   |
| P21 | RoomKeeper | Meeting room screens | HTTPS | EVT01 | Host name | 0 | 0 | n/a |   |   |
| P22 | PC Sentry | PC reservation, 9 members | TCP 4900 | reserve | Destination address set in client | 10 | 0 | No | own staff | Client settings are pushed by each member’s IT |
| P23 | Unified Wireless | Public Wi-Fi sign-in, 11 members | RADIUS | RADIUS01 | Source and destination address | 15 | 0 | Yes | account manager |   |
| P24 | Parcel Route | Delivery tracking | HTTPS | DELIV01 | Host name | 0 | 0 | n/a |   |   |
| P25 | Marrowstone support | ILS vendor remote access | VPN | vpn | Tunnel peer address | 5 | 0 | Yes | S. Espinoza |   |
| P26 | State statistics upload | Annual report | SFTP | RPT-WEB01 | User name | 0 | 0 | n/a |   | January only |

## STLC\_financial\_policies\_and\_board\_calendar.docx

[Open the file](inputs/STLC_financial_policies_and_board_calendar.docx) · Word document, 38 KB

Scioto Trail Library Cooperative is an Ohio nonprofit corporation, exempt under Section 501(c)(3). Last revised by the Board of Trustees December 10, 2025.

#### 4. Purchasing

4.1 The Executive Director may approve purchases and contracts of \$25,000 or less that are within the approved budget.

4.2 Purchases and contracts over \$25,000 need approval by the Board. Purchases that belong to one project are added together when this limit is applied, and the value of a multi-year contract is its total over the term. The Board may approve a project as a whole and authorize the Executive Director to sign the individual orders.

4.3 Between meetings, the Board Chair and the Treasurer may together approve in writing one purchase of up to \$90,000 that cannot reasonably wait for the next regular meeting. The approval states why, and is reported for ratification at that meeting.

4.4 Where practical, three quotes are obtained for equipment over \$10,000. The Board may accept fewer where the Executive Director explains why.

4.5 Total spending on a project may not go over the amount the Board approved. The Executive Director returns to the Board before that point.

#### 7. Capital Reserve

7.1 The Capital Reserve pays for one-time equipment and projects. Recurring costs are paid from the operating budget.

7.2 The balance of the Capital Reserve at any month-end will be at least 20% of budgeted operating expenditure for the year.

7.3 The Board may allow the balance to fall below this level by resolution. The resolution gives the lowest balance allowed and the date by which the balance will be restored.

7.4 Grant money is credited to the Reserve when it is received, not when it is awarded or claimed.

7.5 \$15,000 is transferred from operations to the Reserve on June 30 and December 31 of each year.

#### Board calendar 2026

| **Meeting (4:30 p.m.)** | **Packet closes** | **Usual business**           |
|-------------------------|-------------------|------------------------------|
| Wed, Feb 18             | Feb 11            | Year-end results             |
| Wed, Apr 15             | Apr 8             | Audit plan, capital projects |
| Wed, Jun 17             | Jun 10            | Mid-year review              |
| Wed, Aug 19             | Aug 12            | Member assessments for 2027  |
| Wed, Oct 21             | Oct 14            | Draft 2027 budget            |
| Wed, Dec 9              | Dec 2             | 2027 budget adoption         |

Officers for 2026: Gloria Esposito, Chair; Peter Walker, Treasurer.

## Staff\_project\_hours\_2026.xlsx

[Open the file](inputs/Staff_project_hours_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Project hours by week**

| Week of (Monday) | Systems Architect | A. Gordon | L. Miller | W. Soto | A. Ortega | On call | Notes |
|---|---|---|---|---|---|---|---|
| 2026-03-16 | 24 | 16 | 10 | 12 | 10 | Linh |   |
| 2026-03-23 | 12 | 16 | 20 | 12 | 10 | Architect |   |
| 2026-03-30 | 24 | 8 | 20 | 12 | 10 | Anthony |   |
| 2026-04-06 | 24 | 16 | 10 | 0 | 10 | Linh | Wanda away |
| 2026-04-13 | 12 | 16 | 20 | 12 | 10 | Architect |   |
| 2026-04-20 | 24 | 8 | 20 | 12 | 10 | Anthony |   |
| 2026-04-27 | 24 | 16 | 10 | 12 | 10 | Linh |   |
| 2026-05-04 | 12 | 16 | 20 | 12 | 10 | Architect |   |
| 2026-05-11 | 24 | 8 | 20 | 12 | 10 | Anthony |   |
| 2026-05-18 | 8 | 16 | 10 | 12 | 10 | Linh | Architect at conference 3 days |
| 2026-05-25 | 10 | 13 | 16 | 10 | 8 | Architect | Memorial Day |
| 2026-06-01 | 24 | 8 | 20 | 6 | 10 | Anthony |   |
| 2026-06-08 | 24 | 16 | 10 | 6 | 10 | Linh |   |
| 2026-06-15 | 10 | 0 | 16 | 5 | 8 | Architect | Juneteenth (Fri); Anthony away June 15-26 |
| 2026-06-22 | 12 | 0 | 20 | 6 | 10 | Architect | Anthony away June 15-26; On call swapped |
| 2026-06-29 | 19 | 13 | 8 | 5 | 8 | Linh | July 3 office closed |
| 2026-07-06 | 12 | 16 | 0 | 6 | 10 | Architect | Linh away July 6-17, flights booked |
| 2026-07-13 | 24 | 8 | 0 | 6 | 10 | Anthony | Linh away July 6-17, flights booked |
| 2026-07-20 | 24 | 16 | 10 | 6 | 10 | Linh |   |
| 2026-07-27 | 12 | 16 | 20 | 6 | 10 | Architect |   |
| 2026-08-03 | 24 | 8 | 20 | 6 | 10 | Anthony |   |
| 2026-08-10 | 24 | 16 | 10 | 12 | 10 | Linh |   |
| 2026-08-17 | 12 | 16 | 20 | 12 | 10 | Architect |   |
| 2026-08-24 | 24 | 8 | 20 | 12 | 10 | Anthony |   |
| 2026-08-31 | 24 | 16 | 10 | 12 | 10 | Linh |   |
| 2026-09-07 | 10 | 13 | 16 | 10 | 8 | Architect | Labor Day |
| 2026-09-14 | 24 | 8 | 20 | 12 | 10 | Anthony |   |
| 2026-09-21 | 24 | 16 | 10 | 12 | 10 | Linh |   |
| 2026-09-28 | 12 | 16 | 20 | 12 | 10 | Architect |   |

**Sheet: How to read this**

- Notes from Diane, March 9, 2026
- Hours are what each person can give to projects in the week, after day-to-day work, holidays, leave and on-call.
- The on-call person keeps about half of their usual project time. On-call weeks can be swapped if both people agree.
- Wanda has half her usual project time June 1 to August 8 because she covers Summer Reading questions from members.
- Everyone is salaried. Weekend work is taken back as time off within 30 days.
- We have no spare staff. Temporary help, if any, comes out of the project.

## Tillinghast-Boone\_award\_TBF-2026-118.pdf

[Open the file](inputs/Tillinghast-Boone_award_TBF-2026-118.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
The Tillinghast-Boone Foundation  |  Award TBF-2026-118
Page 1
The Tillinghast-Boone Foundation
88 East Broad Street, Suite 1410, Columbus, OH 43215  |  grants@tillinghastboone.org
February 27, 2026
Diane Howard, Executive Director
Scioto Trail Library Cooperative
Award TBF-2026-118: Shared Systems for Member Libraries
Dear Diane:
I am delighted to tell you that the trustees have approved a grant of up to $75,000 to help the Cooperative
replace and relocate the shared systems its member libraries rely on. The trustees were struck by how many
small-town libraries stand behind a single server room.
The terms are below. Please return the signed acceptance and a budget schedule, showing which costs you
expect to claim, by Friday, April 24, 2026. The schedule in your October application was prepared before
you had quotes, and we know it will have changed.
With warm congratulations,
Grants Office
The Tillinghast-Boone Foundation

--- page 2 of 2 ---
The Tillinghast-Boone Foundation  |  Award TBF-2026-118
Page 2
Terms of Award TBF-2026-118
1. Grant period. July 1, 2026 through March 31, 2027.
2. Amount. The Foundation reimburses 75% of eligible costs, to a maximum of $75,000. The Cooperative
meets the remainder from its own funds.
3. Eligible costs. Purchase of equipment; installation, migration and other one-time professional services. A
cost is eligible only if the order, contract or work order that commits the Cooperative to it is dated within the
grant period, and the goods or services are received within the grant period. A cost committed before July 1,
2026 is not eligible even if it is delivered or paid for later.
4. Costs that are not eligible. Recurring charges of any kind, including space, power, telecommunications,
subscriptions and maintenance; equipment rental; wages of the Cooperative’s staff and temporary workers
who stand in for them; removal or disposal of existing equipment; contingency.
5. Payment. The grant is paid in arrears. Claims are made once per calendar quarter, within 15 days after the
quarter ends, for eligible costs invoiced and paid in that quarter. The Foundation pays approved claims
within 60 days of receipt. Advances are not available.
6. Changes. The Cooperative may move funds among eligible costs without approval. The grant period will
not be moved earlier. A request to extend the end date must be made by January 15, 2027.
7. Records. Keep orders, invoices, proof of payment and receiving documents for three years. Purchases
should follow the Cooperative’s own purchasing policy.
8. Recognition. Please mention the Foundation in one public notice about the project.
```

## Vendor\_quotes\_March\_2026.pdf

[Open the file](inputs/Vendor_quotes_March_2026.pdf) · PDF, 11 KB

```
--- page 1 of 5 ---
Scioto Trail Library Cooperative  |  Vendor quotes received, March 2026
Page 1
Northbank Technology Supply
4401 Equity Drive, Columbus, OH 43228  |  quotes@northbanktech.com
Quote NB-61877: primary storage array
Quote date: March 4, 2026    Valid through: April 3, 2026
Ship to: to be confirmed at order    Customer: Scioto Trail Library Cooperative (C-20417), tax-exempt certificate
on file
Part
Description
Qty
Unit
Extended
HX5-24N-CTL
HX5 all-flash array, dual controller, 25 GbE
1
$38,900.00
$38,900.00
HX5-7T68-12
Drive pack, 12 x 7.68 TB NVMe (64 TB usable after RAID,
about 2:1 reduction on mixed data)
1
$29,760.00
$29,760.00
HX5-SUP-5Y
Support, 24x7, 4-hour parts, 5 years
1
$14,980.00
$14,980.00
FRT-WG
White-glove freight, lift-gate
1
$1,180.00
$1,180.00
Total
$84,820.00
Lead time: 11 to 13 weeks after receipt of order. The factory is quoting the long end on NVMe drive packs at
the moment. Expedite is not offered on this line.
Terms: net 30 from shipment. Orders cannot be cancelled once they are accepted by the factory (normally 10
days). Flash pricing is moving monthly, so we are not able to extend this quote past the date shown; a new
quote will be at the price of the day.

--- page 2 of 5 ---
Scioto Trail Library Cooperative  |  Vendor quotes received, March 2026
Page 2
Northbank Technology Supply
4401 Equity Drive, Columbus, OH 43228  |  quotes@northbanktech.com
Quote NB-61878: virtualization hosts
Quote date: March 4, 2026    Valid through: April 30, 2026
Ship to: to be confirmed at order    Customer: Scioto Trail Library Cooperative (C-20417), tax-exempt certificate
on file
Part
Description
Qty
Unit
Extended
RX740-2S16
Rack server, 2 x 16-core, 768 GB, dual 25 GbE,
redundant power
3
$14,310.00
$42,930.00
RX-SUP-5Y
Support, next business day, 5 years
3
$1,350.00
$4,050.00
Total
$46,980.00
Lead time: 5 to 7 weeks after receipt of order.
Terms: net 30 from shipment. Freight included. Existing vSphere subscription (96 cores) covers this
configuration.
Northbank Technology Supply
4401 Equity Drive, Columbus, OH 43228  |  quotes@northbanktech.com
Quote NB-61879: firewalls and switches
Quote date: March 4, 2026    Valid through: April 30, 2026
Ship to: to be confirmed at order    Customer: Scioto Trail Library Cooperative (C-20417), tax-exempt certificate
on file
Part
Description
Qty
Unit
Extended
FG-210-HA
Firewall, high-availability pair, 3-year threat and support
bundle
1
$17,650.00
$17,650.00
SW-4825-R
Switch, 48-port 25 GbE, redundant power
2
$6,150.00
$12,300.00
OPT-KIT
Optics and cable kit
1
$1,500.00
$1,500.00
Total
$31,450.00
Lead time: 4 to 6 weeks after receipt of order.
Terms: net 30 from shipment. Freight included.

--- page 3 of 5 ---
Scioto Trail Library Cooperative  |  Vendor quotes received, March 2026
Page 3
Northbank Technology Supply
4401 Equity Drive, Columbus, OH 43228  |  quotes@northbanktech.com
Quote NB-61902: backup repository
Quote date: March 10, 2026    Valid through: July 31, 2026
Ship to: to be confirmed at order    Customer: Scioto Trail Library Cooperative (C-20417), tax-exempt certificate
on file
Part
Description
Qty
Unit
Extended
BR-12X16
Backup repository server, 12 x 16 TB, immutable storage
option, dual 25 GbE
1
$22,150.00
$22,150.00
BR-SUP-5Y
Support, next business day, 5 years
1
$2,650.00
$2,650.00
Total
$24,800.00
Lead time: 3 to 4 weeks after receipt of order.
Terms: net 30 from shipment. Freight included. Replaces the 2018 unit at Suite 240. Your current backup
subscription moves across with no change.

--- page 4 of 5 ---
Scioto Trail Library Cooperative  |  Vendor quotes received, March 2026
Page 4
Midstate Fiber Communications
Commercial Sales, 660 Morrison Road, Gahanna, OH 43230  |  orders@midstatefiber.com
Budgetary proposal MF-Q-11862: dedicated internet access
Date: March 3, 2026    Valid 60 days    Service address: Alum Creek Data Center, 2950 Refugee Road, Hall 2
Item
Term
Monthly
One-time
Dedicated internet access, 1 Gbps symmetrical, with /27 IPv4
block
36 months
$1,190.00
$1,500.00
Installation interval. 75 business days. The interval starts when Midstate holds both a signed order and the
data center’s LOA-CFA for the circuit. Federal holidays are not business days. Construction is required in the
Refugee Road vault, so we cannot offer an expedite at this address.
Addresses. WAN and LAN address blocks are assigned at circuit turn-up and shown on the completion notice.
Not included. Cross-connect fees charged by the data center, customer router, and inside wiring beyond the
meet-me room.
Service levels. 99.99% monthly availability; four-hour mean time to repair.

--- page 5 of 5 ---
Scioto Trail Library Cooperative  |  Vendor quotes received, March 2026
Page 5
Darbyville Asset Recovery
1725 Harmon Avenue, Columbus, OH 43223  |  pickups@darbyvillerecovery.com
Estimate DAR-2609: retired equipment, Suite 240, 577 West Rich Street
Date: March 9, 2026    Good for 2026    Based on the equipment list sent by A. Gordon (96 drives, 84 tapes, 14
chassis)
Option
What we do
Price
A. Pick up and recycle
De-rack, palletize, remove from building. Working items are tested and
resold; the rest is recycled.
$1,880.00
B. Pick up, shred and recycle
As A, and all drives and tapes are shredded on our truck at the dock
before they leave. Witness welcome. Certificate lists every serial
number. Includes pick-up $1,880.00, 96 drives at $38.00, 84 tapes at
$8.00.
$6,200.00
Please allow three weeks to book a truck in September. One full day on site for this quantity. Net 30 from
pick-up.
```
