# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-STD-014\_Email\_Quarantine\_and\_Filtering.docx

[Open the file](inputs/IT-STD-014_Email_Quarantine_and_Filtering.docx) · Word document, 40 KB

| **Standard**   | **Owner**                  | **Rev** | **Effective** |
|----------------|----------------------------|---------|---------------|
| **IT-STD-014** | Diane Crawford, IT Manager | 4       | 7/23/2026     |

#### 1. Scope

All mail to @rinconvalleymech.com held by Microsoft 365. Users get a quarantine notice but cannot release anything themselves. Only IT releases mail.

#### 2. Weekly review

Every Monday IT reviews everything held the previous Monday through Sunday, Tucson time. Microsoft exports are in UTC. Every held message gets one decision. Held mail expires after 30 days.

#### 3. Decisions

| **Decision** | **Use it for**                                                                                                                                                                                                                                    |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RELEASE**  | Legitimate business mail that meets section 4.                                                                                                                                                                                                    |
| **REFER**    | Any message from a registered partner that asks us to change bank, ACH or remittance details, however genuine it looks. It stays in quarantine. The Controller calls the partner at the phone number on file, then tells IT to release or delete. |
| **DELETE**   | Phishing, impersonation, malware and scams, whatever verdict Microsoft gave them. Blocked file types. Archives from anyone not marked for plan sets.                                                                                              |
| **LEAVE**    | Ordinary spam, marketing and anything else that does not meet section 4 but is not dangerous. Let it expire.                                                                                                                                      |
| **NONE**     | Already released before the review.                                                                                                                                                                                                               |

#### 4. What can be released

- Registered senders. The sender is Active in the partner and sender register, the content fits what they do for us, and the message passes composite authentication (CompAuth pass).

- Registered senders using a service. A CompAuth failure is acceptable only where the register shows that partner, or us, sending through that service and the mail came from that service.

- Public mailboxes. Customer enquiries to service@ and job applications to hr@ from people we do not know, if CompAuth passes, there are no links, and any attachment is a PDF, Word document or photo.

- Requested mail. Anyone else, if the recipient has a ticket saying they expect it and CompAuth passes. This includes newsletters.

- Staff personal addresses. Only if that person has confirmed the address in a ticket. Otherwise treat it as impersonation.

- Archives (zip, 7z, rar). Only from partners marked Y under Plan sets in the register.

- Malware verdicts and blocked file types are never released. If the sender is genuine, they can upload the file to drop.rinconvalleymech.com, where it is scanned.

#### 5. Filter changes

**Allowing.** When two or more legitimate messages from the same sender were held in the review week, fix the filter so it stops. Count the ones already released. If only one was held, release it and leave the filter alone.

- Only for senders Active in the register, or a staff personal address confirmed in a ticket. A ticket asking for a whitelist does not change this.

- Make the fix at the control that held the mail. Use the single address wherever that control takes one, and a domain only where it does not or where the domain itself is what was matched. The archive rule's exceptions are kept by domain.

- Sender allow entries are set to drop off 45 days after last use.

- High confidence phish cannot be allowed by an entry. Release the message and mark it "Submit to Microsoft" in the review sheet. It is submitted from the portal when it is released.

**Blocking.**

- A domain made to look like ours, a registered partner's or a registered platform's: block the domain, no expiry, even for one message.

- Forged mail using our real address or a registered partner's real address: block that address and sending infrastructure as a spoof pair, even for one message. Never put our domain or a partner's real domain in the sender block list.

- Other phishing that reached three or more mailboxes in the week from one address: block that address for 90 days.

- Nothing else. No entries for ordinary spam, for malware or for phishing from addresses seen once or twice.

Do not use the allowed and blocked sender lists inside the anti-spam policy, do not bypass filtering with a mail flow rule, and do not allow a free mail domain. Thresholds and file types are changed only at the quarterly policy review.

#### 6. Review sheet

Excel, one row per held message, named quarantine_review\_ and the Monday date. Columns, in this order:

Network message ID; Received (Tucson time); From; Recipients; Subject; Held as; Decision; Reason (a few words); Ticket; Filter change (the change number from the script, or Submit to Microsoft).

#### 7. Change scripts

- Filter changes are made by Exchange Online PowerShell script, not in the portal. One script per review, named filter_changes\_ and the Monday date.

- Number each change and give the reason in a comment. Where the cmdlet takes a note, include the review date and the ticket number if there is one.

- Print the affected settings before and after, for the change record.

- Existing entries stay as they are unless the change is about them.

#### Revision history

| **Rev** | **Date**  | **Change**                                                             |
|---------|-----------|------------------------------------------------------------------------|
| **4**   | 7/23/2026 | Controller call-back added for bank changes. Staff personal addresses. |
| **3**   | 2/19/2026 | Archive rule and plan set exceptions. File drop.                       |
| **2**   | 9/8/2025  | Moved changes from the portal to scripts.                              |
| **1**   | 4/14/2025 | First issue.                                                           |

## email\_events\_2026-09-14\_to\_09-20.csv

[Open the file](inputs/email_events_2026-09-14_to_09-20.csv) · CSV table, 51 KB

| Timestamp | NetworkMessageId | RecipientEmailAddress | SenderDisplayName | SenderFromAddress | SenderMailFromAddress | AuthenticationDetails | BulkComplaintLevel | ThreatTypes | DetectionMethods | AttachmentNames | UrlDomains | LatestDeliveryLocation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-14T09:14:55Z | ce817c49-a2df-4887-a5b8-d41938a72af3 | purchasing@rinconvalleymech.com | Purchasing Dept | procure@omexa-trading.com | procure@omexa-trading.com | {"SPF":"fail","DKIM":"none","DMARC":"none","CompAuth":"none"} | 0 | Malware | {"Malware": \["File detonation"\]} | RFQ\_2026-0914.doc |   | Quarantine |
| 2026-09-14T11:10:32Z | 7ce21cfe-e9f9-4f74-a24c-d7e9473629e2 | info@rinconvalleymech.com | Rank Higher SEO | hello@rankhigher-local.com | hello@rankhigher-local.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 3 | Spam | {"Spam": \["General filter"\]} |   | rankhigher-local.com | Quarantine |
| 2026-09-14T12:00:37Z | 2ffd722c-d276-4746-8b6e-0895506d0607 | ichavez@rinconvalleymech.com | RVM Safety Training | safety@rinconvalleymech.com | notify@trailheadlms.com | {"SPF":"pass","DKIM":"none","DMARC":"fail","CompAuth":"fail"} | 2 | Phish | {"Phish": \["Spoof intra-org"\]} |   | rvm.trailheadlms.com | Quarantine |
| 2026-09-14T12:00:58Z | 9bb4860c-765c-45df-8da2-8eeec5c6bc5c | warehouse@rinconvalleymech.com | RVM Safety Training | safety@rinconvalleymech.com | notify@trailheadlms.com | {"SPF":"pass","DKIM":"none","DMARC":"fail","CompAuth":"fail"} | 2 | Phish | {"Phish": \["Spoof intra-org"\]} |   | rvm.trailheadlms.com | Quarantine |
| 2026-09-14T13:03:32Z | 4c386356-734d-4f83-adf1-d95631c743ae | ap@rinconvalleymech.com | Old Pueblo Pipe &amp; Supply A/R | ar@oldpueblopipe.com | bounces@mta2.paperlanebilling.com | {"SPF":"pass","DKIM":"pass","DMARC":"fail","CompAuth":"fail"} | 1 | Phish | {"Phish": \["Spoof external domain"\]} | INV\_311874.pdf | view.paperlanebilling.com | Inbox/folder |
| 2026-09-14T13:44:55Z | 83e27409-f6ad-4524-ab19-64c3d50efb37 | service@rinconvalleymech.com | Contractor Leads Pro | deals@contractorleadspro.net | deals@contractorleadspro.net | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 7 | Spam | {"Spam": \["Bulk"\]} |   | contractorleadspro.net | Quarantine |
| 2026-09-14T14:12:03Z | bd950d23-c8b9-4661-8d8d-37f94cdf1683 | estimating@rinconvalleymech.com | BidTrellis Invitations | invites@bidtrellis.com | bounce-4471@mail.bidtrellis.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | app.bidtrellis.com | Inbox/folder |
| 2026-09-14T15:22:17Z | 040d94a8-f5f7-48f7-aec6-8c580f24227b | cbutler@rinconvalleymech.com | Voice Mail Notice | notify@voxnote-delivery.com | notify@voxnote-delivery.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Fingerprint matching"\]} | VM\_playback.htm |   | Quarantine |
| 2026-09-14T15:22:45Z | 6ec993b9-4a86-4102-ae9a-35a4bb8b34c0 | service@rinconvalleymech.com | Voice Mail Notice | notify@voxnote-delivery.com | notify@voxnote-delivery.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Fingerprint matching"\]} | VM\_playback.htm |   | Quarantine |
| 2026-09-14T15:23:54Z | bdced1eb-88b5-4976-bd84-a535a9ded8fb | info@rinconvalleymech.com | Voice Mail Notice | notify@voxnote-delivery.com | notify@voxnote-delivery.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Fingerprint matching"\]} | VM\_playback.htm |   | Quarantine |
| 2026-09-14T15:25:49Z | ebb2ec90-8377-4a71-ba7c-a2a6fece15f7 | purchasing@rinconvalleymech.com | Voice Mail Notice | notify@voxnote-delivery.com | notify@voxnote-delivery.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Fingerprint matching"\]} | VM\_playback.htm |   | Quarantine |
| 2026-09-14T16:05:39Z | 72aa1c0f-28c4-48db-bc2e-7020884c08c6 | warehouse@rinconvalleymech.com | ToolCrate Outlet | sale@toolcrateoutlet.com | sale@toolcrateoutlet.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 6 | Spam | {"Spam": \["Bulk"\]} |   | shop.toolcrateoutlet.com | Quarantine |
| 2026-09-14T16:48:57Z | 5b8cb981-880f-463d-bcfe-68cfbc49d56f | job2607@rinconvalleymech.com | Santa Rita Crane Dispatch | dispatch@santaritacrane.com | dispatch@santaritacrane.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 1 | Spam | {"Spam": \["Advanced filter"\]} | Lift\_plan\_2607.pdf |   | Quarantine |
| 2026-09-14T17:02:02Z | 0f02540d-34d0-4670-8612-098b6dc927bc | mfox@rinconvalleymech.com | Marilyn Pruitt | mpruitt@rinconvalley-mech.com | mpruitt@rinconvalley-mech.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Impersonation domain"\]} |   |   | Quarantine |
| 2026-09-14T17:33:04Z | c3476dd1-e6ed-4e74-8d54-438ece51150e | lcastillo@rinconvalleymech.com | BuildTech Webinars | events@buildtechwebinars.com | events@buildtechwebinars.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 6 | Spam | {"Spam": \["Bulk"\]} |   | register.buildtechwebinars.com | Quarantine |
| 2026-09-14T18:51:19Z | 59c1e889-ae1d-4379-8017-7d85cf94d8b6 | purchasing@rinconvalleymech.com | Desertaire Supply Quotes | quotes@desertaire-supply.com | quotes@desertaire-supply.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 1 | Spam | {"Spam": \["Advanced filter"\]} | Q-88213.pdf |   | Inbox/folder |
| 2026-09-14T19:09:47Z | 5e7f0770-8b9a-49dc-81ec-22b072badad2 | warehouse@rinconvalleymech.com | Parcel Desk | tracking@parcel-holdnotice.com | tracking@parcel-holdnotice.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["URL malicious reputation"\]} |   | parcel-holdnotice.com | Quarantine |
| 2026-09-14T19:57:49Z | 6c7db03b-d202-4a81-a18f-86ee0986a718 | mfox@rinconvalleymech.com | Fastlane Business Capital | funding@fastlanebizcap.com | funding@fastlanebizcap.com | {"SPF":"fail","DKIM":"none","DMARC":"none","CompAuth":"none"} | 5 | Spam | {"Spam": \["Advanced filter"\]} |   | fastlanebizcap.com | Quarantine |
| 2026-09-14T20:40:04Z | f1137929-2dbc-4e6c-90e4-4eb5d26a477c | estimating@rinconvalleymech.com | BidTrellis Invitations | invites@bidtrellis.com | bounce-4471@mail.bidtrellis.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | app.bidtrellis.com | Quarantine |
| 2026-09-14T20:40:04Z | f1137929-2dbc-4e6c-90e4-4eb5d26a477c | lcastillo@rinconvalleymech.com | BidTrellis Invitations | invites@bidtrellis.com | bounce-4471@mail.bidtrellis.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | app.bidtrellis.com | Quarantine |
| 2026-09-14T21:19:08Z | 34f5b148-7203-490b-b895-0c982362c935 | ap@rinconvalleymech.com | OfficeNest | promo@officenest-deals.com | promo@officenest-deals.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 7 | Spam | {"Spam": \["Bulk"\]} |   | officenest-deals.com | Quarantine |
| 2026-09-14T22:36:13Z | cb5c4849-6f24-4b05-8610-feeaf0f25217 | job2618@rinconvalleymech.com | Linden &amp; Ames Transmittals | transmittals@lindenames.com | transmittals@lindenames.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 |   |   | 2618\_M-IFC\_2026-09-14.zip |   | Quarantine |
| 2026-09-14T22:48:09Z | d6388dc6-65c8-4f1e-85b8-279d6af88038 | purchasing@rinconvalleymech.com | Ning Li | sales7@hzductfans.cn | sales7@hzductfans.cn | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 1 | Spam | {"Spam": \["Advanced filter"\]} | Catalog\_fans.pdf |   | Quarantine |
| 2026-09-14T23:20:32Z | 94c5e36a-40eb-4873-b6ae-d8a18a148073 | estimating@rinconvalleymech.com | Southwest PlanVault | addenda@swplanvault.com | return@swplanvault.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 4 | Spam | {"Spam": \["Bulk"\]} |   | www.swplanvault.com | Quarantine |
| 2026-09-15T00:15:56Z | ea2c7dca-16eb-4070-9171-2ebb86809941 | service@rinconvalleymech.com | R. Delgadillo | rdelgadillo.tuc@gmail.com | rdelgadillo.tuc@gmail.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Spam | {"Spam": \["General filter"\]} |   |   | Quarantine |
| 2026-09-15T02:32:18Z | c5771580-1746-4ef0-9895-daadc9409360 | hr@rinconvalleymech.com | J Arvizu | jarvizu.hvac@gmail.com | jarvizu.hvac@gmail.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Spam | {"Spam": \["General filter"\]} | Arvizu\_resume.pdf |   | Quarantine |
| 2026-09-15T03:41:56Z | 837ef291-9f67-445f-a3ce-2cb0f0fbc5d0 | mfox@rinconvalleymech.com | Marilyn Pruitt | mpruitt.home@gmail.com | mpruitt.home@gmail.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Impersonation user"\]} | Bonding letter - MP edits.docx |   | Quarantine |
| 2026-09-15T06:48:46Z | f39ac368-c017-4d38-847d-7257a505d623 | warehouse@rinconvalleymech.com | Security Team | team@harborlinefreight-ops.com | team@harborlinefreight-ops.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Advanced filter"\]} | enroll\_qr.png |   | Quarantine |
| 2026-09-15T08:55:42Z | b41aa841-09f1-45b9-aba9-74662fa5a7e2 | ap@rinconvalleymech.com | Accounts | accounts@delvinshipping.net | accounts@delvinshipping.net | {"SPF":"fail","DKIM":"none","DMARC":"none","CompAuth":"none"} | 0 | Malware | {"Malware": \["File reputation"\]} | SWIFT\_copy.js |   | Quarantine |
| 2026-09-15T10:37:04Z | c9f6606d-47e1-4717-ae54-0a0725a96374 | info@rinconvalleymech.com | Email Lists USA | data@verifiedlists-usa.com | data@verifiedlists-usa.com | {"SPF":"fail","DKIM":"none","DMARC":"none","CompAuth":"none"} | 4 | Spam | {"Spam": \["General filter"\]} |   |   | Quarantine |
| 2026-09-15T11:30:54Z | dfebd221-fcbe-4bf9-a614-a848f93c15de | ichavez@rinconvalleymech.com | Desert Mechanical Monthly | news@desertmechmonthly.com | b-8827@send.desertmechmonthly.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 6 | Spam | {"Spam": \["Bulk"\]} |   | www.desertmechmonthly.com | Quarantine |
| 2026-09-15T12:00:12Z | 79143605-83ee-42ba-8d45-57eb555fce87 | kweber@rinconvalleymech.com | RVM Safety Training | safety@rinconvalleymech.com | notify@trailheadlms.com | {"SPF":"pass","DKIM":"none","DMARC":"fail","CompAuth":"fail"} | 2 | Phish | {"Phish": \["Spoof intra-org"\]} |   | rvm.trailheadlms.com | Quarantine |
| 2026-09-15T12:00:19Z | 62ae4e17-9e2a-44cc-99b4-30bdc0c14b86 | cbutler@rinconvalleymech.com | RVM Safety Training | safety@rinconvalleymech.com | notify@trailheadlms.com | {"SPF":"pass","DKIM":"none","DMARC":"fail","CompAuth":"fail"} | 2 | Phish | {"Phish": \["Spoof intra-org"\]} |   | rvm.trailheadlms.com | Quarantine |
| 2026-09-15T12:15:07Z | bfe8a1fd-9acb-4231-881e-252f7e308ee4 | thill@rinconvalleymech.com | HR Compass Daily | daily@hrcompassdaily.com | daily@hrcompassdaily.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | www.hrcompassdaily.com | Quarantine |
| 2026-09-15T13:02:28Z | 117da3ce-18ef-48c7-bbd5-ff82ab34b82e | ap@rinconvalleymech.com | Old Pueblo Pipe &amp; Supply A/R | ar@oldpueblopipe.com | bounces@mta2.paperlanebilling.com | {"SPF":"pass","DKIM":"pass","DMARC":"fail","CompAuth":"fail"} | 1 | Phish | {"Phish": \["Spoof external domain"\]} | INV\_311902.pdf | view.paperlanebilling.com | Quarantine |
| 2026-09-15T13:37:26Z | 52a2e85a-1f43-434c-8a82-99238543c004 | mpruitt@rinconvalleymech.com | AZ Contractor License Renewals | renewals@azroc-renewals.com | renewals@azroc-renewals.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Advanced filter"\]} |   | azroc-renewals.com | Quarantine |
| 2026-09-15T13:37:45Z | 6ea2af33-41be-4754-89a2-cb0578853bc1 | info@rinconvalleymech.com | AZ Contractor License Renewals | renewals@azroc-renewals.com | renewals@azroc-renewals.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Advanced filter"\]} |   | azroc-renewals.com | Quarantine |
| 2026-09-15T14:50:24Z | 22eb1959-ff39-433a-ba75-ad7dc4171f80 | service@rinconvalleymech.com | Front Office | office@sabinopediatricdental.com | office@sabinopediatricdental.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 0 | Spam | {"Spam": \["Advanced filter"\]} |   |   | Quarantine |
| 2026-09-15T15:05:21Z | a5ec79b6-d1be-45fc-92f0-9d5b26eae19d | estimating@rinconvalleymech.com | BidTrellis Invitations | invites@bidtrellis.com | bounce-4471@mail.bidtrellis.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | app.bidtrellis.com | Quarantine |
| 2026-09-15T15:31:25Z | 72810c26-b2f5-425e-95bf-6c70fde959b5 | estimating@rinconvalleymech.com | SkyMap Drones | team@skymapdrones.io | team@skymapdrones.io | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | skymapdrones.io | Quarantine |
| 2026-09-15T16:10:19Z | 1b9e250e-dc3e-430d-bdfd-1cca53bc47a5 | mfox@rinconvalleymech.com | Voice Mail Notice | notify@voxnote-delivery.com | notify@voxnote-delivery.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Fingerprint matching"\]} | VM\_playback.htm |   | Quarantine |
| 2026-09-15T16:11:10Z | 16ef4e3e-62a0-4ac5-bd52-8ae3b684c58f | hr@rinconvalleymech.com | Voice Mail Notice | notify@voxnote-delivery.com | notify@voxnote-delivery.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Fingerprint matching"\]} | VM\_playback.htm |   | Quarantine |
| 2026-09-15T16:57:36Z | 99cddea8-d439-4eca-94e3-db4fa61b9913 | purchasing@rinconvalleymech.com | Uniform Depot West | offers@uniformdepotwest.com | offers@uniformdepotwest.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 6 | Spam | {"Spam": \["Bulk"\]} |   | uniformdepotwest.com | Quarantine |
| 2026-09-15T17:09:04Z | cd8e891d-62d7-4e6b-8b73-ac24d0030efa | job2611@rinconvalleymech.com | Vega Alta Document Control | docs@vegaaltacontractors.com | docs@vegaaltacontractors.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 0 |   |   | VA\_2611\_ASI-07.zip |   | Quarantine |
| 2026-09-15T17:14:15Z | 9a037272-839e-4fcf-9e62-24b36a1dbdea | ap@rinconvalleymech.com | Old Pueblo Pipe &amp; Supply | ar@oldpueblopipes.com | ar@oldpueblopipes.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Advanced filter"\]} | ACH\_Update\_Form.pdf |   | Quarantine |
| 2026-09-15T18:22:41Z | 2765b1e5-35b7-4b86-8975-160296be5a65 | purchasing@rinconvalleymech.com | Rincon Valley Metals - Orders | orders@rinconvalleymetals.com | orders@rinconvalleymetals.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 1 | Phish | {"Phish": \["Impersonation domain"\]} | Ack\_55218.pdf |   | Quarantine |
| 2026-09-15T18:35:59Z | e6f88ddc-3d66-4932-91d3-aedae57c66c3 | thill@rinconvalleymech.com | PeakHire Staffing | bd@peakhirestaffing.com | bd@peakhirestaffing.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 3 | Spam | {"Spam": \["General filter"\]} |   |   | Quarantine |
| 2026-09-15T19:30:40Z | 45459319-446e-48b3-af9a-84f7dd3ee685 | mfox@rinconvalleymech.com | PayDraw Notifications | noreply@paydraw.app | em@mail.paydraw.app | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 2 | Phish | {"Phish": \["URL detonation reputation"\]} |   | secure.paydraw.app | Quarantine |
| 2026-09-15T20:08:12Z | 13a768bd-573d-4756-8c84-62910b909efb | ichavez@rinconvalleymech.com | Catalina Controls &amp; Automation | support@catalinacontrols.com | support@catalinacontrols.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Malware | {"Malware": \["File type block"\]} | CC900\_Updater\_4.2.1.exe |   | Quarantine |
| 2026-09-15T21:02:22Z | a4f6113c-a35e-444e-8426-50d70c8a03e3 | mpruitt@rinconvalleymech.com | CoolTech Expo 2026 | info@cooltechexpo.com | info@cooltechexpo.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 6 | Spam | {"Spam": \["Bulk"\]} |   | cooltechexpo.com | Quarantine |
| 2026-09-15T21:26:19Z | 539653bd-0495-46f1-9693-189d416e4189 | submittals@rinconvalleymech.com | K. Lowry (via Shared File) | klowry@tritonlandsurveys.com | klowry@tritonlandsurveys.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["URL detonation"\]} |   | tritonls.files-viewer.net | Quarantine |
| 2026-09-15T22:19:14Z | 51491e7f-003b-44a2-bbe2-504a6ea93053 | cbutler@rinconvalleymech.com | Margaret Fox | mfox@rinconvalleymecn.com | mfox@rinconvalleymecn.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Impersonation domain"\]} |   |   | Quarantine |
| 2026-09-15T22:44:08Z | abfc6b14-be79-478e-a63d-2f33ec04e006 | cbutler@rinconvalleymech.com | Margaret Fox | mfox@rinconvalleymecn.com | mfox@rinconvalleymecn.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Impersonation domain"\]} | Wire\_details.pdf |   | Quarantine |
| 2026-09-15T23:05:00Z | 1c792008-3c67-49a5-a5fa-66a4deb07792 | job2611@rinconvalleymech.com | Copperline Test &amp; Balance | reports@copperlinetab.com | reports@copperlinetab.com | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 1 | Spam | {"Spam": \["General filter"\]} | TAB\_prelim\_2611.pdf |   | Quarantine |
| 2026-09-15T23:40:10Z | 88a468ab-6623-42ff-ba98-aadb7770cff0 | dispatch@rinconvalleymech.com | Lumen Fleet GPS | hello@lumenfleetgps.com | hello@lumenfleetgps.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 5 | Spam | {"Spam": \["Bulk"\]} |   | lumenfleetgps.com | Quarantine |
| 2026-09-16T00:58:29Z | d18d1bc7-7668-4acd-bee0-d505a44f1429 | info@rinconvalleymech.com | Web Design Offer | raj@pixelgrovestudio.in | raj@pixelgrovestudio.in | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 2 | Spam | {"Spam": \["General filter"\]} |   |   | Quarantine |
| 2026-09-16T03:18:20Z | 22acd1d9-e523-47b7-9200-2bc3e235f051 | hr@rinconvalleymech.com | Danielle K | dkendrick.weld@yahoo.com | dkendrick.weld@yahoo.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Spam | {"Spam": \["Advanced filter"\]} | resume 2026.docx; weld certs.pdf |   | Quarantine |
| 2026-09-16T04:10:13Z | 097dc874-0624-4b94-ac90-9f2abebf6d62 | mpruitt@rinconvalleymech.com | Marilyn Pruitt | mpruitt.home@gmail.com | mpruitt.home@gmail.com | {"SPF":"pass","DKIM":"pass","DMARC":"pass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["Impersonation user"\]} | Agenda 9-16.docx |   | Quarantine |
| 2026-09-16T05:33:43Z | 626b9d99-c09f-4a57-a504-91826f374f9e | hr@rinconvalleymech.com | Career Applicant | apply@workseek-mail.net | apply@workseek-mail.net | {"SPF":"pass","DKIM":"none","DMARC":"bestguesspass","CompAuth":"pass"} | 0 | Phish | {"Phish": \["File detonation reputation"\]} | Resume\_view.htm |   | Quarantine |

… (106 more rows in the original file)

## exo\_filter\_settings\_2026-09-21.txt

[Open the file](inputs/exo_filter_settings_2026-09-21.txt) · text, 7 KB

```
**********************
PowerShell transcript start
Start time: 20260921071804
Username: RVM\dcrawford
Machine: RVM-ADM01
**********************

PS C:\Scripts> Get-HostedContentFilterPolicy "RVM Inbound" | Format-List

Name                             : RVM Inbound
Enabled                          : True
SpamAction                       : Quarantine
HighConfidenceSpamAction         : Quarantine
PhishSpamAction                  : Quarantine
HighConfidencePhishAction        : Quarantine
BulkSpamAction                   : Quarantine
BulkThreshold                    : 4
MarkAsSpamBulkMail               : On
QuarantineRetentionPeriod        : 30
SpamQuarantineTag                : RVMNotifyOnly
BulkQuarantineTag                : RVMNotifyOnly
PhishQuarantineTag               : RVMNotifyOnly
HighConfidencePhishQuarantineTag : AdminOnlyAccessPolicy
AllowedSenders                   : {}
AllowedSenderDomains             : {}
BlockedSenders                   : {}
BlockedSenderDomains             : {}
ZapEnabled                       : True
SpamZapEnabled                   : True
PhishZapEnabled                  : True
WhenChanged                      : 6/11/2026 4:12:08 PM

PS C:\Scripts> Get-HostedContentFilterRule | Format-Table Name,State,Priority,RecipientDomainIs

Name        State   Priority RecipientDomainIs
----        -----   -------- -----------------
RVM Inbound Enabled 0        {rinconvalleymech.com}

PS C:\Scripts> Get-AntiPhishPolicy "RVM Anti-Phish" | Format-List

Name                                : RVM Anti-Phish
Enabled                             : True
PhishThresholdLevel                 : 2
EnableTargetedUserProtection        : True
TargetedUsersToProtect              : {Marilyn Pruitt;mpruitt@rinconvalleymech.com, Margaret Fox;mfox@rinconvalleymech.com, Crystal Butler;cbutler@rinconvalleymech.com, Tamika Hill;thill@rinconvalleymech.com, Lars Castillo;lcastillo@rinconvalleymech.com}
TargetedUserProtectionAction        : Quarantine
EnableOrganizationDomainsProtection : True
EnableTargetedDomainsProtection     : False
TargetedDomainsToProtect            : {}
TargetedDomainProtectionAction      : Quarantine
EnableMailboxIntelligence           : True
EnableMailboxIntelligenceProtection : True
MailboxIntelligenceProtectionAction : MoveToJmf
ExcludedSenders                     : {l.castillo.baseball@outlook.com}
ExcludedDomains                     : {rinconvalleyministorage.com}
EnableSpoofIntelligence             : True
AuthenticationFailAction            : Quarantine
HonorDmarcPolicy                    : True
DmarcQuarantineAction               : Quarantine
DmarcRejectAction                   : Reject
EnableUnauthenticatedSender         : True
EnableFirstContactSafetyTips        : True
WhenChanged                         : 7/23/2026 9:40:51 AM

PS C:\Scripts> Get-MalwareFilterPolicy "RVM Malware" | Format-List

Name             : RVM Malware
EnableFileFilter : True
FileTypeAction   : Quarantine
FileTypes        : {ace, apk, app, appx, ani, arj, bat, cab, cmd, com, deb, dex, dll, docm, elf, exe, hta, img, iso, jar, jnlp, js, lnk, msi, ps1, reg, scr, vbs, vhd, wsf, xlsm, xz, z}
QuarantineTag    : AdminOnlyAccessPolicy
ZapEnabled       : True
WhenChanged      : 2/19/2026 2:05:33 PM

PS C:\Scripts> Get-SafeAttachmentPolicy "RVM Safe Attachments" | Format-List

Name          : RVM Safe Attachments
Enable        : True
Action        : Block
QuarantineTag : AdminOnlyAccessPolicy
Redirect      : False
WhenChanged   : 2/19/2026 2:11:17 PM

PS C:\Scripts> Get-TransportRule | Format-Table Priority,Name,State,Mode

Priority Name                                  State   Mode
-------- ----                                  -----   ----
0        RVM - External sender banner          Enabled Enforce
1        RVM - Copier relay                    Enabled Enforce
2        RVM - Quarantine archive attachments  Enabled Enforce
3        RVM - Block external auto-forward     Enabled Enforce

PS C:\Scripts> Get-TransportRule "RVM - Quarantine archive attachments" | Format-List

Name                            : RVM - Quarantine archive attachments
State                           : Enabled
Mode                            : Enforce
Priority                        : 2
Comments                        : Archives only from firms that send us plan sets. See IT-STD-014 s.5. DC 2/2026
FromScope                       : NotInOrganization
AttachmentExtensionMatchesWords : {zip, 7z, rar}
ExceptIfSenderDomainIs          : {pantanoeng.com, kesslerdunn.com, copperlinetab.com, montroseridge.com}
Quarantine                      : True
StopRuleProcessing              : False
SetAuditSeverity                : Medium
WhenChanged                     : 5/6/2026 10:22:47 AM

PS C:\Scripts> Get-TenantAllowBlockListItems -ListType Sender | Format-Table Action,Value,ExpirationDate,RemoveAfter,LastModifiedDateTime,Notes -AutoSize

Action Value                        ExpirationDate RemoveAfter LastModified Notes
------ -----                        -------------- ----------- ------------ -----
Allow  noreply@fieldtally.com                      45          6/29/2026    Timecard approvals held as bulk. HD-20377
Allow  service@gilavalleyboiler.com                45          8/24/2026    2 held wk of 8/17. HD-20804
Block  rinconvalley-mech.com                                   3/9/2026     Lookalike of ours. HD-19215
Block  rinconvalleymech.co                                     3/9/2026     Lookalike of ours. HD-19215
Block  montroseridge-bids.com                                  5/18/2026    Lookalike of Montrose Ridge
Block  statement@qbpay-notices.net  10/18/2026                 7/20/2026    Phish, 7 mailboxes, wk of 7/13
Block  hr-team@benefits-open.org    11/1/2026                  8/3/2026     Phish, 5 mailboxes, wk of 7/27
Block  fax@efaxline-docs.com        11/29/2026                 8/31/2026    Phish, 4 mailboxes, wk of 8/24

PS C:\Scripts> Get-TenantAllowBlockListSpoofItems | Format-Table SpoofedUser,SendingInfrastructure,SpoofType,Action -AutoSize

SpoofedUser                  SendingInfrastructure    SpoofType Action
-----------                  ---------------------    --------- ------
payroll@rinconvalleymech.com ledgerpointpay.com       Internal  Allow
billing@rinconvalleymech.com 193-ptr.mailvps-host.net Internal  Block

PS C:\Scripts> Get-SpoofIntelligenceInsight | Format-Table SpoofedUser,SendingInfrastructure,MessageCount,LastSeen,SpoofType,Action -AutoSize

SpoofedUser                  SendingInfrastructure MessageCount LastSeen  SpoofType Action
-----------                  --------------------- ------------ --------  --------- ------
safety@rinconvalleymech.com  trailheadlms.com      6            9/18/2026 Internal  Block
hr@rinconvalleymech.com      hostbrix.net          5            9/16/2026 Internal  Block
ar@oldpueblopipe.com         paperlanebilling.com  5            9/18/2026 External  Block
billing@tanqueverdeinsul.com paperlanebilling.com  1            9/16/2026 External  Block
dispatch@santaritacrane.com  cloudpeg.net          1            9/16/2026 External  Block
payroll@rinconvalleymech.com ledgerpointpay.com    3            9/18/2026 Internal  Allow

**********************
PowerShell transcript end
End time: 20260921072111
**********************
```

## helpdesk\_release\_requests.csv

[Open the file](inputs/helpdesk_release_requests.csv) · CSV table, 4 KB

| TicketNo | Opened | Requester | Category | Summary | Description | TechNotes | Status | AssignedTo |
|---|---|---|---|---|---|---|---|---|
| HD-20931 | 2026-09-14 09:15 | Crystal Butler | Email - quarantine | Voicemail in quarantine | Got a quarantine notice for a voicemail from this morning. Might be a vendor calling me back. Can you release it? |   | Open | Jason Olson |
| HD-20934 | 2026-09-14 10:42 | Lars Castillo | Email - quarantine | BidTrellis invites not reaching estimating | The Grant Rd medical office invitation is on the BidTrellis site but it never hit the estimating inbox. Third week running. We can't be finding bids by luck. Can these come straight through? | KW 9/14: released the Grant Rd one. The rest will keep getting held. | Open | Jason Olson |
| HD-20938 | 2026-09-14 11:20 | Crystal Butler | Email - quarantine | Old Pueblo Pipe invoices missing | Old Pueblo moved to an online billing system this month and I have not had one invoice from them by email since. Their A/R says they go out every morning around 6. | KW 9/14: released 311874 from quarantine so she could pay it. Same thing will happen tomorrow - leaving open. | Open | Jason Olson |
| HD-20940 | 2026-09-14 13:25 | Kai Weber | Email - quarantine | Walk-up: purchasing waiting on Desertaire quote | Purchasing needed Q-88213 for an order going out today. | KW 9/14: released it. Nothing changed on the filter. | Closed | Kai Weber |
| HD-20944 | 2026-09-15 08:15 | Marilyn Pruitt | Email - quarantine | My own email from home is being blocked | I sent the bonding letter to Margaret last night from home and she never got it. The address is mpruitt.home@gmail.com, that is me and it's the only one I use. Please make it stop. |   | Open | Jason Olson |
| HD-20947 | 2026-09-15 08:50 | Tamika Hill | Email - quarantine | Safety training reminders not showing up | People say they never got their Trailhead assignments. Trailhead says they were sent. Heat illness training has to be done by 9/30. |   | Open | Jason Olson |
| HD-20951 | 2026-09-15 09:05 | Tamika Hill | Email - quarantine | Applicants going to quarantine | Two applicants told me they emailed hr@ and heard nothing. Most of them write from Gmail. Can we just whitelist gmail.com? Please release any from this week. |   | Open | Jason Olson |
| HD-20953 | 2026-09-15 13:50 | Ingrid Chavez | Email - quarantine | Catalina Controls update file | Catalina sent the CC-900 updater for our RTU controllers and it got blocked. The techs need it for a PM on Thursday 9/24. |   | Open | Jason Olson |
| HD-20958 | 2026-09-16 08:40 | Ingrid Chavez | Email - quarantine | Trade newsletter | I signed up for Desert Mechanical Monthly and the September one is in quarantine. I'd like to read the A2L piece. No rush. |   | Open | Jason Olson |
| HD-20960 | 2026-09-16 11:30 | Crystal Butler | Email - quarantine | Release Arroyo Rental letter | Quarantine notice shows a letter from Arroyo Equipment Rental about new bank details. Please release so I can update them before the next check run. |   | Open | Jason Olson |
| HD-20963 | 2026-09-16 13:15 | Lars Castillo | Email - quarantine | Kessler-Dunn RFP | There's an RFP from Kessler-Dunn in quarantine with a link to a bid site. I didn't know they had one. Can you let it through? |   | Open | Jason Olson |
| HD-20966 | 2026-09-16 17:20 | Lars Castillo | Email - quarantine | Linden &amp; Ames drawings never arrive | Linden &amp; Ames say they have sent two transmittals on 2618 this week. Job mailbox has nothing. We are laying out sleeves off old drawings. |   | Open | Jason Olson |
| HD-20969 | 2026-09-17 09:30 | Lars Castillo | Email - quarantine | New pump rep - Cholla Bend Hydronics | We're pricing Green Valley Clinic with Cholla Bend. I asked them for selections and both emails are stuck. Please release and whitelist them. |   | Open | Jason Olson |
| HD-20972 | 2026-09-17 13:10 | Margaret Fox | Email - quarantine | PayDraw notices | Kessler-Dunn's payment portal says it has emailed me twice this week about draw 6 on 2607. I need the lien waiver signed by Wednesday. |   | Open | Jason Olson |
| HD-20975 | 2026-09-17 15:05 | Ingrid Chavez | Email - quarantine | School district schedule | Facilities at Ocotillo Wash Unified just told me on the phone they sent the fall break PM schedule. Not in my inbox or junk. |   | Open | Jason Olson |

## partner\_sender\_register.xlsx

[Open the file](inputs/partner_sender_register.xlsx) · Excel workbook, 11 KB

**Sheet: Partners**

| Partner register - suppliers, subs, engineers, GCs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Accounting (partners) and IT (platforms). Last updated 9/11/2026. |   |   |   |   |   |   |   |   |   |   |
| ID | Name | Type | Status | Email domain | Usual sending addresses | Bills sent through | Plan sets (zip) | Phone on file | Last checked | Notes |
| P-1007 | Agua Caliente Boiler Works | Subcontractor | Inactive | aguacalienteboiler.com | office@ |   | N | 520-555-0120 | 2026-01-11 | Closed 2025 |
| P-1014 | Altar Valley Builders | GC | Inactive | altarvalleybuilders.com | bids@ |   | N | 520-555-0187 | 2026-01-07 |   |
| P-1020 | Arroyo Equipment Rental | Rental | Active | arroyorents.com | ar@, reservations@ |   | N | 520-555-0134 | 2026-04-04 | Lifts, trenchers |
| P-1030 | Avra Valley Filter | Supplier | Active | avravalleyfilter.com | orders@ |   | N | 520-555-0160 | 2026-04-03 | Standing monthly order |
| P-1036 | Baboquivari Concrete Coring | Subcontractor | Active | babocoring.com | office@ |   | N | 520-555-0131 | 2026-05-10 |   |
| P-1042 | Barrio Sign &amp; Print | Supplier | Active | barriosignprint.com | orders@ |   | N | 520-555-0113 | 2026-06-09 | Tags, plan prints |
| P-1048 | Benson Highway Auto Parts | Supplier | Active | bensonhwyparts.com | ar@ |   | N | 520-555-0163 | 2026-02-03 |   |
| P-1057 | Cactus Fleet &amp; Upfit | Service | Active | cactusfleetupfit.com | service@, billing@ |   | N | 520-555-0103 | 2026-07-04 |   |
| P-1062 | Canyon del Oro Plumbing Wholesale | Supplier | Active | cdoplumbingwholesale.com | ar@, will-call@ |   | N | 520-555-0156 | 2026-03-09 |   |
| P-1070 | Catalina Controls &amp; Automation | Supplier | Active | catalinacontrols.com | support@, sales@ |   | N | 520-555-0186 | 2026-01-03 | CC-900 RTU controllers |
| P-1078 | Cienega Pump &amp; Motor | Service | Active | cienegapump.com | shop@ |   | N | 520-555-0145 | 2026-06-07 | Rewinds |
| P-1086 | Copperline Test &amp; Balance | Subcontractor | Active | copperlinetab.com | reports@ |   | Y | 520-555-0162 | 2026-06-11 | TAB on 2607, 2611 |
| P-1091 | Cortaro Uniform Service | Service | Active | cortarouniform.com | routes@, billing@ |   | N | 520-555-0158 | 2026-08-03 |   |
| P-1095 | Desertaire Supply Co. | Supplier | Active | desertaire-supply.com | quotes@, ap-ar@ |   | N | 520-555-0123 | 2026-05-09 | Packaged units, VRF |
| P-1107 | Dos Cabezas Drafting | Service | Inactive | doscabezascad.com | drawings@ |   | N | 520-555-0192 | 2026-01-03 | Work moved in-house 1/2026 |
| P-1109 | Gila Refrigerant Recovery | Service | Active | gilarefrigerant.com | certs@ |   | N | 520-555-0140 | 2026-05-11 | Reclaim certs |
| P-1121 | Gila Valley Boiler Service | Subcontractor | Active | gilavalleyboiler.com | service@ |   | N | 520-555-0136 | 2026-08-06 |   |
| P-1128 | Ironwood Commissioning | Engineer | Active | ironwoodcx.com | cx@ |   | N | 520-555-0167 | 2026-07-07 |   |
| P-1130 | Kessler-Dunn Builders | GC | Active | kesslerdunn.com | projects@, precon@ |   | Y | 520-555-0171 | 2026-08-07 | Job 2607. Pay apps through PayDraw |
| P-1138 | Linden &amp; Ames Consulting Engineers | Engineer | Active | lindenames.com | transmittals@ |   | Y | 520-555-0180 | 2026-08-06 | EOR 2618. Added 8/2026 |
| P-1148 | Madera Canyon Janitorial | Service | Active | maderajanitorial.com | office@ |   | N | 520-555-0143 | 2026-02-09 | Main office and shop |
| P-1151 | Mescal Safety Supply | Supplier | Active | mescalsafety.com | orders@, ar@ |   | N | 520-555-0152 | 2026-04-06 | PPE |
| P-1159 | Montrose Ridge Construction | GC | Active | montroseridge.com | bids@, docs@ |   | Y | 520-555-0135 | 2026-04-08 | Job 2618 |
| P-1168 | Old Pueblo Pipe &amp; Supply | Supplier | Active | oldpueblopipe.com | ar@, orders@ | PaperLane since 9/1/26 | N | 520-555-0139 | 2026-08-27 | Pipe, valves, fittings. A/R confirmed the billing change by phone 8/27 |
| P-1175 | Pantano Engineering Group | Engineer | Active | pantanoeng.com | rfi@, transmittals@ |   | Y | 520-555-0175 | 2026-02-04 | EOR 2607 |
| P-1182 | Patagonia Valve &amp; Gauge | Supplier | Active | patagoniavalve.com | sales@ |   | N | 520-555-0118 | 2026-07-10 |   |
| P-1188 | Picture Rocks Portable Offices | Rental | Active | prportableoffices.com | rentals@ |   | N | 520-555-0196 | 2026-03-08 | Job trailers |
| P-1197 | Pima Fastener &amp; Hanger | Supplier | Active | pimafastener.com | statements@, counter@ |   | N | 520-555-0137 | 2026-05-08 | Acct 10442 |
| P-1202 | Redington Electric | Subcontractor | Active | redingtonelectric.net | pm@, ap@ |   | N | 520-555-0117 | 2026-07-05 |   |
| P-1208 | Rincon Valley Metals | Supplier | Active | rinconvalleymetals.com | orders@, shop@ |   | N | 520-555-0105 | 2026-02-04 | Duct fab. No relation to us |
| P-1215 | Saguaro Vacuum &amp; Sewer Parts | Supplier | Inactive | saguarovac.com | specials@, ar@ |   | N | 520-555-0190 | 2026-01-05 | No purchases since 2023 |
| P-1226 | San Xavier Trucking &amp; Haul | Service | Active | sxhaul.com | dispatch@ |   | N | 520-555-0195 | 2026-04-02 |   |
| P-1231 | Sandario Builders | GC | Active | sandariobuilders.com | plans@ |   | Y | 520-555-0197 | 2026-03-06 |   |
| P-1237 | Santa Rita Crane &amp; Rigging | Subcontractor | Active | santaritacrane.com | dispatch@, office@ |   | N | 520-555-0177 | 2026-01-04 |   |
| P-1245 | Sierrita Sheet &amp; Coil | Supplier | Active | sierritacoil.com | sales@, ar@ |   | N | 520-555-0128 | 2026-09-07 |   |
| P-1253 | Silverbell Fire Protection | Subcontractor | Active | silverbellfp.com | dispatch@ |   | N | 520-555-0115 | 2026-06-04 |   |
| P-1261 | Sonoita Water Treatment | Service | Active | sonoitawater.com | accounting@, field@ |   | N | 520-555-0172 | 2026-09-11 | Closed loop chemicals |
| P-1268 | Tanque Verde Insulation | Subcontractor | Active | tanqueverdeinsul.com | billing@, pm@ | PaperLane since 7/1/26 | N | 520-555-0189 | 2026-01-09 |   |
| P-1275 | Three Points Welding Supply | Supplier | Active | threepointsweld.com | orders@ |   | N | 520-555-0154 | 2026-09-08 | Gases, rod |
| P-1280 | Tortolita Tool Repair | Service | Active | tortolitatool.com | repairs@ |   | N | 520-555-0170 | 2026-07-08 |   |
| P-1284 | Vega Alta Contractors | GC | Active | vegaaltacontractors.com | docs@ |   | Y | 520-555-0185 | 2026-08-08 | Job 2611 |
| P-1291 | Whetstone Structural | Engineer | Active | whetstonestructural.com | submittals@ |   | N | 520-555-0130 | 2026-04-03 | Roof curb letters |

**Sheet: Platforms**

| Platforms and services that email us or email as us |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kept by Accounting (partners) and IT (platforms). Last updated 9/11/2026. |   |   |   |   |   |   |   |
| Service | Used for | Owner | Sends as | Sending domain | Approved to send as @rinconvalleymech.com | Status | Approved on |
| BidTrellis | Bid invitations from GCs | Estimating | invites@bidtrellis.com | bidtrellis.com | No | Active | 2024-02-10 |
| Southwest PlanVault | Plan room, addenda notices | Estimating | addenda@swplanvault.com | swplanvault.com | No | Active | 2024-02-10 |
| PayDraw | Pay applications, lien waivers (Kessler-Dunn) | Accounting | noreply@paydraw.app | paydraw.app | No | Active | 2026-05-04 |
| SignHarbor | E-signature | HR, Accounting | envelopes@signharbor.com | signharbor.com | No | Active | 2024-11-18 |
| PaperLane Billing | Invoice delivery used by some suppliers | Accounting | the supplier's own A/R address | paperlanebilling.com | Suppliers only | Active | 2026-07-01 |
| Trailhead LMS | Safety training assignments and reminders | HR / Safety | safety@rinconvalleymech.com | trailheadlms.com | Yes | Active | 2026-08-31 |
| LedgerPoint Payroll | Pay stubs, W-2 notices | HR / Payroll | payroll@rinconvalleymech.com | ledgerpointpay.com | Yes | Active | 2025-01-06 |
| FieldTally | Time cards and approvals | Operations | noreply@fieldtally.com | fieldtally.com | No | Active | 2025-03-17 |
| CrewPost | Text and email alerts to field crews | Operations | alerts@crewpost.io | crewpost.io | No | Retired | 2023-04-02 |

## quarantine\_export\_2026-09-14\_to\_09-20.csv

[Open the file](inputs/quarantine_export_2026-09-14_to_09-20.csv) · CSV table, 51 KB

| Identity | ReceivedTime | Type | PolicyType | PolicyName | Direction | SenderAddress | RecipientAddress | RecipientCount | Subject | Size | ReleaseStatus | Expires | MessageId |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ce817c49-a2df-4887-a5b8-d41938a72af3\\0c7bdde1-3575-485a-a9b0-6c3145efb2fc | 2026-09-14 09:14:55 | Malware | SafeAttachmentPolicy | RVM Safe Attachments | Inbound | procure@omexa-trading.com | purchasing@rinconvalleymech.com | 1 | RFQ 2026-0914 urgent quotation | 231172 | NOTRELEASED | 2026-10-14 09:14:55 | &lt;3d8f681072e7f52915d9@omexa-trading.com&gt; |
| 7ce21cfe-e9f9-4f74-a24c-d7e9473629e2\\51b3237e-84b0-4a22-b8e8-7c5f0d2354c3 | 2026-09-14 11:10:32 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | hello@rankhigher-local.com | info@rinconvalleymech.com | 1 | Your website is losing customers | 11269 | NOTRELEASED | 2026-10-14 11:10:32 | &lt;d3bb83ea7ae660970c32@rankhigher-local.com&gt; |
| 2ffd722c-d276-4746-8b6e-0895506d0607\\ed59d7a2-ef92-4387-93fb-c78b88f72c26 | 2026-09-14 12:00:37 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | safety@rinconvalleymech.com | ichavez@rinconvalleymech.com | 1 | Training due in 7 days: Refrigerant Handling Refresher | 55034 | NOTRELEASED | 2026-10-14 12:00:37 | &lt;542c3ffa650cebb33ee2@trailheadlms.com&gt; |
| 9bb4860c-765c-45df-8da2-8eeec5c6bc5c\\e60220bf-ecb5-4515-864b-f26464fb6021 | 2026-09-14 12:00:58 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | safety@rinconvalleymech.com | warehouse@rinconvalleymech.com | 1 | Training due in 7 days: Forklift Operator Recertification | 21718 | NOTRELEASED | 2026-10-14 12:00:58 | &lt;6550cf70e292c89e5d62@trailheadlms.com&gt; |
| 4c386356-734d-4f83-adf1-d95631c743ae\\80cdf4a9-ccf9-4aff-a580-9a94df2b7a61 | 2026-09-14 13:03:32 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | ar@oldpueblopipe.com | ap@rinconvalleymech.com | 1 | Invoice 311874 from Old Pueblo Pipe &amp; Supply - PO 26-4417 | 604638 | RELEASED | 2026-10-14 13:03:32 | &lt;305fd25087e811601259@mta2.paperlanebilling.com&gt; |
| 83e27409-f6ad-4524-ab19-64c3d50efb37\\92d6f778-2ace-44df-b175-9b07407a3bdd | 2026-09-14 13:44:55 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | deals@contractorleadspro.net | service@rinconvalleymech.com | 1 | 50 exclusive HVAC leads in Tucson - first 10 free | 19163 | NOTRELEASED | 2026-10-14 13:44:55 | &lt;0c9695dca1b1d2c51b64@contractorleadspro.net&gt; |
| bd950d23-c8b9-4661-8d8d-37f94cdf1683\\d913d460-e56c-4803-8a25-699adae3ed6d | 2026-09-14 14:12:03 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | invites@bidtrellis.com | estimating@rinconvalleymech.com | 1 | Invitation to Bid: Grant Rd Medical Office TI - Div 23 due 9/29 | 42914 | RELEASED | 2026-10-14 14:12:03 | &lt;46819f7d78d1b0d24b5a@mail.bidtrellis.com&gt; |
| 040d94a8-f5f7-48f7-aec6-8c580f24227b\\eeeae123-da06-4075-bb61-cee01bdfaffd | 2026-09-14 15:22:17 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | notify@voxnote-delivery.com | cbutler@rinconvalleymech.com | 1 | New voice message (0:41) from WIRELESS CALLER | 369279 | NOTRELEASED | 2026-10-14 15:22:17 | &lt;293f5558d817659ad715@voxnote-delivery.com&gt; |
| 6ec993b9-4a86-4102-ae9a-35a4bb8b34c0\\92d6f778-2ace-44df-b175-9b07407a3bdd | 2026-09-14 15:22:45 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | notify@voxnote-delivery.com | service@rinconvalleymech.com | 1 | New voice message (1:07) from WIRELESS CALLER | 513505 | NOTRELEASED | 2026-10-14 15:22:45 | &lt;31da837c11b5934981fc@voxnote-delivery.com&gt; |
| bdced1eb-88b5-4976-bd84-a535a9ded8fb\\51b3237e-84b0-4a22-b8e8-7c5f0d2354c3 | 2026-09-14 15:23:54 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | notify@voxnote-delivery.com | info@rinconvalleymech.com | 1 | New voice message (0:33) from WIRELESS CALLER | 509879 | NOTRELEASED | 2026-10-14 15:23:54 | &lt;42302610921e0337b746@voxnote-delivery.com&gt; |
| ebb2ec90-8377-4a71-ba7c-a2a6fece15f7\\0c7bdde1-3575-485a-a9b0-6c3145efb2fc | 2026-09-14 15:25:49 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | notify@voxnote-delivery.com | purchasing@rinconvalleymech.com | 1 | New voice message (0:52) from WIRELESS CALLER | 455497 | NOTRELEASED | 2026-10-14 15:25:49 | &lt;83ed8c9b6b994d996043@voxnote-delivery.com&gt; |
| 72aa1c0f-28c4-48db-bc2e-7020884c08c6\\e60220bf-ecb5-4515-864b-f26464fb6021 | 2026-09-14 16:05:39 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | sale@toolcrateoutlet.com | warehouse@rinconvalleymech.com | 1 | 48-hour flash sale: press tools up to 40% off | 59755 | NOTRELEASED | 2026-10-14 16:05:39 | &lt;b475ac348119f4103b2f@toolcrateoutlet.com&gt; |
| 5b8cb981-880f-463d-bcfe-68cfbc49d56f\\cd0a81c4-010b-456e-acf4-59208176a972 | 2026-09-14 16:48:57 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | dispatch@santaritacrane.com | job2607@rinconvalleymech.com | 1 | Pick confirmation Sat 9/19 - 90T, Job 2607 RTU set | 324728 | NOTRELEASED | 2026-10-14 16:48:57 | &lt;37f758bc6208d809a917@santaritacrane.com&gt; |
| 0f02540d-34d0-4670-8612-098b6dc927bc\\5ae8c395-3889-45a1-8d8e-a878d7ac7d9f | 2026-09-14 17:02:02 | HighConfPhish | HostedContentFilterPolicy | RVM Inbound | Inbound | mpruitt@rinconvalley-mech.com | mfox@rinconvalleymech.com | 1 | Confidential - acquisition payment | 29194 | NOTRELEASED | 2026-10-14 17:02:02 | &lt;1bb842e1b65c678d6ab5@rinconvalley-mech.com&gt; |
| c3476dd1-e6ed-4e74-8d54-438ece51150e\\e3c6936f-c08b-4d7f-9fe2-00f84731cdff | 2026-09-14 17:33:04 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | events@buildtechwebinars.com | lcastillo@rinconvalleymech.com | 1 | Webinar: AI takeoff for mechanical estimators | 52927 | NOTRELEASED | 2026-10-14 17:33:04 | &lt;6970f4068a0ca3a3fbd5@buildtechwebinars.com&gt; |
| 59c1e889-ae1d-4379-8017-7d85cf94d8b6\\0c7bdde1-3575-485a-a9b0-6c3145efb2fc | 2026-09-14 18:51:19 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | quotes@desertaire-supply.com | purchasing@rinconvalleymech.com | 1 | Quote Q-88213 - (6) 10T package units, 460V | 469324 | RELEASED | 2026-10-14 18:51:19 | &lt;dc8a8412b4d5d7dc5b07@desertaire-supply.com&gt; |
| 5e7f0770-8b9a-49dc-81ec-22b072badad2\\e60220bf-ecb5-4515-864b-f26464fb6021 | 2026-09-14 19:09:47 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | tracking@parcel-holdnotice.com | warehouse@rinconvalleymech.com | 1 | Package held - address confirmation fee \$1.95 | 58896 | NOTRELEASED | 2026-10-14 19:09:47 | &lt;ef628bda36e6f03befbc@parcel-holdnotice.com&gt; |
| 6c7db03b-d202-4a81-a18f-86ee0986a718\\5ae8c395-3889-45a1-8d8e-a878d7ac7d9f | 2026-09-14 19:57:49 | HighConfSpam | HostedContentFilterPolicy | RVM Inbound | Inbound | funding@fastlanebizcap.com | mfox@rinconvalleymech.com | 1 | Pre-approved: \$250,000 working capital | 59093 | NOTRELEASED | 2026-10-14 19:57:49 | &lt;961899234267e9fc63e7@fastlanebizcap.com&gt; |
| f1137929-2dbc-4e6c-90e4-4eb5d26a477c\\d913d460-e56c-4803-8a25-699adae3ed6d | 2026-09-14 20:40:04 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | invites@bidtrellis.com | estimating@rinconvalleymech.com;lcastillo@rinconvalleymech.com | 2 | Invitation to Bid: Flowing Wells Branch Library RTU Replacement - due 10/1 | 35643 | NOTRELEASED | 2026-10-14 20:40:04 | &lt;a4b829914c37c0a370f9@mail.bidtrellis.com&gt; |
| 34f5b148-7203-490b-b895-0c982362c935\\80cdf4a9-ccf9-4aff-a580-9a94df2b7a61 | 2026-09-14 21:19:08 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | promo@officenest-deals.com | ap@rinconvalleymech.com | 1 | Toner clearance - this week only | 14681 | NOTRELEASED | 2026-10-14 21:19:08 | &lt;ec58d34d604df5643496@officenest-deals.com&gt; |
| cb5c4849-6f24-4b05-8610-feeaf0f25217\\ab53d1a0-2a75-4680-9f75-f39273762875 | 2026-09-14 22:36:13 | TransportRule | ExchangeTransportRule | RVM - Quarantine archive attachments | Inbound | transmittals@lindenames.com | job2618@rinconvalleymech.com | 1 | Transmittal 014 - Job 2618 IFC mechanical set | 4098889 | NOTRELEASED | 2026-10-14 22:36:13 | &lt;8b3f2af541ccd7861b6f@lindenames.com&gt; |
| d6388dc6-65c8-4f1e-85b8-279d6af88038\\0c7bdde1-3575-485a-a9b0-6c3145efb2fc | 2026-09-14 22:48:09 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | sales7@hzductfans.cn | purchasing@rinconvalleymech.com | 1 | axial fan manufacturer good price | 467817 | NOTRELEASED | 2026-10-14 22:48:09 | &lt;ba1506b35830c200366d@hzductfans.cn&gt; |
| 94c5e36a-40eb-4873-b6ae-d8a18a148073\\d913d460-e56c-4803-8a25-699adae3ed6d | 2026-09-14 23:20:32 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | addenda@swplanvault.com | estimating@rinconvalleymech.com | 1 | Addendum 2 posted - Marana Operations Center Phase 1 | 21434 | NOTRELEASED | 2026-10-14 23:20:32 | &lt;ec6ee352af29d50e6515@swplanvault.com&gt; |
| ea2c7dca-16eb-4070-9171-2ebb86809941\\92d6f778-2ace-44df-b175-9b07407a3bdd | 2026-09-15 00:15:56 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | rdelgadillo.tuc@gmail.com | service@rinconvalleymech.com | 1 | AC blowing warm at our shop on E 22nd St, need someone this week | 56424 | NOTRELEASED | 2026-10-15 00:15:56 | &lt;003cea9989884224c6bc@gmail.com&gt; |
| c5771580-1746-4ef0-9895-daadc9409360\\d801ecbd-edca-409f-b426-a9934660c46c | 2026-09-15 02:32:18 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | jarvizu.hvac@gmail.com | hr@rinconvalleymech.com | 1 | Application - HVAC Service Technician (req 26-31) | 99667 | NOTRELEASED | 2026-10-15 02:32:18 | &lt;47fb075379a809263c1f@gmail.com&gt; |
| 837ef291-9f67-445f-a3ce-2cb0f0fbc5d0\\5ae8c395-3889-45a1-8d8e-a878d7ac7d9f | 2026-09-15 03:41:56 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | mpruitt.home@gmail.com | mfox@rinconvalleymech.com | 1 | Bonding letter markup | 347820 | NOTRELEASED | 2026-10-15 03:41:56 | &lt;3e51151906f49ff468e0@gmail.com&gt; |
| f39ac368-c017-4d38-847d-7257a505d623\\e60220bf-ecb5-4515-864b-f26464fb6021 | 2026-09-15 06:48:46 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | team@harborlinefreight-ops.com | warehouse@rinconvalleymech.com | 1 | Action required: re-enroll your authenticator (scan code) | 265126 | NOTRELEASED | 2026-10-15 06:48:46 | &lt;9b373cd71853c256f507@harborlinefreight-ops.com&gt; |
| b41aa841-09f1-45b9-aba9-74662fa5a7e2\\80cdf4a9-ccf9-4aff-a580-9a94df2b7a61 | 2026-09-15 08:55:42 | Malware | AntiMalwarePolicy | RVM Malware | Inbound | accounts@delvinshipping.net | ap@rinconvalleymech.com | 1 | Payment advice - SWIFT copy | 364892 | NOTRELEASED | 2026-10-15 08:55:42 | &lt;08b7191b9892cf70700d@delvinshipping.net&gt; |
| c9f6606d-47e1-4717-ae54-0a0725a96374\\51b3237e-84b0-4a22-b8e8-7c5f0d2354c3 | 2026-09-15 10:37:04 | HighConfSpam | HostedContentFilterPolicy | RVM Inbound | Inbound | data@verifiedlists-usa.com | info@rinconvalleymech.com | 1 | Facility managers email list Arizona (18,400 contacts) | 30185 | NOTRELEASED | 2026-10-15 10:37:04 | &lt;7cdffac92ec840229e04@verifiedlists-usa.com&gt; |
| dfebd221-fcbe-4bf9-a614-a848f93c15de\\ed59d7a2-ef92-4387-93fb-c78b88f72c26 | 2026-09-15 11:30:54 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | news@desertmechmonthly.com | ichavez@rinconvalleymech.com | 1 | September issue: A2L refrigerant transition checklist | 54766 | NOTRELEASED | 2026-10-15 11:30:54 | &lt;c4483ead2fbd17a01f48@send.desertmechmonthly.com&gt; |
| 79143605-83ee-42ba-8d45-57eb555fce87\\1f95c567-03d6-406e-978b-0d881f1dbea4 | 2026-09-15 12:00:12 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | safety@rinconvalleymech.com | kweber@rinconvalleymech.com | 1 | Training assigned: Heat Illness Prevention 2026 | 29068 | NOTRELEASED | 2026-10-15 12:00:12 | &lt;89f09827c00897df854d@trailheadlms.com&gt; |
| 62ae4e17-9e2a-44cc-99b4-30bdc0c14b86\\eeeae123-da06-4075-bb61-cee01bdfaffd | 2026-09-15 12:00:19 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | safety@rinconvalleymech.com | cbutler@rinconvalleymech.com | 1 | Training assigned: Heat Illness Prevention 2026 | 51680 | NOTRELEASED | 2026-10-15 12:00:19 | &lt;1e6c046b3e17e934774a@trailheadlms.com&gt; |
| bfe8a1fd-9acb-4231-881e-252f7e308ee4\\3bb79098-5d38-4d7f-8a2c-bca3231a223d | 2026-09-15 12:15:07 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | daily@hrcompassdaily.com | thill@rinconvalleymech.com | 1 | 5 onboarding mistakes to stop making | 47315 | NOTRELEASED | 2026-10-15 12:15:07 | &lt;533723d4d3429dc85d0f@hrcompassdaily.com&gt; |
| 117da3ce-18ef-48c7-bbd5-ff82ab34b82e\\80cdf4a9-ccf9-4aff-a580-9a94df2b7a61 | 2026-09-15 13:02:28 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | ar@oldpueblopipe.com | ap@rinconvalleymech.com | 1 | Invoice 311902 from Old Pueblo Pipe &amp; Supply - PO 26-4431 | 203436 | NOTRELEASED | 2026-10-15 13:02:28 | &lt;8bc5defc5afc4020c3cd@mta2.paperlanebilling.com&gt; |
| 52a2e85a-1f43-434c-8a82-99238543c004\\b02d8070-1e78-444b-914d-b4326bc82b5f | 2026-09-15 13:37:26 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | renewals@azroc-renewals.com | mpruitt@rinconvalleymech.com | 1 | FINAL NOTICE: contractor license suspension - pay renewal fee | 37283 | NOTRELEASED | 2026-10-15 13:37:26 | &lt;0f8f6115f84e3205742d@azroc-renewals.com&gt; |
| 6ea2af33-41be-4754-89a2-cb0578853bc1\\51b3237e-84b0-4a22-b8e8-7c5f0d2354c3 | 2026-09-15 13:37:45 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | renewals@azroc-renewals.com | info@rinconvalleymech.com | 1 | FINAL NOTICE: contractor license suspension - pay renewal fee | 60801 | NOTRELEASED | 2026-10-15 13:37:45 | &lt;db7a800062497ebe4d81@azroc-renewals.com&gt; |
| 22eb1959-ff39-433a-ba75-ad7dc4171f80\\92d6f778-2ace-44df-b175-9b07407a3bdd | 2026-09-15 14:50:24 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | office@sabinopediatricdental.com | service@rinconvalleymech.com | 1 | Request for maintenance agreement quote - 3 rooftop units | 29140 | NOTRELEASED | 2026-10-15 14:50:24 | &lt;3956495c7a21d96555e4@sabinopediatricdental.com&gt; |
| a5ec79b6-d1be-45fc-92f0-9d5b26eae19d\\d913d460-e56c-4803-8a25-699adae3ed6d | 2026-09-15 15:05:21 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | invites@bidtrellis.com | estimating@rinconvalleymech.com | 1 | Bid reminder: Grant Rd Medical Office TI - 14 days remaining | 58042 | NOTRELEASED | 2026-10-15 15:05:21 | &lt;0d5c9211eb56f03d036b@mail.bidtrellis.com&gt; |
| 72810c26-b2f5-425e-95bf-6c70fde959b5\\d913d460-e56c-4803-8a25-699adae3ed6d | 2026-09-15 15:31:25 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | team@skymapdrones.io | estimating@rinconvalleymech.com | 1 | Roof surveys in 20 minutes - see a demo | 39099 | NOTRELEASED | 2026-10-15 15:31:25 | &lt;19f4cd7096dce767f4b2@skymapdrones.io&gt; |
| 1b9e250e-dc3e-430d-bdfd-1cca53bc47a5\\5ae8c395-3889-45a1-8d8e-a878d7ac7d9f | 2026-09-15 16:10:19 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | notify@voxnote-delivery.com | mfox@rinconvalleymech.com | 1 | New voice message (1:18) from WIRELESS CALLER | 145994 | NOTRELEASED | 2026-10-15 16:10:19 | &lt;6bce974632ed7610022e@voxnote-delivery.com&gt; |
| 16ef4e3e-62a0-4ac5-bd52-8ae3b684c58f\\d801ecbd-edca-409f-b426-a9934660c46c | 2026-09-15 16:11:10 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | notify@voxnote-delivery.com | hr@rinconvalleymech.com | 1 | New voice message (0:29) from WIRELESS CALLER | 426441 | NOTRELEASED | 2026-10-15 16:11:10 | &lt;18c30f9aaf3f1e198d97@voxnote-delivery.com&gt; |
| 99cddea8-d439-4eca-94e3-db4fa61b9913\\0c7bdde1-3575-485a-a9b0-6c3145efb2fc | 2026-09-15 16:57:36 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | offers@uniformdepotwest.com | purchasing@rinconvalleymech.com | 1 | Hi-vis shirts with your logo from \$11 | 18619 | NOTRELEASED | 2026-10-15 16:57:36 | &lt;6b368c9fea0fc63d7c9a@uniformdepotwest.com&gt; |
| cd8e891d-62d7-4e6b-8b73-ac24d0030efa\\8cb14328-62f3-407d-ae14-810e1cc0c198 | 2026-09-15 17:09:04 | TransportRule | ExchangeTransportRule | RVM - Quarantine archive attachments | Inbound | docs@vegaaltacontractors.com | job2611@rinconvalleymech.com | 1 | Job 2611 - ASI 07 drawings | 17174598 | NOTRELEASED | 2026-10-15 17:09:04 | &lt;2179119978f8d18e1192@vegaaltacontractors.com&gt; |
| 9a037272-839e-4fcf-9e62-24b36a1dbdea\\80cdf4a9-ccf9-4aff-a580-9a94df2b7a61 | 2026-09-15 17:14:15 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | ar@oldpueblopipes.com | ap@rinconvalleymech.com | 1 | RE: Past due invoices - our banking information has changed | 294384 | NOTRELEASED | 2026-10-15 17:14:15 | &lt;830f1bde935709fe67c8@oldpueblopipes.com&gt; |
| 2765b1e5-35b7-4b86-8975-160296be5a65\\0c7bdde1-3575-485a-a9b0-6c3145efb2fc | 2026-09-15 18:22:41 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | orders@rinconvalleymetals.com | purchasing@rinconvalleymech.com | 1 | Order ack 55218 - 24ga spiral duct, Job 2607 | 116980 | NOTRELEASED | 2026-10-15 18:22:41 | &lt;b559a1e15c46084004b0@rinconvalleymetals.com&gt; |
| e6f88ddc-3d66-4932-91d3-aedae57c66c3\\3bb79098-5d38-4d7f-8a2c-bca3231a223d | 2026-09-15 18:35:59 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | bd@peakhirestaffing.com | thill@rinconvalleymech.com | 1 | Journeyman candidates available now | 51294 | NOTRELEASED | 2026-10-15 18:35:59 | &lt;404b8db82acc45d57d1f@peakhirestaffing.com&gt; |
| 45459319-446e-48b3-af9a-84f7dd3ee685\\5ae8c395-3889-45a1-8d8e-a878d7ac7d9f | 2026-09-15 19:30:40 | HighConfPhish | HostedContentFilterPolicy | RVM Inbound | Inbound | noreply@paydraw.app | mfox@rinconvalleymech.com | 1 | Pay application 6 approved - Kessler-Dunn Builders, Job 2607 | 34208 | NOTRELEASED | 2026-10-15 19:30:40 | &lt;6af1b92b747a82b0e4cd@mail.paydraw.app&gt; |
| 13a768bd-573d-4756-8c84-62910b909efb\\ed59d7a2-ef92-4387-93fb-c78b88f72c26 | 2026-09-15 20:08:12 | Malware | AntiMalwarePolicy | RVM Malware | Inbound | support@catalinacontrols.com | ichavez@rinconvalleymech.com | 1 | CC-900 field updater v4.2.1 for your RTU controllers | 599187 | NOTRELEASED | 2026-10-15 20:08:12 | &lt;f05a18fa44a52a635c67@catalinacontrols.com&gt; |
| a4f6113c-a35e-444e-8426-50d70c8a03e3\\b02d8070-1e78-444b-914d-b4326bc82b5f | 2026-09-15 21:02:22 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | info@cooltechexpo.com | mpruitt@rinconvalleymech.com | 1 | Early-bird registration ends Friday | 32997 | NOTRELEASED | 2026-10-15 21:02:22 | &lt;d00259d3b4f4ca188476@cooltechexpo.com&gt; |
| 539653bd-0495-46f1-9693-189d416e4189\\5fd8aea6-2f2f-4143-8658-5b676593e170 | 2026-09-15 21:26:19 | HighConfPhish | HostedContentFilterPolicy | RVM Inbound | Inbound | klowry@tritonlandsurveys.com | submittals@rinconvalleymech.com | 1 | K. Lowry shared "Final closeout package.pdf" with you | 44398 | NOTRELEASED | 2026-10-15 21:26:19 | &lt;7ce562a0ec4a75642c8f@tritonlandsurveys.com&gt; |
| 51491e7f-003b-44a2-bbe2-504a6ea93053\\eeeae123-da06-4075-bb61-cee01bdfaffd | 2026-09-15 22:19:14 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | mfox@rinconvalleymecn.com | cbutler@rinconvalleymech.com | 1 | Wire needed today | 23243 | NOTRELEASED | 2026-10-15 22:19:14 | &lt;3948b9cfaa1e3f0d06ad@rinconvalleymecn.com&gt; |
| abfc6b14-be79-478e-a63d-2f33ec04e006\\eeeae123-da06-4075-bb61-cee01bdfaffd | 2026-09-15 22:44:08 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | mfox@rinconvalleymecn.com | cbutler@rinconvalleymech.com | 1 | RE: Wire needed today | 366552 | NOTRELEASED | 2026-10-15 22:44:08 | &lt;2edae7a5e97091c86007@rinconvalleymecn.com&gt; |
| 1c792008-3c67-49a5-a5fa-66a4deb07792\\8cb14328-62f3-407d-ae14-810e1cc0c198 | 2026-09-15 23:05:00 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | reports@copperlinetab.com | job2611@rinconvalleymech.com | 1 | Prelim TAB report - Job 2611 AHU-1 thru AHU-4 | 376834 | NOTRELEASED | 2026-10-15 23:05:00 | &lt;125b89b3699794b90569@copperlinetab.com&gt; |
| 88a468ab-6623-42ff-ba98-aadb7770cff0\\a7854076-b25b-4d6f-9757-0ae4a4f35c0f | 2026-09-15 23:40:10 | Bulk | HostedContentFilterPolicy | RVM Inbound | Inbound | hello@lumenfleetgps.com | dispatch@rinconvalleymech.com | 1 | Cut fuel costs 18% across your fleet | 31811 | NOTRELEASED | 2026-10-15 23:40:10 | &lt;db11b280bc4ae658a397@lumenfleetgps.com&gt; |
| d18d1bc7-7668-4acd-bee0-d505a44f1429\\51b3237e-84b0-4a22-b8e8-7c5f0d2354c3 | 2026-09-16 00:58:29 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | raj@pixelgrovestudio.in | info@rinconvalleymech.com | 1 | Redesign proposal for your website | 61637 | NOTRELEASED | 2026-10-16 00:58:29 | &lt;64a92a5724d375677d02@pixelgrovestudio.in&gt; |
| 22acd1d9-e523-47b7-9200-2bc3e235f051\\d801ecbd-edca-409f-b426-a9934660c46c | 2026-09-16 03:18:20 | Spam | HostedContentFilterPolicy | RVM Inbound | Inbound | dkendrick.weld@yahoo.com | hr@rinconvalleymech.com | 1 | Applying for pipefitter/welder position | 281325 | NOTRELEASED | 2026-10-16 03:18:20 | &lt;5f3815bcb08577aa6884@yahoo.com&gt; |
| 097dc874-0624-4b94-ac90-9f2abebf6d62\\b02d8070-1e78-444b-914d-b4326bc82b5f | 2026-09-16 04:10:13 | Phish | AntiPhishPolicy | RVM Anti-Phish | Inbound | mpruitt.home@gmail.com | mpruitt@rinconvalleymech.com | 1 | print for Weds | 162034 | NOTRELEASED | 2026-10-16 04:10:13 | &lt;fca1fd117b33e571df1f@gmail.com&gt; |
| 626b9d99-c09f-4a57-a504-91826f374f9e\\d801ecbd-edca-409f-b426-a9934660c46c | 2026-09-16 05:33:43 | HighConfPhish | HostedContentFilterPolicy | RVM Inbound | Inbound | apply@workseek-mail.net | hr@rinconvalleymech.com | 1 | Resume for open position | 333929 | NOTRELEASED | 2026-10-16 05:33:43 | &lt;493f496b20dc527be2bf@workseek-mail.net&gt; |
| 836f26a9-ae3e-4e74-93fb-ea3d0de09cbe\\d801ecbd-edca-409f-b426-a9934660c46c | 2026-09-16 07:31:28 | Phish | HostedContentFilterPolicy | RVM Inbound | Inbound | mfa@northgatefloral.net | hr@rinconvalleymech.com | 1 | Action required: re-enroll your authenticator (scan code) | 520900 | NOTRELEASED | 2026-10-16 07:31:28 | &lt;8f3e0fe3e7914500b225@northgatefloral.net&gt; |

… (100 more rows in the original file)
