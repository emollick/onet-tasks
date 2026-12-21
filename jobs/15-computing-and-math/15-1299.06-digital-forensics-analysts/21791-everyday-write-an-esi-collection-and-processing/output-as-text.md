# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VN-26-031\_Collection-Processing-Specification\_v1.0\_2026-04-14.docx

[Open the file](output/VN-26-031_Collection-Processing-Specification_v1.0_2026-04-14.docx) · Word document, 53 KB

SUPERIOR COURT OF THE STATE OF CALIFORNIA  
COUNTY OF FRESNO, CIVIL DIVISION

**NAVELENCIA ORCHARDS LP, et al.,** Plaintiffs,  
v.  
**WAHTOKE CREEK FRUIT COMPANY, INC.,** Defendant.  
Case No. 25CECG03318

DEFENDANT’S COLLECTION AND PROCESSING SPECIFICATION

Stipulation and Order re Electronically Stored Information, filed March 20, 2026, paragraph 18

[TABLE]

#### 1. Basis

This Specification states what Defendant Wahtoke Creek Fruit Company, Inc. (“Wahtoke Creek”) and its vendor, Van Ness Litigation Support, Inc. (“Van Ness”), will do to collect and process electronically stored information. The Order controls if the two differ. References to “¶” are to the Order, and defined terms have the Order’s meaning.

It includes the points counsel agreed on April 8, 2026 and confirmed in writing on April 9, 2026 (the “April 9 confirmation”). Where the Order is silent, the choice Wahtoke Creek has made is stated. All dates and times are Pacific.

Each source has a number, VN-26-031-E001 through E029, shortened here to E001 and so on. That number is the SourceID in every report and production.

#### 2. Sources to be collected (¶18(a))

Twenty-nine sources will be collected. Appendix A lists each one with its custodian, the dates it covers, the method, the preservation step and the planned date. The methods are:

[TABLE]

“User-created files” means documents, spreadsheets, presentations, PDFs, images, text files, audio, video, email stores and archives. Programs, operating system files and application caches are not processed. The whole image is preserved.

#### 3. ESI that has been lost and sources that will not be collected (¶18(b))

##### 3.1 ESI known to be lost

The dates below come from system settings and IT records. The collection log will state the earliest message actually found in each Teams source and on each phone.

| **What**                                                               | **Dates affected**                                    | **What happened**                                                                                                                                                                          | **What remains**                                                                                                                                                                                                               |
|------------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Teams chats: Petrov, Jones, Morris, Garcia**                         | September 6, 2022 to August 11, 2023                  | Teams began on September 6, 2022 with a retention policy that deletes each message two years after it is sent. Litigation Holds placed August 12, 2025 kept only messages not yet deleted. | Chats sent on or after August 12, 2023.                                                                                                                                                                                        |
| **Teams chats: Mendoza**                                               | May 15, 2023 (her start date) to about April 14, 2024 | The same policy. Her mailbox was not on hold before April 2026 (section 4.2).                                                                                                              | Later chats, and her chats with the four custodians above sent on or after August 12, 2023, from their mailboxes.                                                                                                              |
| **Channel posts, “Grower Accounting” team**                            | September 6, 2022 to about April 14, 2024             | The same policy. Holds on individual mailboxes do not cover channel posts.                                                                                                                 | Later posts. The team’s files are not affected.                                                                                                                                                                                |
| **Text and iMessages on Mr. Morris’s company iPhone**                  | January 1, 2022 to February 28, 2025                  | He returned the phone when he left on February 28, 2025. It was reset on March 10, 2025 and reissued. No copy was made, and iCloud backup was off.                                         | Messages he exchanged with Mr. Petrov, Ms. Mendoza or Mr. Garcia, to the extent they are on those phones. The image of his laptop (E020) will be checked for a local phone backup and the result stated in the collection log. |
| **Files on Mr. Garcia’s former laptop, outside Desktop and Documents** | January 1, 2022 to June 10, 2024                      | The laptop was replaced on June 10, 2024 and recycled on June 28, 2024.                                                                                                                    | Desktop and Documents, which were syncing to his OneDrive (E010) before the change.                                                                                                                                            |

The end date of “about April 14, 2024” assumes that the holds in section 4.2 took effect on April 15, 2026. The policy deletes one more day of messages for each day without a hold. Microsoft 365 is not covered by the company’s server backups, so the lost Teams messages cannot be restored from them.

No loss of in-scope email is known. Email that a user deleted is recoverable for 14 days unless the mailbox is on hold, so an email deleted more than 14 days before its mailbox went on hold could not be recovered.

##### 3.2 Sources that will not be collected

Appendix B lists each other source known to hold or to have held in-scope ESI that will not be collected, with the reason. These are mainly the categories in ¶4 and content that ¶¶6 to 9 place outside collection or processing.

#### 4. Preservation (¶18(c))

##### 4.1 Steps already taken

| **Date**            | **Step**                                                                                                                                                                       |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **March 3, 2025**   | Mr. Morris’s laptop powered off and stored; not used since. His OneDrive copied to the Field share before the account expired.                                                 |
| **August 11, 2025** | Written hold notices sent to Mr. Petrov, Ms. Jones, Mr. Morris and Mr. Garcia.                                                                                                 |
| **August 12, 2025** | Litigation Hold, with no end date, placed on the Petrov, Jones, Morris, Garcia and groweracct mailboxes. Do-not-delete notice sent to everyone with access to the four shares. |
| **March 23, 2026**  | Written hold notice sent to Ms. Mendoza. Do-not-delete notice for the four shares sent again.                                                                                  |

##### 4.2 Steps directed on April 14, 2026, to be in place by April 15, 2026

- Litigation Hold, with no end date, on Ms. Mendoza’s mailbox, which also holds her Teams chats.

- A Purview hold on the “Grower Accounting” team’s channel posts and files.

- The two-year Teams retention policy turned off.

- A Litigation Hold on the fieldreports mailbox, which needs a license assigned first.

- A Purview hold on the OneDrive accounts of Mr. Petrov, Ms. Jones, Mr. Garcia and Ms. Mendoza.

The collection log will state the date and time each hold took effect.

##### 4.3 Sources in daily use

The shares, computers and phones remain in use until collected. No listed device will be reset, replaced or reissued before its image is verified. Mr. Morris’s laptop will stay powered off until it is imaged. PackLedger is not purged, its changes are logged, and the database holding the 2022 season is read-only.

#### 5. Verification, storage and tracking (¶18(d))

- **Hashing.** SHA-256 (and MD5) is calculated at acquisition for every item: each drive image, share image, Microsoft 365 export file, phone extraction, Gmail export and accounting file. SHA-256 is calculated again after every transfer and compared. An item that does not match is copied or collected again.

- **Custody.** A chain-of-custody form is opened for each source number at hand-over and records every later transfer.

- **Storage.** Two copies, preservation and working, are kept on separate encrypted drives in an evidence safe with a two-person access log. Processing uses the working copy only.

- **Originals.** Devices go back to their users the same day. Mr. Morris’s laptop goes back to secure storage, powered off.

- **End of case.** Within sixty days after final disposition, Wahtoke Creek and Van Ness will return or destroy Plaintiffs’ ESI, destroy collected images they no longer have a duty to keep, and confirm in writing (¶23).

#### 6. Processing settings (¶18(e))

The steps run in this order: expand containers, remove system files, remove duplicates, apply the date filter, run search terms, promote to review.

| **Setting**                         | **What will be done**                                                                                                                                                                                                                                                                                                                                                                         |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Time zone**                       | America/Los_Angeles with daylight saving time observed, for processing and display (¶11).                                                                                                                                                                                                                                                                                                     |
| **System files**                    | Loose files on the NIST NSRL list are removed, using the set current when processing starts. The processing report states the version. An attachment is never removed from its parent.                                                                                                                                                                                                        |
| **Duplicate hash**                  | MD5, across all custodians, at family level. This is the HashValue field. SHA-256 is used for verification, not for duplicate removal.                                                                                                                                                                                                                                                        |
| **Email fields hashed**             | From, To, CC, BCC, Subject, date and time sent (Pacific with UTC offset, to the second), body text with white space removed, attachment names and attachment hashes. Because BCC is hashed, a sender’s copy that shows a BCC is kept in addition to the recipient’s copy.                                                                                                                     |
| **Loose files hashed**              | MD5 of the file. A loose file is never treated as a duplicate of an attachment.                                                                                                                                                                                                                                                                                                               |
| **Copy kept**                       | The copy kept is the first in this order: the custodians as listed in ¶3, shared mailboxes, team site, shares. AllCustodians lists every custodian or shared source that held a copy and is updated with each production. Files from the copy of Mr. Morris’s OneDrive are attributed to him, and email in the two old PST files in GrowerAcct to Ms. Jones.                                  |
| **Date filter: email**              | Date sent, from 12:00:00 a.m. January 1, 2022 through 11:59:59 p.m. March 31, 2025. Attachments follow the parent. Email inside PST, OST and MBOX files, and saved .msg and .eml files, is filtered as email. Calendar items and drafts with no sent date are kept.                                                                                                                           |
| **Date filter: loose files**        | A file is kept if its last-modified date is in the Relevant Period, or if it sits in or below a folder for the 2022, 2023 or 2024 season, whatever its date. Last-modified means the embedded date or, if there is none, the date recorded by the file system, OneDrive or SharePoint. A missing date, or one before 1980 or after collection, is treated as unreliable and the file is kept. |
| **Duplicates and dates**            | Duplicates are removed before the date filter, so the date test looks at every copy. A file is kept if any copy of it meets the test, even when the copy retained does not.                                                                                                                                                                                                                   |
| **Containers and embedded objects** | ZIP, RAR, 7z, PST, OST and MBOX files are expanded. The date filter applies to the contents, not the container. Embedded Office objects are extracted as family members. Inline logos and signature images under 10 KB stay in the email and are not separate documents.                                                                                                                      |
| **Families**                        | An email and its attachments, or a file and the objects extracted from it. Files in the same loose ZIP are not a family. A hit on any member brings in the whole family (¶15).                                                                                                                                                                                                                |
| **Text and OCR**                    | Native text is extracted, including hidden rows and sheets, comments, speaker notes and tracked changes. Images, and PDF pages with fewer than 25 characters of text, are OCR’d in English and Spanish.                                                                                                                                                                                       |
| **Linked documents**                | See section 6.1.                                                                                                                                                                                                                                                                                                                                                                              |
| **Spanish**                         | Documents and messages in Spanish are produced in the original. They are not translated.                                                                                                                                                                                                                                                                                                      |

##### 6.1 Linked documents (¶17)

The Microsoft 365 export tool available to Wahtoke Creek does not collect a document that an email or Teams message links to, and cannot retrieve the version that existed when the link was sent. Wahtoke Creek will therefore:

- Collect the team site and the four OneDrive accounts whole, which captures the **current version** of most linked documents. The April 9 confirmation accepts current versions on this basis.

- Fill in LinkedDocs for every email and message with a link: the address of each linked document, and its SourceID if it was collected. Links to Mr. Morris’s expired OneDrive are matched by file name and path to the copy in the Field share (E015) where possible.

- Treat a linked document as a loose file, not as an attachment. It is filtered and searched on its own, and a hit on the message does not by itself bring it in. Links to outside sites are listed but not collected.

#### 7. Search index (¶18(f))

The 16 terms in Exhibit A are run in dtSearch, exactly as written, on email and loose files, including Mr. Petrov’s Gmail, and on Teams messages. They are not run on phone messages or accounting data.

| **Setting**               | **Treatment**                                                                                                                                                                                                                                                 |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Hyphen**                | Indexed as a space. “pack-out” is found as “pack out”. G-0118 is found when written “G-0118” or “G 0118”, but not “G0118”.                                                                                                                                    |
| **Other punctuation**     | Also indexed as a space, including the period, slash, underscore, apostrophe and @ sign. Words in file names such as Pool_Close_2023 are therefore searchable.                                                                                                |
| **Accents**               | Ignored. “liquidación” and “liquidacion” are both found.                                                                                                                                                                                                      |
| **Numbers**               | Indexed, including inside words, so that term 12 works and G-0203\* also finds G-0203B.                                                                                                                                                                       |
| **Noise words**           | Van Ness’s standard list of 120 words, less every word or single letter used in an Exhibit A term. “Out” (term 4), “after” (term 8) and “G” (term 12) are therefore searchable, and those phrases are found as written. The list will be supplied on request. |
| **Case, stemming, fuzzy** | Not case-sensitive. Stemming, fuzzy and synonym searching are off. Only the asterisk expands a word.                                                                                                                                                          |
| **Fields searched**       | Body or extracted and OCR text, subject, sender and recipient fields, attachment names and file name. Folder paths are not searched.                                                                                                                          |

#### 8. Phone and Teams messages (¶18(g))

##### 8.1 Which phone messages are processed

SMS, MMS, RCS, iMessage and WhatsApp messages dated January 1, 2022 through March 31, 2025 in a conversation that (a) includes a Grower Contact, including a group conversation, or (b) is solely among the five custodians. Grower Contacts are matched by every telephone number on the March 13, 2026 list, including the former number noted there, and for iMessage also by email address. No search terms are applied. Photos, voice notes and documents sent in a selected conversation are processed with it.

From a company phone, the rest of the extraction is preserved but not processed. From Mr. Garcia’s phone, nothing else is taken.

##### 8.2 Teams messages

Chats and channel posts in the Relevant Period are subject to Exhibit A. A hit brings in the full conversation day. Each channel is treated as one conversation.

##### 8.3 How messages are presented

- **One document per conversation per calendar day**, midnight to midnight Pacific, with all participants shown. A day with a hit does not bring in the day before or after.

- Files sent in a message are family members of that day’s document. Voice notes are produced in native form with a slip sheet and are not transcribed.

- The duplicate hash for a conversation day uses the application, conversation, participants, date, and each message’s sender, time and text. Identical days are removed. If two custodians’ copies differ in any way, for example because one is incomplete, both are kept.

#### 9. Accounting exports (¶18(h))

Wahtoke Creek will export the ten PackLedger reports in Appendix C, which cover all five items in Exhibit C. The exports are comma-delimited text (UTF-8) with a header row, in one file per report per season.

- **Season** means the harvest year assigned in PackLedger, not the posting date. The 2022 season is exported from the archive database (E028) and the 2023 and 2024 seasons from the current database (E029). The current database will also be checked for 2022-season rows, and any found will be exported.

- **Plaintiffs’ grower numbers** are the seven on the Grower Contact list: G-0118, G-0142, G-0167, G-0203, G-0203B, G-0211 and G-0236.

- **Pool reports** cover the whole pool for every pool that includes a Plaintiff’s fruit. Growers who are not parties are shown by grower number only. The list of pools is supplied with the exports.

- **Totals.** Each file has a row count and a control total, in both dollars and boxes where the report carries both. The total is taken in PackLedger and compared with the sum of the exported file.

- **Code tables.** The charge code table and the crosswalk between the two-digit codes used before 2023 and the four-digit codes used since are supplied in full. The grower number table is supplied for Plaintiffs’ numbers only.

- **Run date.** Pools can be adjusted after close, so each export states the date and time it was run and reflects the data at that time. Pool average prices are those posted at close.

#### 10. Files that cannot be processed (¶18(i))

Every file that fails is given one code, two attempts and a final status. Nothing is dropped without a line in the exception report. A file that cannot be searched is not excluded because it has no search hit.

| **Code** | **Meaning**                     | **What will be done**                                                 |
|----------|---------------------------------|-----------------------------------------------------------------------|
| **X1**   | Password or encryption          | Ask the custodian for passwords, then try a word list for this matter |
| **X2**   | Corrupt or will not open        | Try a second tool, then look for another copy                         |
| **X3**   | No text after OCR               | Flag for manual review                                                |
| **X4**   | Unsupported type                | Flag; produce in native form if responsive                            |
| **X5**   | Zero bytes                      | List                                                                  |
| **X6**   | Container only partly expanded  | Run again from the working copy                                       |
| **X7**   | Could not be read at collection | Collect again, or explain                                             |

#### 11. Contents of the reports (¶18(j))

[TABLE]

These dates are five and fifteen court days after May 15, 2026 (¶20). Memorial Day, May 25, is not counted.

#### 12. Order and dates of collection (¶18(k))

| **Planned date**       | **Sources**                                                                                                        |
|------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Monday, April 27**   | All Microsoft 365 sources (E001 to E013); Mr. Morris’s laptop (E020)                                               |
| **Tuesday, April 28**  | Packing office computer (E022) and Ms. Mendoza’s phone (E025); the four file shares, in the evening (E014 to E017) |
| **Thursday, April 30** | Mr. Garcia’s laptop (E021) and his own phone (E026)                                                                |
| **Monday, May 4**      | Mr. Petrov’s laptop (E018), phone (E024) and Gmail (E027)                                                          |
| **Thursday, May 7**    | PackLedger archive database, 2022 season (E028)                                                                    |
| **Friday, May 8**      | Ms. Jones’s computer (E019) and external drive (E023); PackLedger current database, 2023 and 2024 seasons (E029)   |
| **May 11 to May 15**   | Held open for any source that has to be moved or collected again                                                   |

Microsoft 365, the shared computer and the shares come first because they change daily. The other dates follow the custodians’ availability. A source may move to another day if a person or device is not available, but all collection will be completed by May 15, 2026, and the collection log will show the actual dates.

First production is due June 26, 2026, with production substantially complete by July 31, 2026 (¶21). Form of production and metadata fields are as stated in ¶22 and Exhibit B.

[TABLE]

#### Appendix A. Sources to be collected

Source numbers carry the prefix VN-26-031-. “Full history” means the source is collected whole and filtered to the Relevant Period in processing. Planned dates are in 2026. “Directed April 14” means the step in section 4.2, to be in place by April 15, 2026.

| **No.**                          | **Source**                                                                                                        | **Custodian**                                 | **Dates covered**                                                                                      | **Method**                                                               | **Preservation**                                                        | **Planned** |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|-------------------------------------------------------------------------|-------------|
| **Microsoft 365**                |                                                                                                                   |                                               |                                                                                                        |                                                                          |                                                                         |             |
| **E001**                         | Mailbox, with Teams chats                                                                                         | Terrence Petrov                               | Email: full history. Teams chats: from August 12, 2023                                                 | Purview export, whole                                                    | Hold notice August 11, 2025; Litigation Hold August 12, 2025            | April 27    |
| **E002**                         | Mailbox and online archive, with Teams chats                                                                      | Olivia Jones                                  | Email: full history. Teams chats: from August 12, 2023                                                 | Purview export, whole                                                    | Hold notice August 11, 2025; Litigation Hold August 12, 2025            | April 27    |
| **E003**                         | Mailbox, with Teams chats                                                                                         | Sean Morris                                   | Email: full history; he left February 28, 2025. Teams chats: from August 12, 2023                      | Purview export, whole                                                    | Hold notice August 11, 2025; Litigation Hold August 12, 2025            | April 27    |
| **E004**                         | Mailbox, with Teams chats                                                                                         | Nicholas Garcia                               | Email: full history. Teams chats: from August 12, 2023                                                 | Purview export, whole                                                    | Hold notice August 11, 2025; Litigation Hold August 12, 2025            | April 27    |
| **E005**                         | Mailbox, with Teams chats                                                                                         | Jessica Mendoza                               | Email: from May 15, 2023 (start date). Teams chats: from about April 15, 2024                          | Purview export, whole                                                    | Hold notice March 23, 2026; Litigation Hold directed April 14           | April 27    |
| **E006**                         | Shared mailbox, groweracct                                                                                        | Accounting (shared)                           | Full history                                                                                           | Purview export, whole                                                    | Litigation Hold August 12, 2025                                         | April 27    |
| **E007**                         | Shared mailbox, fieldreports                                                                                      | Field (shared)                                | Full history                                                                                           | Purview export, whole                                                    | Litigation Hold directed April 14                                       | April 27    |
| **E008**                         | OneDrive                                                                                                          | Terrence Petrov                               | Full history                                                                                           | Purview export, whole                                                    | Hold notice August 11, 2025; Purview hold directed April 14             | April 27    |
| **E009**                         | OneDrive                                                                                                          | Olivia Jones                                  | Full history                                                                                           | Purview export, whole                                                    | Hold notice August 11, 2025; Purview hold directed April 14             | April 27    |
| **E010**                         | OneDrive, including Desktop and Documents synced from his former laptop                                           | Nicholas Garcia                               | Full history                                                                                           | Purview export, whole                                                    | Hold notice August 11, 2025; Purview hold directed April 14             | April 27    |
| **E011**                         | OneDrive                                                                                                          | Jessica Mendoza                               | From May 15, 2023 (start date)                                                                         | Purview export, whole                                                    | Hold notice March 23, 2026; Purview hold directed April 14              | April 27    |
| **E012**                         | “Grower Accounting” team, channel posts (General, Pool Close, Charges)                                            | Accounting, field and packing office (shared) | From about April 15, 2024                                                                              | Purview export, whole                                                    | Purview hold and end of retention policy directed April 14              | April 27    |
| **E013**                         | “Grower Accounting” team, files                                                                                   | Accounting, field and packing office (shared) | Full history; current versions                                                                         | Purview export, whole                                                    | Purview hold directed April 14                                          | April 27    |
| **File server**                  |                                                                                                                   |                                               |                                                                                                        |                                                                          |                                                                         |             |
| **E014**                         | GrowerAcct share: pool worksheets, settlement backup, charge and rate sheets, code tables, two old PST files      | Accounting (shared); PST files: Olivia Jones  | Season folders from 2014 on                                                                            | Logical forensic image, whole share                                      | Do-not-delete notices August 12, 2025 and March 23, 2026                | April 28    |
| **E015**                         | Field share: field reports, crop estimates, visit notes, and the copy of Mr. Morris’s OneDrive made March 3, 2025 | Field (shared); OneDrive copy: Sean Morris    | Full history; OneDrive copy to March 3, 2025                                                           | Logical forensic image, whole share                                      | As E014                                                                 | April 28    |
| **E016**                         | QC\Packout share: packout and cull sheets by lot                                                                  | Quality control (shared)                      | Full history, by season                                                                                | Logical forensic image, whole share                                      | As E014                                                                 | April 28    |
| **E017**                         | Sales share: pool sales backup, broker confirmations, price adjustments, customer claims                          | Sales (shared)                                | Full history, by season                                                                                | Logical forensic image, whole share                                      | As E014                                                                 | April 28    |
| **Computers and external drive** |                                                                                                                   |                                               |                                                                                                        |                                                                          |                                                                         |             |
| **E018**                         | Dell Latitude 7440 laptop, 512 GB                                                                                 | Terrence Petrov                               | All user-created files on the drive                                                                    | Full physical image                                                      | Hold notice August 11, 2025                                             | May 4       |
| **E019**                         | Dell OptiPlex 7010 desktop, 1 TB, including C:\PoolWork                                                           | Olivia Jones                                  | All user-created files on the drive                                                                    | Full physical image                                                      | Hold notice August 11, 2025                                             | May 8       |
| **E020**                         | Dell Latitude 5420 laptop, 256 GB                                                                                 | Sean Morris                                   | To March 3, 2025, when it was powered off                                                              | Full physical image                                                      | Powered off and stored since March 3, 2025; hold notice August 11, 2025 | April 27    |
| **E021**                         | Dell Latitude 5540 laptop, 512 GB                                                                                 | Nicholas Garcia                               | From June 10, 2024, when it was issued, with any older files moved to it                               | Full physical image                                                      | Hold notice August 11, 2025                                             | April 30    |
| **E022**                         | Dell OptiPlex 5090 desktop, packing office, 512 GB, shared                                                        | Jessica Mendoza; common folder C:\PackOut     | Her profile from May 15, 2023; C:\PackOut, full history                                                | Full physical image; only her profile and C:\PackOut processed           | Hold notice March 23, 2026                                              | April 28    |

… (the rest is in the original file)

## VN-26-031\_Collection-Schedule\_v1.0\_2026-04-14.xlsx

[Open the file](output/VN-26-031_Collection-Schedule_v1.0_2026-04-14.xlsx) · Excel workbook, 34 KB

**Sheet: Schedule**

| Collection schedule: Navelencia v. Wahtoke Creek, No. 25CECG03318 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Matter VN-26-031  \|  v1.0, April 14, 2026  \|  Internal working document for Van Ness and R. Myers. Not for service. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other tabs shorten VN-26-031-E001 to E001. Hours come from the Rates and drives tab. All times Pacific. Fill in the yellow columns on the day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Source | Asset tag or location | Custodian | Method | Hold status on April 10 | Needed beforehand | Planned date | Start | Finish | Hours | GB per copy | Who does it | Who must be there | Fallback | Actual date |
| 1.  DO NOW: preservation. A day of Teams messages is deleted for every day these wait. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P1 | Jessica Mendoza mailbox, with her Teams chats | jmendoza@ | Jessica Mendoza | Litigation Hold, no end date | None | Nothing | 2026-04-14 |   |   |   |   | Ravi Myers |   | April 15 at the latest |   |
| P2 | “Grower Accounting” team: channel posts and files | Team mailbox and SharePoint site | Shared | Purview eDiscovery case hold on both locations, no search filter | None | Ravi creates the case (E3 allows this) | 2026-04-14 |   |   |   |   | Ravi Myers |   | April 15 at the latest |   |
| P3 | Teams two-year retention policy | Purview, company-wide | All Teams users | Turn off. Do not delete it or edit it. | Running since September 6, 2022 | Do P1 and P2 in the same sitting | 2026-04-14 |   |   |   |   | Ravi Myers |   | April 15 at the latest |   |
| P4 | fieldreports shared mailbox | fieldreports@ | Field (shared) | Assign a license, then Litigation Hold with no end date | None. Not licensed, so it cannot take a hold yet. | A license that includes Litigation Hold: E3 or Exchange Online Plan 2 | 2026-04-15 |   |   |   |   | Ravi Myers |   | None |   |
| P5 | Four OneDrive accounts | Petrov, Jones, Garcia, Mendoza | As listed | Add to the Purview case hold from P2 | None | P2 done | 2026-04-15 |   |   |   |   | Ravi Myers |   | None |   |
| P6 | Five existing Litigation Holds | tpetrov@, ojones@, smorris@, ngarcia@, groweracct@ | As listed | Check they are still on. Keep the licenses on smorris@ and groweracct@. | Litigation Hold August 12, 2025 | Nothing | 2026-04-15 |   |   |   |   | Ravi Myers |   | None |   |
| P7 | All listed computers, phones and the USB drive | See E018 to E026 | All | No resets, replacements, updates to the Morris laptop, or reissues until Van Ness confirms the image is verified | Hold notices August 11, 2025 and March 23, 2026 | Nothing | 2026-04-15 |   |   |   |   | Ravi Myers | Petrov and Garcia, by phone or email | None |   |
| 2.  COLLECT: April 27 to May 15, in date order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VN-26-031-E001 | Mailbox, with Teams chats | tpetrov@ | Terrence Petrov | Purview export, whole mailbox, no date filter. PST plus export reports. | Litigation Hold 8/12/2025 | Purview roles for our account by 4/24 | 2026-04-27 | 10:00 | 11:08 | 1.14 | 22.8 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E002 | Mailbox and archive, with Teams chats | ojones@ | Olivia Jones | Purview export, whole mailbox, no date filter. PST plus export reports. | Litigation Hold 8/12/2025 | Purview roles for our account by 4/24 | 2026-04-27 | 11:08 | 12:42 | 1.57 | 31.4 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E003 | Mailbox, with Teams chats | smorris@ | Sean Morris | Purview export, whole mailbox, no date filter. PST plus export reports. | Litigation Hold 8/12/2025 | Purview roles for our account by 4/24. License stays on. | 2026-04-27 | 12:42 | 13:26 | 0.73 | 14.6 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E004 | Mailbox, with Teams chats | ngarcia@ | Nicholas Garcia | Purview export, whole mailbox, no date filter. PST plus export reports. | Litigation Hold 8/12/2025 | Purview roles for our account by 4/24 | 2026-04-27 | 13:26 | 13:55 | 0.49 | 9.7 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E005 | Mailbox, with Teams chats | jmendoza@ | Jessica Mendoza | Purview export, whole mailbox, no date filter. PST plus export reports. | None. See P1. | P1 done. Purview roles for our account by 4/24 | 2026-04-27 | 13:55 | 14:20 | 0.41 | 8.2 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E006 | Shared mailbox | groweracct@ | Accounting (shared) | Purview export, whole mailbox, no date filter. PST plus export reports. | Litigation Hold 8/12/2025 | Purview roles for our account by 4/24 | 2026-04-27 | 14:20 | 15:17 | 0.95 | 18.9 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E007 | Shared mailbox | fieldreports@ | Field (shared) | Purview export, whole mailbox, no date filter. PST plus export reports. | None. See P4. | P4 done. Purview roles for our account by 4/24 | 2026-04-27 | 15:17 | 15:36 | 0.32 | 6.3 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E008 | OneDrive | T Petrov | Terrence Petrov | Purview export, whole account. Native files plus export reports. | None. See P5. | P5 done. Purview roles for our account by 4/24 | 2026-04-27 | 15:36 | 16:11 | 0.58 | 11.5 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E009 | OneDrive | O Jones | Olivia Jones | Purview export, whole account. Native files plus export reports. | None. See P5. | P5 done. Purview roles for our account by 4/24 | 2026-04-27 | 16:11 | 17:33 | 1.36 | 27.2 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E010 | OneDrive | N Garcia | Nicholas Garcia | Purview export, whole account. Native files plus export reports. | None. See P5. | P5 done. Purview roles for our account by 4/24 | 2026-04-27 | 17:33 | 17:46 | 0.22 | 4.4 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E011 | OneDrive | J Mendoza | Jessica Mendoza | Purview export, whole account. Native files plus export reports. | None. See P5. | P5 done. Purview roles for our account by 4/24 | 2026-04-27 | 17:46 | 17:54 | 0.13 | 2.6 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E012 | “Grower Accounting” team, channel posts | Team mailbox | Accounting, field, packing office (shared) | Purview export of the team mailbox. PST plus export reports. | None. See P2, P3. | P2 done. Purview roles for our account by 4/24 | 2026-04-27 | 17:54 | 17:57 | 0.05 | 0.9 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E013 | “Grower Accounting” team, files | SharePoint site | Accounting, field, packing office (shared) | Purview export, whole site, current versions. Native files plus export reports. | None. See P2. | P2 done. Purview roles for our account by 4/24 | 2026-04-27 | 17:57 | 18:35 | 0.64 | 12.7 | K. Begay, unattended | None | 4/28 to 5/8 |   |
| VN-26-031-E020 | Dell Latitude 5420 laptop | WCF-LT-009, IT closet | Sean Morris | Full physical image, E01, write block or forensic boot. Verify. | Powered off since 3/3/2025; hold notice 8/11/2025 | BitLocker: recovery key from Entra, ready to enter on the day. Laptop left off until we arrive. | 2026-04-27 | 10:30 | 11:51 | 1.35 | 256 | K. Begay | Ravi Myers | 4/28 |   |
| VN-26-031-E022 | Dell OptiPlex 5090 desktop, shared | WCF-DT-011, packing office | Jessica Mendoza; C:\\PackOut | Full physical image, E01, write block or forensic boot. Verify. | Hold notice 3/23/2026 | Tell shipping the PC is down 1:00 to about 3:15 | 2026-04-28 | 13:00 | 15:12 | 2.21 | 512 | K. Begay | Jessica Mendoza | 4/29 or 5/6 |   |
| VN-26-031-E025 | iPhone 13 | PH-11 | Jessica Mendoza | Cellebrite, full file system if supported, otherwise advanced logical. Airplane mode first. | Hold notice 3/23/2026 | Passcode given in person, not by email. Phone charged. | 2026-04-28 | 13:00 | 17:00 | 4 | 128 | K. Begay | Jessica Mendoza | 4/29 or 5/6 |   |
| VN-26-031-E014 | GrowerAcct share | \\\\WCF-FS01\\GrowerAcct | Accounting (shared); PSTs: Olivia Jones | FTK Imager logical image (AD1), whole share | Do-not-delete notice 8/12/2025 and 3/23/2026. Not locked. | Account that can read every folder, by 4/24. Evening access: confirm with Ravi by 4/24. | 2026-04-28 | 18:00 | 19:09 | 1.15 | 86.3 | K. Begay | Ravi Myers | 4/29 or 5/5, 6:00 to 11:00 pm |   |
| VN-26-031-E015 | Field share | \\\\WCF-FS01\\Field | Field (shared); \_SMorris\_OneDrive: Sean Morris | FTK Imager logical image (AD1), whole share | Do-not-delete notice 8/12/2025 and 3/23/2026. Not locked. | As E014 | 2026-04-28 | 19:09 | 19:39 | 0.5 | 37.5 | K. Begay | Ravi Myers | As E014 |   |
| VN-26-031-E016 | QC\\Packout share | \\\\WCF-FS01\\QC\\Packout | Quality control (shared) | FTK Imager logical image (AD1), whole share | Do-not-delete notice 8/12/2025 and 3/23/2026. Not locked. | As E014 | 2026-04-28 | 19:39 | 19:56 | 0.29 | 21.4 | K. Begay | Ravi Myers | As E014 |   |
| VN-26-031-E017 | Sales share | \\\\WCF-FS01\\Sales | Sales (shared) | FTK Imager logical image (AD1), whole share | Do-not-delete notice 8/12/2025 and 3/23/2026. Not locked. | As E014 | 2026-04-28 | 19:56 | 20:48 | 0.86 | 64.2 | K. Begay | Ravi Myers | As E014 |   |
| VN-26-031-E021 | Dell Latitude 5540 laptop | WCF-LT-017 | Nicholas Garcia | Full physical image, E01, write block or forensic boot. Verify. | Hold notice 8/11/2025 | BitLocker: recovery key from Entra, ready to enter on the day | 2026-04-30 | 07:00 | 09:12 | 2.21 | 512 | K. Begay | Nicholas Garcia; Ravi Myers | 5/7 or 5/14, 7:00 to noon |   |
| VN-26-031-E026 | Samsung Galaxy S22 (personal) | His own phone | Nicholas Garcia | Cellebrite selective extraction, by conversation. NO full image. | Hold notice 8/11/2025; consent signed | Signed consent in hand. List of custodians’ mobile numbers. Offer Natalie a seat. | 2026-04-30 | 07:00 | 10:00 | 3 | 10 | K. Begay | Nicholas Garcia, throughout | 5/7 or 5/14, 7:00 to noon |   |
| VN-26-031-E018 | Dell Latitude 7440 laptop | WCF-LT-014 | Terrence Petrov | Full physical image, E01, write block or forensic boot. Verify. | Hold notice 8/11/2025 | BitLocker: recovery key from Entra, ready to enter on the day | 2026-05-04 | 08:00 | 10:12 | 2.21 | 512 | K. Begay | Terrence Petrov; Ravi Myers | 5/5 only |   |
| VN-26-031-E024 | iPhone 14 Pro | PH-03 | Terrence Petrov | Cellebrite, full file system if supported, otherwise advanced logical. Airplane mode first. | Hold notice 8/11/2025 | Passcode given in person, not by email. Phone charged. | 2026-05-04 | 08:00 | 12:00 | 4 | 256 | K. Begay | Terrence Petrov | 5/5 only |   |
| VN-26-031-E027 | Gmail (personal) | Web sign-in | Terrence Petrov | He signs in. Search by the nine grower addresses and dates; export hits with headers. Sign out, revoke access. | Hold notice 8/11/2025; consent signed | Signed consent in hand. Search string on the Phone and Gmail lists tab. | 2026-05-04 | 13:00 | 15:00 | 2 | 5 | K. Begay | Terrence Petrov | 5/5 only |   |
| VN-26-031-E028 | PackLedger\_ARC, 2022 season | SQL Server | Accounting (shared) | Ten reports to CSV, UTF-8, header row. Ravi runs, we watch. | Read-only | Read access, or Ravi at the keyboard. See PackLedger runs tab. | 2026-05-07 | 14:15 | 16:45 | 2.5 | 2.5 | K. Begay with R. Myers | Olivia Jones for totals; Ravi Myers | 5/11 |   |
| VN-26-031-E019 | Dell OptiPlex 7010 desktop | WCF-DT-006 | Olivia Jones | Full physical image, E01, write block or forensic boot. Verify. | Hold notice 8/11/2025 | Her list of workbook passwords (about 30) | 2026-05-08 | 08:30 | 12:19 | 3.83 | 1000 | K. Begay | Olivia Jones | 5/11 or 5/12 |   |
| VN-26-031-E023 | WD My Passport USB drive | WCF-EX-02, her desk | Olivia Jones | Full physical image, E01, write block or forensic boot. Verify. | Hold notice 8/11/2025 | BitLocker To Go password from Olivia. Not in Entra. | 2026-05-08 | 08:30 | 12:19 | 3.83 | 1000 | K. Begay | Olivia Jones | 5/11 or 5/12 |   |
| VN-26-031-E029 | PackLedger, 2023 and 2024 seasons | SQL Server | Accounting (shared) | Ten reports per season to CSV, UTF-8, header row. Ravi runs, we watch. | Not purged; changes logged | As E028 | 2026-05-08 | 14:00 | 16:45 | 2.75 | 2.5 | K. Begay with R. Myers | Olivia Jones for totals; Ravi Myers | 5/12 |   |
| Total | 29 sources |   |   |   |   |   |   |   |   | 45.28 | 4576.6 |   |   |   |   |
| 3.  NOT COLLECTED: no visit needed. Listed so that every source has a row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N1 | Optical sizer images (412 GB) | QC\\SizerImages | Quality control | Not collected. Order ¶4(d) |   |   | None |   |   |   |   |   |   |   |   |
| N2 | Server backups (Veeam) | Both servers | IT | Not collected. Order ¶4(b) |   |   | None |   |   |   |   |   |   |   |   |
| N3 | Security cameras, 21 days | — | IT | Not collected. Order ¶4(c) |   |   | None |   |   |   |   |   |   |   |   |
| N4 | Desk phone voicemail, 60 days | — | IT | Not collected. Order ¶4(a) |   |   | None |   |   |   |   |   |   |   |   |
| N5 | iPhone 12 | PH-07 | Sean Morris | Not collected. Reset 3/10/2025; contents lost |   |   | None |   |   |   |   |   |   |   |   |
| N6 | Dell Latitude 5400 laptop | WCF-LT-008 | Nicholas Garcia | Not collected. Recycled 6/28/2024 |   |   | None |   |   |   |   |   |   |   |   |
| N7 | Sean Morris’s OneDrive account | Expired | Sean Morris | Not collected. Account gone |   |   | None |   |   |   |   |   |   |   |   |
| N8 | PackLedger: GA-190 crop estimates and the change log | SQL Server | Accounting | Not collected. Not in Exhibit C |   |   | None |   |   |   |   |   |   |   |   |
| N9 | PackLedger: AR-300, INV-410, PR-500, GL-600 | SQL Server | Accounting | Not collected. Outside Order ¶1 and Exhibit C |   |   | None |   |   |   |   |   |   |   |   |
| N10 | hr@ mailbox | Microsoft 365 | Office | Not collected. Outside Order ¶1 |   |   | None |   |   |   |   |   |   |   |   |
| N11 | maintenance@ mailbox | Microsoft 365 | Shop | Not collected. Outside Order ¶1 |   |   | None |   |   |   |   |   |   |   |   |
| N12 | HR share | \\\\WCF-FS01\\HR | Office | Not collected. Outside Order ¶1 |   |   | None |   |   |   |   |   |   |   |   |
| N13 | FoodSafety share | \\\\WCF-FS01\\FoodSafety | Plant | Not collected. Outside Order ¶1 |   |   | None |   |   |   |   |   |   |   |   |
| N14 | Maintenance share | \\\\WCF-FS01\\Maintenance | Shop | Not collected. Outside Order ¶1 |   |   | None |   |   |   |   |   |   |   |   |
| N15 | Marketing share | \\\\WCF-FS01\\Marketing | Marketing | Not collected. Outside Order ¶1 |   |   | None |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Answers for Ravi**

| Answers to Ravi’s six questions |   |   |   |   |
|---|---|---|---|---|
| From section 8 of the questionnaire dated April 10, 2026. Question 1 cannot wait. |   |   |   |   |
|   | Your question | Short answer | What to do | By when |
| 1 | Do you want me to do anything with Jessica’s account, the fieldreports mailbox or the Grower Accounting team before you get here? | Yes. Please do it today. Teams is deleting another day of messages every day, and once gone they cannot be brought back. | Do steps 1 to 3 in one sitting.<br>1. Jessica: turn on Litigation Hold for her mailbox, no end date, the same way you did the other five. This covers her email and her Teams chats.<br>2. Grower Accounting team: a hold on a person’s mailbox does not cover channel posts. In Purview, create an … | Steps 1 to 3: today, April 14.<br>Steps 4 to 7: Wednesday, April 15. |
| 2 | Do you need whole mailboxes, or should I export just 2022 to early 2025? | Whole mailboxes. The court order says so. We apply the dates later. | Please do not export anything yourself. Give our account the Purview eDiscovery Manager role and permission to export. We will start the export on Monday, April 27 and it will run by itself for about nine hours. Same for OneDrive and the team site. | Roles by Friday, April 24. |
| 3 | I could copy the four shares to a USB drive with File Explorer over a weekend and save you a trip. Would that work? | No, but thank you. File Explorer changes file dates, can skip files it cannot open, and leaves no record that the copy is complete. The order makes us sort files by date and prove every copy. | Give us an account that can read every folder in GrowerAcct, Field, QC\\Packout and Sales. We will copy all four on Tuesday, April 28, from 6:00 to about 9:00 pm, before your 11:00 pm backup. Please plan to be there or reachable. People should keep working as usual and not delete or reorganize … | Account by Friday, April 24. Evening of Tuesday, April 28. |
| 4 | Which PackLedger reports do you need, and for which growers? Some of those pools have forty growers in them. | Ten reports, for the 2022, 2023 and 2024 seasons. Use harvest year, not posting date. | Seven plaintiff grower numbers only (G-0118, G-0142, G-0167, G-0203, G-0203B, G-0211, G-0236):<br>GA-110, GA-125, GA-140, GA-160, GA-180, AP-335.<br>Whole pool, all growers in it, for every pool with plaintiff fruit:<br>SL-210, SL-215, SL-220. Show the other growers by number only, with no … | Thursday, May 7, 2:15 pm (2022).<br>Friday, May 8, 2:00 pm (2023 and 2024). |
| 5 | Sean’s laptop has missed a year of Windows updates. Should I start it up and update it before you come? | No. Please leave it off. Starting Windows changes dates and overwrites data, and an update does much more of both. | Leave it in the closet, off and unplugged. Do not reissue it. Leave its record in Entra alone, because the recovery key is stored there. Have the key ready when we arrive. We will copy the drive without starting Windows. | Monday, April 27, 10:30 am. |
| 6 | Do you need the Veeam backups, the camera recordings or the sizer images? The sizer images are the biggest thing we have. | No to all three. The order says they do not have to be collected. The same goes for desk phone voicemail. | Let the backups, cameras and voicemail run on their normal cycles. Leave the sizer images where they are: not collecting them is not permission to delete them. If you run short of space, ask Natalie first. | Nothing to do. |

**Sheet: Day by day**

| Day by day |   |   |   |   |
|---|---|---|---|---|
| Nothing is planned for May 13 (Ravi away) or May 2 (PackLedger patch). The week of May 11 is held in reserve. |   |   |   |   |
| Date | Time | What | Who | Where or note |
| Before we arrive |   |   |   |   |
| 2026-04-14 | Today | P1 to P3: Jessica hold, team hold, Teams policy off | Ravi | Answers for Ravi, question 1 |
| 2026-04-15 | By end of day | P4 to P7: fieldreports, OneDrives, check existing holds, no device changes | Ravi | Screenshots to Keoni |
| 2026-04-21 | By end of day | Check the gaps in the inventory:<br>1. Terrence’s and Olivia’s computers look like 2023 models. What did each use from January 2022, and where is it now?<br>2. Where are the phones Terrence used before 11/2023 and Nicholas used before 2/2023?<br>3. Did Olivia ever text Terrence, Sean, Nicholas or … | Ravi asks; answers to Natalie and Keoni | A “yes” or a missing device has to go into the Specification before it is served on April 24 |
| 2026-04-24 | By end of day | Ready: Purview roles; account that reads every folder on the four shares; BitLocker recovery keys for the Terrence, Sean and Nicholas laptops (bring them up on the day, do not email them); mobile numbers of all five custodians, including Sean’s old company number; a lockable room | Ravi | Confirm evening access for April 28 |
| 2026-04-24 | — | Specification served. Collection may start once both sides have served. | Natalie | If Plaintiffs’ is late, Natalie decides whether we start on April 27 |
| Collection |   |   |   |   |
| 2026-04-27 | 10:00 am, overnight | Microsoft 365 exports, E001 to E013. Runs unattended. | Keoni; Ravi to start | IT office |
| 2026-04-27 | 10:30 am to noon | Sean’s laptop, E020 | Keoni, Ravi | IT office |
| 2026-04-28 | 1:00 to 3:15 pm | Packing office PC, E022 | Keoni, Jessica | Back in use by 4:00 at the latest |
| 2026-04-28 | 1:00 to 5:00 pm | Jessica’s phone, E025 | Keoni, Jessica | Returned by 5:00 |
| 2026-04-28 | 6:00 to 9:00 pm | Four shares, E014 to E017 | Keoni, Ravi | Hard stop 11:00 pm, backups |
| 2026-04-30 | 7:00 to 10:00 am | Nicholas’s laptop and phone side by side, E021 and E026 | Keoni, Nicholas, Ravi; Natalie’s office if it wishes | Yard. He leaves at noon with both. |
| 2026-05-01 | — | Last day for Plaintiffs to object if we serve April 24 (five court days) | Natalie | An objection stops only the source objected to. Natalie tells Keoni the same day. |
| 2026-05-04 | 8:00 am to noon | Terrence’s laptop and phone side by side, E018 and E024 | Keoni, Terrence, Ravi | Front office |
| 2026-05-04 | 1:00 to 3:00 pm | Terrence’s Gmail, E027 | Keoni, Terrence | Phone must be back with him first |
| 2026-05-05 | 8:00 am to 3:00 pm | Held for Terrence. His only other day. | Keoni, Terrence | Release once E018, E024 and E027 verify |
| 2026-05-07 | 7:00 am to noon | Held for Nicholas, if April 30 falls through | Keoni, Nicholas | Last chance after this is May 14 |
| 2026-05-07 | 2:15 to 4:45 pm | PackLedger\_ARC, 2022 season, E028 | Keoni, Ravi, Olivia | Olivia signs off totals |
| 2026-05-08 | 8:30 am to 12:30 pm | Olivia’s desktop and USB drive side by side, E019 and E023 | Keoni, Olivia | Accounting |
| 2026-05-08 | 2:00 to 4:45 pm | PackLedger, 2023 and 2024 seasons, E029 | Keoni, Ravi, Olivia | Olivia signs off totals |
| Reserve and reports |   |   |   |   |
| 2026-05-11 | May 11, 12, 14, 15 | Anything moved or to be repeated. Olivia: any of these days. Nicholas: May 14, 7:00 to noon. Not Jessica or Terrence. | Keoni, Ravi | Not May 13 |
| 2026-05-15 | — | Court deadline: collection complete | Keoni | Order ¶20 |
| 2026-05-22 | — | Collection log due (five court days) | Keoni to Natalie by May 20 | Order ¶20(a) |
| 2026-06-08 | — | Processing, search term hit and exception reports due (fifteen court days; Memorial Day not counted) | Keoni to Natalie by June 4 | Order ¶20(b) |

**Sheet: PackLedger runs**

| PackLedger runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One CSV per report per season. Filter on harvest year. Expected rows are Ravi’s counts of April 9. Yellow cells are filled in on the day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Season | Database | Report | Name | Exh. C item | Filter | Control total | Expected rows | Actual rows | Difference | PackLedger total | Second total, if any | CSV sum agrees? (Y/N) | SHA-256 | Olivia’s initials |
| Thursday, May 7, 2:15 pm: PackLedger\_ARC (E028). Last three after 4:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2022 | PackLedger\_ARC | GA-180 | Settlement Statement Lines | 5 | Seven numbers | Boxes; charges \$; net \$ | 9420 |   |   |   |   |   |   |   |
| 2 | 2022 | PackLedger\_ARC | GA-110 | Bin Receipts Detail | 1 | Seven numbers | Bins; net weight | 6214 |   |   |   |   |   |   |   |
| 3 | 2022 | PackLedger\_ARC | GA-140 | Cull Disposition by Lot | 2 | Seven numbers | Cull weight | 1872 |   |   |   |   |   |   |   |
| 4 | 2022 | PackLedger\_ARC | GA-165 | Charge Rate Table History | 4 | Complete table | Number of codes; sum of rates (check figure) | 214 |   |   |   |   |   |   |   |
| 5 | 2022 | PackLedger\_ARC | SL-215 | Pool Average Price at Close | 3 | Whole pool | Number of pools; sum of averages (check figure) | 1406 |   |   |   |   |   |   |   |
| 6 | 2022 | PackLedger\_ARC | SL-220 | Price Adjustments and Claims | 3 | Whole pool | Adjustment \$ | 4931 |   |   |   |   |   |   |   |
| 7 | 2022 | PackLedger\_ARC | AP-335 | Grower Advances and Payments | 5 | Seven numbers | Amount paid \$ | 506 |   |   |   |   |   |   |   |
| 8 | 2022 | PackLedger\_ARC | GA-125 | Packout by Lot | 2 | Seven numbers | Boxes | 18344 |   |   |   |   |   |   |   |
| 9 | 2022 | PackLedger\_ARC | GA-160 | Grower Charge Detail | 4 | Seven numbers | Charges \$ | 22510 |   |   |   |   |   |   |   |
| 10 | 2022 | PackLedger\_ARC | SL-210 | Pool Sales Detail | 3 | Whole pool | Boxes; sales \$ (boxes x price) | 71265 |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Expected rows, 2022 | 136682 |   |   |   |   |   |   |   |
| Friday, May 8, 2:00 pm: PackLedger (E029). Last three reports after 4:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | 2022 | PackLedger | All ten | Any 2022-season rows in the current database? | All | As above | Row count | 0 |   |   |   |   |   |   |   |
| 11 | 2023 | PackLedger | GA-180 | Settlement Statement Lines | 5 | Seven numbers | Boxes; charges \$; net \$ | 9288 |   |   |   |   |   |   |   |
| 12 | 2024 | PackLedger | GA-180 | Settlement Statement Lines | 5 | Seven numbers | Boxes; charges \$; net \$ | 9761 |   |   |   |   |   |   |   |
| 13 | 2023 | PackLedger | GA-110 | Bin Receipts Detail | 1 | Seven numbers | Bins; net weight | 5987 |   |   |   |   |   |   |   |
| 14 | 2024 | PackLedger | GA-110 | Bin Receipts Detail | 1 | Seven numbers | Bins; net weight | 6402 |   |   |   |   |   |   |   |
| 15 | 2023 | PackLedger | GA-140 | Cull Disposition by Lot | 2 | Seven numbers | Cull weight | 1811 |   |   |   |   |   |   |   |
| 16 | 2024 | PackLedger | GA-140 | Cull Disposition by Lot | 2 | Seven numbers | Cull weight | 1946 |   |   |   |   |   |   |   |
| 17 | 2023 | PackLedger | GA-165 | Charge Rate Table History | 4 | Complete table | Number of codes; sum of rates (check figure) | 231 |   |   |   |   |   |   |   |
| 18 | 2024 | PackLedger | GA-165 | Charge Rate Table History | 4 | Complete table | Number of codes; sum of rates (check figure) | 238 |   |   |   |   |   |   |   |
| 19 | 2023 | PackLedger | SL-215 | Pool Average Price at Close | 3 | Whole pool | Number of pools; sum of averages (check figure) | 1388 |   |   |   |   |   |   |   |
| 20 | 2024 | PackLedger | SL-215 | Pool Average Price at Close | 3 | Whole pool | Number of pools; sum of averages (check figure) | 1452 |   |   |   |   |   |   |   |
| 21 | 2023 | PackLedger | SL-220 | Price Adjustments and Claims | 3 | Whole pool | Adjustment \$ | 5260 |   |   |   |   |   |   |   |
| 22 | 2024 | PackLedger | SL-220 | Price Adjustments and Claims | 3 | Whole pool | Adjustment \$ | 5744 |   |   |   |   |   |   |   |
| 23 | 2023 | PackLedger | AP-335 | Grower Advances and Payments | 5 | Seven numbers | Amount paid \$ | 498 |   |   |   |   |   |   |   |
| 24 | 2024 | PackLedger | AP-335 | Grower Advances and Payments | 5 | Seven numbers | Amount paid \$ | 531 |   |   |   |   |   |   |   |
| 25 | 2023 | PackLedger | GA-125 | Packout by Lot | 2 | Seven numbers | Boxes | 17905 |   |   |   |   |   |   |   |
| 26 | 2024 | PackLedger | GA-125 | Packout by Lot | 2 | Seven numbers | Boxes | 19128 |   |   |   |   |   |   |   |
| 27 | 2023 | PackLedger | GA-160 | Grower Charge Detail | 4 | Seven numbers | Charges \$ | 23166 |   |   |   |   |   |   |   |
| 28 | 2024 | PackLedger | GA-160 | Grower Charge Detail | 4 | Seven numbers | Charges \$ | 24873 |   |   |   |   |   |   |   |
| 29 | 2023 | PackLedger | SL-210 | Pool Sales Detail | 3 | Whole pool | Boxes; sales \$ (boxes x price) | 68840 |   |   |   |   |   |   |   |
| 30 | 2024 | PackLedger | SL-210 | Pool Sales Detail | 3 | Whole pool | Boxes; sales \$ (boxes x price) | 74518 |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Expected rows, 2023 and 2024 | 278967 |   |   |   |   |   |   |   |
| Tables to hand over with the exports |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | All | Setup folder | Table | Charge code table, GrowerAcct\\Setup | 4 | Complete | Row count |   |   |   |   |   |   |   |   |
|   | All | Setup folder | Table | Charge code crosswalk, two-digit to four-digit | 4 | Complete | Row count |   |   |   |   |   |   |   |   |
|   | All | Setup folder | Table | Grower number table | All | Seven numbers only. The full table names growers who are not parties. | Row count |   |   |   |   |   |   |   |   |
|   | All | From exports | Table | Pool list by season | 3 | From GA-180, checked against SL-210 | Row count |   |   |   |   |   |   |   |   |
| Seven numbers: G-0118, G-0142, G-0167, G-0203, G-0203B, G-0211, G-0236. G-0203B starts with the 2023 season. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run GA-180 first. The pool numbers in it are the filter for SL-210, SL-215 and SL-220 (“whole pool”). Check the list against the grower numbers in SL-210. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If Ravi’s April 9 whole-pool counts covered every pool and not just pools with plaintiff fruit, SL-210, SL-215 and SL-220 will come in lower. Note the reason in the custody form. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2023 and 2024 counts can also move if a pool has been reopened since April 9. Record the run date and time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Phone and Gmail lists**

| Phone and Gmail lists |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the Grower Contact list exchanged March 13, 2026. Use for E024, E025, E026 and E027. |   |   |   |   |   |   |
| Grower no. | Grower | Contact | Phone to match | Email to match | Apps known | Note |
| G-0118 | Navelencia Orchards LP | Managing partner | 559-555-0161 | manager@navelencia-orchards.com | SMS, WhatsApp |   |
| G-0118 | Navelencia Orchards LP | Ranch foreman | 559-555-0162 |   | WhatsApp |   |
| G-0118 | Navelencia Orchards LP | Bookkeeper | 559-555-0163 | books@navelencia-orchards.com |   |   |
| G-0142 | Cobbles Weir Farming Co. | Owner | 559-555-0164 | office@cobblesweirfarming.com | SMS |   |
| G-0142 | Cobbles Weir Farming Co. | Owner (old number) | 559-555-0117 |   | SMS | Used until about June 2023 |
| G-0167 | Orange Cove Ranch Partners | General partner | 559-555-0165 | gp@orangecoveranch-partners.com | SMS |   |
| G-0167 | Orange Cove Ranch Partners | Office | 559-555-0166 | office@orangecoveranch-partners.com |   |   |
| G-0203 | Smith Mountain Stone Fruit LLC | Member | 559-555-0171 | smsf@smithmtn-stonefruit.com | SMS, WhatsApp |   |
| G-0203B | Smith Mountain Stone Fruit LLC | Member | 559-555-0171 | smsf@smithmtn-stonefruit.com | SMS, WhatsApp | Organic blocks, own number since 2023 season |
| G-0203 | Smith Mountain Stone Fruit LLC | Ranch foreman | 559-555-0172 |   | WhatsApp |   |
| G-0211 | Traver Canal Farms | Owner | 559-555-0173 | travercanalfarms@valleymailbox.net | SMS |   |
| G-0211 | Traver Canal Farms | Spouse / office | 559-555-0174 | travercanalfarms@valleymailbox.net | SMS |   |
| G-0236 | Minkler Road Orchards | Owner | 559-555-0175 | owner@minklerroadorchards.com | SMS, WhatsApp |   |
| G-0236 | Minkler Road Orchards | Farm manager | 559-555-0176 | fm@minklerroadorchards.com | WhatsApp |   |
| Count | 13 different phone numbers and 9 different email addresses. |   |   |   |   |   |
| Phones | Match on all numbers, with and without the 1 and the area code punctuation. Match iMessage on the email addresses too. Include group conversations with any one of these people. |   |   |   |   |   |
| Custodians | Also take conversations in which every participant is one of the five custodians. Get all their mobile numbers from Ravi first, including Sean’s old company number. |   |   |   |   |   |
| Gmail search | in:anywhere after:2021/12/31 before:2025/04/02 {from:manager@navelencia-orchards.com to:manager@navelencia-orchards.com cc:manager@navelencia-orchards.com bcc:manager@navelencia-orchards.com from:books@navelencia-orchards.com to:books@navelencia-orchards.com cc:books@navelencia-orchards.com … |   |   |   |   |   |
| Gmail dates | The search runs a day wide at each end. Trim to January 1, 2022 through March 31, 2025, Pacific time, and delete the rest. Then take the other in-range messages in each thread that hit. |   |   |   |   |   |

**Sheet: Rates and drives**

| Planning rates and evidence drives |   |   |
|---|---|---|
| Rates are from VN-P-04 section 7. Change a yellow cell and the hours on the Schedule tab follow. |   |   |
| Rate | Value | Unit |
| Drive imaging speed | 300 | GB of drive capacity per hour |
| Drive setup | 0.5 | hours per drive |
| Server share | 75 | GB per hour |
| Microsoft 365 export and download | 20 | GB per hour, unattended |
| Company phone | 4 | hours each |
| Personal phone, selective | 3 | hours each |
| Personal webmail | 2 | hours per account |
| Database report | 0.25 | hours per report per database |
| Evidence drives |   |   |
| Space needed per copy | GB | From |
| Computers and USB drive | 3792 | Full capacity |
| Server shares | 209.4 | Size on server |
| Microsoft 365 | 171.2 | Reported size |
| Company phones | 384 | Full capacity |
| Personal phone | 10 | Planning figure |
| Personal webmail | 5 | Planning figure |
| Databases | 5 | Planning figure |
| Total per copy | 4576.6 | Agrees with the Schedule total |
| Fits a 4 TB drive? | No | 4,000 GB |
| Fits an 8 TB drive? | Yes | 8,000 GB |
| Bring two encrypted 8 TB drives: one preservation copy, one working copy. They are kept apart from the first day on. |   |   |
| Run SHA-256 separately on FTK Imager output. FTK Imager itself reports MD5 and SHA-1 only, and the Order requires SHA-256 at acquisition and after each transfer. |   |   |
