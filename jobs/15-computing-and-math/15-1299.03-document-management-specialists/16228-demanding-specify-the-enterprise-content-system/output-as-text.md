# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECS-FTS-001.docx

[Open the file](output/ECS-FTS-001.docx) · Word document, 86 KB

**ECS-FTS-001 Enterprise Content System**

Functional and technical specification. For the Architecture Review Board, Thursday 23 July 2026. Project ENT-2291.

**What the Board is asked to approve**

> 1\. This specification, to be attached to the request for proposals. One platform replaces six legacy systems at thirteen sites on 1 February 2027.
>
> 2\. Edge nodes at Eudora, Greensboro and Farmerville. These are the three nodes already funded.
>
> 3\. The four variances to EAS-12 listed below. EAS-12 11.1 requires the Associate General Counsel to be present for this vote.

**Headline numbers**

| **Subject**                       | **Number**       | **What it means**                                                                                                                    |
|-----------------------------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Legacy containers**             | 857              | Migrate 356. Migrate on hold 63. Destroy 399. Redundant 20. Unassigned and left in place 19.                                         |
| **Storage in each of two copies** | 11.0 TB usable   | Enough for 31 January 2032: 2,346.88 GB counted as migrating plus 4,502.57 GB of new content, with the EAS-12 allowances.            |
| **Eudora pre-shipment review**    | 4.5 minutes late | On a 95th percentile night, a review in Moorhead ends after the 01:50 truck. Eudora is reviewed at the plant.                        |
| **Trucks held by FY26 outages**   | 3, 4 and 3       | At Eudora, Greensboro and Farmerville, had there been no node. No other plant had more than one, which Plant Operations accepts.     |
| **Tier 1 services**               | 1                | Packet capture, review and signature. All other services are Tier 2 or Tier 3.                                                       |
| **AP voucher images**             | 3,495,022        | Open from the ERP the morning after cutover. Another 2,552,859 have passed their retention; their button shows a destruction notice. |

**Variances requested**

| **No.**   | **EAS-12 clause**                       | **Departure**                                                                                                                          |
|-----------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **VAR-1** | 5.4 Ten-year lock on all content        | Content is locked until its retention ends, not for ten years. A ten-year lock would make it impossible to destroy any record on time. |
| **VAR-2** | 6.4 Audit events deleted at seven years | Events are kept for as long as the record they concern, if that is longer.                                                             |
| **VAR-3** | 6.1 Sign-on by the corporate provider   | Named people at the three node plants sign on at the node while the circuit is down, for up to 24 hours.                               |
| **VAR-4** | 6.3 Audit events forwarded in 5 minutes | A node that is cut off forwards its events within 5 minutes of reconnecting.                                                           |

**What the Board should know before it votes**

- The Records Desk needs three trained reviewers from 00:00 to 03:00 on every production night. The project papers do not say who they are (OI-3).

- 41 of the containers to be destroyed cannot be destroyed before 31 December 2026, and must be gone by 1 February 2027.

- Six items are still open (section 11). Each has an owner, a date and a working assumption. None of them stops the request for proposals.

**Document control**

| **Document**            | ECS-FTS-001, Enterprise Content System, functional and technical specification                                   |
|-------------------------|------------------------------------------------------------------------------------------------------------------|
| **Issue**               | Issue for Board review, 20 July 2026. Work order ERI-2026-04187                                                  |
| **Sponsor**             | Ingrid Bishop, Director, Enterprise Records & Information                                                        |
| **Prepared by**         |                                                                                                                  |
| **Supporting workbook** | ECS-FTS-001_Workbook.xlsx. Its sheets Requirements, Containers and Field mapping are part of this specification. |

| **Approval**                                               | **Name**                                    | **Signature** | **Date** |
|------------------------------------------------------------|---------------------------------------------|---------------|----------|
| Architecture Review Board, chair                           | Peter Bryant                                |               |          |
| Variances to EAS-12 sections 5 and 6, present for the vote | Margaret Johnson, Associate General Counsel |               |          |
| Sponsor                                                    | Ingrid Bishop                               |               |          |

**Contents**

[1 Purpose, scope and terms 3](#purpose-scope-and-terms)

[2 Positions taken where requests conflict 4](#positions-taken-where-requests-conflict)

[3 Functional requirements 5](#functional-requirements)

[4 Capture profiles 11](#capture-profiles)

[5 Interfaces 12](#interfaces)

[6 Migration 17](#migration)

[7 Retention, holds and destruction 21](#retention-holds-and-destruction)

[8 Capacity and throughput 23](#capacity-and-throughput)

[9 Service tiers and continuity 25](#service-tiers-and-continuity)

[10 Variances to EAS-12 27](#variances-to-eas-12)

[11 Open items 29](#open-items)

[12 Basis and assumptions 29](#basis-and-assumptions)

[Annex A Code of every legacy container 31](#annex-a-code-of-every-legacy-container)

#### 1 Purpose, scope and terms

This document says what the Enterprise Content System does, how it connects to eight other systems, what moves into it, how fast it works, and how it treats retention, holds and destruction. It is written to fit any product.

##### 1.1 In scope and out of scope

[TABLE]

##### 1.2 How to read it

The requirements are in tables. Each has an identifier, one obligation, a measure, a source and a priority. The vendor is held to every requirement, and to any table or rule that a requirement names. Other text explains. "Analysis" in a source column means the section of this document with that number.

Response times are measured at the user's screen with the site's circuit in service. Where a measure says 95 of every 100, the vendor reports the other five each month.

##### 1.3 Terms

| **Term**                | **Meaning**                                                                                                  |
|-------------------------|--------------------------------------------------------------------------------------------------------------|
| **Platform**            | Everything the vendor supplies, including the edge nodes.                                                    |
| **Central platform**    | The platform without its edge nodes.                                                                         |
| **Edge node**           | A managed appliance at a plant, as EAS-12 section 10 defines it.                                             |
| **Cutover**             | 1 February 2027. It is also the content freeze and the first day of operation.                               |
| **Local time**          | U.S. Central time. All thirteen sites are in it. Times in this document are local unless marked UTC.         |
| **Production night**    | The night that follows a day on which the plant produced.                                                    |
| **Packet**              | All HACCP pages of one production day at one plant, sent as one batch.                                       |
| **Closed**              | Said of a packet when the shift QA supervisor has signed it, it has been scanned, and it is marked complete. |
| **First truck**         | The first dispatch of the morning after the production day, at the time in section 8.2.                      |
| **Margin**              | Minutes from the end of the review to the first truck.                                                       |
| **Latest review start** | The time of the first truck less the review minutes for the plant.                                           |
| **Held dispatch**       | A first truck whose review ends after its departure time.                                                    |
| **Records Desk**        | The reviewers in Moorhead.                                                                                   |
| **Plant reviewer**      | One of the two people at each plant who are trained to do the pre-shipment review.                           |
| **Retention end date**  | The day retention ends under Schedule Rev 14. A record may be destroyed on that day and not before.          |
| **Lock**                | Object storage retention lock in compliance mode. No account can delete a locked object or shorten its lock. |
| **Business day**        | Monday to Friday, except company holidays.                                                                   |
| **Company phone**       | A phone enrolled in the company's device management.                                                         |

#### 2 Positions taken where requests conflict

The workshops produced 68 statements. 43 are adopted as asked, 17 are adopted with a change, 5 are declined and 3 are out of scope. The workbook sheet Statements accounts for each one. This section gives the position where two requests, or a request and a rule, could not both be met.

| **Subject**                | **What was asked**                                                                                                           | **Position**                                                                                                                                                | **Why**                                                                                                                                                    |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **One review desk**        | All pre-shipment reviews at the Records Desk (W1-01). Trucks leave on time (W1-09).                                          | The desk reviews for eight plants. Eudora is reviewed at the plant every night. Greensboro and Farmerville fall back to the plant when the circuit is down. | Eudora cannot make its 01:50 truck from Moorhead. Section 8.2.                                                                                             |
| **Review time**            | 45 minutes (W1-04), then 35, 50 and 40 (W4-14).                                                                              | 35 minutes for catfish, 50 for poultry, 40 for Indianola.                                                                                                   | The second figures were timed.                                                                                                                             |
| **When content is sent**   | Between 03:00 and 05:00 (W3-04). Review before the first truck (W1-07).                                                      | A packet is sent when it is closed, at any hour, inside the 20 percent cap.                                                                                 | First trucks leave from 01:50 to 03:30. A 03:00 start misses all nine.                                                                                     |
| **Where the nodes go**     | Where the line is down most (W3-07).                                                                                         | Eudora, Greensboro and Farmerville.                                                                                                                         | Stuttgart and Cleveland are down most and send no packet. De Queen, third, would have had one held dispatch. Section 8.4.                                  |
| **Scan quality**           | Everything at 300 color (W1-05).                                                                                             | The smallest profile that passes the trial, for each family. HACCP logs are scanned at 200 color.                                                           | EAS-12 8.3. At 300 color Farmerville would also miss its first truck.                                                                                      |
| **Ten-year lock**          | Everything immutable for ten years (W3-02). I-9s destroyed when they may be (W2-12). A record of what was destroyed (W4-04). | Everything is locked, and nobody can shorten a lock. The lock ends when retention ends.                                                                     | Under a ten-year lock the Schedule cannot be carried out. VAR-1.                                                                                           |
| **Delete button**          | HR supervisors delete misfiled pages (W2-11). Nobody deletes (W4-03).                                                        | No delete function. An HR supervisor moves the page to the right file.                                                                                      | The problem is a page in the wrong file. A move fixes it and leaves a trail.                                                                               |
| **One employee screen**    | Everything on one screen, medical included (W2-10). Medical behind a wall (W4-08).                                           | One file and one screen, which shows only what the user's role allows.                                                                                      | HR-340 is Restricted in the Schedule.                                                                                                                      |
| **Rehires**                | One file for life (W2-14). I-9s gone on time (W2-12).                                                                        | One file for each employee number, with a separate employment period for each hire.                                                                         | Each Form I-9 has its own clock. Section 7.3.                                                                                                              |
| **Audit trail**            | Kept as long as the record (W4-06). Deleted at seven years (EAS-12 6.4).                                                     | Seven years, or the life of the record, whichever is longer.                                                                                                | A judge may ask who opened a record that is 20 years old. VAR-2.                                                                                           |
| **21 CFR Part 11**         | The whole system (W1-13). Nowhere (W3-08).                                                                                   | FM-710 feed records at Inverness, and nowhere else.                                                                                                         | From 1 October 2026 the tablet signature is the only record of a medicated batch, and those records fall under FDA rules. The HACCP plants are under USDA. |
| **Document identifier**    | Every interface stores the UUID (W3-09). Closed periods are not opened (W3-10).                                              | The UUID is the identifier. The ERP keeps its 12-character key, which the platform resolves to the UUID.                                                    | 36 characters do not fit in IMG_DOC_KEY, and closed vouchers cannot be changed.                                                                            |
| **Old voucher images**     | Every voucher back to 2010 opens (W2-01). FN-110 ends at seven years.                                                        | The button works on every voucher. It shows the image, or a notice that the image was destroyed.                                                            | The Schedule makes no exception for images that the ERP links to.                                                                                          |
| **Shredding**              | Paper shredded 30 days after inspection (W1-16). Holds cover originals (hold memo).                                          | 30 days, and both copies stored, and not on hold.                                                                                                           | Section 7.6.                                                                                                                                               |
| **Old systems off**        | Off 30 days after cutover (W3-14).                                                                                           | Users lose access on 3 March 2027. Each system is switched off when it meets five conditions.                                                               | Each of the six holds at least one unassigned container, which the charter says is kept in place. Section 6.5.                                             |
| **Logs for the inspector** | Never "the line is down" (W1-08). Three nodes funded (W3-07).                                                                | From the node at three plants. Elsewhere, the paper for 30 days and then a company phone on a cellular network.                                             | A phone does not use the plant circuit, and phone access was already asked for (W1-17).                                                                    |
| **Service tier**           | Tier 2 for the whole product (W3-03).                                                                                        | A tier for each service. One service is Tier 1.                                                                                                             | EAS-12 4.1. Four hours would hold trucks at all nine plants. Section 9.1.                                                                                  |

#### 3 Functional requirements

Requirements for interfaces are in section 5, for migration in section 6, and for edge nodes and service levels in section 9.

##### 3.1 Capture and transmission

Profiles are in section 4. Packet timing is in section 8.

| **ID**          | **Requirement**                                                                                                         | **Measure**                                                                                   | **Source**                          | **Priority** |
|-----------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|-------------------------------------|--------------|
| **ECS-CAP-001** | The platform shall accept scanned paper from each of the thirteen sites.                                                | One test batch from each site is stored and can be opened.                                    | Charter 2                           | Must         |
| **ECS-CAP-002** | The platform shall apply to each scanned batch the capture profile that section 4 sets for its family.                  | In a 50-batch test of each family, every page has the resolution and color mode in section 4. | W1-06; EAS-12 8.1 to 8.3; ST-26-03  | Must         |
| **ECS-CAP-003** | The platform shall store every page it scans as PDF/A.                                                                  | A PDF/A validator passes every file in a 1,000-file sample.                                   | EAS-12 8.4                          | Must         |
| **ECS-CAP-004** | The platform shall accept a HACCP batch only after the shift QA supervisor has marked it signed and complete.           | A batch without the mark cannot be submitted.                                                 | W1-03                               | Must         |
| **ECS-CAP-005** | The platform shall hold each scanned batch for image inspection until a named inspector passes it.                      | No batch shows as passed without an inspector name and a time.                                | W1-16                               | Must         |
| **ECS-CAP-006** | The platform shall release a paper batch for shredding only when all four conditions in section 7.6 are met.            | In a test of four batches, each failing one condition, none is released.                      | W1-16, W4-02; hold memo 2 July 2026 | Must         |
| **ECS-CAP-007** | The platform shall capture the attachments of every message sent to the AP mailbox without manual entry.                | Each attachment of 100 test messages is in the AP queue within 5 minutes of delivery.         | W2-04                               | Must         |
| **ECS-CAP-008** | The platform shall take email from no mailbox other than the AP mailbox.                                                | The connection list shows one mailbox.                                                        | W4-16; Charter 3                    | Must         |
| **ECS-CAP-009** | The platform shall accept feed directives at Inverness as PDF files.                                                    | A test PDF directive is stored and indexed by directive number.                               | W4-10                               | Must         |
| **ECS-CAP-010** | The platform shall accept feed directives at Inverness as fax images.                                                   | A test fax is stored and indexed by directive number.                                         | W4-10                               | Must         |
| **ECS-CAP-011** | The platform shall start to send a packet when the batch is closed, at any hour.                                        | The first page leaves within 60 seconds of closing, tested at 00:35 and at 14:00.             | W1-07, W1-09; analysis 8.2          | Must         |
| **ECS-CAP-012** | The platform shall send packet pages before any other content waiting at the same site.                                 | With 1,000 other pages queued, the next page sent after a packet closes is a packet page.     | W1-09; analysis 8.2                 | Must         |
| **ECS-CAP-013** | The platform shall limit its traffic on each plant circuit to 20 percent of the provisioned upstream rate at all hours. | Measured at the circuit, no 5-minute average exceeds the limit in a 7-day test.               | W3-05, W3-06; EAS-12 7.2            | Must         |
| **ECS-CAP-014** | The platform shall resume an interrupted transfer without sending again any page already received.                      | After a forced break at mid-batch, no page is sent twice.                                     | Analysis 8.3                        | Must         |

##### 3.2 Indexing

| **ID**          | **Requirement**                                                                                                                   | **Measure**                                                                                                          | **Source**                    | **Priority** |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|-------------------------------|--------------|
| **ECS-IDX-001** | The platform shall give every document a UUID in 36-character text form as its identifier.                                        | Every document in a 10,000-document sample has one, and none repeats.                                                | W3-09; EAS-12 9.1             | Must         |
| **ECS-IDX-002** | The platform shall keep a document in the capture queue until its record series, site and record date are filled.                 | A document with any of the three empty cannot leave the queue.                                                       | Charter 2; Schedule Rev 14    | Must         |
| **ECS-IDX-003** | The platform shall index each HACCP, sanitation and laboratory document under every lot number it covers.                         | A document covering three lots is returned by a search on each of the three.                                         | W1-15                         | Must         |
| **ECS-IDX-004** | The platform shall index laboratory results from IF-03 with no manual entry.                                                      | Of 500 test results, none needs a keystroke.                                                                         | W1-14                         | Must         |
| **ECS-IDX-005** | The platform shall store the employee number as eight characters of text.                                                         | 00027744 and P0027744 are stored unchanged and open two different files.                                             | Analysis 5.2                  | Must         |
| **ECS-IDX-006** | The platform shall keep one employee file for each employee number, including after rehire.                                       | A rehired worker in test has one file.                                                                               | W2-10, W2-14                  | Must         |
| **ECS-IDX-007** | The platform shall keep a separate employment period, with its own hire and separation dates, for each time a person is employed. | After a test rehire the earlier hire date is still shown.                                                            | W2-12, W2-14; analysis 5.2    | Must         |
| **ECS-IDX-008** | The platform shall index grower documents by grower number.                                                                       | After a name change in IF-05, a search on the grower number returns every document from before and after the change. | W4-12                         | Must         |
| **ECS-IDX-009** | The platform shall allow one invoice document to carry more than one voucher number.                                              | Both vouchers of each of the 165 shared images in the IF-01 sample open the same document.                           | Analysis 5.1                  | Must         |
| **ECS-IDX-010** | The platform shall set the access class of a document from its record series.                                                     | For all 38 series in Schedule Rev 14, the class set equals the class in the Schedule.                                | Schedule Rev 14               | Must         |
| **ECS-IDX-011** | The platform shall mark exactly one revision of each drawing as the current as-built.                                             | When revision G is released, revision F loses the mark.                                                              | W4-15                         | Must         |
| **ECS-IDX-012** | The platform shall index each Form I-9 under series HR-320, whichever file it arrived in.                                         | In a sample of 200 active personnel files, every Form I-9 is found by a search on HR-320.                            | W2-12, W2-15; Schedule Rev 14 | Must         |

##### 3.3 Workflow

| **ID**          | **Requirement**                                                                                                                                                                                                     | **Measure**                                                                                                    | **Source**                        | **Priority** |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|-----------------------------------|--------------|
| **ECS-WFL-001** | The platform shall route each packet from Belzoni, Isola, Greensboro, Carthage, Forest, Farmerville, De Queen and Indianola to the Records Desk.                                                                    | Each test packet is in the desk queue within 1 minute of its last page arriving.                               | W1-01                             | Must         |
| **ECS-WFL-002** | The platform shall route every packet from Eudora to the plant reviewer on the Eudora edge node.                                                                                                                    | On five production nights, all five packets go to the plant reviewer.                                          | W1-01, W1-09, W1-10; analysis 8.2 | Must         |
| **ECS-WFL-003** | The platform shall assign a Greensboro or Farmerville packet to the plant reviewer when the edge node has been out of contact with the central platform for 5 minutes in a row before the whole packet has arrived. | With the circuit unplugged 2 minutes after closing, the plant reviewer has the packet 5 minutes later.         | W1-01, W1-09, W1-10; analysis 8.4 | Must         |
| **ECS-WFL-004** | The platform shall make a packet ready for review without waiting for any document outside the HACCP form family.                                                                                                   | A packet can be signed while its sanitation logs are unsent.                                                   | W1-02                             | Must         |
| **ECS-WFL-005** | The platform shall open a packet for review only when every page has arrived.                                                                                                                                       | A packet one page short cannot be opened for review.                                                           | W1-03, W4-14                      | Must         |
| **ECS-WFL-006** | The platform shall list waiting packets in order of latest review start time, earliest first.                                                                                                                       | Order is correct for a test set of eight packets.                                                              | W1-04, W1-07, W1-09               | Should       |
| **ECS-WFL-007** | The platform shall show HACCP pages in the color in which they were scanned.                                                                                                                                        | A red entry on the test sheet is named as red by two readers.                                                  | W1-06                             | Must         |
| **ECS-WFL-008** | The platform shall show the release of a packet at the shipping plant within 1 minute of the signature.                                                                                                             | Timed on ten test packets with the circuit in service.                                                         | W1-07                             | Must         |
| **ECS-WFL-009** | The platform shall accept a review signed on paper during an outage and link it to its packet.                                                                                                                      | A scanned paper review is shown on the packet record with the reviewer, the date and the outage ticket number. | W1-10; analysis 8.4               | Must         |
| **ECS-WFL-010** | The platform shall send an invoice match exception to the buyer at the plant on the purchase order.                                                                                                                 | The exception is in the buyer's queue within 5 minutes.                                                        | W2-05                             | Must         |
| **ECS-WFL-011** | The platform shall send a match exception to the plant controller when it has been open for two business days.                                                                                                      | An exception opened Monday 09:00 is with the controller Wednesday 09:00.                                       | W2-05                             | Must         |
| **ECS-WFL-012** | The platform shall stop an invoice before posting when the vendor number, invoice number and amount equal those of an invoice already held.                                                                         | In a test of 50 duplicates and 50 near-duplicates, exactly the 50 duplicates stop.                             | W2-06                             | Must         |
| **ECS-WFL-013** | The platform shall show the approval stamps and the coding block on the invoice image when it opens.                                                                                                                | Both are visible on the first screen for each of 200 test invoices.                                            | W2-02                             | Must         |
| **ECS-WFL-014** | The platform shall notify Feed and Grower Services 90 days before the end date of each grower agreement.                                                                                                            | A test agreement ending in 90 days produces one notice that day.                                               | W4-11                             | Should       |
| **ECS-WFL-015** | The platform shall show as blocked each medicated batch that has no feed directive on file.                                                                                                                         | A batch with MEDICATED_FLG = Y and no matching directive shows as blocked within 5 minutes of arrival.         | W4-10                             | Must         |

##### 3.4 Search and retrieval

| **ID**          | **Requirement**                                                                                                                  | **Measure**                                                                       | **Source**                     | **Priority** |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|--------------------------------|--------------|
| **ECS-SRC-001** | The platform shall return the first page of search results within 2 seconds.                                                     | 95 of every 100 searches in a calendar month.                                     | W2-03                          | Must         |
| **ECS-SRC-002** | The platform shall open a bill of lading found by trailer number, load number or customer PO within 5 seconds.                   | 95 of every 100 look-ups in a calendar month, timed at the gate.                  | W1-11                          | Must         |
| **ECS-SRC-003** | The platform shall match a trailer number without regard to spaces, hyphens or letter case.                                      | QRT 5317, QRT-5317 and qrt5317 return the same load.                              | W1-11; interface catalog IF-06 | Must         |
| **ECS-SRC-004** | The platform shall return, from one lot number, every HACCP, sanitation, laboratory and shipping document indexed with that lot. | A mock recall on a test lot is complete within 10 minutes of entering the number. | W1-15                          | Must         |
| **ECS-SRC-005** | The platform shall export any result list to an .xlsx file.                                                                      | A 10,000-row list exports and opens with every row.                               | W2-08                          | Should       |
| **ECS-SRC-006** | The platform shall export every Form I-9 of one site as a single job.                                                            | The largest site's forms are ready within 24 hours of the request.                | W2-15                          | Should       |
| **ECS-SRC-007** | The platform shall report, by site, each current worker who has no Form I-9 on file.                                             | The report equals a hand count for a 100-worker test group.                       | W2-16                          | Should       |
| **ECS-SRC-008** | The platform shall report, by site, each current worker who has no handbook signature on file.                                   | The report equals a hand count for a 100-worker test group.                       | W2-16                          | Could        |
| **ECS-SRC-009** | The platform shall show in one employee view only the documents that the user's roles allow.                                     | An HR generalist sees no medical document and no sign that one exists.            | W2-10, W4-08                   | Must         |
| **ECS-SRC-010** | The platform shall serve plant records to a company phone over a public cellular network.                                        | A log opens on the phone while the plant circuit is unplugged.                    | W1-08, W1-17                   | Must         |

##### 3.5 Records, retention and disposition

Section 7 explains how these work together.

| **ID**          | **Requirement**                                                                                                                         | **Measure**                                                                                                         | **Source**                 | **Priority** |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|----------------------------|--------------|
| **ECS-REC-001** | The platform shall assign one record series from Schedule Rev 14 to every document.                                                     | No document in the repository has an empty series.                                                                  | Charter 2; Schedule Rev 14 | Must         |
| **ECS-REC-002** | The platform shall calculate the date retention ends by the trigger and period that Schedule Rev 14 sets for the series.                | Correct for two test documents in each of the 38 series.                                                            | Schedule Rev 14            | Must         |

… (the rest is in the original file)

## ECS-FTS-001\_Workbook.xlsx

[Open the file](output/ECS-FTS-001_Workbook.xlsx) · Excel workbook, 1.4 MB

**Sheet: Read me**

| ECS-FTS-001 Workbook |   |
|---|---|
| What this is | Supporting workbook for ECS-FTS-001, Enterprise Content System, functional and technical specification. Issue for the Architecture Review Board, 23 July 2026. |
| Colors | Blue figures are inputs copied from a source file or set by a standard. Black figures are formulas or text. |
| Numbers | The main figures in the specification, live, beside the printed figure. |
| Requirements | Requirements register. Same wording as the specification. |
| Statements | All 68 workshop statements, with the outcome and what each led to. |
| Containers | One row for each of the 857 containers, with code and reason. |
| Container summary | Totals by code, repository, hold and destruction date. |
| Capture profiles | The trial results and the profile each family gets. |
| Throughput | Packet timing at each plant, sensitivity cases, and daily load at all 13 sites. |
| Outages | Each of the 242 FY26 outages tested against the packet timetable. |
| Edge nodes | Placement and size. |
| Records Desk | How many reviewers the desk needs. |
| Capacity | Five-year storage, month by month. |
| Field mapping | All 61 fields of the eight interfaces. |
| Interfaces | Direction, timing, key, trigger and error handling. |
| ECS properties | The property list that results. |
| Image key test | Why the image key alone does not find the right voucher image. |
| Schedule, Holds | Reference tables the container formulas read. |
| FY26 volumes, HACCP daily, Site daily MB, FY26 data | Capture volumes, from total down to the source rows. |
| Sources | Capture\_Volumes\_FY26\_daily.csv; EAS-12 rev 5; ECS\_Interface\_Catalog\_draftB.xlsx; ENT-2291 Charter v1.2; ENT-2291 Workshop Record, 26 June 2026; ERP\_IF01\_image\_links\_sample.csv; HRIS\_IF02\_sample\_2026-06-29.csv; Legacy\_Container\_Inventory\_2026-06-30.xlsx; QRF Retention Schedule Rev 14; Margaret … |
| Assumption: whole-day packet | The packet is taken as all HACCP pages of the production day, because the volume file counts by day. Sheet Throughput shows the case where it is half. The choice of sites does not change. |
| Assumption: redundant copies | A copy is redundant if its source migrates, its dates fall inside the source's dates, and it holds no more documents than the source. Counts cannot prove that every document matches, so ECS-MIG-009 requires a hash check. |
| Assumption: feed records | Feed records are sized at FY26 paper volume and the paper page size, although BatchTrack replaces most of the paper from 1 October 2026. |
| Not counted | Documents added between 30 June 2026 and the freeze (Charter 6). |

**Sheet: Numbers**

| Main figures in the specification, and where they come from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Column D is live. Column E is the figure printed in the specification. Column F compares them. |   |   |   |   |   |   |
| Spec section | Number | Sheet | Live value | In the specification | Match | Check |
| 1 | Legacy containers | Container summary | 857 | 857 | OK | Figures that match |
| 1 | Legacy documents | Container summary | 30481570 | 30481570 | OK | 103 of 103 |
| 1 | Legacy size, GB | Container summary | 5689.85 | 5689.85 | OK |   |
| 6.1 | Code H, containers | Container summary | 63 | 63 | OK |   |
| 6.1 | Code H, documents | Container summary | 1462874 | 1462874 | OK |   |
| 6.1 | Code H, GB | Container summary | 242.26 | 242.26 | OK |   |
| 6.1 | Code M, containers | Container summary | 356 | 356 | OK |   |
| 6.1 | Code M, documents | Container summary | 10737313 | 10737313 | OK |   |
| 6.1 | Code M, GB | Container summary | 1973.52 | 1973.52 | OK |   |
| 6.1 | Code U, containers | Container summary | 19 | 19 | OK |   |
| 6.1 | Code U, documents | Container summary | 261098 | 261098 | OK |   |
| 6.1 | Code U, GB | Container summary | 131.1 | 131.1 | OK |   |
| 6.1 | Code X, containers | Container summary | 20 | 20 | OK |   |
| 6.1 | Code X, documents | Container summary | 1385017 | 1385017 | OK |   |
| 6.1 | Code X, GB | Container summary | 261.99 | 261.99 | OK |   |
| 6.1 | Code D, containers | Container summary | 399 | 399 | OK |   |
| 6.1 | Code D, documents | Container summary | 16635268 | 16635268 | OK |   |
| 6.1 | Code D, GB | Container summary | 3080.98 | 3080.98 | OK |   |
| 8.5 | Counted as migrating, GB | Container summary | 2346.88 | 2346.88 | OK |   |
| 7.4 | LH-2023-04, containers | Container summary | 18 | 18 | OK |   |
| 7.4 | LH-2023-04, documents | Container summary | 414400 | 414400 | OK |   |
| 7.4 | LH-2023-04, GB | Container summary | 43.65 | 43.65 | OK |   |
| 7.4 | LH-2024-02, containers | Container summary | 23 | 23 | OK |   |
| 7.4 | LH-2024-02, documents | Container summary | 60662 | 60662 | OK |   |
| 7.4 | LH-2024-02, GB | Container summary | 67.89 | 67.89 | OK |   |
| 7.4 | LH-2025-03, containers | Container summary | 22 | 22 | OK |   |
| 7.4 | LH-2025-03, documents | Container summary | 987812 | 987812 | OK |   |
| 7.4 | LH-2025-03, GB | Container summary | 130.72 | 130.72 | OK |   |
| 6.4 | Code D, retention already ended at issue, containers | Container summary | 342 | 342 | OK |   |
| 6.4 | Code D, retention already ended at issue, documents | Container summary | 14716795 | 14716795 | OK |   |
| 6.4 | Code D, retention already ended at issue, GB | Container summary | 2690.46 | 2690.46 | OK |   |
| 6.4 | Code D, ends 21 July to 30 December 2026, containers | Container summary | 16 | 16 | OK |   |
| 6.4 | Code D, ends 21 July to 30 December 2026, documents | Container summary | 31097 | 31097 | OK |   |
| 6.4 | Code D, ends 21 July to 30 December 2026, GB | Container summary | 6.03 | 6.03 | OK |   |
| 6.4 | Code D, ends 31 December 2026 or after, containers | Container summary | 41 | 41 | OK |   |
| 6.4 | Code D, ends 31 December 2026 or after, documents | Container summary | 1887376 | 1887376 | OK |   |
| 6.4 | Code D, ends 31 December 2026 or after, GB | Container summary | 384.49 | 384.49 | OK |   |
| 5.1 | Voucher images that migrate | Container summary | 3495022 | 3495022 | OK |   |
| 5.1 | Voucher images destroyed | Container summary | 2552859 | 2552859 | OK |   |
| 10 | Code M containers with a set end date | Container summary | 321 | 321 | OK |   |
| 10 | of these, ending before 1 February 2037 | Container summary | 321 | 321 | OK |   |
| 8.2 | Belzoni, P95 pages | Throughput | 1242 | 1242 | OK |   |
| 8.2 | Belzoni, transfer, min | Throughput | 3.7326 | 3.7 | OK |   |
| 8.2 | Belzoni, margin, min | Throughput | 106.267 | 106.3 | OK |   |
| 8.3 | Belzoni, held dispatches FY26 | Throughput | 0 | 0 | OK |   |
| 8.3 | Belzoni, outage minutes FY26 | Throughput | 651 | 651 | OK |   |
| 8.2 | Isola, P95 pages | Throughput | 1040.4 | 1040.4 | OK |   |
| 8.2 | Isola, transfer, min | Throughput | 7.8169 | 7.8 | OK |   |
| 8.2 | Isola, margin, min | Throughput | 87.1831 | 87.2 | OK |   |
| 8.3 | Isola, held dispatches FY26 | Throughput | 1 | 1 | OK |   |
| 8.3 | Isola, outage minutes FY26 | Throughput | 1712 | 1712 | OK |   |
| 8.2 | Eudora, P95 pages | Throughput | 976.4 | 976.4 | OK |   |
| 8.2 | Eudora, transfer, min | Throughput | 24.4534 | 24.5 | OK |   |
| 8.2 | Eudora, margin, min | Throughput | -4.4534 | -4.5 | OK |   |
| 8.3 | Eudora, held dispatches FY26 | Throughput | 3 | 3 | OK |   |
| 8.3 | Eudora, outage minutes FY26 | Throughput | 1330 | 1330 | OK |   |
| 8.2 | Greensboro, P95 pages | Throughput | 994.8 | 994.8 | OK |   |

… (46 more rows in the original file)

**Sheet: Requirements**

| Requirements register: 171 requirements |   |   |   |   |   |
|---|---|---|---|---|---|
| Wording is the same as in the specification. Identifiers are not reused. |   |   |   |   |   |
| ID | Area | Requirement | Measure | Source | Priority |
| ECS-CAP-001 | Capture and transmission | The platform shall accept scanned paper from each of the thirteen sites. | One test batch from each site is stored and can be opened. | Charter 2 | Must |
| ECS-CAP-002 | Capture and transmission | The platform shall apply to each scanned batch the capture profile that section 4 sets for its family. | In a 50-batch test of each family, every page has the resolution and color mode in section 4. | W1-06; EAS-12 8.1 to 8.3; ST-26-03 | Must |
| ECS-CAP-003 | Capture and transmission | The platform shall store every page it scans as PDF/A. | A PDF/A validator passes every file in a 1,000-file sample. | EAS-12 8.4 | Must |
| ECS-CAP-004 | Capture and transmission | The platform shall accept a HACCP batch only after the shift QA supervisor has marked it signed and complete. | A batch without the mark cannot be submitted. | W1-03 | Must |
| ECS-CAP-005 | Capture and transmission | The platform shall hold each scanned batch for image inspection until a named inspector passes it. | No batch shows as passed without an inspector name and a time. | W1-16 | Must |
| ECS-CAP-006 | Capture and transmission | The platform shall release a paper batch for shredding only when all four conditions in section 7.6 are met. | In a test of four batches, each failing one condition, none is released. | W1-16, W4-02; hold memo 2 July 2026 | Must |
| ECS-CAP-007 | Capture and transmission | The platform shall capture the attachments of every message sent to the AP mailbox without manual entry. | Each attachment of 100 test messages is in the AP queue within 5 minutes of delivery. | W2-04 | Must |
| ECS-CAP-008 | Capture and transmission | The platform shall take email from no mailbox other than the AP mailbox. | The connection list shows one mailbox. | W4-16; Charter 3 | Must |
| ECS-CAP-009 | Capture and transmission | The platform shall accept feed directives at Inverness as PDF files. | A test PDF directive is stored and indexed by directive number. | W4-10 | Must |
| ECS-CAP-010 | Capture and transmission | The platform shall accept feed directives at Inverness as fax images. | A test fax is stored and indexed by directive number. | W4-10 | Must |
| ECS-CAP-011 | Capture and transmission | The platform shall start to send a packet when the batch is closed, at any hour. | The first page leaves within 60 seconds of closing, tested at 00:35 and at 14:00. | W1-07, W1-09; analysis 8.2 | Must |
| ECS-CAP-012 | Capture and transmission | The platform shall send packet pages before any other content waiting at the same site. | With 1,000 other pages queued, the next page sent after a packet closes is a packet page. | W1-09; analysis 8.2 | Must |
| ECS-CAP-013 | Capture and transmission | The platform shall limit its traffic on each plant circuit to 20 percent of the provisioned upstream rate at all hours. | Measured at the circuit, no 5-minute average exceeds the limit in a 7-day test. | W3-05, W3-06; EAS-12 7.2 | Must |
| ECS-CAP-014 | Capture and transmission | The platform shall resume an interrupted transfer without sending again any page already received. | After a forced break at mid-batch, no page is sent twice. | Analysis 8.3 | Must |
| ECS-IDX-001 | Indexing | The platform shall give every document a UUID in 36-character text form as its identifier. | Every document in a 10,000-document sample has one, and none repeats. | W3-09; EAS-12 9.1 | Must |
| ECS-IDX-002 | Indexing | The platform shall keep a document in the capture queue until its record series, site and record date are filled. | A document with any of the three empty cannot leave the queue. | Charter 2; Schedule Rev 14 | Must |
| ECS-IDX-003 | Indexing | The platform shall index each HACCP, sanitation and laboratory document under every lot number it covers. | A document covering three lots is returned by a search on each of the three. | W1-15 | Must |
| ECS-IDX-004 | Indexing | The platform shall index laboratory results from IF-03 with no manual entry. | Of 500 test results, none needs a keystroke. | W1-14 | Must |
| ECS-IDX-005 | Indexing | The platform shall store the employee number as eight characters of text. | 00027744 and P0027744 are stored unchanged and open two different files. | Analysis 5.2 | Must |
| ECS-IDX-006 | Indexing | The platform shall keep one employee file for each employee number, including after rehire. | A rehired worker in test has one file. | W2-10, W2-14 | Must |
| ECS-IDX-007 | Indexing | The platform shall keep a separate employment period, with its own hire and separation dates, for each time a person is employed. | After a test rehire the earlier hire date is still shown. | W2-12, W2-14; analysis 5.2 | Must |
| ECS-IDX-008 | Indexing | The platform shall index grower documents by grower number. | After a name change in IF-05, a search on the grower number returns every document from before and after the change. | W4-12 | Must |
| ECS-IDX-009 | Indexing | The platform shall allow one invoice document to carry more than one voucher number. | Both vouchers of each of the 165 shared images in the IF-01 sample open the same document. | Analysis 5.1 | Must |
| ECS-IDX-010 | Indexing | The platform shall set the access class of a document from its record series. | For all 38 series in Schedule Rev 14, the class set equals the class in the Schedule. | Schedule Rev 14 | Must |
| ECS-IDX-011 | Indexing | The platform shall mark exactly one revision of each drawing as the current as-built. | When revision G is released, revision F loses the mark. | W4-15 | Must |
| ECS-IDX-012 | Indexing | The platform shall index each Form I-9 under series HR-320, whichever file it arrived in. | In a sample of 200 active personnel files, every Form I-9 is found by a search on HR-320. | W2-12, W2-15; Schedule Rev 14 | Must |
| ECS-WFL-001 | Workflow | The platform shall route each packet from Belzoni, Isola, Greensboro, Carthage, Forest, Farmerville, De Queen and Indianola to the Records Desk. | Each test packet is in the desk queue within 1 minute of its last page arriving. | W1-01 | Must |
| ECS-WFL-002 | Workflow | The platform shall route every packet from Eudora to the plant reviewer on the Eudora edge node. | On five production nights, all five packets go to the plant reviewer. | W1-01, W1-09, W1-10; analysis 8.2 | Must |
| ECS-WFL-003 | Workflow | The platform shall assign a Greensboro or Farmerville packet to the plant reviewer when the edge node has been out of contact with the central platform for 5 minutes in a row before the whole packet has arrived. | With the circuit unplugged 2 minutes after closing, the plant reviewer has the packet 5 minutes later. | W1-01, W1-09, W1-10; analysis 8.4 | Must |
| ECS-WFL-004 | Workflow | The platform shall make a packet ready for review without waiting for any document outside the HACCP form family. | A packet can be signed while its sanitation logs are unsent. | W1-02 | Must |
| ECS-WFL-005 | Workflow | The platform shall open a packet for review only when every page has arrived. | A packet one page short cannot be opened for review. | W1-03, W4-14 | Must |
| ECS-WFL-006 | Workflow | The platform shall list waiting packets in order of latest review start time, earliest first. | Order is correct for a test set of eight packets. | W1-04, W1-07, W1-09 | Should |
| ECS-WFL-007 | Workflow | The platform shall show HACCP pages in the color in which they were scanned. | A red entry on the test sheet is named as red by two readers. | W1-06 | Must |
| ECS-WFL-008 | Workflow | The platform shall show the release of a packet at the shipping plant within 1 minute of the signature. | Timed on ten test packets with the circuit in service. | W1-07 | Must |
| ECS-WFL-009 | Workflow | The platform shall accept a review signed on paper during an outage and link it to its packet. | A scanned paper review is shown on the packet record with the reviewer, the date and the outage ticket number. | W1-10; analysis 8.4 | Must |
| ECS-WFL-010 | Workflow | The platform shall send an invoice match exception to the buyer at the plant on the purchase order. | The exception is in the buyer's queue within 5 minutes. | W2-05 | Must |
| ECS-WFL-011 | Workflow | The platform shall send a match exception to the plant controller when it has been open for two business days. | An exception opened Monday 09:00 is with the controller Wednesday 09:00. | W2-05 | Must |
| ECS-WFL-012 | Workflow | The platform shall stop an invoice before posting when the vendor number, invoice number and amount equal those of an invoice already held. | In a test of 50 duplicates and 50 near-duplicates, exactly the 50 duplicates stop. | W2-06 | Must |
| ECS-WFL-013 | Workflow | The platform shall show the approval stamps and the coding block on the invoice image when it opens. | Both are visible on the first screen for each of 200 test invoices. | W2-02 | Must |
| ECS-WFL-014 | Workflow | The platform shall notify Feed and Grower Services 90 days before the end date of each grower agreement. | A test agreement ending in 90 days produces one notice that day. | W4-11 | Should |
| ECS-WFL-015 | Workflow | The platform shall show as blocked each medicated batch that has no feed directive on file. | A batch with MEDICATED\_FLG = Y and no matching directive shows as blocked within 5 minutes of arrival. | W4-10 | Must |
| ECS-SRC-001 | Search and retrieval | The platform shall return the first page of search results within 2 seconds. | 95 of every 100 searches in a calendar month. | W2-03 | Must |
| ECS-SRC-002 | Search and retrieval | The platform shall open a bill of lading found by trailer number, load number or customer PO within 5 seconds. | 95 of every 100 look-ups in a calendar month, timed at the gate. | W1-11 | Must |
| ECS-SRC-003 | Search and retrieval | The platform shall match a trailer number without regard to spaces, hyphens or letter case. | QRT 5317, QRT-5317 and qrt5317 return the same load. | W1-11; interface catalog IF-06 | Must |
| ECS-SRC-004 | Search and retrieval | The platform shall return, from one lot number, every HACCP, sanitation, laboratory and shipping document indexed with that lot. | A mock recall on a test lot is complete within 10 minutes of entering the number. | W1-15 | Must |
| ECS-SRC-005 | Search and retrieval | The platform shall export any result list to an .xlsx file. | A 10,000-row list exports and opens with every row. | W2-08 | Should |
| ECS-SRC-006 | Search and retrieval | The platform shall export every Form I-9 of one site as a single job. | The largest site's forms are ready within 24 hours of the request. | W2-15 | Should |
| ECS-SRC-007 | Search and retrieval | The platform shall report, by site, each current worker who has no Form I-9 on file. | The report equals a hand count for a 100-worker test group. | W2-16 | Should |
| ECS-SRC-008 | Search and retrieval | The platform shall report, by site, each current worker who has no handbook signature on file. | The report equals a hand count for a 100-worker test group. | W2-16 | Could |
| ECS-SRC-009 | Search and retrieval | The platform shall show in one employee view only the documents that the user's roles allow. | An HR generalist sees no medical document and no sign that one exists. | W2-10, W4-08 | Must |
| ECS-SRC-010 | Search and retrieval | The platform shall serve plant records to a company phone over a public cellular network. | A log opens on the phone while the plant circuit is unplugged. | W1-08, W1-17 | Must |
| ECS-REC-001 | Records, retention and disposition | The platform shall assign one record series from Schedule Rev 14 to every document. | No document in the repository has an empty series. | Charter 2; Schedule Rev 14 | Must |
| ECS-REC-002 | Records, retention and disposition | The platform shall calculate the date retention ends by the trigger and period that Schedule Rev 14 sets for the series. | Correct for two test documents in each of the 38 series. | Schedule Rev 14 | Must |
| ECS-REC-003 | Records, retention and disposition | The platform shall start event-based retention from the event date that arrives by the source named in section 7.2. | A test separation, retirement and agreement end each set the date from IF-02, IF-04 and IF-05 with no manual entry. | W2-13; Schedule Rev 14 | Must |
| ECS-REC-004 | Records, retention and disposition | The platform shall calculate HR-310 and HR-340 retention from the person's latest separation date. | A worker separated in 2024, rehired in 2026 and separated on 1 May 2027 shows 1 May 2034. | W2-14; Schedule Rev 14 | Must |
| ECS-REC-005 | Records, retention and disposition | The platform shall calculate HR-320 retention for each employment period as the later of hire plus 3 years and separation plus 1 year. | Hire 1 March 2027 and separation 1 June 2027 give 1 March 2030. | W2-12; Schedule Rev 14 | Must |
| ECS-REC-006 | Records, retention and disposition | The platform shall lock each document in a date-based series, on ingest, until the day its retention ends. | The lock date equals the retention end date on 1,000 test documents. | W3-02; EAS-12 5.4 by VAR-1 | Must |

… (114 more rows in the original file)

**Sheet: Statements**

| Workshop statements: all 68 accounted for |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Adopted: taken as asked. Modified: taken with a change. Declined: not taken. Out of scope: excluded by the charter. |   |   |   |   |   |   |
| No. | Session | Who | Statement (from the workshop record) | Outcome | Led to | Reason or change |
| W1-01 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Pre-shipment review comes off the plants and onto the Records Desk in Moorhead, for every plant under USDA inspection. One desk, one way of doing it. | Modified | ECS-WFL-001, ECS-WFL-002, ECS-WFL-003 | The Records Desk reviews for eight of the nine plants under USDA inspection. Eudora is reviewed at the plant, because its packet cannot be reviewed in Moorhead before the 01:50 truck. Greensboro and Farmerville fall back to the plant when the circuit is down. |
| W1-02 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | The packet for review is the HACCP form family. That is all it is. Nobody is waiting on sanitation logs to load a truck. | Adopted | ECS-WFL-004 | The packet is the HACCP form family only. |
| W1-03 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | You cannot scan as the shift goes along. The shift QA supervisor checks and signs the whole set at the end, and it goes to the scanner signed, as one batch. | Adopted | ECS-CAP-004, ECS-WFL-005 | The set is signed first and sent as one batch. |
| W1-04 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Allow 45 minutes at the desk for a packet once all of it is there. | Modified | ECS-SVC-008, ECS-WFL-006 | Replaced by the timed figures in W4-14: 35, 50 and 40 minutes. |
| W1-05 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Scan everything from the plants at 300 color. I have had my fill of calls about an entry nobody can read. | Declined | ECS-CAP-002 | Each family gets the smallest profile that passes the trial (EAS-12 8.3). At 300 color the Farmerville packet would miss its first truck as well as the Eudora packet. HACCP logs pass at 200 color with 0.4 percent of fields failed. |
| W1-06 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Corrective actions are written in red. The reviewer has to see that they are red. | Adopted | ECS-CAP-002, ECS-WFL-007 | HACCP logs are scanned and shown in color. |
| W1-07 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | The reviewer signs and dates in the system, with the lots listed, before the first truck leaves. | Adopted | ECS-SIG-001, ECS-SIG-002, ECS-WFL-008, ECS-CAP-011, ECS-WFL-006 | Taken as asked. |
| W1-08 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | When an inspector asks for a log, the plant puts it in front of him. I do not want to hear that the line is down. | Modified | ECS-EDG-004, ECS-SRC-010 | Met from the node at the three node plants. At the other plants, paper covers the first 30 days and a company phone on a cellular network covers the rest, because only three nodes are funded. |
| W1-09 | 1 Plants and food safety, 9 June 2026 | Willie Howell | Trucks leave on time. I can live with one dispatch a year per plant held up on account of this. Not two. | Adopted | ECS-WFL-002, ECS-WFL-003, ECS-EDG-001, ECS-CAP-012, ECS-CAP-011, ECS-WFL-006 | Used as the test for placing edge nodes: more than one held dispatch in FY26 earns a node. |
| W1-10 | 1 Plants and food safety, 9 June 2026 | Willie Howell | If Moorhead cannot do a review, somebody trained at the plant does it there. Each plant has two people trained and they can stay trained. | Adopted | ECS-WFL-002, ECS-WFL-003, ECS-WFL-009, ECS-EDG-003, ECS-SEC-021, ECS-EDG-002 | Taken as asked. |
| W1-11 | 1 Plants and food safety, 9 June 2026 | Willie Howell | The gate looks up a bill of lading by trailer, load number or customer PO and has it inside five seconds. | Adopted | ECS-SRC-002, ECS-SRC-003, ECS-INT-018 | Taken as asked. |
| W1-12 | 1 Plants and food safety, 9 June 2026 | Willie Howell | Gate clerks see bills of lading. They do not see anything else. | Adopted | ECS-SEC-014 | Taken as asked. |
| W1-13 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Make the whole system Part 11. One standard, one training course, and no arguing about which plant is which. | Modified | ECS-SIG-003 | Part 11 applies to FM-710 at Inverness only. The other plants' logs are kept under USDA rules, or under the food safety plan rule at Stuttgart, and do not need it. |
| W1-14 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Lab results come across from the lab system on their own, tied to the lot. Nobody keys them. | Adopted | ECS-IDX-004 | Taken as asked. |
| W1-15 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Give me a lot number and I want everything that touches that lot: logs, lab, loads, feed if it is ours. Ten minutes, because that is what a customer gives us on a mock recall. | Modified | ECS-SRC-004, ECS-IDX-003 | Logs, lab results and loads come back from the lot number in 10 minutes. Feed does not, because no source system ties a feed batch to a product lot (OI-6). Loads depend on OI-5. |
| W1-16 | 1 Plants and food safety, 9 June 2026 | Barbara Abernathy | Paper is shredded 30 days after the scan passes inspection. | Modified | ECS-CAP-005, ECS-CAP-006 | Thirty days stands, with two more conditions: both copies are stored, and the paper is not on hold. |
| W1-17 | 1 Plants and food safety, 9 June 2026 | Willie Howell | Plant managers can read their own plant's records on a phone. | Modified | ECS-SRC-010, ECS-SEC-015, ECS-SEC-002 | Own plant and Internal class only, with a second factor. Personnel and medical files are not opened to plant managers. |
| W1-18 | 1 Plants and food safety, 9 June 2026 | Miguel Hawkins | Whatever sits in a plant has to run without a technician. The nearest one is usually two hours off. | Adopted | ECS-EDG-007, ECS-EDG-008 | Taken as asked. |
| W2-01 | 2 Finance and HR, 11 June 2026 | Lori Alexander | A clerk sitting on a voucher clicks the image button and the invoice opens. It works today on every voucher back to 2010. It has to work the morning after cutover. | Modified | ECS-INT-006, ECS-INT-007, ECS-INT-010, ECS-MIG-012, ECS-MIG-013, ECS-MIG-014 | The button works on every voucher the morning after cutover. Where the Schedule has ended the life of the image (FY2011 to FY2016, and FY2019), it opens a notice and not an image. |
| W2-02 | 2 Finance and HR, 11 June 2026 | Lori Alexander | The approval stamps and the coding block have to be on the image when it opens. The auditors look at the stamp before they look at the invoice. | Adopted | ECS-WFL-013, ECS-MIG-003, ECS-MIG-004 | Taken as asked. |
| W2-03 | 2 Finance and HR, 11 June 2026 | Lori Alexander | Search comes back in two seconds. | Adopted | ECS-SRC-001 | Taken as asked. |
| W2-04 | 2 Finance and HR, 11 June 2026 | Lori Alexander | Invoices that come to the AP mailbox go straight in. We stopped printing them in 2022. | Adopted | ECS-CAP-007 | Taken as asked. |
| W2-05 | 2 Finance and HR, 11 June 2026 | Lori Alexander | A match exception goes to the buyer at the plant and goes up to the plant controller if it sits two business days. | Adopted | ECS-WFL-010, ECS-WFL-011 | Taken as asked. |
| W2-06 | 2 Finance and HR, 11 June 2026 | Lori Alexander | Catch a duplicate invoice before it posts: same vendor, same number, same amount. | Adopted | ECS-WFL-012 | Taken as asked. |
| W2-07 | 2 Finance and HR, 11 June 2026 | Lori Alexander | Outside auditors get read-only access to a date range and it shuts itself off. | Adopted | ECS-SEC-016, ECS-SEC-017 | Taken as asked. |
| W2-08 | 2 Finance and HR, 11 June 2026 | Lori Alexander | Any result list exports to Excel. | Adopted | ECS-SRC-005 | Taken as asked. |
| W2-09 | 2 Finance and HR, 11 June 2026 | Lori Alexander | While we are at it, replace check printing. | Out of scope |   | Check printing is an ERP function (Charter 3). |
| W2-10 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | One employee file. I open the person and see everything, medical included, on one screen. | Modified | ECS-SRC-009, ECS-IDX-006, ECS-SEC-013 | One file and one screen, showing only what the user's role allows. Medical stays behind its wall (W4-08; HR-340 is Restricted). |
| W2-11 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | HR supervisors need a delete button. Pages get filed to the wrong person every week. | Declined | ECS-REC-016, ECS-REC-017 | Nobody deletes (W4-03). The need is a page in the wrong file, and a move fixes that. |
| W2-12 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | I-9s go when they are allowed to go, and not a day later than they have to. Old ones are nothing but exposure. | Adopted | ECS-REC-005, ECS-REC-009, ECS-REC-011, ECS-IDX-012, ECS-IDX-007 | Approval is collected in the 30 days before, so destruction falls on the day itself. |
| W2-13 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | When somebody leaves, the clock starts by itself. My people are not keying separations a second time. | Adopted | ECS-INT-011, ECS-INT-012, ECS-REC-003, ECS-REC-008 | IF-02 carries current workers only and TERM\_DT is empty on every row of the sample, so absence from the file is the signal. |
| W2-14 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | About one in eleven of our people has worked here before. When they come back it is the same file, not a new one. | Adopted | ECS-IDX-006, ECS-IDX-007, ECS-INT-013, ECS-REC-004, ECS-REC-019 | One file, with a separate employment period for each hire. |
| W2-15 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | If we get an I-9 notice I want a whole plant's I-9s pulled in a day. | Adopted | ECS-SRC-006, ECS-IDX-012 | Taken as asked. |
| W2-16 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | Show me by site who is missing what: no I-9, no handbook signature. | Adopted | ECS-SRC-007, ECS-SRC-008 | Taken as asked. |
| W2-17 | 2 Finance and HR, 11 June 2026 | Rosemary Lindqvist | Employees look up their own documents from home. | Out of scope |   | Employee self-service is excluded (Charter 3). |
| W3-01 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | Corporate sign-on, and a second factor outside the building. | Modified | ECS-SEC-001, ECS-SEC-002, ECS-SEC-021 | Adopted, except that a node plant's reviewer signs on at the node while the circuit is down (VAR-3). |
| W3-02 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | Everything is immutable for ten years, per EAS-12, and nobody can shorten it. That is our answer to ransomware and I am not looking for a second one. | Modified | ECS-REC-006, ECS-REC-007, ECS-REC-018 | Every document is locked and nobody can shorten a lock. The lock ends when retention ends and not at ten years (VAR-1). |
| W3-03 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | One tier for the whole product. Tier 2. Four hours is fine for documents. | Declined | ECS-SVC-001, ECS-SVC-003, ECS-SVC-005 | EAS-12 4.1 assigns tiers by service. Four hours would hold trucks at every plant: the longest wait any plant can absorb on a 95th percentile night is 106 minutes. |
| W3-04 | 3 Architecture, security and network, 16 June 2026 | Miguel Hawkins | Content leaves the plants between 03:00 and 05:00. That is when the pipe is quiet. | Declined | ECS-CAP-011, ECS-CAP-013 | First trucks leave between 01:50 and 03:30. A 03:00 start would miss the first truck at all nine plants. |
| W3-05 | 3 Architecture, security and network, 16 June 2026 | Miguel Hawkins | Twenty percent is the cap while a plant is running or loading. The scales and the line systems share that circuit. | Adopted | ECS-CAP-013 | Taken as asked. |
| W3-06 | 3 Architecture, security and network, 16 June 2026 | Miguel Hawkins | No circuit changes before FY28. A carrier order out here takes fourteen months when it goes well. | Adopted | ECS-CAP-013, ECS-SVC-008 | Taken as a constraint. All figures use today's circuits. |
| W3-07 | 3 Architecture, security and network, 16 June 2026 | Miguel Hawkins | An edge node is about the size of a small server and there is money for three. I would put them where the line is down most. | Modified | ECS-EDG-001 | Three nodes, placed where an outage would hold a truck more than once a year. The most downtime is at Stuttgart, Cleveland and De Queen: two send no packet, and De Queen would have had one held dispatch. |
| W3-08 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | We are a USDA company. Leave Part 11 out altogether. It doubles the validation work. | Modified | ECS-SIG-003 | Part 11 is left out everywhere except FM-710 at Inverness, where an electronic signature is the only record of a medicated batch. |
| W3-09 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | The document ID is the UUID. That is what every interface stores. | Modified | ECS-IDX-001, ECS-INT-008, ECS-INT-015 | The UUID is the document ID. IMG\_DOC\_KEY holds 12 characters and cannot take 36, so IF-01 stores a 12-character key that resolves to the UUID. |
| W3-10 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | Closed periods in the ERP are sealed. I am not opening them to rewrite image keys. | Adopted | ECS-INT-009, ECS-INT-006, ECS-MIG-012, ECS-INT-008 | Taken as asked. |
| W3-11 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | Interfaces are documented and versioned. No one reads the database directly. | Adopted | ECS-INT-004, ECS-INT-005 | Taken as asked. |
| W3-12 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | Audit events go to security monitoring as they happen. | Modified | ECS-AUD-003, ECS-EDG-011 | Within 5 minutes, as EAS-12 6.3 sets. A node that is cut off forwards its events on reconnection (VAR-4). |
| W3-13 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | Our keys, not the vendor's. | Adopted | ECS-SEC-008 | Taken as asked. |
| W3-14 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | The old systems are switched off 30 days after cutover. | Modified | ECS-MIG-001, ECS-MIG-008, ECS-MIG-009 | Users lose access on 3 March 2027, 30 days after cutover. Each system is switched off when it meets the conditions in section 6.5. All six hold unassigned containers today. |
| W3-15 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | If we leave the vendor, everything comes out with its metadata in a form somebody else can load. | Adopted | ECS-ADM-003 | Taken as asked. |
| W3-16 | 3 Architecture, security and network, 16 June 2026 | Miguel Hawkins | If a plant's queue is stuck for 15 minutes somebody gets paged, and the page says which plant. | Adopted | ECS-ADM-001, ECS-ADM-002 | Taken as asked. |
| W3-17 | 3 Architecture, security and network, 16 June 2026 | Peter Bryant | We own Microsoft licenses already. Write it around SharePoint Online. | Declined |   | Requirements do not name a product (EAS-12 3.6), and no platform has been chosen (Charter 5). |
| W4-01 | 4 Legal, feed and growers, 18 June 2026 | Margaret Johnson | I place a hold by matter, site, series and dates, and it bites the same day, on every copy and every version. | Adopted | ECS-HLD-001, ECS-HLD-002, ECS-HLD-003, ECS-HLD-004, ECS-EDG-010, ECS-REC-014, ECS-HLD-007 | Taken as asked. |
| W4-02 | 4 Legal, feed and growers, 18 June 2026 | Margaret Johnson | A hold beats everything: the schedule, the users, the administrators. | Adopted | ECS-HLD-002, ECS-HLD-006, ECS-HLD-008, ECS-REC-013, ECS-CAP-006, ECS-MIG-007 | Taken as asked. |
| W4-03 | 4 Legal, feed and growers, 18 June 2026 | Margaret Johnson | Nobody deletes. Not a supervisor, and not an administrator working alone. | Adopted | ECS-REC-010, ECS-REC-016 | Taken as asked. |
| W4-04 | 4 Legal, feed and growers, 18 June 2026 | Margaret Johnson | I need to show a judge what was destroyed, when, on whose approval and under which line of the schedule. | Adopted | ECS-REC-010, ECS-REC-015, ECS-AUD-006, ECS-INT-010, ECS-REC-009, ECS-REC-012, ECS-REC-014, ECS-REC-020 | Taken as asked. |
| W4-05 | 4 Legal, feed and growers, 18 June 2026 | Margaret Johnson | Exports for a case carry a hash, a load file and the original metadata. | Adopted | ECS-HLD-009, ECS-MIG-002 | Taken as asked. |

… (17 more rows in the original file)

**Sheet: Containers**

| Legacy container disposition: one row for each of the 857 containers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to M are the inventory counted on 30 June 2026. N to S are live formulas on sheets Schedule and Holds. Codes are tried in the order H, U, X, D, M. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Container | Repository | Name | Series | Site | Docs | Size GB | Earliest | Latest | Trigger date | Format | Copy of | Remarks in inventory | Trigger type | Years | Retention ends |
| LC-1001 | ImageTrail A | AP QRC FY2011 Q1 | FN-110 | HQ01 | 45829 | 6.28 | 2010-07-01 | 2010-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2018-06-30 |
| LC-1002 | ImageTrail A | AP QRC FY2011 Q2 | FN-110 | HQ01 | 41639 | 4.96 | 2010-10-01 | 2010-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2018-06-30 |
| LC-1003 | ImageTrail A | AP QRC FY2011 Q3 | FN-110 | HQ01 | 42869 | 5.53 | 2011-01-01 | 2011-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2018-06-30 |
| LC-1004 | ImageTrail A | AP QRC FY2011 Q4 | FN-110 | HQ01 | 38843 | 5.24 | 2011-04-01 | 2011-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2018-06-30 |
| LC-1005 | ImageTrail A | AP QRC FY2012 Q1 | FN-110 | HQ01 | 40165 | 5.26 | 2011-07-01 | 2011-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2019-06-30 |
| LC-1006 | ImageTrail A | AP QRC FY2012 Q2 | FN-110 | HQ01 | 44076 | 6.13 | 2011-10-01 | 2011-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2019-06-30 |
| LC-1007 | ImageTrail A | AP QRC FY2012 Q3 | FN-110 | HQ01 | 39805 | 4.78 | 2012-01-01 | 2012-03-31 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2019-06-30 |
| LC-1008 | ImageTrail A | AP QRC FY2012 Q4 | FN-110 | HQ01 | 40937 | 5.28 | 2012-04-01 | 2012-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2019-06-30 |
| LC-1009 | ImageTrail A | AP QRC FY2013 Q1 | FN-110 | HQ01 | 43254 | 5.23 | 2012-07-01 | 2012-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2020-06-30 |
| LC-1010 | ImageTrail A | AP QRC FY2013 Q2 | FN-110 | HQ01 | 38009 | 4.56 | 2012-10-01 | 2012-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2020-06-30 |
| LC-1011 | ImageTrail A | AP QRC FY2013 Q3 | FN-110 | HQ01 | 46379 | 5.47 | 2013-01-01 | 2013-03-31 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2020-06-30 |
| LC-1012 | ImageTrail A | AP QRC FY2013 Q4 | FN-110 | HQ01 | 45196 | 5.38 | 2013-04-01 | 2013-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2020-06-30 |
| LC-1013 | ImageTrail A | AP QRC FY2014 Q1 | FN-110 | HQ01 | 39115 | 4.77 | 2013-07-01 | 2013-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2021-06-30 |
| LC-1014 | ImageTrail A | AP QRC FY2014 Q2 | FN-110 | HQ01 | 45981 | 6.07 | 2013-10-01 | 2013-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2021-06-30 |
| LC-1015 | ImageTrail A | AP QRC FY2014 Q3 | FN-110 | HQ01 | 38253 | 5.2 | 2014-01-01 | 2014-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2021-06-30 |
| LC-1016 | ImageTrail A | AP QRC FY2014 Q4 | FN-110 | HQ01 | 44960 | 5.98 | 2014-04-01 | 2014-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2021-06-30 |
| LC-1017 | ImageTrail A | AP QRC FY2015 Q1 | FN-110 | HQ01 | 41149 | 5.39 | 2014-07-01 | 2014-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2022-06-30 |
| LC-1018 | ImageTrail A | AP QRC FY2015 Q2 | FN-110 | HQ01 | 45510 | 5.78 | 2014-10-01 | 2014-12-31 |   | TIFF G4 + .ann |   | 3 batches re-indexed | FY | 7 | 2022-06-30 |
| LC-1019 | ImageTrail A | AP QRC FY2015 Q3 | FN-110 | HQ01 | 40745 | 5.17 | 2015-01-01 | 2015-03-31 |   | TIFF G4 + .ann |   | 3 batches re-indexed | FY | 7 | 2022-06-30 |
| LC-1020 | ImageTrail A | AP QRC FY2015 Q4 | FN-110 | HQ01 | 40118 | 4.93 | 2015-04-01 | 2015-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2022-06-30 |
| LC-1021 | ImageTrail A | AP QRC FY2016 Q1 | FN-110 | HQ01 | 44857 | 5.74 | 2015-07-01 | 2015-09-30 |   | TIFF G4 + .ann |   | 3 batches re-indexed | FY | 7 | 2023-06-30 |
| LC-1022 | ImageTrail A | AP QRC FY2016 Q2 | FN-110 | HQ01 | 41094 | 5.71 | 2015-10-01 | 2015-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2023-06-30 |
| LC-1023 | ImageTrail A | AP QRC FY2016 Q3 | FN-110 | HQ01 | 38048 | 4.83 | 2016-01-01 | 2016-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2023-06-30 |
| LC-1024 | ImageTrail A | AP QRC FY2016 Q4 | FN-110 | HQ01 | 38527 | 4.7 | 2016-04-01 | 2016-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2023-06-30 |
| LC-1025 | ImageTrail A | AP QRC FY2017 Q1 | FN-110 | HQ01 | 43031 | 5.25 | 2016-07-01 | 2016-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2024-06-30 |
| LC-1026 | ImageTrail A | AP QRC FY2017 Q2 | FN-110 | HQ01 | 39570 | 4.67 | 2016-10-01 | 2016-12-31 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2024-06-30 |
| LC-1027 | ImageTrail A | AP QRC FY2017 Q3 | FN-110 | HQ01 | 39894 | 4.91 | 2017-01-01 | 2017-03-31 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2024-06-30 |
| LC-1028 | ImageTrail A | AP QRC FY2017 Q4 | FN-110 | HQ01 | 39828 | 4.9 | 2017-04-01 | 2017-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2024-06-30 |
| LC-1029 | ImageTrail A | AP QRC FY2018 Q1 | FN-110 | HQ01 | 45305 | 5.39 | 2017-07-01 | 2017-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2025-06-30 |
| LC-1030 | ImageTrail A | AP QRC FY2018 Q2 | FN-110 | HQ01 | 38315 | 5.02 | 2017-10-01 | 2017-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2025-06-30 |
| LC-1031 | ImageTrail A | AP QRC FY2018 Q3 | FN-110 | HQ01 | 38136 | 4.61 | 2018-01-01 | 2018-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2025-06-30 |
| LC-1032 | ImageTrail A | AP QRC FY2018 Q4 | FN-110 | HQ01 | 42160 | 5.35 | 2018-04-01 | 2018-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2025-06-30 |
| LC-1033 | ImageTrail A | AP QRC FY2019 Q1 | FN-110 | HQ01 | 38734 | 4.73 | 2018-07-01 | 2018-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2026-06-30 |
| LC-1034 | ImageTrail A | AP QRC FY2019 Q2 | FN-110 | HQ01 | 43682 | 5.72 | 2018-10-01 | 2018-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2026-06-30 |
| LC-1035 | ImageTrail A | AP QRC FY2019 Q3 | FN-110 | HQ01 | 40965 | 5.24 | 2019-01-01 | 2019-03-31 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2026-06-30 |
| LC-1036 | ImageTrail A | AP QRC FY2019 Q4 | FN-110 | HQ01 | 43205 | 5.53 | 2019-04-01 | 2019-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2026-06-30 |
| LC-1037 | ImageTrail A | AP QRC FY2020 Q1 | FN-110 | HQ01 | 39516 | 4.94 | 2019-07-01 | 2019-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2027-06-30 |
| LC-1038 | ImageTrail A | AP QRC FY2020 Q2 | FN-110 | HQ01 | 39850 | 5.46 | 2019-10-01 | 2019-12-31 |   | TIFF G4 + .ann |   | 3 batches re-indexed | FY | 7 | 2027-06-30 |
| LC-1039 | ImageTrail A | AP QRC FY2020 Q3 | FN-110 | HQ01 | 42014 | 5.71 | 2020-01-01 | 2020-03-31 |   | TIFF G4 + .ann |   | 3 batches re-indexed | FY | 7 | 2027-06-30 |
| LC-1040 | ImageTrail A | AP QRC FY2020 Q4 | FN-110 | HQ01 | 44930 | 5.71 | 2020-04-01 | 2020-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2027-06-30 |
| LC-1041 | ImageTrail A | AP QRC FY2021 Q1 | FN-110 | HQ01 | 43810 | 5.26 | 2020-07-01 | 2020-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2028-06-30 |
| LC-1042 | ImageTrail A | AP QRC FY2021 Q2 | FN-110 | HQ01 | 46210 | 5.64 | 2020-10-01 | 2020-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2028-06-30 |
| LC-1043 | ImageTrail A | AP QRC FY2021 Q3 | FN-110 | HQ01 | 40168 | 5.58 | 2021-01-01 | 2021-03-31 |   | TIFF G4 + .ann |   | 3 batches re-indexed | FY | 7 | 2028-06-30 |
| LC-1044 | ImageTrail A | AP QRC FY2021 Q4 | FN-110 | HQ01 | 40715 | 5.5 | 2021-04-01 | 2021-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2028-06-30 |
| LC-1045 | ImageTrail A | AP QRC FY2022 Q1 | FN-110 | HQ01 | 45979 | 5.7 | 2021-07-01 | 2021-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2029-06-30 |
| LC-1046 | ImageTrail A | AP QRC FY2022 Q2 | FN-110 | HQ01 | 39752 | 5.29 | 2021-10-01 | 2021-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2029-06-30 |
| LC-1047 | ImageTrail A | AP QRC FY2022 Q3 | FN-110 | HQ01 | 40307 | 5.16 | 2022-01-01 | 2022-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2029-06-30 |
| LC-1048 | ImageTrail A | AP QRC FY2022 Q4 | FN-110 | HQ01 | 44926 | 5.48 | 2022-04-01 | 2022-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2029-06-30 |
| LC-1049 | ImageTrail A | AP QRC FY2023 Q1 | FN-110 | HQ01 | 41228 | 5.69 | 2022-07-01 | 2022-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2030-06-30 |
| LC-1050 | ImageTrail A | AP QRC+QRP FY2023 Q2 | FN-110 | HQ01 | 72043 | 9.58 | 2022-10-01 | 2022-12-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2030-06-30 |
| LC-1051 | ImageTrail A | AP QRC+QRP FY2023 Q3 | FN-110 | HQ01 | 78427 | 10.43 | 2023-01-01 | 2023-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2030-06-30 |
| LC-1052 | ImageTrail A | AP QRC+QRP FY2023 Q4 | FN-110 | HQ01 | 78608 | 9.28 | 2023-04-01 | 2023-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2030-06-30 |
| LC-1053 | ImageTrail A | AP QRC+QRP FY2024 Q1 | FN-110 | HQ01 | 77294 | 9.2 | 2023-07-01 | 2023-09-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2031-06-30 |
| LC-1054 | ImageTrail A | AP QRC+QRP FY2024 Q2 | FN-110 | HQ01 | 74661 | 9.78 | 2023-10-01 | 2023-12-31 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2031-06-30 |
| LC-1055 | ImageTrail A | AP QRC+QRP FY2024 Q3 | FN-110 | HQ01 | 74254 | 10.1 | 2024-01-01 | 2024-03-31 |   | TIFF G4 + .ann |   |   | FY | 7 | 2031-06-30 |
| LC-1056 | ImageTrail A | AP QRC+QRP FY2024 Q4 | FN-110 | HQ01 | 75385 | 9.8 | 2024-04-01 | 2024-06-30 |   | TIFF G4 + .ann |   |   | FY | 7 | 2031-06-30 |
| LC-1057 | ImageTrail A | AP QRC+QRP FY2025 Q1 | FN-110 | HQ01 | 77948 | 9.2 | 2024-07-01 | 2024-09-30 |   | TIFF G4 + .ann |   | index rebuilt 2021 | FY | 7 | 2032-06-30 |

… (800 more rows and more columns in the original file)

**Sheet: Container summary**

| Container disposition: totals |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All cells are live on sheet Containers. |   |   |   |   |   |   |
| Code | Containers | Documents | GB | Meaning |   |   |
| H | 63 | 1462874 | 242.26 | On hold, migrated |   |   |
| M | 356 | 10737313 | 1973.52 | Migrate |   |   |
| U | 19 | 261098 | 131.1 | Unassigned, stays in place |   |   |
| X | 20 | 1385017 | 261.99 | Redundant, not migrated |   |   |
| D | 399 | 16635268 | 3080.98 | Destroy before the freeze |   |   |
| Total | 857 | 30481570 | 5689.85 |   |   |   |
| Counted as migrating (H, M, U) | 438 | 12461285 | 2346.88 |   |   |   |
| Check against sheet Repositories in the inventory | OK | OK | OK |   |   |   |
| Containers by repository | H | M | U | X | D | Total |
| ImageTrail A | 8 | 28 | 1 | 0 | 28 | 65 |
| ImageTrail B | 8 | 13 | 1 | 0 | 20 | 42 |
| DocuPlant QA | 0 | 105 | 2 | 0 | 147 | 254 |
| HRFile | 19 | 104 | 1 | 0 | 101 | 225 |
| SharePoint 2016 | 16 | 40 | 3 | 8 | 30 | 97 |
| Shared drives | 12 | 66 | 11 | 12 | 73 | 174 |
| Total | 63 | 356 | 19 | 20 | 399 | 857 |
| GB by repository | H | M | U | X | D | Total |
| ImageTrail A | 40.1 | 218.98 | 6.34 | 0 | 149.59 | 415.01 |
| ImageTrail B | 70.62 | 116.43 | 6.73 | 0 | 175.67 | 369.45 |
| DocuPlant QA | 0 | 889.73 | 7.42 | 0 | 2009.9 | 2907.05 |
| HRFile | 43.19 | 113.58 | 3.34 | 0 | 92.16 | 252.27 |
| SharePoint 2016 | 37.52 | 218.49 | 14.93 | 210.38 | 149.18 | 630.5 |
| Shared drives | 50.83 | 416.31 | 92.34 | 51.61 | 504.48 | 1115.57 |
| Total | 242.26 | 1973.52 | 131.1 | 261.99 | 3080.98 | 5689.85 |
| Containers on hold, by matter | Containers | Documents | GB |   |   |   |
| LH-2023-04 | 18 | 414400 | 43.65 |   |   |   |
| LH-2024-02 | 23 | 60662 | 67.89 |   |   |   |
| LH-2025-03 | 22 | 987812 | 130.72 |   |   |   |
| Total | 63 | 1462874 | 242.26 |   |   |   |
| Code D, by the date retention ends | Containers | Documents | GB | From | To |   |
| Already ended at issue | 342 | 14716795 | 2690.46 | 1990-01-01 | 2026-07-20 |   |
| Ends later in 2026, before 31 December | 16 | 31097 | 6.03 | 2026-07-21 | 2026-12-30 |   |
| Ends 31 December 2026 or after | 41 | 1887376 | 384.49 | 2026-12-31 | 2027-02-01 |   |
| Total | 399 | 16635268 | 3080.98 |   |   |   |
| ImageTrail voucher images (FN-110) | Documents |   |   |   |   |   |
| Migrate (H and M) | 3495022 |   |   |   |   |   |
| Destroyed (D) | 2552859 |   |   |   |   |   |
| Code M containers with a set end date | 321 |   |   |   |   |   |
| of these, ending before 1 February 2037 | 321 |   |   |   |   |   |
| Remarks that still cite LH-2022-07 | 15 |   |   |   |   |   |

**Sheet: Throughput**

| Throughput by plant: can the HACCP packet be reviewed in Moorhead before the first truck? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transfer minutes = pages x KB x 8 x 1.15 / usable rate (EAS-12 7.3). Blue cells are inputs. Times are plant local (Central), counted from the production date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of circuit allowed (EAS-12 7.2) |   |   |   |   | 0.2 |   |   |   |   |   |   |   |   |   |   |
| Protocol overhead (EAS-12 7.3) |   |   |   |   | 1.15 |   |   |   |   |   |   |   |   |   |   |
| Percentile (EAS-12 7.1) |   |   |   |   | 0.95 |   |   |   |   |   |   |   |   |   |   |
| Growth a year (Charter 5) |   |   |   |   | 0.03 |   |   |   |   |   |   |   |   |   |   |
| Held dispatches a plant accepts in a year (W1-09) |   |   |   |   | 1 |   |   |   |   |   |   |   |   |   |   |
| Site | Town | USDA inspected | Provisioned up, Mbps | Usable, Mbps | P95 HACCP pages | KB a page | Packet, MB | Transfer, min | Ready to send | Last page arrives | Review, min | Review complete | First truck | Margin, min | Latest review start |
| CF02 | Belzoni | Y | 50 | 10 | 1242 | 196 | 243.432 | 3.7326 | 1900-01-01 00:35 | 1900-01-01 00:38 | 35 | 1900-01-01 01:13 | 1900-01-01 03:00 | 106.267 | 1900-01-01 02:25 |
| CF03 | Isola | Y | 20 | 4 | 1040.4 | 196 | 203.918 | 7.8169 | 1900-01-01 00:50 | 1900-01-01 00:57 | 35 | 1900-01-01 01:32 | 1900-01-01 03:00 | 87.1831 | 1900-01-01 02:25 |
| CF04 | Eudora | Y | 6 | 1.2 | 976.4 | 196 | 191.374 | 24.4534 | 1900-01-01 00:55 | 1900-01-01 01:19 | 35 | 1900-01-01 01:54 | 1900-01-01 01:50 | -4.4534 | 1900-01-01 01:15 |
| CF05 | Greensboro | Y | 10 | 2 | 994.8 | 196 | 194.981 | 14.9485 | 1900-01-01 00:40 | 1900-01-01 00:54 | 35 | 1900-01-01 01:29 | 1900-01-01 02:45 | 75.0515 | 1900-01-01 02:10 |
| PL06 | Carthage | Y | 100 | 20 | 2566.8 | 196 | 503.093 | 3.857 | 1900-01-01 01:00 | 1900-01-01 01:03 | 50 | 1900-01-01 01:53 | 1900-01-01 03:30 | 96.143 | 1900-01-01 02:40 |
| PL07 | Forest | Y | 50 | 10 | 2345.2 | 196 | 459.659 | 7.0481 | 1900-01-01 00:45 | 1900-01-01 00:52 | 50 | 1900-01-01 01:42 | 1900-01-01 02:50 | 67.9519 | 1900-01-01 02:00 |
| PL08 | Farmerville | Y | 10 | 2 | 1986.4 | 196 | 389.334 | 29.849 | 1900-01-01 01:10 | 1900-01-01 01:39 | 50 | 1900-01-01 02:29 | 1900-01-01 02:50 | 20.151 | 1900-01-01 02:00 |
| PL09 | De Queen | Y | 20 | 4 | 2080.2 | 196 | 407.719 | 15.6292 | 1900-01-01 00:35 | 1900-01-01 00:50 | 50 | 1900-01-01 01:40 | 1900-01-01 02:45 | 64.3708 | 1900-01-01 01:55 |
| FP11 | Indianola | Y | 10 | 2 | 1152.8 | 196 | 225.949 | 17.3227 | 23:50 | 1900-01-01 00:07 | 40 | 1900-01-01 00:47 | 1900-01-01 01:50 | 62.6773 | 1900-01-01 01:10 |
| RM10 | Stuttgart | N | 10 | 2 | 311 | 196 | 60.956 | 4.6733 | 23:30 | 23:34 | none | n/a | 1900-01-01 01:30 | n/a | n/a |
| Stuttgart keeps rice food safety logs under QA-210. It is not under USDA inspection, so no pre-shipment review holds its trucks. It is shown for its circuit load only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Town | Margin as designed | Margin at 300 color | Margin if sending starts 03:00 | Margin if packet is half the day | Margin at year-5 growth | Margin, median night | Margin at 45 min review |   |   |   |   |   |   |   |
| CF02 | Belzoni | 106.267 | 102.344 | -38.7326 | 108.134 | 105.543 | 106.775 | 96.2674 |   |   |   |   |   |   |   |
| CF03 | Isola | 87.1831 | 78.9674 | -42.8169 | 91.0916 | 85.6662 | 88.2906 | 77.1831 |   |   |   |   |   |   |   |
| CF04 | Eudora | -4.4534 | -30.1544 | -129.453 | 7.7733 | -9.1986 | -1.1375 | -14.4534 |   |   |   |   |   |   |   |
| CF05 | Greensboro | 75.0515 | 59.3403 | -64.9485 | 82.5257 | 72.1507 | 76.9418 | 65.0515 |   |   |   |   |   |   |   |
| PL06 | Carthage | 96.143 | 92.0891 | -23.857 | 98.0715 | 95.3945 | 96.6641 | 101.143 |   |   |   |   |   |   |   |
| PL07 | Forest | 67.9519 | 60.5442 | -67.0481 | 71.4759 | 66.5842 | 68.8751 | 72.9519 |   |   |   |   |   |   |   |
| PL08 | Farmerville | 20.151 | -11.2208 | -89.849 | 35.0755 | 14.3588 | 24.7702 | 25.151 |   |   |   |   |   |   |   |
| PL09 | De Queen | 64.3708 | 47.9441 | -80.6292 | 72.1854 | 61.3379 | 66.491 | 69.3708 |   |   |   |   |   |   |   |
| FP11 | Indianola | 62.6773 | 44.4707 | -127.323 | 71.3386 | 59.3157 | 65.2288 | 57.6773 |   |   |   |   |   |   |   |
| Minutes. A negative figure means the first truck waits. Half the day: the case where each of the two shifts is sent as its own batch. Year-5 growth: six increases of 3 percent. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Town | Usable, Mbps | P95 day, all paper, MB | Hours to send at the cap |   |   |   |   |   |   |   |   |   |   |   |
| HQ01 | Moorhead | 100 | 54.6968 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| CF02 | Belzoni | 10 | 373.364 | 0.0954 |   |   |   |   |   |   |   |   |   |   |   |
| CF03 | Isola | 4 | 311.904 | 0.1993 |   |   |   |   |   |   |   |   |   |   |   |
| CF04 | Eudora | 1.2 | 293.763 | 0.6256 |   |   |   |   |   |   |   |   |   |   |   |
| CF05 | Greensboro | 2 | 298.944 | 0.382 |   |   |   |   |   |   |   |   |   |   |   |
| PL06 | Carthage | 20 | 771.163 | 0.0985 |   |   |   |   |   |   |   |   |   |   |   |
| PL07 | Forest | 10 | 712.423 | 0.1821 |   |   |   |   |   |   |   |   |   |   |   |
| PL08 | Farmerville | 2 | 585.339 | 0.7479 |   |   |   |   |   |   |   |   |   |   |   |
| PL09 | De Queen | 4 | 619.791 | 0.396 |   |   |   |   |   |   |   |   |   |   |   |
| FP11 | Indianola | 2 | 345.685 | 0.4417 |   |   |   |   |   |   |   |   |   |   |   |
| RM10 | Stuttgart | 2 | 117.088 | 0.1496 |   |   |   |   |   |   |   |   |   |   |   |
| FM12 | Inverness | 2 | 56.2428 | 0.0719 |   |   |   |   |   |   |   |   |   |   |   |
| DC13 | Cleveland | 4 | 142.982 | 0.0913 |   |   |   |   |   |   |   |   |   |   |   |
| At the 20 percent cap every site clears a 95th percentile day of paper in under an hour, so other content never needs a night window. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Outages**

| Outage test: which FY26 outages would have held a truck if every review were done in Moorhead? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The log is in UTC. Central is UTC-6 from 2 November 2025 to 8 March 2026 and UTC-5 otherwise. Held: the outage starts before the last page arrives, it is a production night, and the review then ends after the first truck. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Site | Down, UTC | Restored, UTC | Minutes | UTC offset | Down, local | Restored, local | Production date | Production night? | Packet ready | Last page due | Delay, min | Review complete | First truck | Overlap? |
| NT260000 | PL08 | 2025-07-03 16:30 | 2025-07-03 18:52 | 142 | 5 | 2025-07-03 11:30 | 2025-07-03 13:52 | 2025-07-02 | Yes | 2025-07-03 01:10 | 2025-07-03 01:39 | 0 | 2025-07-03 02:29 | 2025-07-03 02:50 | No |
| NT260009 | PL08 | 2025-07-06 21:07 | 2025-07-06 21:42 | 35 | 5 | 2025-07-06 16:07 | 2025-07-06 16:42 | 2025-07-06 | No | 2025-07-07 01:10 | 2025-07-07 01:39 | 0 | 2025-07-07 02:29 | 2025-07-07 02:50 | No |
| NT260017 | DC13 | 2025-07-07 16:59 | 2025-07-07 19:00 | 121 | 5 | 2025-07-07 11:59 | 2025-07-07 14:00 | 2025-07-06 | n/a |   |   |   |   |   | n/a |
| NT260022 | CF05 | 2025-07-09 16:21 | 2025-07-09 16:30 | 9 | 5 | 2025-07-09 11:21 | 2025-07-09 11:30 | 2025-07-08 | Yes | 2025-07-09 00:40 | 2025-07-09 00:54 | 0 | 2025-07-09 01:29 | 2025-07-09 02:45 | No |
| NT260031 | PL08 | 2025-07-10 21:24 | 2025-07-10 23:57 | 153 | 5 | 2025-07-10 16:24 | 2025-07-10 18:57 | 2025-07-10 | Yes | 2025-07-11 01:10 | 2025-07-11 01:39 | 0 | 2025-07-11 02:29 | 2025-07-11 02:50 | No |
| NT260035 | RM10 | 2025-07-11 14:58 | 2025-07-11 16:09 | 71 | 5 | 2025-07-11 09:58 | 2025-07-11 11:09 | 2025-07-10 | n/a |   |   |   |   |   | n/a |
| NT260042 | DC13 | 2025-07-11 16:46 | 2025-07-11 19:53 | 187 | 5 | 2025-07-11 11:46 | 2025-07-11 14:53 | 2025-07-10 | n/a |   |   |   |   |   | n/a |
| NT260052 | PL09 | 2025-07-12 14:56 | 2025-07-12 15:58 | 62 | 5 | 2025-07-12 09:56 | 2025-07-12 10:58 | 2025-07-11 | Yes | 2025-07-12 00:35 | 2025-07-12 00:50 | 0 | 2025-07-12 01:40 | 2025-07-12 02:45 | No |
| NT260060 | PL06 | 2025-07-16 13:04 | 2025-07-16 14:08 | 64 | 5 | 2025-07-16 08:04 | 2025-07-16 09:08 | 2025-07-15 | Yes | 2025-07-16 01:00 | 2025-07-16 01:03 | 0 | 2025-07-16 01:53 | 2025-07-16 03:30 | No |
| NT260065 | DC13 | 2025-07-17 13:54 | 2025-07-17 20:34 | 400 | 5 | 2025-07-17 08:54 | 2025-07-17 15:34 | 2025-07-16 | n/a |   |   |   |   |   | n/a |
| NT260074 | CF05 | 2025-07-17 17:47 | 2025-07-17 18:02 | 15 | 5 | 2025-07-17 12:47 | 2025-07-17 13:02 | 2025-07-17 | Yes | 2025-07-18 00:40 | 2025-07-18 00:54 | 0 | 2025-07-18 01:29 | 2025-07-18 02:45 | No |
| NT260080 | CF03 | 2025-07-22 19:40 | 2025-07-22 19:47 | 7 | 5 | 2025-07-22 14:40 | 2025-07-22 14:47 | 2025-07-22 | Yes | 2025-07-23 00:50 | 2025-07-23 00:57 | 0 | 2025-07-23 01:32 | 2025-07-23 03:00 | No |
| NT260089 | PL09 | 2025-07-22 21:37 | 2025-07-22 23:49 | 132 | 5 | 2025-07-22 16:37 | 2025-07-22 18:49 | 2025-07-22 | Yes | 2025-07-23 00:35 | 2025-07-23 00:50 | 0 | 2025-07-23 01:40 | 2025-07-23 02:45 | No |
| NT260095 | PL07 | 2025-07-23 06:10 | 2025-07-23 06:20 | 10 | 5 | 2025-07-23 01:10 | 2025-07-23 01:20 | 2025-07-22 | Yes | 2025-07-23 00:45 | 2025-07-23 00:52 | 0 | 2025-07-23 01:42 | 2025-07-23 02:50 | No |
| NT260098 | PL06 | 2025-07-24 06:29 | 2025-07-24 06:36 | 7 | 5 | 2025-07-24 01:29 | 2025-07-24 01:36 | 2025-07-23 | Yes | 2025-07-24 01:00 | 2025-07-24 01:03 | 0 | 2025-07-24 01:53 | 2025-07-24 03:30 | No |
| NT260108 | FP11 | 2025-07-24 18:34 | 2025-07-24 19:52 | 78 | 5 | 2025-07-24 13:34 | 2025-07-24 14:52 | 2025-07-24 | Yes | 2025-07-24 23:50 | 2025-07-25 00:07 | 0 | 2025-07-25 00:47 | 2025-07-25 01:50 | No |
| NT260116 | CF03 | 2025-07-27 16:34 | 2025-07-27 18:43 | 129 | 5 | 2025-07-27 11:34 | 2025-07-27 13:43 | 2025-07-26 | No | 2025-07-27 00:50 | 2025-07-27 00:57 | 0 | 2025-07-27 01:32 | 2025-07-27 03:00 | No |
| NT260123 | RM10 | 2025-07-28 13:10 | 2025-07-28 15:00 | 110 | 5 | 2025-07-28 08:10 | 2025-07-28 10:00 | 2025-07-27 | n/a |   |   |   |   |   | n/a |
| NT260129 | FP11 | 2025-07-28 14:21 | 2025-07-28 15:37 | 76 | 5 | 2025-07-28 09:21 | 2025-07-28 10:37 | 2025-07-27 | No | 2025-07-27 23:50 | 2025-07-28 00:07 | 0 | 2025-07-28 00:47 | 2025-07-28 01:50 | No |
| NT260137 | RM10 | 2025-07-29 18:23 | 2025-07-30 01:03 | 400 | 5 | 2025-07-29 13:23 | 2025-07-29 20:03 | 2025-07-29 | n/a |   |   |   |   |   | n/a |
| NT260142 | RM10 | 2025-07-29 19:55 | 2025-07-29 20:41 | 46 | 5 | 2025-07-29 14:55 | 2025-07-29 15:41 | 2025-07-29 | n/a |   |   |   |   |   | n/a |
| NT260150 | PL09 | 2025-07-31 05:25 | 2025-07-31 08:06 | 161 | 5 | 2025-07-31 00:25 | 2025-07-31 03:06 | 2025-07-30 | Yes | 2025-07-31 00:35 | 2025-07-31 00:50 | 151 | 2025-07-31 04:11 | 2025-07-31 02:45 | Yes |
| NT260155 | CF02 | 2025-08-01 06:12 | 2025-08-01 06:21 | 9 | 5 | 2025-08-01 01:12 | 2025-08-01 01:21 | 2025-07-31 | Yes | 2025-08-01 00:35 | 2025-08-01 00:38 | 0 | 2025-08-01 01:13 | 2025-08-01 03:00 | No |
| NT260165 | PL09 | 2025-08-06 00:22 | 2025-08-06 02:23 | 121 | 5 | 2025-08-05 19:22 | 2025-08-05 21:23 | 2025-08-05 | Yes | 2025-08-06 00:35 | 2025-08-06 00:50 | 0 | 2025-08-06 01:40 | 2025-08-06 02:45 | No |
| NT260169 | PL06 | 2025-08-06 06:36 | 2025-08-06 06:42 | 6 | 5 | 2025-08-06 01:36 | 2025-08-06 01:42 | 2025-08-05 | Yes | 2025-08-06 01:00 | 2025-08-06 01:03 | 0 | 2025-08-06 01:53 | 2025-08-06 03:30 | No |
| NT260177 | HQ01 | 2025-08-09 17:09 | 2025-08-09 20:04 | 175 | 5 | 2025-08-09 12:09 | 2025-08-09 15:04 | 2025-08-09 | n/a |   |   |   |   |   | n/a |
| NT260184 | DC13 | 2025-08-12 19:36 | 2025-08-12 23:38 | 242 | 5 | 2025-08-12 14:36 | 2025-08-12 18:38 | 2025-08-12 | n/a |   |   |   |   |   | n/a |
| NT260191 | PL07 | 2025-08-13 19:52 | 2025-08-13 23:04 | 192 | 5 | 2025-08-13 14:52 | 2025-08-13 18:04 | 2025-08-13 | Yes | 2025-08-14 00:45 | 2025-08-14 00:52 | 0 | 2025-08-14 01:42 | 2025-08-14 02:50 | No |
| NT260196 | PL07 | 2025-08-17 05:30 | 2025-08-17 08:46 | 196 | 5 | 2025-08-17 00:30 | 2025-08-17 03:46 | 2025-08-16 | No | 2025-08-17 00:45 | 2025-08-17 00:52 | 181 | 2025-08-17 04:43 | 2025-08-17 02:50 | Yes |
| NT260208 | PL06 | 2025-08-17 16:48 | 2025-08-17 16:57 | 9 | 5 | 2025-08-17 11:48 | 2025-08-17 11:57 | 2025-08-16 | No | 2025-08-17 01:00 | 2025-08-17 01:03 | 0 | 2025-08-17 01:53 | 2025-08-17 03:30 | No |
| NT260213 | DC13 | 2025-08-17 21:50 | 2025-08-18 04:11 | 381 | 5 | 2025-08-17 16:50 | 2025-08-17 23:11 | 2025-08-17 | n/a |   |   |   |   |   | n/a |
| NT260222 | RM10 | 2025-08-19 16:52 | 2025-08-19 16:59 | 7 | 5 | 2025-08-19 11:52 | 2025-08-19 11:59 | 2025-08-18 | n/a |   |   |   |   |   | n/a |
| NT260224 | RM10 | 2025-08-21 04:20 | 2025-08-21 07:40 | 200 | 5 | 2025-08-20 23:20 | 2025-08-21 02:40 | 2025-08-20 | n/a |   |   |   |   |   | n/a |
| NT260231 | CF03 | 2025-08-24 16:45 | 2025-08-24 18:27 | 102 | 5 | 2025-08-24 11:45 | 2025-08-24 13:27 | 2025-08-23 | No | 2025-08-24 00:50 | 2025-08-24 00:57 | 0 | 2025-08-24 01:32 | 2025-08-24 03:00 | No |
| NT260243 | FM12 | 2025-08-25 14:15 | 2025-08-25 15:36 | 81 | 5 | 2025-08-25 09:15 | 2025-08-25 10:36 | 2025-08-24 | n/a |   |   |   |   |   | n/a |
| NT260247 | PL06 | 2025-08-25 15:42 | 2025-08-25 17:21 | 99 | 5 | 2025-08-25 10:42 | 2025-08-25 12:21 | 2025-08-24 | No | 2025-08-25 01:00 | 2025-08-25 01:03 | 0 | 2025-08-25 01:53 | 2025-08-25 03:30 | No |
| NT260257 | PL08 | 2025-08-25 17:53 | 2025-08-25 18:08 | 15 | 5 | 2025-08-25 12:53 | 2025-08-25 13:08 | 2025-08-25 | Yes | 2025-08-26 01:10 | 2025-08-26 01:39 | 0 | 2025-08-26 02:29 | 2025-08-26 02:50 | No |
| NT260260 | PL08 | 2025-08-25 20:30 | 2025-08-25 20:46 | 16 | 5 | 2025-08-25 15:30 | 2025-08-25 15:46 | 2025-08-25 | Yes | 2025-08-26 01:10 | 2025-08-26 01:39 | 0 | 2025-08-26 02:29 | 2025-08-26 02:50 | No |
| NT260271 | RM10 | 2025-08-27 18:05 | 2025-08-27 23:20 | 315 | 5 | 2025-08-27 13:05 | 2025-08-27 18:20 | 2025-08-27 | n/a |   |   |   |   |   | n/a |
| NT260276 | FP11 | 2025-08-29 04:42 | 2025-08-29 07:02 | 140 | 5 | 2025-08-28 23:42 | 2025-08-29 02:02 | 2025-08-28 | Yes | 2025-08-28 23:50 | 2025-08-29 00:07 | 132 | 2025-08-29 02:59 | 2025-08-29 01:50 | Yes |
| NT260281 | RM10 | 2025-08-29 14:31 | 2025-08-29 15:29 | 58 | 5 | 2025-08-29 09:31 | 2025-08-29 10:29 | 2025-08-28 | n/a |   |   |   |   |   | n/a |
| NT260292 | CF03 | 2025-09-03 15:49 | 2025-09-03 21:27 | 338 | 5 | 2025-09-03 10:49 | 2025-09-03 16:27 | 2025-09-02 | Yes | 2025-09-03 00:50 | 2025-09-03 00:57 | 0 | 2025-09-03 01:32 | 2025-09-03 03:00 | No |
| NT260299 | PL07 | 2025-09-05 06:34 | 2025-09-05 06:47 | 13 | 5 | 2025-09-05 01:34 | 2025-09-05 01:47 | 2025-09-04 | Yes | 2025-09-05 00:45 | 2025-09-05 00:52 | 0 | 2025-09-05 01:42 | 2025-09-05 02:50 | No |
| NT260301 | FP11 | 2025-09-07 13:39 | 2025-09-07 14:04 | 25 | 5 | 2025-09-07 08:39 | 2025-09-07 09:04 | 2025-09-06 | No | 2025-09-06 23:50 | 2025-09-07 00:07 | 0 | 2025-09-07 00:47 | 2025-09-07 01:50 | No |
| NT260311 | CF04 | 2025-09-10 16:32 | 2025-09-10 17:14 | 42 | 5 | 2025-09-10 11:32 | 2025-09-10 12:14 | 2025-09-09 | Yes | 2025-09-10 00:55 | 2025-09-10 01:19 | 0 | 2025-09-10 01:54 | 2025-09-10 01:50 | No |
| NT260316 | PL08 | 2025-09-13 17:34 | 2025-09-13 17:49 | 15 | 5 | 2025-09-13 12:34 | 2025-09-13 12:49 | 2025-09-13 | Yes | 2025-09-14 01:10 | 2025-09-14 01:39 | 0 | 2025-09-14 02:29 | 2025-09-14 02:50 | No |
| NT260325 | CF04 | 2025-09-16 20:10 | 2025-09-16 20:17 | 7 | 5 | 2025-09-16 15:10 | 2025-09-16 15:17 | 2025-09-16 | Yes | 2025-09-17 00:55 | 2025-09-17 01:19 | 0 | 2025-09-17 01:54 | 2025-09-17 01:50 | No |
| NT260330 | RM10 | 2025-09-19 20:55 | 2025-09-19 22:51 | 116 | 5 | 2025-09-19 15:55 | 2025-09-19 17:51 | 2025-09-19 | n/a |   |   |   |   |   | n/a |
| NT260340 | RM10 | 2025-09-22 15:20 | 2025-09-22 18:26 | 186 | 5 | 2025-09-22 10:20 | 2025-09-22 13:26 | 2025-09-21 | n/a |   |   |   |   |   | n/a |
| NT260347 | FM12 | 2025-09-22 18:19 | 2025-09-22 18:42 | 23 | 5 | 2025-09-22 13:19 | 2025-09-22 13:42 | 2025-09-22 | n/a |   |   |   |   |   | n/a |
| NT260353 | CF04 | 2025-09-22 20:44 | 2025-09-22 21:16 | 32 | 5 | 2025-09-22 15:44 | 2025-09-22 16:16 | 2025-09-22 | Yes | 2025-09-23 00:55 | 2025-09-23 01:19 | 0 | 2025-09-23 01:54 | 2025-09-23 01:50 | No |
| NT260360 | PL08 | 2025-09-23 05:05 | 2025-09-23 09:25 | 260 | 5 | 2025-09-23 00:05 | 2025-09-23 04:25 | 2025-09-22 | Yes | 2025-09-23 01:10 | 2025-09-23 01:39 | 195 | 2025-09-23 05:44 | 2025-09-23 02:50 | Yes |
| NT260366 | FP11 | 2025-09-23 15:11 | 2025-09-23 15:56 | 45 | 5 | 2025-09-23 10:11 | 2025-09-23 10:56 | 2025-09-22 | Yes | 2025-09-22 23:50 | 2025-09-23 00:07 | 0 | 2025-09-23 00:47 | 2025-09-23 01:50 | No |
| NT260374 | CF03 | 2025-09-24 13:08 | 2025-09-24 13:45 | 37 | 5 | 2025-09-24 08:08 | 2025-09-24 08:45 | 2025-09-23 | Yes | 2025-09-24 00:50 | 2025-09-24 00:57 | 0 | 2025-09-24 01:32 | 2025-09-24 03:00 | No |
| NT260378 | PL09 | 2025-09-27 15:47 | 2025-09-27 16:23 | 36 | 5 | 2025-09-27 10:47 | 2025-09-27 11:23 | 2025-09-26 | Yes | 2025-09-27 00:35 | 2025-09-27 00:50 | 0 | 2025-09-27 01:40 | 2025-09-27 02:45 | No |
| NT260389 | PL08 | 2025-09-27 18:18 | 2025-09-27 18:35 | 17 | 5 | 2025-09-27 13:18 | 2025-09-27 13:35 | 2025-09-27 | No | 2025-09-28 01:10 | 2025-09-28 01:39 | 0 | 2025-09-28 02:29 | 2025-09-28 02:50 | No |
| NT260397 | CF05 | 2025-09-28 13:07 | 2025-09-28 13:27 | 20 | 5 | 2025-09-28 08:07 | 2025-09-28 08:27 | 2025-09-27 | No | 2025-09-28 00:40 | 2025-09-28 00:54 | 0 | 2025-09-28 01:29 | 2025-09-28 02:45 | No |

… (185 more rows and more columns in the original file)

**Sheet: Edge nodes**

| Edge node placement and size |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Three nodes are funded (Charter 5). A plant earns one when Moorhead cannot finish the review in time, or when outages would have held more than one truck in FY26. |   |   |   |   |   |   |   |   |
| Site | Town | FY26 outage min | Rank by downtime | Held dispatches, no node | Margin, min | Node? | Longest outage, min | Why |
| HQ01 | Moorhead | 502 | 13 | No packet | n/a |   | 206 | The Records Desk. None of its outages fell at night. |
| CF02 | Belzoni | 651 | 12 | 0 | 106.267 |   | 167 | No held dispatch. |
| CF03 | Isola | 1712 | 5 | 1 | 87.1831 |   | 338 | One held dispatch, which W1-09 accepts. |
| CF04 | Eudora | 1330 | 7 | 3 | -4.4534 | Node | 188 | The packet finishes 4.5 minutes after the first truck on a 95th percentile night with the circuit up, and three outages would have held a truck. |
| CF05 | Greensboro | 1298 | 8 | 4 | 75.0515 | Node | 236 | Four outages would have held a truck. |
| PL06 | Carthage | 775 | 10 | 0 | 96.143 |   | 167 | No held dispatch. |
| PL07 | Forest | 1762 | 4 | 1 | 67.9519 |   | 203 | One held dispatch. Four long outages fell after Saturdays with no production. |
| PL08 | Farmerville | 1377 | 6 | 3 | 20.151 | Node | 260 | Three outages would have held a truck, and the margin is the thinnest of any plant that can use the desk. |
| PL09 | De Queen | 2811 | 3 | 1 | 64.3708 |   | 247 | One held dispatch. Its other long outages were in the early evening, before the packet is ready. |
| FP11 | Indianola | 974 | 9 | 1 | 62.6773 |   | 256 | One held dispatch. |
| RM10 | Stuttgart | 7262 | 1 | No packet | n/a |   | 1105 | Most downtime of any site, but no pre-shipment review waits on it. |
| FM12 | Inverness | 701 | 11 | No packet | n/a |   | 184 | No pre-shipment review. |
| DC13 | Cleveland | 4713 | 2 | No packet | n/a |   | 400 | Second most downtime, but no pre-shipment review waits on it. |
|   | Nodes needed |   |   |   |   | 3 |   |   |
|   | Nodes funded |   |   |   |   | 3 |   |   |
| Site | Town | HACCP, GB a year FY26 | Sanitation, GB a year FY26 | Growth to FY32 | Years on hand at peak | GB at peak | GB provisioned |   |
| CF04 | Eudora | 41.7496 | 12.234 | 1.1941 | 4 | 257.837 | 412.539 |   |
| CF05 | Greensboro | 42.7862 | 12.5691 | 1.1941 | 4 | 264.389 | 423.022 |   |
| PL08 | Farmerville | 89.0038 | 25.8309 | 1.1941 | 4 | 548.475 | 877.559 |   |
| Three years after the end of the calendar year means up to four calendar years on hand. The largest figure sets the 1 TB requirement for all three (ECS-EDG-005). |   |   |   |   |   |   |   |   |

**Sheet: Records Desk**

| Records Desk load on a 95th percentile night |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Eight packets go to the desk. Each reviewer takes the waiting packet with the earliest latest-start time. |   |   |   |   |   |   |   |   |
| Three reviewers: every packet is done in time |   |   |   |   |   |   |   |   |
| Reviewer | Plant | Site | Arrives | Starts | Review, min | Ends | First truck | Margin, min |
| 1 | Indianola | FP11 | 1900-01-01 00:07 | 1900-01-01 00:07 | 40 | 1900-01-01 00:47 | 1900-01-01 01:50 | 62.6773 |
| 2 | Belzoni | CF02 | 1900-01-01 00:38 | 1900-01-01 00:38 | 35 | 1900-01-01 01:13 | 1900-01-01 03:00 | 106.267 |
| 1 | De Queen | PL09 | 1900-01-01 00:50 | 1900-01-01 00:50 | 50 | 1900-01-01 01:40 | 1900-01-01 02:45 | 64.3708 |
| 3 | Forest | PL07 | 1900-01-01 00:52 | 1900-01-01 00:52 | 50 | 1900-01-01 01:42 | 1900-01-01 02:50 | 67.9519 |
| 2 | Greensboro | CF05 | 1900-01-01 00:54 | 1900-01-01 01:13 | 35 | 1900-01-01 01:48 | 1900-01-01 02:45 | 56.2674 |
| 1 | Farmerville | PL08 | 1900-01-01 01:39 | 1900-01-01 01:40 | 50 | 1900-01-01 02:30 | 1900-01-01 02:50 | 19.3708 |
| 3 | Isola | CF03 | 1900-01-01 00:57 | 1900-01-01 01:42 | 35 | 1900-01-01 02:17 | 1900-01-01 03:00 | 42.9519 |
| 2 | Carthage | PL06 | 1900-01-01 01:03 | 1900-01-01 01:48 | 50 | 1900-01-01 02:38 | 1900-01-01 03:30 | 51.2674 |
| Least margin |   |   |   |   |   |   |   | 19.3708 |
| Two reviewers: at least one truck waits |   |   |   |   |   |   |   |   |
| Reviewer | Plant | Site | Arrives | Starts | Review, min | Ends | First truck | Margin, min |
| 1 | Indianola | FP11 | 1900-01-01 00:07 | 1900-01-01 00:07 | 40 | 1900-01-01 00:47 | 1900-01-01 01:50 | 62.6773 |
| 2 | Belzoni | CF02 | 1900-01-01 00:38 | 1900-01-01 00:38 | 35 | 1900-01-01 01:13 | 1900-01-01 03:00 | 106.267 |
| 1 | De Queen | PL09 | 1900-01-01 00:50 | 1900-01-01 00:50 | 50 | 1900-01-01 01:40 | 1900-01-01 02:45 | 64.3708 |
| 2 | Forest | PL07 | 1900-01-01 00:52 | 1900-01-01 01:13 | 50 | 1900-01-01 02:03 | 1900-01-01 02:50 | 46.2674 |
| 1 | Farmerville | PL08 | 1900-01-01 01:39 | 1900-01-01 01:40 | 50 | 1900-01-01 02:30 | 1900-01-01 02:50 | 19.3708 |
| 2 | Greensboro | CF05 | 1900-01-01 00:54 | 1900-01-01 02:03 | 35 | 1900-01-01 02:38 | 1900-01-01 02:45 | 6.2674 |
| 1 | Isola | CF03 | 1900-01-01 00:57 | 1900-01-01 02:30 | 35 | 1900-01-01 03:05 | 1900-01-01 03:00 | -5.6292 |
| 2 | Carthage | PL06 | 1900-01-01 01:03 | 1900-01-01 02:38 | 50 | 1900-01-01 03:28 | 1900-01-01 03:30 | 1.2674 |
| Least margin |   |   |   |   |   |   |   | -5.6292 |
| All 40,320 orders of the eight packets were tried for two reviewers. None meets every first truck. |   |   |   |   |   |   |   |   |

**Sheet: Capacity**

| Storage needed on 31 January 2032, the end of the fifth year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EAS-12 7.4 to 7.6. Each month column shows the GB captured that month if its retention ends after 31 January 2032, and zero if not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth at each 1 July |   | 0.03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| End of fifth year |   | 2032-01-31 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Text, indexes, renditions |   | 0.12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill limit |   | 0.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result |   | GB |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Migrated content (codes H, M, U) |   | 2346.88 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New content still inside retention |   | 4502.57 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Content on hand |   | 6849.45 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| With 12 percent added |   | 7671.39 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Usable capacity in each copy |   | 10959.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Usable capacity in both copies |   | 21918.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each copy, TB, rounded up to one decimal |   | 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each copy if all were locked ten years, GB |   | 14229.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Fiscal year | 2027 | 2027 | 2027 | 2027 | 2027 |
|   |   |   |   |   |   |   |   |   |   | Growth factor | 1.03 | 1.03 | 1.03 | 1.03 | 1.03 |
| Family | Code | Channel | Pages FY26 | KB a page | GB a year at FY26 volume | Trigger | Years | Months still held | GB on hand | GB captured in 5 years | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| HACCP logs | HAC | PAPER | 3306771 | 196 | 648.127 | CY | 3 | 37 | 2286.38 | 3606.25 | 0 | 0 | 0 | 0 | 0 |
| Sanitation logs | SSO | PAPER | 1487207 | 128 | 190.363 | CY | 3 | 37 | 671.537 | 1059.2 | 0 | 0 | 0 | 0 | 0 |
| Bills of lading | BOL | PAPER | 1409187 | 151 | 212.787 | FY | 3 | 43 | 866.904 | 1183.97 | 0 | 0 | 0 | 0 | 0 |
| Laboratory results | LAB | SYSTEM | 231139 | 88 | 20.3402 | CY | 5 | 60 | 113.175 | 113.175 | 1.7459 | 1.7459 | 1.7459 | 1.7459 | 1.7459 |
| AP invoices, paper | APV | PAPER | 221464 | 41 | 9.08 | FY | 7 | 60 | 50.5222 | 50.5222 | 0.7794 | 0.7794 | 0.7794 | 0.7794 | 0.7794 |
| AP invoices, email | APV | EMAIL\_PDF | 600512 | 94 | 56.4481 | FY | 7 | 60 | 314.083 | 314.083 | 4.8451 | 4.8451 | 4.8451 | 4.8451 | 4.8451 |
| Personnel | HRP | PAPER | 139270 | 58 | 8.0777 | EV | 7 | 60 | 44.945 | 44.945 | 0.6933 | 0.6933 | 0.6933 | 0.6933 | 0.6933 |
| Medical and exposure | HRM | PAPER | 19408 | 59 | 1.1451 | EV | 7 | 60 | 6.3713 | 6.3713 | 0.0983 | 0.0983 | 0.0983 | 0.0983 | 0.0983 |
| Drawings | ENG | PAPER | 5484 | 2980 | 16.3423 | EV | 5 | 60 | 90.9304 | 90.9304 | 1.4027 | 1.4027 | 1.4027 | 1.4027 | 1.4027 |
| Grower agreements | GRW | PAPER | 22561 | 63 | 1.4213 | EV | 7 | 60 | 7.9085 | 7.9085 | 0.122 | 0.122 | 0.122 | 0.122 | 0.122 |
| Feed batch, directives | FED | PAPER | 108206 | 64 | 6.9252 | CY | 3 | 37 | 24.4298 | 38.5325 | 0 | 0 | 0 | 0 | 0 |
| Customer specifications | CUS | SYSTEM | 41765 | 132 | 5.513 | CY | 4 | 49 | 25.3845 | 30.6748 | 0 | 0 | 0 | 0 | 0 |
| Total new content |   |   | 7592974 |   | 1176.57 |   |   |   | 4502.57 | 6546.56 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Capture profiles**

| Capture profile for each paper family |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trial ST-26-03. A profile qualifies when failures are 0.5 percent or less, and it is 300 dpi where the record is kept for ten years or more or until an unknown event. The smallest that qualifies is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Family | What it is | Series | Retention (years) | KB 200 bitonal | KB 300 bitonal | KB 200 gray | KB 300 gray | KB 200 color | KB 300 color | Fail % 200 bitonal | Fail % 300 bitonal | Fail % 200 gray | Fail % 300 gray | Fail % 200 color | Fail % 300 color |
| HAC | HACCP and food safety logs | QA-210 | 3 | 38 | 61 | 142 | 268 | 196 | 402 | 6.8 | 3.9 | 2.3 | 1.6 | 0.4 | 0.3 |
| SSO | Sanitation logs | QA-220 | 3 | 35 | 56 | 128 | 240 | 181 | 371 | 2.9 | 0.8 | 0.4 | 0.3 | 0.4 | 0.2 |
| BOL | Bills of lading, gate and seal | LG-410 | 3 | 44 | 72 | 151 | 281 | 208 | 419 | 3.1 | 0.9 | 0.3 | 0.3 | 0.3 | 0.2 |
| APV | AP invoices on paper | FN-110 | 7 | 41 | 66 | 149 | 274 | 203 | 411 | 0.4 | 0.2 | 0.2 | 0.1 | 0.2 | 0.1 |
| HRP | Personnel | HR-310 | event | 36 | 58 | 131 | 246 | 186 | 380 | 0.7 | 0.3 | 0.3 | 0.2 | 0.3 | 0.2 |
| HRM | Medical and exposure | HR-340 | event | 37 | 59 | 134 | 251 | 188 | 388 | 0.4 | 0.2 | 0.3 | 0.2 | 0.2 | 0.1 |
| ENG | Drawings | EN-620 | event | 310 | 520 | 1180 | 2250 | 1640 | 2980 | 1.9 | 0.9 | 0.8 | 0.6 | 0.3 | 0.2 |
| GRW | Grower agreements | GR-510 | event | 39 | 63 | 138 | 259 | 192 | 395 | 0.6 | 0.2 | 0.3 | 0.2 | 0.2 | 0.1 |
| FED | Feed batch sheets and directives | FM-710 | 3 | 40 | 64 | 144 | 265 | 199 | 405 | 0.7 | 0.4 | 0.4 | 0.3 | 0.3 | 0.2 |
|   |   |   | Names | 200 bitonal | 300 bitonal | 200 gray | 300 gray | 200 color | 300 color |   |   |   |   |   |   |
| Families that do not arrive on paper |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Family | Source | Series |   | KB per page |   |   |   |   |   |   |   |   |   |   |   |
| LAB | PDF from the laboratory system | QA-240 |   | 88 |   |   |   |   |   |   |   |   |   |   |   |
| CUS | PDF and DOCX converted on receipt | CS-810 |   | 132 |   |   |   |   |   |   |   |   |   |   |   |
| APV | Invoices received by email as PDF | FN-110 |   | 94 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (10 more sheets in the original file: Field mapping, Interfaces, ECS properties, Image key test, Schedule, Holds, FY26 volumes, HACCP daily, Site daily MB, FY26 data)
