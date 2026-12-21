# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT\_Environment\_2026-01-16.xlsx

[Open the file](inputs/IT_Environment_2026-01-16.xlsx) · Excel workbook, 13 KB

**Sheet: Platforms**

| Conway-Hale Supply Company: what we run |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| As of January 16, 2026. 1,940 employees, 68 branches (FL, GA, AL, SC), distribution centers (DCs) in Orlando, Tampa and Macon. |   |   |   |   |   |   |   |
| Area | Product | Version | Count | Unit | Where / used for | Owner | Notes |
| Endpoint | Windows 11 Enterprise | 25H2 | 90 | PCs | IT and Orlando office first ring | Ethan Campbell | Managed in Intune |
| Endpoint | Windows 11 Enterprise | 24H2 | 884 | PCs | Orlando office, branches, DCs | Ethan Campbell |   |
| Endpoint | Windows 11 Enterprise | 23H2 | 212 | PCs | Mostly branch counters in GA and SC | Ethan Campbell | Held back for the old counter receipt-printer driver; new driver passed testing in December |
| Endpoint | Windows 10 Enterprise | 22H2 + ESU year 1 | 26 | PCs | Branch warehouses | Ethan Campbell | Cannot run Windows 11; being replaced |
| Endpoint | PC firmware / Secure Boot | on, all models | 1212 | PCs | All of the PCs above | Ethan Campbell | 96 units are 2018 or older models whose makers no longer issue firmware. Windows diagnostic data is switched off by policy on all PCs. |
| Endpoint | macOS | 15 | 11 | laptops | Marketing | Ethan Campbell |   |
| Endpoint | Microsoft 365 Apps | Current Enterprise Channel | 1180 | PCs | All E3 users and shared counters | Ethan Campbell |   |
| Endpoint | Java runtime | Eclipse Temurin 17 and 21 | 74 | PCs and servers | Label design, two Tradeline utilities | Marvin Nguyen | Oracle JDK removed everywhere in 2023 |
| Microsoft 365 | Microsoft 365 E3 |   | 790 | licenses | Office staff, branch managers, sales | Ethan Campbell | Bought through reseller at list price; three-year term renews 2026-11-01, price held until then |
| Microsoft 365 | Microsoft 365 F3 |   | 1010 | licenses | Counter, warehouse, drivers | Ethan Campbell | Same agreement and renewal date as E3 |
| Microsoft 365 | Exchange Online / Teams / Teams Phone |   | 1800 | mailboxes | Company-wide | Ethan Campbell | Phones moved to Teams in 2024 |
| Microsoft 365 | SharePoint Online |   |   |   | Company-wide | Ethan Campbell | No SharePoint Server on premises |
| Microsoft 365 | Entra ID sign-in | P1 | 1800 | accounts | Company-wide | Ethan Campbell | Authenticator app for MFA; hardware keys for admins |
| Servers | Hyper-V hosts, Windows Server 2022 | 2022 | 14 | hosts | Orlando and Macon server rooms | Marvin Nguyen | Replaced VMware; last ESXi host retired August 2024 |
| Servers | Windows Server | 2022 | 52 | VMs | Orlando, Macon, Azure | Marvin Nguyen |   |
| Servers | Windows Server | 2019 | 38 | VMs | Orlando, Macon | Marvin Nguyen |   |
| Servers | Windows Server | 2016 | 11 | VMs | Orlando (8), Macon (3) | Marvin Nguyen | Three of these host the SQL Server 2016 instances below |
| Servers | SQL Server Standard | 2016 SP3 | 3 | instances | SQLORL04 Tradeline reporting; SQLORL07 vendor rebates; SQLMAC01 Macon labor tracking | Marvin Nguyen |   |
| Servers | SQL Server Standard | 2019 | 4 | instances | Tradeline production and test, HR, document imaging | Marvin Nguyen |   |
| Servers | SQL Server Standard | 2022 | 5 | instances | Data warehouse, pricing, fleet, credit, and web store | Marvin Nguyen |   |
| Servers | Portway Transfer Server (managed file transfer) | 9.2.4 | 1 | server | files.conwayhalesupply.com. Bank files, payroll, supplier price files | Marvin Nguyen | Reachable from the internet; web client is on |
| Servers | Strongbox Backup | 12.3 | 1 | server | All VMs, copy to Azure | Marvin Nguyen |   |
| Network | Bastion firewall and remote access gateway | 8.1.4 | 71 | units | 68 branches and 3 DCs | Silvia Sanders | All units on the same release since October |
| Network | Arrowpoint AX220 access points (Wi-Fi 6) | 10.7 | 540 | units | All sites | Silvia Sanders | Installed 2023; maker support runs to 2030 |
| Network | SD-WAN / branch internet |   | 71 | sites | All sites | Silvia Sanders |   |
| Network | Public TLS certificates |   | 24 | certificates | See Certificates sheet | Silvia Sanders | 15 from Northgate Trust, 9 from Let's Encrypt |
| Business apps | Corvane Tradeline ERP | 11.4 | 1350 | named users | Orders, inventory, purchasing, warehouse, finance | Alice Lawrence | Upgraded from 10.8 in May 2024. On our own servers. |
| Business apps | Tradeline Web Services (SOAP) | 11.4 | 4 | integrations | See Integrations sheet | Alice Lawrence |   |
| Business apps | HR and payroll | hosted | 1940 | employees | Company-wide | Alice Lawrence |   |
| Business apps | Document imaging | 7.1 | 1 | server | Accounts payable, proof of delivery | Alice Lawrence |   |
| Branch and warehouse | Kestrel K40 handhelds | Android 11 | 612 | units | Branch receiving and picking, Orlando DC | Rachel Rivera | Bought 2020-2022 |
| Branch and warehouse | Kestrel K52 handhelds | Android 13 | 140 | units | Tampa and Macon DCs | Rachel Rivera | Bought 2024 |
| Branch and warehouse | Counter barcode scanners, 2D imagers |   | 210 | units | Branches | Rachel Rivera | Read 1D and 2D codes |
| Branch and warehouse | Counter barcode scanners, laser |   | 58 | units | 29 branches | Rachel Rivera | Read 1D codes only |
| Branch and warehouse | Counter card readers | firmware 6.1 / 6.2 | 204 | units | 68 branches, 3 each | Rachel Rivera | Moving to 6.2 |
| Branch and warehouse | ShipRight ship stations | 5.8 | 9 | stations | Orlando, Tampa and Macon DCs, 3 each | Rachel Rivera | Rates and labels for LTL freight |
| Web | Web store on Azure Kubernetes Service | 1.33 | 2 | clusters | Production and staging; about 9% of company orders | Sean Guerrero |   |
| Web | ingress-nginx (installed by us, not the AKS add-on) | 1.12 | 2 | clusters | All web store and API traffic comes in through it | Sean Guerrero |   |
| Web | Web store services, .NET | 8 | 14 | services | Catalog, cart, pricing, account, order posting | Sean Guerrero |   |
| Web | EDI / AS2 gateway | hosted | 46 | trading partners | Suppliers and large contractors | Sean Guerrero | Two suppliers also require a client certificate, see Certificates sheet |

**Sheet: Integrations**

| No. | From | To | What it does | Method | Owner |
|---|---|---|---|---|---|
| INT-01 | Web store | Tradeline | Post orders | SOAP | Sean Guerrero |
| INT-02 | Web store | Tradeline | Price and stock lookup | REST | Sean Guerrero |
| INT-03 | ShipRight ship stations | Tradeline | Close shipments, write back freight cost | SOAP | Rachel Rivera |
| INT-04 | ShipRight ship stations | Gulf &amp; Piedmont Freight | LTL rates, labels, pickup requests | XML (legacy rating and label service) | Rachel Rivera |
| INT-05 | Web store | Gulf &amp; Piedmont Freight | Delivery estimate in cart | REST v3 | Sean Guerrero |
| INT-06 | EDI / AS2 gateway | Tradeline | Purchase orders, acknowledgments, invoices | SOAP | Sean Guerrero |
| INT-07 | Macon labor tracking | Tradeline | Pick counts by employee | SOAP | Alice Lawrence |
| INT-08 | Tradeline | Bank | Payments, positive pay | SFTP through Portway | Alice Lawrence |
| INT-09 | Suppliers | Pricing database | Price files | SFTP through Portway | Alice Lawrence |
| INT-10 | HR and payroll | Entra ID | Joiners and leavers | REST | Ethan Campbell |
| INT-11 | Tradeline | Data warehouse | Nightly load | SQL | Marvin Nguyen |
| INT-12 | Counter card readers | Tradeline | Payment confirmation | REST | Rachel Rivera |

**Sheet: Certificates**

| Name | Used for | Type | Issuer | Issued | Expires | Life (days) | Renewal | Owner |
|---|---|---|---|---|---|---|---|---|
| imaging.conwayhalesupply.com | Document imaging web access | Server | Northgate Trust | 2025-01-02 | 2026-02-03 | 397 | Manual | Silvia Sanders |
| remote.conwayhalesupply.com | Remote access gateway | Server | Northgate Trust | 2025-01-18 | 2026-02-19 | 397 | Manual | Silvia Sanders |
| files.conwayhalesupply.com | Portway Transfer Server | Server | Northgate Trust | 2025-01-26 | 2026-02-27 | 397 | Manual | Silvia Sanders |
| sts.conwayhalesupply.com | Sign-in for older applications | Server | Northgate Trust | 2025-02-05 | 2026-03-09 | 397 | Manual | Silvia Sanders |
| tradeline.conwayhalesupply.com | Tradeline web client | Server | Northgate Trust | 2025-02-23 | 2026-03-27 | 397 | Manual | Silvia Sanders |
| tlws.conwayhalesupply.com | Tradeline Web Services | Server | Northgate Trust | 2025-03-13 | 2026-04-14 | 397 | Manual | Silvia Sanders |
| guestwifi.conwayhalesupply.com | Guest Wi-Fi sign-in page | Server | Northgate Trust | 2025-03-29 | 2026-04-30 | 397 | Manual | Silvia Sanders |
| reports.conwayhalesupply.com | Reporting portal | Server | Northgate Trust | 2025-04-20 | 2026-05-22 | 397 | Manual | Silvia Sanders |
| edi-hartwell.conwayhalesupply.com | Identifies us to Hartwell Valve for EDI | Client | Northgate Trust | 2025-05-07 | 2026-06-08 | 397 | Manual | Silvia Sanders |
| mdm.conwayhalesupply.com | Handheld device management | Server | Northgate Trust | 2025-05-30 | 2026-07-01 | 397 | Manual | Silvia Sanders |
| rebates.conwayhalesupply.com | Vendor rebate portal | Server | Northgate Trust | 2025-06-15 | 2026-07-17 | 397 | Manual | Silvia Sanders |
| edi-dunmore.conwayhalesupply.com | Identifies us to Dunmore Pump for EDI | Client | Northgate Trust | 2025-07-20 | 2026-08-21 | 397 | Manual | Silvia Sanders |
| fleet.conwayhalesupply.com | Delivery tracking | Server | Northgate Trust | 2025-08-09 | 2026-09-10 | 397 | Manual | Silvia Sanders |
| helpdesk.conwayhalesupply.com | IT help desk | Server | Northgate Trust | 2025-09-27 | 2026-10-29 | 397 | Manual | Silvia Sanders |
| voice.conwayhalesupply.com | Teams Phone session border controller | Server | Northgate Trust | 2025-12-13 | 2027-01-14 | 397 | Manual | Silvia Sanders |
| www.conwayhalesupply.com | Public site | Server | Let's Encrypt | 2025-12-18 | 2026-03-18 | 90 | Automatic: cert-manager in AKS, renews at two-thirds of certificate life | Sean Guerrero |
| shop.conwayhalesupply.com | Web store | Server | Let's Encrypt | 2025-12-18 | 2026-03-18 | 90 | Automatic: cert-manager in AKS, renews at two-thirds of certificate life | Sean Guerrero |
| api.conwayhalesupply.com | Web store API | Server | Let's Encrypt | 2025-12-24 | 2026-03-24 | 90 | Automatic: cert-manager in AKS, renews at two-thirds of certificate life | Sean Guerrero |
| images.conwayhalesupply.com | Product images | Server | Let's Encrypt | 2026-01-02 | 2026-04-02 | 90 | Automatic: cert-manager in AKS, renews at two-thirds of certificate life | Sean Guerrero |
| staging.conwayhalesupply.com | Web store staging | Server | Let's Encrypt | 2026-01-06 | 2026-04-06 | 90 | Automatic: cert-manager in AKS, renews at two-thirds of certificate life | Sean Guerrero |
| careers.conwayhalesupply.com | Careers page | Server | Let's Encrypt | 2025-12-11 | 2026-03-11 | 90 | Automatic: scheduled script, renews every 60 days | Sean Guerrero |
| training.conwayhalesupply.com | Counter training site | Server | Let's Encrypt | 2025-12-11 | 2026-03-11 | 90 | Automatic: scheduled script, renews every 60 days | Sean Guerrero |
| specs.conwayhalesupply.com | Submittal sheets | Server | Let's Encrypt | 2025-12-11 | 2026-03-11 | 90 | Automatic: scheduled script, renews every 60 days | Sean Guerrero |
| events.conwayhalesupply.com | Contractor events | Server | Let's Encrypt | 2025-12-11 | 2026-03-11 | 90 | Automatic: scheduled script, renews every 60 days | Sean Guerrero |

## IT\_Leads\_Notes\_2026-01-15.docx

[Open the file](inputs/IT_Leads_Notes_2026-01-15.docx) · Word document, 38 KB

Thursday, January 15, 2026, 1:00 pm. Present: Susan Weber, Nicholas Porter, Silvia Sanders, Marvin Nguyen, Alice Lawrence, Rachel Rivera, Sean Guerrero, Ethan Campbell (notes).

#### Technology Watch items

##### Marvin Nguyen, servers and data

- Exchange Server 2016 management server switched off and removed on January 10. This can be closed.

- SQL Server 2016: two of the five instances moved in December. Three left: Tradeline reporting, vendor rebates, Macon labor. Rebates is next, in March.

- Windows Server 2016: still 11 virtual machines. Three go when the SQL moves finish. The other eight have no plan yet.

- Portway advisory came in yesterday. Update to 9.2.7 is booked for Saturday, January 31. Web client is still on because payroll uses it for uploads. Will talk to payroll about SFTP in the meantime.

##### Ethan Campbell, PCs and Microsoft 365

- Windows 10: down from 41 PCs to 26. The last replacements are due in February.

- Secure Boot: 96 older PCs listed. Not yet decided how we will roll out the new certificates to the rest. No tests run so far.

- Passkeys: trial with 25 IT staff starts February 2.

- Receipt-printer driver that held back Windows 11 23H2 PCs passed testing. Feature update can be scheduled.

##### Silvia Sanders, network and security

- Certificate inventory finished and added to the environment workbook. None of the Northgate certificates renew automatically today.

- Wi-Fi: nothing planned. The access points are fine.

##### Rachel Rivera, branch and warehouse

- Card readers: 61 of 68 branches done. The other seven are booked, last visit January 28.

- Ship stations: ShipRight 6.0 supports the new Gulf & Piedmont service and is out now. It needs installing on all nine stations. No dates set.

- Handhelds: has the Kestrel notice. Wants to look at K40 numbers by branch before saying anything about replacement.

##### Alice Lawrence, business applications

- Tradeline 12.0: no decision. Needs to work out with Sean, Rachel and Marvin what the SOAP removal means.

- Tampa Westshore branch manager forwarded a pitch from Plumbline AI. Told him not to send them any customer lists.

##### Sean Guerrero, web and integration

- A test build of the web store on .NET 10 is running in staging. Two of the 14 services done.

- Has not started on a replacement for ingress-nginx. Will look at the options.

#### Other

- Katherine Mason asked Susan what an "AI agent" is and whether branches should be talking to these vendors.

- Next meeting: Thursday, January 22, 1:00 pm.

## Tech\_Watch\_Clippings\_Jan2026.pdf

[Open the file](inputs/Tech_Watch_Clippings_Jan2026.pdf) · PDF, 18 KB

```
--- page 1 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 1
Tech Watch clippings
Saved to the board from December 12, 2025 to January 16, 2026. 26 items, oldest first.
1. Retirement of legacy XML rating and label service
Dec 15, 2025 | Email | Gulf & Piedmont Freight, Customer Technology
Customers using our legacy XML service for rates, labels and pickup requests must move to the REST v3 API. The
XML service will be switched off on February 27, 2026. After that date XML requests will return an error and no label
will print.
REST v3 covers every function in the XML service. Customers already on REST v3 do not need to do anything. If
you use packaged shipping software, ask your software supplier for a version that supports REST v3. Our records
show both XML and REST traffic on your account, GP-44718.
Ref. CT-2025-118
2. Shorter certificate lifetimes from March 15, 2026
Dec 16, 2025 | Email | Northgate Trust, Account Services
Under CA/Browser Forum ballot SC-081v3, every public certificate authority must shorten the maximum life of TLS
certificates:
March 15, 2026: 200 days
March 15, 2027: 100 days
March 15, 2029: 47 days
The period for which a domain check can be reused falls on the same dates, to 200, 100 and then 10 days.
Northgate will issue certificates of up to 398 days through March 14, 2026. Those certificates stay valid until they
expire. You may renew early; a renewal starts a new certificate from the day it is issued. Automated renewal using
the ACME protocol is included in your Business account (NT-20773) at no extra charge and works with common
Windows and Linux clients. Network appliances vary, so check with the maker.
Notice NT-N-0412
3. Counting the pipe yard with cameras and RFID
Dec 16, 2025 | Article | Distribution Floor magazine
A Midwest pipe, valve and fittings distributor has spent six months trying two ways of counting outdoor stock at three
branches. Fixed cameras with counting software were within 2 percent on bundled PVC and copper, but struggled
with loose lengths and after dark. RFID tags on bundles were more accurate, but somebody has to tag material that
suppliers ship untagged, and metal pipe interferes with cheaper tags.
The company plans to keep the cameras at the three branches and has not decided on a wider rollout. Its operations
director said the cameras cut a weekly yard count from five hours to one. The software maker quoted the magazine
$400 to $650 per camera per year, before installation.

--- page 2 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 2
4. Agent connection standard moves to the Linux Foundation
Dec 17, 2025 | Article | Enterprise Stack Weekly
The Model Context Protocol, the open standard that lets AI assistants and agents connect to other software, now
belongs to a neutral body. Anthropic, which published MCP in November 2024, has donated it to the new Agentic AI
Foundation, formed under the Linux Foundation in December.
MCP gives a common way for a program to tell an AI model what data it can read and what actions it can take. A
software maker builds one MCP server for its product, and any assistant that supports the protocol can use it.
OpenAI, Google and Microsoft all support it. Before MCP, each pairing of assistant and application needed its own
connector.
Neutral ownership makes the standard a safer bet for buyers. It does not settle how well any given connector
controls access. That remains up to whoever builds it and whoever sets it up.
5. Tradeline 12.0 release and 11.x support dates
Dec 18, 2025 | Email | Corvane Software, Customer Success
Tradeline 12.0 will be generally available on April 27, 2026. Release 12.1 is planned for the fourth quarter of 2026.
Support dates
11.2 and earlier: full support has ended
11.4: full support ends December 31, 2026. Sustaining support (no tax tables, no new fixes) runs to December 31,
2028
Main changes in 12.0
New warehouse task screens for Android handhelds (Android 12 or later)
Faster month-end close
SOAP Web Services are removed. All integrations must use the REST API, which has been available since 11.0
The database must be SQL Server 2019 or later
Your account: Conway-Hale Supply Company, release 11.4, on premises.
Bulletin CB-2025-31
6. Microsoft 365 commercial prices rise July 1, 2026
Dec 18, 2025 | Feed summary | Microsoft 365 blog
Microsoft will raise list prices for several commercial plans on July 1, 2026. Per user per month in US dollars:
Microsoft 365 E3: $36 to $39
Microsoft 365 E5: $57 to $60
Microsoft 365 F1: $2.25 to $3
Microsoft 365 F3: $8 to $10
Office 365 E3: $23 to $26
Customers partway through a term pay the new price from their next renewal. Microsoft says the increase reflects
added security, management and AI chat features, which will reach the plans during 2026.

--- page 3 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 3
7. SharePoint Server 2016 and 2019 support ends July 14, 2026
Dec 19, 2025 | Feed summary | Microsoft lifecycle
Extended support for SharePoint Server 2016 and SharePoint Server 2019 ends on July 14, 2026. There will be no
security updates after that date. Microsoft recommends SharePoint Server Subscription Edition or SharePoint
Online. SharePoint Online is not affected.
8. Certificate life going from 90 days to 45
Dec 22, 2025 | Feed summary | Let's Encrypt blog
Let's Encrypt will shorten its certificates ahead of the industry limit.
May 13, 2026: 45-day certificates available to those who opt in
February 10, 2027: the default falls from 90 days to 64
February 16, 2028: the default falls to 45 days
Most users will not need to act, but check how your client decides when to renew. A fixed interval of 60 days will not
be often enough. Let's Encrypt recommends renewing about two-thirds of the way through a certificate's life, or
using ACME Renewal Information (ARI) so that the server tells the client when.
9. Planning for the end of vSphere 8
Dec 23, 2025 | Article | Virtual Infrastructure News
General support for VMware vSphere 8 ends on October 11, 2027. Teams that expect to stay with VMware should
plan the move to version 9 during 2026, starting with a check of older hosts and storage adapters, some of which
version 9 no longer supports. Those planning to leave should allow 12 to 18 months for a few hundred virtual
machines.
10. AX700 series: Wi-Fi 7 for offices and warehouses
Jan 5, 2026 | Email | Arrowpoint Networks, Partner News
The AX700 series is now shipping. It adds Wi-Fi 7 features: channels up to 320 MHz wide in the 6 GHz band and
the use of two bands at once for steadier connections. Client devices must also support Wi-Fi 7 to benefit. To reach
full speed each access point needs a 2.5 Gb or faster switch port and 802.3bt power.
AX200 series customers, including AX220 owners, can run both series from the same controller on release 11.0.
AX200 series support continues to 2030. Trade-in credit is available until June 30, 2026.
11. Free updates for Oracle JDK 21 end in September
Jan 5, 2026 | Feed summary | Java licensing newsletter
Oracle JDK 21 can be used at no cost under its current terms until September 2026. Updates released after that fall
under the Oracle Technology Network license, and production use will normally need a paid subscription counted by
employee. Oracle JDK 25 is free under the no-fee terms until a year after the next long-term release. Other
OpenJDK builds, such as Temurin, Corretto and Zulu, are not affected.

--- page 4 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 4
12. K40 handheld: final security update
Jan 6, 2026 | Email | Kestrel Mobile, Product Lifecycle
The last security update for the Kestrel K40 will be released on September 30, 2026. The K40 will stay on Android
11; there will be no Android 12 release. Repair service and batteries will be available until September 30, 2028.
Devices will keep working after the final update. Customers with their own security or card-handling rules should
consider whether an unpatched device is acceptable on their network. The K52 (Android 13, with Android 14 and 15
updates planned) receives security updates until December 2030.
Lifecycle notice K40-LC-03
13. Reminder: Secure Boot certificates start to expire in June 2026
Jan 6, 2026 | Feed summary | Windows IT Pro blog
The Microsoft Secure Boot certificates issued in 2011, which nearly all Windows PCs made since 2012 rely on, start
to expire in June 2026. The one that signs the Windows boot loader expires in October 2026. They must be replaced
by the 2023 certificates.
A PC that misses the change will still start, and ordinary Windows updates will still install. It will no longer receive
security fixes for the early boot process, and may not trust newer boot software.
Most PCs can get the new certificates through Windows Update. Organizations that want Microsoft to manage the
rollout must opt in and allow at least the required level of diagnostic data. Those that do not can deploy the change
themselves with registry settings or Group Policy. Apply the latest firmware from the PC maker first, and test on a
few PCs of each model. Windows Server and virtual machines with Secure Boot on need attention too.
14. Client authentication to be removed from public TLS certificates
Jan 7, 2026 | Email | Northgate Trust, Account Services
Browser makers now require public TLS certificates to be used for servers only. From May 1, 2026 Northgate will no
longer include the client authentication purpose (extended key usage) in public TLS certificates, whether new,
renewed or reissued. Certificates issued before May 1 keep working as they do today until they expire.
This matters only if you present one of our certificates to prove your own identity to another organization's system,
known as mutual TLS. Ordinary websites are not affected. For mutual TLS, Northgate offers certificates from its
private-trust Partner Identity service. The other organization must add the Partner Identity root to its trusted list, so
allow time to arrange that.
Notice NT-N-0415
15. Six months to the end of SQL Server 2016 support
Jan 8, 2026 | Feed summary | Microsoft lifecycle
Extended support for SQL Server 2016 ends on July 14, 2026. Customers who cannot move in time may buy
Extended Security Updates for up to three years. These cover critical security fixes only. In-place upgrade from SQL
Server 2016 SP3 to SQL Server 2022 is supported.

--- page 5 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 5
16. Revised date: legacy XML service
Jan 9, 2026 | Email | Gulf & Piedmont Freight, Customer Technology
At the request of customers with peak-season change freezes, we have moved the switch-off of the legacy XML
rating and label service from February 27 to March 31, 2026. This replaces the date in our December 15 notice,
CT-2025-118. There will be no further extension. A test environment for REST v3 is open to all accounts.
Ref. CT-2026-004
17. ingress-nginx: three months left
Jan 9, 2026 | Article | Cloud Native Briefing
The Kubernetes project will retire ingress-nginx, one of the most widely used ways of bringing web traffic into a
cluster. Maintainers are giving it best-effort support until March 2026. After that there will be no releases, bug fixes
or security patches. Existing installations will go on running.
The project recommends moving to Gateway API or to another ingress controller. Its reasons are a shortage of
maintainers and features that have become hard to secure. Teams should list any custom annotations and
configuration snippets first, since these take the most work to convert. This notice concerns the community project,
ingress-nginx. The separate NGINX Ingress Controller from F5 continues. Azure's managed application routing
add-on will get critical security patches until November 2026.
18. Tradeline Assist and the MCP connector
Jan 12, 2026 | Email | Corvane Software, Product Marketing
Tradeline Assist is an AI assistant inside Tradeline. In 12.0 it answers questions about stock, orders and customers
using the signed-in user's own permissions. It can read records but cannot change them. Assist is included in 12.0
at no extra charge for the first year. The price after that has not been set.
The Tradeline MCP connector, planned for 12.1, will let outside AI agents work with Tradeline. Agents will be able to
look up stock and prices, and to create and change quotes and orders. Version one will use a single service account
for each connected agent. Per-user permissions and approval steps are on the roadmap with no date.
Customers on 11.4 can try both from March to June 2026 on a demonstration company that we host. No customer
data is needed. Reply to this email to ask for access.
19. Two-dimensional codes: where Sunrise 2027 stands
Jan 12, 2026 | Article | Barcode & Label Today
The industry target is for retail checkouts to read 2D codes as well as the familiar UPC by the end of 2027. UPC
codes are not being withdrawn, and most products will carry both for years.
Several large plumbing and electrical manufacturers have started to put GS1 QR codes on cartons, with batch
number and a link to installation sheets. Distributors need scanners that can read 2D codes and item files that can
take the extra data. Laser scanners cannot read 2D codes and cannot be upgraded to do so.

--- page 6 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 6
20. Windows 11 versions and end dates
Jan 13, 2026 | Feed summary | Windows release health
Version 23H2: Home and Pro ended November 11, 2025. Enterprise and Education end November 10, 2026.
Version 24H2: Home and Pro end October 13, 2026. Enterprise and Education end October 12, 2027.
Version 25H2: Home and Pro end October 12, 2027. Enterprise and Education end October 10, 2028.
PCs on 24H2 move to 25H2 with a small enablement package and one restart. PCs on 23H2 need a full feature
update.
21. Advisory BN-SA-2026-01: remote access gateway
Jan 13, 2026 | Email | Bastion Networks, Product Security
A flaw in the remote access gateway sign-in page could let an attacker who is not signed in restart the gateway.
Severity: high.
Affected: 7.2 through 8.0.6
Not affected: 8.1.0 and later
Fixed in: 8.0.7
We know of no attacks using this flaw.
22. Advisory PSA-2026-003: Portway Transfer Server web client
Jan 14, 2026 | Email | Portway Software, Security Response
A flaw in the web client could let someone who is not signed in read files that other users have uploaded. Severity:
critical.
Affected: 9.0.0 through 9.2.6
Fixed in: 9.2.7 and 9.3.1
Until you can upgrade: turn off the web client (Settings, Services, HTTPS client). SFTP is not affected and can stay
on.
We know of no attacks using this flaw so far. We will publish technical details on February 13, 2026, and ask
customers to upgrade before then. Updating from 9.2.x to 9.2.7 takes about 20 minutes and one service restart.
23. Quotes from emailed material lists in minutes
Jan 14, 2026 | Email | Plumbline AI, Sales
Contractors email your branches a material list, often a photo or a spreadsheet. Plumbline reads it, matches each
line to your item numbers, applies customer pricing and drafts the quote. Distributors using Plumbline report that 85
percent of lines match without help.
New for 2026: Plumbline Agent connects to your ERP through MCP. It can send the quote to the customer and turn
an accepted quote into an order with nobody touching it. You choose which steps need a person's approval.
We spoke with your Tampa Westshore branch last week and would welcome a call with your operations leadership.
Pricing starts at $149 per branch per month.

--- page 7 of 7 ---
Tech Watch board, saved Dec 12, 2025 to Jan 16, 2026
Page 7
24. Post-quantum: what to do in 2026
Jan 15, 2026 | Article | Enterprise Stack Weekly
NIST finished its first three post-quantum standards in August 2024. Its draft transition plan, IR 8547, would
discourage RSA-2048 and similar keys after 2030 and disallow them after 2035. Large browsers and content
networks already use a hybrid key exchange for much of their traffic, with no change by site owners. Public
certificates that use post-quantum signatures are still some way off.
For most companies the work this year is to know where encryption is used, and to ask suppliers of VPNs, file
transfer and hardware with long lives when they will support the new standards. Data that must stay secret past
2035 deserves attention first.
25. .NET 8 and .NET 9 both end on November 10, 2026
Jan 15, 2026 | Feed summary | .NET blog
.NET 8 (long-term support) and .NET 9 (standard support) both leave support on November 10, 2026. .NET 10,
released in November 2025, is the current long-term release and is supported until November 2028. Applications will
still run on an unsupported version but will get no security fixes. Container images for .NET 8 will no longer be
updated.
26. When the email gives the orders
Jan 16, 2026 | Article | Security Operations Digest
Prompt injection is at the top of the OWASP list of risks for applications built on large language models. A model
reads instructions and data in the same way, so text hidden in an email, a PDF or a web page can steer it. If the
model only writes a summary, the harm is a bad summary. If it can send mail, change records or place orders, the
harm is whatever its account is allowed to do.
No filter catches every attempt. Practitioners recommend giving an agent its own account with the fewest rights that
will do the job, starting with read-only access, requiring a person to approve anything that moves money or goods,
and keeping a log of every action that can be traced to a request.
```

## Technology\_Watch\_2025-12.docx

[Open the file](inputs/Technology_Watch_2025-12.docx) · Word document, 39 KB

Issue date: December 11, 2025. Prepared by Nicholas Porter for the IT leads and Katherine Mason.

#### In short

- Counter card readers must be on new firmware by January 31 or they stop taking cards. 38 of 68 branches are done. Branch managers should expect a 15-minute visit to each counter.

- One mail management server has been out of support since October. It comes out in early January. Nobody outside IT will notice.

- From March, the certificates that secure our websites and file transfers will last about half as long, so we will renew them twice as often. We are counting them now.

- Sign-in without passwords is ready for a small trial. This month's explainer covers it.

#### Act and Prepare

Act means we have work to do within 90 days. Prepare means there is a date within 12 months.

| **Rating**  | **What is changing**                                                     | **What it touches here**                                           | **Key date**        | **Owner and next step**                               |
|-------------|--------------------------------------------------------------------------|--------------------------------------------------------------------|---------------------|-------------------------------------------------------|
| **Act**     | Card processor requires reader firmware 6.2 (TW-25-19)                   | 204 readers at 68 branches. Readers left on 6.1 stop taking cards. | Jan 31, 2026        | Rachel Rivera: finish the remaining 30 branches       |
| **Act**     | Exchange Server 2016 is out of support (TW-25-15)                        | One server kept for managing mail settings                         | Passed Oct 14, 2025 | Marvin Nguyen: move management online, switch it off  |
| **Prepare** | Public TLS certificates limited to 200 days, later 100 and 47 (TW-25-09) | Northgate certificates, which we renew by hand once a year         | Mar 15, 2026        | Silvia Sanders: finish the certificate inventory      |
| **Prepare** | Secure Boot certificates from 2011 expire (TW-25-12)                     | All PCs. Older models may need firmware that is no longer made.    | June 2026           | Ethan Campbell: list older models                     |
| **Prepare** | SQL Server 2016 support ends (TW-25-06)                                  | 5 database instances                                               | Jul 14, 2026        | Marvin Nguyen: move two in December, the rest by June |
| **Prepare** | Windows 10 extended updates, year 1 ends (TW-25-10)                      | 41 PCs in branch warehouses                                        | Oct 13, 2026        | Ethan Campbell: replace as deliveries arrive          |

#### On the horizon

**Windows Server 2016 (TW-25-08).** Support ends January 12, 2027. We have 11 virtual machines on it, and several will go when their databases move.

**AI agents in business systems (TW-25-18).** Vendors now offer software that takes steps in an order or pricing system as well as answering questions. Alice Lawrence is collecting what Corvane and others plan.

**Tradeline 12.0 (TW-25-13).** Corvane has talked about it at user group meetings but has published no dates.

**2D barcodes (TW-25-04).** Retailers aim to read them at checkout by the end of 2027. Our 2D imagers are ready. The 58 laser scanners are not.

**Post-quantum cryptography (TW-25-03) and Wi-Fi 7 (TW-25-14).** No change this month.

#### Explainer: passkeys

A passkey replaces a password with a key stored on your phone, your PC or a small USB device. When you sign in, the website asks the device to prove it holds the key. You unlock the device with your face, fingerprint or PIN. Nothing is typed, and nothing secret is sent.

The benefit is protection from fake sign-in pages. A passkey works only with the site it was made for. If someone in a branch clicks a convincing link to a false Microsoft page, the passkey will not respond, and there is no password or code to give away. Our current phone app prompts help, but a person can still be tricked into approving one.

The difficulty for us is shared equipment. A passkey belongs to a person, and a warehouse handheld may pass through six people in a day. Small USB or tap-to-sign-in keys would work at counters, at around \$25 to \$50 each. Lost phones also need a recovery process that does not become the new weak point.

Microsoft 365 already supports passkeys on our licenses. We suggest starting with IT staff, who have their own devices and the most powerful accounts, and learning how recovery works before going further. Office staff would be next. Handhelds should wait.

#### Closed and not us

Closed: label printer TLS versions (TW-25-16), firmware pushed to all sites.

Looked at and set aside: PostgreSQL 13 end of life (none in use); Kestrel K30 end of repair (last units disposed of in 2023).

#### For discussion on December 11

- Can Branch Operations give Rachel a contact at each of the 30 remaining branches for the card reader visits?

- Who in IT should be in the first passkey trial?

## Technology\_Watch\_Log.xlsx

[Open the file](inputs/Technology_Watch_Log.xlsx) · Excel workbook, 11 KB

**Sheet: Open**

| Ref | Subject | Category | First logged | Rating last month | Rating | Key date | What it touches here | Owner | Next step | Last updated | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TW-25-03 | Post-quantum cryptography: replacing RSA and elliptic-curve encryption | Standards | 2025-02-13 | Watch | Watch | 2030 | Certificates, VPN, file transfer, EDI. Nothing to do until vendors ship it. | Silvia Sanders | Ask about it at vendor renewals | 2025-12-11 | NIST draft IR 8547 |
| TW-25-04 | 2D barcodes on product packaging (GS1 "Sunrise 2027") | Standards | 2025-02-13 | Watch | Watch | End of 2027 | 58 laser scanners at 29 branches read 1D codes only | Rachel Rivera | Buy 2D imagers only when scanners are replaced | 2025-12-11 | GS1 US |
| TW-25-06 | SQL Server 2016 support ends | Lifecycle | 2025-03-13 | Prepare | Prepare | 2026-07-14 | 5 instances | Marvin Nguyen | Move two in December, rest by June | 2025-12-11 | Microsoft |
| TW-25-08 | Windows Server 2016 support ends | Lifecycle | 2025-04-10 | Watch | Watch | 2027-01-12 | 11 VMs, some hosting SQL Server 2016 | Marvin Nguyen | Retire along with SQL Server moves where possible | 2025-12-11 | Microsoft |
| TW-25-09 | Public TLS certificates limited to shorter lives (200 days, then 100, then 47) | Standards | 2025-05-08 | Prepare | Prepare | 2026-03-15 | Northgate certificates, renewed by hand once a year | Silvia Sanders | Finish the certificate inventory | 2025-12-11 | CA/Browser Forum ballot SC-081v3 |
| TW-25-10 | Windows 10 extended security updates, year 1 ends | Lifecycle | 2025-05-08 | Prepare | Prepare | 2026-10-13 | 41 PCs in branch warehouses | Ethan Campbell | Replace PCs as deliveries arrive | 2025-12-11 | Microsoft |
| TW-25-12 | Secure Boot certificates from 2011 expire | Security | 2025-07-10 | Prepare | Prepare | June 2026 | All PCs; older models may need firmware their makers no longer issue | Ethan Campbell | List older models | 2025-12-11 | Microsoft |
| TW-25-13 | Corvane Tradeline 12.0 | Vendor change | 2025-08-14 | Watch | Watch |   | ERP, currently 11.4. No release or support dates published yet. | Alice Lawrence | Wait for the Corvane roadmap | 2025-12-11 | Corvane user group |
| TW-25-14 | Wi-Fi 7 access points | New technology | 2025-08-14 | Watch | Watch |   | 540 Wi-Fi 6 access points installed 2023 | Silvia Sanders | None | 2025-12-11 | Trade press |
| TW-25-15 | Exchange Server 2016 past end of support | Lifecycle | 2025-09-11 | Act | Act | 2025-10-14 | One server kept for managing mail settings | Marvin Nguyen | Move management to Exchange Online and switch it off | 2025-12-11 | Microsoft |
| TW-25-17 | Passkeys in place of passwords and app prompts | New technology | 2025-10-09 | Watch | Watch |   | 1,800 sign-in accounts; shared handhelds are the hard case | Ethan Campbell | Plan a small IT pilot | 2025-12-11 | Microsoft, FIDO Alliance |
| TW-25-18 | AI agents that work inside business systems | New technology | 2025-11-13 | Watch | Watch |   | Tradeline orders, pricing and quotes would be the first candidates | Alice Lawrence | Collect what Corvane and others are offering | 2025-12-11 | Trade press |
| TW-25-19 | Counter card readers must run firmware 6.2 | Vendor change | 2025-11-13 | Act | Act | 2026-01-31 | 204 readers at 68 branches. Readers on 6.1 stop taking cards after the date. | Rachel Rivera | 38 branches done; finish the rest | 2025-12-11 | Card processor notice |

**Sheet: Closed**

| Ref | Subject | Category | First logged | Owner | Closed | What was done |
|---|---|---|---|---|---|---|
| TW-25-01 | Legacy MFA and password-reset policies retired | Vendor change | 2025-01-09 | Ethan Campbell | 2025-09-11 | Moved to the Entra authentication methods policy in August |
| TW-25-02 | Old Azure AD PowerShell modules retired | Vendor change | 2025-01-09 | Ethan Campbell | 2025-06-12 | 11 scripts rewritten for Microsoft Graph |
| TW-25-05 | Card security standard PCI DSS 4.0.1, later-dated requirements | Standards | 2025-03-13 | Silvia Sanders | 2025-04-10 | In force March 31, 2025; covered in annual assessment |
| TW-25-07 | Skype retired | Vendor change | 2025-04-10 | Ethan Campbell | 2025-05-08 | Nobody using it |
| TW-25-11 | Bastion gateway 7.x end of support | Lifecycle | 2025-06-12 | Silvia Sanders | 2025-11-13 | All 71 units on 8.1.4 in October |
| TW-25-16 | Maker dropping old TLS versions on label printers | Vendor change | 2025-09-11 | Rachel Rivera | 2025-12-11 | Printer firmware pushed to all sites |

**Sheet: Not us**

| Issue | Subject | Source | Why it does not touch us |
|---|---|---|---|
| 2025-09-11 | Google Workspace storage changes | Google | We are on Microsoft 365 |
| 2025-09-11 | SAP mainstream maintenance dates | Trade press | ERP is Corvane Tradeline |
| 2025-10-09 | Oracle Database 19c support dates | Oracle | No Oracle databases |
| 2025-10-09 | Citrix gateway advisory | Trade press | No Citrix |
| 2025-11-13 | VMware partner program changes | Trade press | Last ESXi host retired August 2024 |
| 2025-11-13 | Jira Data Center end of sale | Atlassian | Help desk system is hosted, different product |
| 2025-12-11 | PostgreSQL 13 end of life | PostgreSQL project | No PostgreSQL in use |
| 2025-12-11 | Kestrel K30 end of repair | Kestrel Mobile | Last K30 units disposed of in 2023 |

**Sheet: Key**

| Term | How we use it |
|---|---|
| Purpose | Running list of outside technology changes that matter to Conway-Hale. Updated with each monthly Technology Watch. |
| Act | Needs work from us within 90 days of the issue date, because of a date or because something we run is exposed now. |
| Prepare | Touches something we run and has a date more than 90 days but no more than 12 months after the issue date. |
| Watch | Touches or could be useful to us, with no date or a date more than 12 months out. |
| Not us | Does not touch anything we run. Goes on the Not us sheet with the reason, and gets no TW number. |
| Key date | The first date the change affects us. If our contract sets a different date from the vendor's announcement, use ours. If the source gives only a month or year, enter that. |
| One line per subject | Several clippings on the same subject go on one line. |
| Numbers | TW, year first logged, next number. First new line in 2026 is TW-26-01. |
| Last month | When updating, copy the old rating to "Rating last month", then set the new rating. New lines show "New". |
| Closing | Finished lines move to the Closed sheet with the issue date and what was done. |
| Owner | The lead responsible for the product or integration it touches, as shown in the environment workbook. |
