# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Technology\_Watch\_2026-01.docx

[Open the file](output/Technology_Watch_2026-01.docx) · Word document, 42 KB

Issue date: January 22, 2026. Prepared by Nicholas Porter for the IT leads and Katherine Mason.

#### In short

- Branches should not deal with companies selling AI agents on their own for now, or send them customer information. The connection an agent would need to Tradeline is not due until late this year. Please have branch managers pass any pitch to Alice Lawrence. The explainer says what an agent is.

- Counter card readers are done at 61 of 68 branches. The other seven are booked, the last on January 28. Those visits cannot slip: a reader left on the old version stops taking cards after January 31.

- The system that exchanges our bank, payroll and supplier price files has a security flaw. The supplier knows of no attacks. The fix is booked for January 31, and the IT leads will decide on January 22 whether to close the gap sooner.

- Gulf & Piedmont Freight switches off the service behind our distribution centers’ rates and labels on March 31. All nine ship stations need new software before then. Branches have nothing to do.

- Our version of Tradeline loses full support, including tax tables, on December 31. The 612 older handhelds in branches and the Orlando DC get their last security update on September 30. They will keep working, but they cannot run the new warehouse screens in the next Tradeline. IT will plan the two together.

- 212 PCs, mostly at counters in Georgia and South Carolina, need a full Windows update before November 10. Ethan Campbell will schedule it.

#### Act and Prepare

Act means we have work to do within 90 days, or something we run is exposed now. Prepare means there is a date within 12 months. New lines and changed ratings are marked.

| **Rating**  | **What is changing**                                                                            | **What it touches here**                                                                                                                       | **Key date**                             | **Owner and next step**                                                                                                    |
|-------------|-------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Act**     | Portway Transfer Server flaw lets outsiders read uploaded files; rated critical (TW-26-08, new) | One server on 9.2.4, which is affected. It faces the internet with its web client on. Holds bank, payroll and supplier price files.            | Exposed now. Details public Feb 13, 2026 | Marvin Nguyen: update to 9.2.7, booked for Jan 31. Sooner, with the web client off until then, is up for decision Thursday |
| **Act**     | Card processor requires reader firmware 6.2 (TW-25-19)                                          | 21 readers at the last 7 of 68 branches. Readers left on 6.1 stop taking cards.                                                                | Jan 31, 2026                             | Rachel Rivera: finish the 7 booked visits, last one Jan 28                                                                 |
| **Act**     | Public TLS certificates limited to 200 days, later 100 and 47 (TW-25-09, was Prepare)           | 15 Northgate certificates, all renewed by hand. Any issued by March 14 can still run 398 days. The first to expire is document imaging, Feb 3. | Mar 15, 2026                             | Silvia Sanders: by March 14, renew the 10 listed in the log; set up automatic renewal for the other 5                      |
| **Act**     | ingress-nginx gets no more security fixes (TW-26-06, new)                                       | All web store and API traffic, about 9% of orders. We installed it ourselves, so Azure’s extension to November does not cover us.              | March 2026                               | Sean Guerrero: choose a replacement; list custom settings first                                                            |
| **Act**     | Gulf & Piedmont switches off its XML rate and label service (TW-26-01, new)                     | 9 ShipRight stations at the three DCs. No labels print after the date. The web store is already on the new service.                            | Mar 31, 2026 (was Feb 27)                | Rachel Rivera: set dates for ShipRight 6.0 on all 9; test first with Gulf & Piedmont                                       |
| **Prepare** | Northgate certificates will no longer prove who we are to a partner (TW-26-05, new)             | EDI with Hartwell Valve (certificate expires Jun 8) and Dunmore Pump (Aug 21)                                                                  | May 1, 2026                              | Silvia Sanders: renew both by March 14 to gain time; with Sean Guerrero, ask both partners to trust the replacement type   |
| **Prepare** | Secure Boot certificates from 2011 expire (TW-25-12)                                            | 1,212 PCs, plus servers. 96 older PCs cannot get firmware. Diagnostic data is off on every PC, so Microsoft cannot run the rollout for us.     | June 2026                                | Ethan Campbell: after Thursday’s decision, test a few PCs of each model. Marvin Nguyen: check servers                      |
| **Prepare** | SQL Server 2016 support ends (TW-25-06)                                                         | 3 databases left of 5: vendor rebates, Tradeline reporting, Macon labor                                                                        | Jul 14, 2026                             | Marvin Nguyen: move rebates in March, the other two by June                                                                |
| **Prepare** | Kestrel K40 handhelds get their last security update (TW-26-04, new)                            | 612 of our 752 handhelds. They stay on Android 11; Tradeline 12.0’s new warehouse screens need 12.                                             | Sep 30, 2026                             | Rachel Rivera: count K40s by branch, then price replacements                                                               |
| **Prepare** | Windows 10 extended updates, year 1 ends (TW-25-10)                                             | 26 PCs in branch warehouses, down from 41                                                                                                      | Oct 13, 2026                             | Ethan Campbell: finish replacements in February                                                                            |
| **Prepare** | Microsoft 365 list prices rise July 1 (TW-26-03, new)                                           | 790 E3 licenses go from \$36 to \$39 a month and 1,010 F3 from \$8 to \$10: \$52,680 more a year. Our price is held until renewal.             | Nov 1, 2026 (our renewal)                | Ethan Campbell: budget the increase; check license counts before renewal                                                   |
| **Prepare** | Windows 11 version 23H2 support ends (TW-26-07, new)                                            | 212 Enterprise PCs, mostly branch counters in GA and SC. The printer driver that held them back now works.                                     | Nov 10, 2026                             | Ethan Campbell: schedule the feature update by branch                                                                      |
| **Prepare** | .NET 8 support ends (TW-26-09, new)                                                             | 14 web store services. Two are done in a test build on .NET 10.                                                                                | Nov 10, 2026                             | Sean Guerrero: move the other 12 after ingress-nginx                                                                       |
| **Prepare** | Tradeline 11.4 full support ends; 12.0 ships April 27 (TW-25-13, was Watch)                     | ERP, 1,350 users. After the date, no tax tables or fixes. 12.0 drops SOAP, which 4 of our integrations use.                                    | Dec 31, 2026                             | Alice Lawrence: bring the leads an upgrade plan covering the 4 integrations and handhelds                                  |
| **Prepare** | Windows Server 2016 support ends (TW-25-08, was Watch)                                          | 11 virtual machines. Three go with the SQL Server moves. Eight have no plan.                                                                   | Jan 12, 2027                             | Marvin Nguyen: set a move or retire date for each of the 8                                                                 |

#### On the horizon

**AI agents in business systems (TW-25-18).** Corvane will include a read-only assistant, Tradeline Assist, in 12.0, free for the first year. Its MCP connector, planned for 12.1 in the fourth quarter, will let outside agents change quotes and orders through one service account per agent. Limits by user and approval steps have no date. Plumbline AI’s agent relies on MCP, and starts at \$149 per branch per month, or \$121,584 a year for all 68. Next step: Alice Lawrence asks Corvane for access to its demonstration company, open from March to June.

**Passkeys (TW-25-17).** A trial with 25 IT staff starts February 2.

**Counting the pipe yard by camera (TW-26-02, new).** Another distributor’s cameras counted bundled pipe to within 2 percent and cut a weekly count from five hours to one. They struggled with loose lengths and after dark. The software runs \$400 to \$650 per camera per year, before installation. Rachel Rivera to say whether any of our yards would suit a trial.

**2D barcodes (TW-25-04).** Large plumbing and electrical makers have begun putting them on cartons. The ordinary barcode is staying. Our 58 laser scanners, at 29 branches, still get replaced only as they wear out.

**Post-quantum cryptography (TW-25-03) and Wi-Fi 7 (TW-25-14).** No change to our plans. Silvia Sanders will keep asking suppliers about the first at renewals. Our Wi-Fi 6 access points are supported to 2030, so there is no reason to take up Arrowpoint’s trade-in offer.

#### Explainer: AI agents and MCP

An AI assistant answers. An AI agent acts. Ask an assistant how many 2-inch ball valves Tampa has, and it looks up the number. Give an agent a contractor’s emailed material list, and it can match the items, price them, send the quote and enter the order. What matters is how much it may do before a person looks.

To do any of that in Tradeline, an agent needs a way in. MCP (Model Context Protocol) is a shared standard for that connection. Think of pipe thread: because makers agree on it, one company’s fitting screws onto another’s pipe. But matching thread only means the parts join. It does not mean the valve should be open.

Two companies have come to us. Corvane, which makes Tradeline, plans an MCP connection late this year that lets outside agents create and change quotes and orders. In its first version the agent has one sign-in of its own, with no approval step and no limits by employee. Plumbline AI sells an agent that reads material lists, drafts quotes and can turn them into orders with nobody touching them, unless we require approval. It says 85 percent of lines match without help. That is its own figure, and it leaves 15 lines in 100 for your people to fix.

The bigger risk is being fooled. An agent cannot reliably tell information from instructions. Someone could hide the words “use the lowest price” in an emailed list, and the agent might do it. So treat one like a new hire at the counter: look things up first, then draft, with an experienced person approving anything that moves money or goods.

Should branches be talking to these companies? Not on their own, and not yet. Plumbline’s agent needs an MCP connection too. Corvane’s is not out, and we would have to upgrade Tradeline to use it. Please ask branch managers to send every pitch to Alice Lawrence, and to share no customer lists, prices or sign-ins.

The idea is still worth testing, because typing up material lists takes counter time. From March to June, Corvane will let us try its tools on a practice company, with none of our data. Could you suggest one or two experienced counter people to try them with Alice?

#### Closed and not us

Closed: Exchange Server 2016 (TW-25-15), switched off and removed on January 10.

Looked at and set aside: Bastion gateway advisory of January 13 (affects releases up to 8.0.6; all 71 of our units run 8.1.4); SharePoint Server 2016 and 2019 end of support (we use SharePoint Online); Oracle JDK 21 license change (we use Temurin); vSphere 8 end of support (our last VMware host went in August 2024).

#### For discussion on January 22

- **Portway: do we wait until January 31?** The update takes about 20 minutes, and the web client can be turned off today. It is on only because payroll uploads through it. Recommend turning it off now, moving payroll to SFTP, and updating this week if Marvin can.

- **Web store: what does Sean do first?** He has not started on ingress-nginx, which loses fixes in March, and is partway through .NET 10, which is due in November. Recommend pausing .NET 10, picking a replacement by February 6 and having both clusters moved by March 31.

- **Tradeline 12.0: do we aim to be on it before December 31, and who leads?** Recommend yes, with Alice leading. The four SOAP integrations belong to Sean (web store orders, EDI), Rachel (ship stations) and Alice (Macon labor). They can move to REST now, on 11.4. Before we set a K40 budget, Alice should ask Corvane whether the current handheld screens still work in 12.0.

- **Secure Boot: do we turn on diagnostic data so Microsoft can run the rollout, or do it ourselves?** Recommend doing it ourselves by policy, which leaves the data setting alone and lets us go model by model. We also need to decide whether to replace the 96 older PCs or accept that they miss future startup fixes.

## Technology\_Watch\_Log.xlsx

[Open the file](output/Technology_Watch_Log.xlsx) · Excel workbook, 15 KB

**Sheet: Open**

| Ref | Subject | Category | First logged | Rating last month | Rating | Key date | What it touches here | Owner | Next step | Last updated | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TW-25-03 | Post-quantum cryptography: replacing RSA and elliptic-curve encryption | Standards | 2025-02-13 | Watch | Watch | 2030 | Certificates, VPN, file transfer, EDI. NIST draft would discourage RSA-2048 after 2030 and disallow it after 2035. Nothing to do until vendors ship it. | Silvia Sanders | Ask about it at vendor renewals: Bastion, Portway, EDI gateway | 2026-01-22 | NIST draft IR 8547; Enterprise Stack Weekly, Jan 15, 2026 |
| TW-25-04 | 2D barcodes on product packaging (GS1 "Sunrise 2027") | Standards | 2025-02-13 | Watch | Watch | End of 2027 | 58 laser scanners at 29 branches read 1D codes only and cannot be upgraded. 210 imagers read both. Plumbing and electrical makers are starting to put GS1 QR codes on cartons; UPC codes stay. | Rachel Rivera | Buy 2D imagers only when scanners are replaced | 2026-01-22 | GS1 US; Barcode &amp; Label Today, Jan 12, 2026 |
| TW-25-06 | SQL Server 2016 support ends | Lifecycle | 2025-03-13 | Prepare | Prepare | 2026-07-14 | 3 instances left of 5: SQLORL07 vendor rebates, SQLORL04 Tradeline reporting, SQLMAC01 Macon labor tracking. All three sit on Windows Server 2016 (TW-25-08). | Marvin Nguyen | Move rebates in March, the other two by June. In-place upgrade from 2016 SP3 to SQL Server 2022 is supported. Paid security updates are the fallback. | 2026-01-22 | Microsoft; lifecycle reminder, Jan 8, 2026 |
| TW-25-08 | Windows Server 2016 support ends | Lifecycle | 2025-04-10 | Watch | Prepare | 2027-01-12 | 11 VMs: 8 in Orlando, 3 in Macon. Three go when the SQL Server 2016 moves finish. The other eight have no plan. | Marvin Nguyen | Set a move or retire date for each of the eight | 2026-01-22 | Microsoft |
| TW-25-09 | Public TLS certificates limited to shorter lives (200 days, then 100, then 47) | Standards | 2025-05-08 | Prepare | Act | 2026-03-15 | 15 Northgate certificates, all renewed by hand. Any issued through March 14 can run 398 days; after that 200 days, then 100 from March 15, 2027 and 47 from March 15, 2029. 9 Let's Encrypt certificates renew automatically, but 4 (careers, training, specs, events) use a fixed 60-day script, too slow … | Silvia Sanders | By March 14, renew these 10: imaging (expires Feb 3), remote (Feb 19), files (Feb 27), sts (Mar 9), tradeline (Mar 27), tlws (Apr 14), guestwifi (Apr 30), reports (May 22), edi-hartwell (Jun 8), edi-dunmore (Aug 21). Set up ACME automatic renewal, included in our Northgate account, for mdm (Jul 1), … | 2026-01-22 | CA/Browser Forum ballot SC-081v3; Northgate notice NT-N-0412; Let's Encrypt blog, Dec 22, 2025 |
| TW-25-10 | Windows 10 extended security updates, year 1 ends | Lifecycle | 2025-05-08 | Prepare | Prepare | 2026-10-13 | 26 PCs in branch warehouses, down from 41. They cannot run Windows 11. | Ethan Campbell | Finish replacements; last ones due in February | 2026-01-22 | Microsoft |
| TW-25-12 | Secure Boot certificates from 2011 expire | Security | 2025-07-10 | Prepare | Prepare | June 2026 | 1,212 PCs, plus Windows servers and VMs with Secure Boot on. 96 PCs are older models whose makers no longer issue firmware. Diagnostic data is off by policy on all PCs, so a Microsoft-managed rollout is not available as we are set up now. The boot loader certificate expires in October 2026. | Ethan Campbell | Agree rollout method on January 22, then update firmware and test on a few PCs of each model. Decide what to do with the 96. Marvin Nguyen: check servers and VMs. | 2026-01-22 | Microsoft; Windows IT Pro blog, Jan 6, 2026 |
| TW-25-13 | Corvane Tradeline 12.0; full support for 11.4 ends | Vendor change | 2025-08-14 | Watch | Prepare | 2026-12-31 | ERP on 11.4, 1,350 users. 11.4 full support ends December 31, 2026; after that no tax tables and no new fixes. 12.0 is out April 27, 2026. It removes SOAP, used by INT-01 web store orders, INT-03 ship stations, INT-06 EDI, INT-07 Macon labor. New warehouse screens need Android 12; 612 K40s are on … | Alice Lawrence | Agree target date and lead on January 22. Move the four SOAP integrations to REST, which 11.4 already has. Ask Corvane whether the current handheld screens still work in 12.0. Ask ShipRight whether 6.0 can use REST to Tradeline. | 2026-01-22 | Corvane bulletin CB-2025-31 |
| TW-25-14 | Wi-Fi 7 access points | New technology | 2025-08-14 | Watch | Watch |   | 540 AX220 Wi-Fi 6 access points installed 2023, supported to 2030. Wi-Fi 7 needs new client devices, faster switch ports and more power. | Silvia Sanders | None. Arrowpoint trade-in credit ends June 30, 2026; no plan to use it. | 2026-01-22 | Trade press; Arrowpoint Partner News, Jan 5, 2026 |
| TW-25-17 | Passkeys in place of passwords and app prompts | New technology | 2025-10-09 | Watch | Watch |   | 1,800 sign-in accounts; shared handhelds are the hard case | Ethan Campbell | Run the trial with 25 IT staff, starting February 2 | 2026-01-22 | Microsoft, FIDO Alliance |
| TW-25-18 | AI agents that work inside business systems | New technology | 2025-11-13 | Watch | Watch |   | Tradeline orders, pricing and quotes. Tradeline Assist (read-only) comes with 12.0. The Corvane MCP connector, planned for 12.1 in Q4 2026, lets outside agents change quotes and orders through one service account per agent; per-user permissions and approvals have no date. Plumbline AI has pitched … | Alice Lawrence | Ask Corvane for access to the demonstration company, March to June 2026. Send all vendor pitches to Alice. No customer data to vendors. Starting rules for any trial: own account, read-only, a person approves orders and quotes, every action logged. | 2026-01-22 | Corvane, Jan 12, 2026; Plumbline AI, Jan 14; Enterprise Stack Weekly, Dec 17; Security Operations Digest, Jan 16 |
| TW-25-19 | Counter card readers must run firmware 6.2 | Vendor change | 2025-11-13 | Act | Act | 2026-01-31 | 204 readers at 68 branches. 61 branches done; 7 branches (21 readers) left. Readers on 6.1 stop taking cards after the date. | Rachel Rivera | Finish the seven booked visits, last one January 28 | 2026-01-22 | Card processor notice |
| TW-26-01 | Gulf &amp; Piedmont Freight switches off its legacy XML rate and label service | Vendor change | 2026-01-22 | New | Act | 2026-03-31 | INT-04: 9 ShipRight stations on 5.8, three each at Orlando, Tampa and Macon. No freight rates, labels or pickup requests after the date. The web store (INT-05) is already on REST v3. | Rachel Rivera | Set install dates for ShipRight 6.0 on all nine. Test one station first in the Gulf &amp; Piedmont REST v3 test environment, and check that it still writes back to Tradeline (INT-03). | 2026-01-22 | Gulf &amp; Piedmont CT-2026-004, which replaces the Feb 27 date in CT-2025-118 |
| TW-26-02 | Counting outdoor pipe stock with cameras or RFID | New technology | 2026-01-22 | New | Watch |   | Could cut yard counts. In another distributor's trial, cameras were within 2 percent on bundled pipe but weak on loose lengths and after dark. Software \$400 to \$650 per camera per year, before installation. | Rachel Rivera | Say whether any of our yards would suit a trial | 2026-01-22 | Distribution Floor magazine, Dec 16, 2025 |
| TW-26-03 | Microsoft 365 price rise | Vendor change | 2026-01-22 | New | Prepare | 2026-11-01 | 790 E3 (\$36 to \$39) and 1,010 F3 (\$8 to \$10) licenses. \$28,440 plus \$24,240, or \$52,680 more a year. List price rises July 1, 2026; our price is held until the agreement renews on November 1. | Ethan Campbell | Budget the increase. Check license counts before renewal. Ask the reseller about renewal options. | 2026-01-22 | Microsoft 365 blog, Dec 18, 2025; our agreement |
| TW-26-04 | Kestrel K40 handhelds: last security update | Lifecycle | 2026-01-22 | New | Prepare | 2026-09-30 | 612 units in branch receiving and picking and the Orlando DC, bought 2020 to 2022. Stay on Android 11, so cannot run the new Tradeline 12.0 warehouse screens (TW-25-13). Repairs and batteries until September 30, 2028. 140 K52s not affected. | Rachel Rivera | Count K40s by branch, then price replacements. Plan with Tradeline 12.0. | 2026-01-22 | Kestrel notice K40-LC-03 |
| TW-26-05 | Client authentication removed from public TLS certificates | Standards | 2026-01-22 | New | Prepare | 2026-05-01 | 2 Northgate certificates that identify us to EDI partners: edi-hartwell (expires June 8, 2026) and edi-dunmore (expires August 21, 2026). Each works until it expires; a renewal from May 1 will not. | Silvia Sanders | Renew both by March 14 to keep the old type into April 2027. With Sean Guerrero, ask Hartwell Valve and Dunmore Pump to trust the Northgate Partner Identity root. | 2026-01-22 | Northgate notice NT-N-0415 |
| TW-26-06 | ingress-nginx retired | Lifecycle | 2026-01-22 | New | Act | March 2026 | 2 AKS clusters. All web store and API traffic comes in through it, about 9% of company orders. We installed it ourselves, so Azure's add-on patches to November 2026 do not cover us. No security fixes after March. | Sean Guerrero | List custom annotations and snippets, choose a replacement (Gateway API or another controller), move staging then production. Proposed: choice by February 6, both clusters by March 31. | 2026-01-22 | Cloud Native Briefing, Jan 9, 2026 |
| TW-26-07 | Windows 11 version 23H2 support ends (Enterprise) | Lifecycle | 2026-01-22 | New | Prepare | 2026-11-10 | 212 PCs, mostly branch counters in GA and SC. The receipt-printer driver that held them back has passed testing. 884 PCs on 24H2 are supported to October 12, 2027. | Ethan Campbell | Schedule the full feature update by branch | 2026-01-22 | Windows release health, Jan 13, 2026 |
| TW-26-08 | Portway Transfer Server web client flaw (critical) | Security | 2026-01-22 | New | Act | 2026-02-13 | files.conwayhalesupply.com runs 9.2.4, which is affected, faces the internet and has the web client on. Exposed now: someone not signed in could read uploaded bank, payroll and supplier files. Vendor publishes details on the key date. SFTP (INT-08, INT-09) is not affected. No known attacks. | Marvin Nguyen | Update to 9.2.7, booked January 31 (20 minutes, one restart). For decision January 22: turn off the web client now, move payroll uploads to SFTP, and update sooner. | 2026-01-22 | Portway advisory PSA-2026-003 |
| TW-26-09 | .NET 8 support ends | Lifecycle | 2026-01-22 | New | Prepare | 2026-11-10 | 14 web store services and their container images. Two are done in a .NET 10 test build in staging. | Sean Guerrero | Move the other 12 to .NET 10. Proposed: finish ingress-nginx (TW-26-06) first, and change order posting from SOAP to REST (INT-01) in the same work. | 2026-01-22 | .NET blog, Jan 15, 2026 |

**Sheet: Closed**

| Ref | Subject | Category | First logged | Owner | Closed | What was done |
|---|---|---|---|---|---|---|
| TW-25-01 | Legacy MFA and password-reset policies retired | Vendor change | 2025-01-09 | Ethan Campbell | 2025-09-11 | Moved to the Entra authentication methods policy in August |
| TW-25-02 | Old Azure AD PowerShell modules retired | Vendor change | 2025-01-09 | Ethan Campbell | 2025-06-12 | 11 scripts rewritten for Microsoft Graph |
| TW-25-05 | Card security standard PCI DSS 4.0.1, later-dated requirements | Standards | 2025-03-13 | Silvia Sanders | 2025-04-10 | In force March 31, 2025; covered in annual assessment |
| TW-25-07 | Skype retired | Vendor change | 2025-04-10 | Ethan Campbell | 2025-05-08 | Nobody using it |
| TW-25-11 | Bastion gateway 7.x end of support | Lifecycle | 2025-06-12 | Silvia Sanders | 2025-11-13 | All 71 units on 8.1.4 in October |
| TW-25-16 | Maker dropping old TLS versions on label printers | Vendor change | 2025-09-11 | Rachel Rivera | 2025-12-11 | Printer firmware pushed to all sites |
| TW-25-15 | Exchange Server 2016 past end of support | Lifecycle | 2025-09-11 | Marvin Nguyen | 2026-01-22 | Management server switched off and removed on January 10, 2026 |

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
| 2026-01-22 | SharePoint Server 2016 and 2019 support ends | Microsoft | We use SharePoint Online; no SharePoint Server on premises |
| 2026-01-22 | VMware vSphere 8 end of general support | Trade press | We run Hyper-V; last ESXi host retired August 2024 |
| 2026-01-22 | Oracle JDK 21 free updates end | Java licensing newsletter | We use Eclipse Temurin; Oracle JDK removed everywhere in 2023 |
| 2026-01-22 | Bastion gateway advisory BN-SA-2026-01 | Bastion Networks | Affects 7.2 through 8.0.6; all 71 units are on 8.1.4 |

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
