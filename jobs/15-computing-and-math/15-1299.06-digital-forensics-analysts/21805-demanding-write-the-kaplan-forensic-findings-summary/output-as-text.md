# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Response\_to\_Draft\_Paragraphs\_21-33\_PRIVILEGED.docx

[Open the file](output/Response_to_Draft_Paragraphs_21-33_PRIVILEGED.docx) · Word document, 45 KB

**To:** Christine Ruiz, Whitlock Ames & Duarte LLP; Samantha Rivera, Deputy General Counsel

**From:** Digital Forensics Laboratory (analyst’s name to be added on signing)

**Matter:** *Halloran Pike Constructors, Inc. v. Kaplan*, Index No. 659417/2025. Laboratory case DFL-2025-0417

**Draft reviewed:** Affirmation excerpt dated 1/13/26

#### 1. Where the draft stands

**Only paragraph 23 can stand as written.** The figures given on the December 11 call were working figures. The server version history, the asset register and the bid receipt came in later and change most of them. Several corrections help the motion: a second, unproduced drive; two files under household names; and use of the SanDisk drive two days after Mr. Kaplan left. Others do not: there is no Google Drive upload, most deletions were ours, and the SanDisk drive is company-issued.

| **¶** | **Supported as written?** | **Main reason**                                                                |
|-------|---------------------------|--------------------------------------------------------------------------------|
| 21    | Only the last day         | The other facts are HR matters, not in the case file.                          |
| 22    | First sentence only       | IT started the laptop and deleted 548 files before the Laboratory received it. |
| 23    | Yes                       | Optional clarification below.                                                  |
| 24    | No                        | The drive is company property, first connected March 18, 2024.                 |
| 25    | No: time                  | It was 1:18 a.m. The file counts are right.                                    |
| 26    | No                        | The traffic was the company’s own bid to the Harbor Crossings Authority.       |
| 27    | No: time and counts       | 2:31 p.m., 427 files, 22 Schedule A items.                                     |
| 28    | No                        | 17 of the 30 items on the drive match the current server copy.                 |
| 29    | No: wrong device          | The files were opened from a Samsung T7, not the SanDisk drive.                |
| 30    | No                        | 63 files, not 611. IT deleted the other 548. Intent is not shown.              |
| 31    | No                        | Five Schedule A items are traced to the Samsung T7.                            |
| 32    | No: the opposite is true  | The drive was used on a Mac on November 16.                                    |
| 33    | No                        | Knowledge and intent are not forensic findings.                                |

**Four things need a decision before the motion is made** (section 3): the demand for the Samsung T7; disclosure of IT’s deletions; Mr. Kaplan’s apparently privileged files; and price figures in the Schedule A file names.

#### 2. Paragraph by paragraph

Sheet names refer to Item001_laptop_artifacts.xlsx (“Laptop workbook”), whose times are in UTC. “SanDisk listing” is Item002_SanDisk_file_listing.csv, cited by its Entry column; its times are already local.

##### ¶ 21. Outside the case file, except the last day

IT’s ticket confirms the last day as November 14. Title, notice date and new employment need an HR source. For your information, a file named “Offer letter EFP.pdf” is among those deleted under Mr. Kaplan’s account on November 13. We have no record of its contents being reviewed.

**Source:** IT ticket RITM0884126, header; Laptop workbook, RecycleBin row 26.

##### ¶ 22. First sentence yes; second sentence no

The laptop was in an IT cage for three days, without an evidence seal, open by badge to nine people. On November 17 an IT technician started it, connected an IT stick and deleted 548 files.

**Wording we can support:**

> “On November 14, 2025 Mr. Kaplan surrendered his company laptop (the ‘Laptop’). It was held by Halloran Pike’s IT department until November 17, 2025, when the Digital Forensics Laboratory took custody of it. On the morning of November 17, before that transfer, an IT technician who had begun preparing the Laptop for reassignment deleted 548 files from it. Those files remained in the Recycle Bin and their contents have been recovered.”

**Source:** IT ticket, entries 11/14 16:35 to 11/17 15:15; custody record, Item 001, line 1; Laptop workbook, Security_logons rows 84 and 85, RecycleBin; examiner notes, sections 4 and 5.

##### ¶ 23. Yes

The image of the Laptop is a true copy of it as received on November 17. If you wish to say so, add:

**Wording we can support:**

> “…that each image is a true copy of the device as the Laboratory received it, on November 17, 2025 (the Laptop) and December 2, 2025 (the SanDisk Drive).”

**Source:** Acquisition logs, Items 001 and 002 (MD5 and SHA1 verified); custody record; Bergstrom letter, December 1, 2025.

##### ¶ 24. No

The asset register lists the drive as company property, issued new to Mr. Kaplan. October 19, 2025 is the date of a Windows upgrade, which reset the “first installed” date of every storage device. The log kept from before the upgrade shows the true date. Ms. Bergstrom’s letter itself describes the drive as marked HP-RM-2217.

**Wording we can support:**

> “The SanDisk Drive is Halloran Pike’s property. It was issued to Mr. Kaplan on March 18, 2024, for transferring files to field offices without network access, and was first connected to the Laptop that day. He did not return it when he surrendered the Laptop.”

**Source:** Asset register query, January 8, 2026; Item001_setupapi_extract.txt, Windows.old section, 2024/03/18 10:42; examiner notes, section 3; IT ticket, 11/14 16:35.

##### ¶ 25. No: the time is wrong; the counts are right

The log reads 06:18:22 UTC. Clocks had gone back at 2:00 a.m. that morning, so local time was 1:18 a.m. All 57 files come from the Pier 11 bid folder. That bid was submitted the next day with Mr. Kaplan as the named submitter, so expect the answer that he was finishing the bid at home. The laptop was on a network named “home.”

**Wording we can support:**

> “At 1:18 a.m. on Sunday, November 2, 2025, the SanDisk Drive was connected to the Laptop. Between 1:21 a.m. and 1:32 a.m., 57 files relating to the HCA-2291 Pier 11 bid were copied to it, including six of the files listed in Schedule A (items 2, 5, 7, 8, 14 and 16).”

**Source:** Laptop workbook, Partition_Diag_1006 records 17 to 19; SRUM_network, 2025-11-02; SanDisk listing, entries 1770, 1782, 1785, 1806, 1807 and 1810; bid portal receipt.

##### ¶ 26. No. Please remove it

The 3.28 GB is everything Chrome sent in the hour ending 3:59 p.m. The Authority’s receipt shows 3,243,106,304 bytes of bid files received from 3:10 to 3:47 p.m., or 98.7 percent of it. The three Google Drive visits in that hour were synchronized from another device, apparently his phone.

One Google Drive visit was made on the Laptop: November 12, 3:31 p.m., for about two minutes, 22 minutes after the SanDisk Drive was removed. Chrome sent 6.2 MB in total that hour. That is a reason to ask for the account, not proof of an upload.

**Wording we can support:**

> “The Laboratory found no record that Halloran Pike files were uploaded from the Laptop to a personal internet storage account. Its records cannot exclude a small upload, and Mr. Kaplan’s personal accounts have not been examined.”

**Source:** FW_HCA-2291_Submission_Received.eml; Laptop workbook, SRUM_network rows 591 and 967, Chrome_history rows 143 to 148 and 258; examiner notes, section 3 (sync device list).

##### ¶ 27. No: the time and both counts are wrong

The SanDisk Drive stores local time. Its 2:31 p.m. was read as UTC and converted to 9:31 a.m. The figure 2,355 is every entry on the drive since March 2024, including folders and deleted entries. The figure 28 counts matching names across the whole drive: it includes items copied on other dates and misses two renamed files.

**Wording we can support:**

> “On the afternoon of Wednesday, November 12, 2025, five days after giving notice, while Mr. Kaplan’s account was logged on to the Laptop, 427 files were copied to the SanDisk Drive between 2:31 p.m. and 2:52 p.m. They include 22 of the 40 items listed in Schedule A. Two of the 22, the competitor bid analysis and the fee and markup policy (items 9 and 19), are on the drive in a folder named ‘Personal\House’ under the names ‘reno budget v3.xlsx’ and ‘appliance list.xlsx.’”
>
> “In all, 30 of the 40 items reached the SanDisk Drive. Four of them (items 10, 20, 28 and 33) were copied only between February and April 2025.”

**Source:** SanDisk listing, files created 2025-11-12 14:31:12 to 14:52:10, entries 2304 and 2305; Partition_Diag_1006 records 28 to 30; FS04_version_history.csv; Summary, Annex A. The notice date is yours.

##### ¶ 28. No

The December 10 comparison used the current server copies only. Comparing the full version history gives the result below. Among the 28 items found by name, 15 match the current copy; the two renamed items make 17.

**Wording we can support:**

> “Of the 30 Schedule A items found on the SanDisk Drive, 17 have the same hash value as the server copy taken on December 10, 2025 and are exact copies. Six more are exact copies of an earlier version saved on the server (items 4, 8, 11, 16, 25 and 33). Four have the same file name but match no version the server retained (items 10, 17, 26 and 27). Three were deleted from the drive and can be identified only by name, size and date (items 13, 21 and 36).”

**Source:** SanDisk listing and FS04_version_history.csv, SHA256 columns; Schedule_A.xlsx; examiner notes, log entry 12/10.

##### ¶ 29. No: the device is wrong; the time and the count are right

The SanDisk Drive was last removed from the Laptop at 8:20 that morning. Windows gives the letter E: to whichever drive is connected. The volume number on these files, C81D-4F60, belongs to the Samsung T7.

**Wording we can support:**

> “At 5:41 p.m. on Thursday, November 13, 2025, a second drive, a Samsung T7 with serial number S6XNNS0TB41877K, was connected to the Laptop for the first time. Halloran Pike has no record of owning it. Between 5:46 p.m. and 5:48 p.m. at least five Schedule A items (items 1, 12, 18, 31 and 38) were written to it. Beginning at 5:52 p.m. those five were opened from it in under half an hour. The drive was removed at 6:27 p.m. It has not been produced.”

**Source:** Partition_Diag_1006 records 33 to 36; LNK rows 123 to 129; Shellbags rows 33 to 47; setupapi extract, 2025/11/13 17:41; asset register query.

##### ¶ 30. No

Mr. Kaplan’s account deleted 63 files, all on November 13. Forty-one were personal documents and pictures; 22 came from bid working folders. All went to the Recycle Bin and stayed there, and no wiping software was found, which sits badly with concealment. What can be said is the timing.

**Wording we can support:**

> “On November 13, 2025, beginning about seven minutes after the Samsung T7 was removed, 63 files were deleted from the Laptop under Mr. Kaplan’s account. Twenty-two came from local folders for two bids and included copies of four Schedule A items (items 2, 5, 12 and 22). All 63 have been recovered.”

**Source:** Laptop workbook, RecycleBin rows 2 to 64 (Mr. Kaplan’s account) and 65 to 612 (local administrator); IT ticket, 11/17 10:02; examiner notes, section 3.

##### ¶ 31. No

Items 18, 31 and 38 are traced only to the Samsung T7.

**Wording we can support:**

> “Thirty-three of the 40 Schedule A items have been traced to two removable devices: 30 to the SanDisk Drive and five to the Samsung T7, with two on both. The Samsung T7 has not been produced, and the Laboratory cannot say what else it holds.”

**Source:** As for paragraphs 27 to 29; Summary, Annex A.

##### ¶ 32. No: the findings contradict the representation

Ms. Bergstrom wrote that the drive had been in a desk drawer since November 14 and that no one had used it. She also wrote that it is the only device or account, other than the Laptop, on which Mr. Kaplan has held company files. The first statement is inconsistent with the drive itself; the second is inconsistent with the Samsung T7.

**Wording we can support:**

> “Counsel for Mr. Kaplan represents that the SanDisk Drive lay unused from his last day until its return. The drive’s own records are inconsistent with that. They show that on the evening of Sunday, November 16, 2025 it was connected to an Apple Mac computer; that a folder named ‘EFP’ and two spreadsheets, ‘EFP unit rate template.xlsx’ and ‘Gowanus comparison.xlsx,’ were created on it; that one Schedule A template (item 27) was altered; and that eight other Schedule A items were last accessed that day. The records do not identify who used the computer.”

**Source:** SanDisk listing, entries 2330 to 2355, 2269, and 2099, 2100, 2129, 2167, 2178, 2206, 2240 and 2244 (last-access dates); Bergstrom letter. The times depend on the Mac’s clock, which we have not seen.

##### ¶ 33. No

The records show what happened to files, not what anyone knew or intended. The inference is for argument.

**Wording we can support:**

> “The forensic evidence shows that 33 of the 40 Schedule A items were placed on removable devices; that two of them were on the SanDisk Drive under unrelated names; that a second drive holding Schedule A items has not been produced; and that the SanDisk Drive was used, and a Schedule A item on it altered, two days after Mr. Kaplan’s last day.”

**Source:** As for paragraphs 27 to 32.

#### 3. What else you should know before the motion is made

##### Needs a decision first

**The Samsung T7 is the most important gap.** We suggest an immediate demand that it be preserved and produced, identified by serial number S6XNNS0TB41877K and volume number C81D-4F60. The same demand could cover every Mac used with the SanDisk drive on November 16, the Google account and the phone synchronized with it, and any EFP system that received the files. Whether to make it before or with the motion is your call.

**The company’s own deletions will be raised against it.** Ms. Rivera’s hold notice went out at 5:20 p.m. on November 14, after the laptop was handed in. Deskside support was not on the list, and the 548 deletions followed on Monday. Nothing appears lost: all 548 files are recoverable, and they include copies of only five Schedule A items. The filed summary states the deletions but not the hold notice. We advise disclosing them in your affirmation. The IT stick used that morning (HP-RM-1904) is still in service and has not been examined; it should be set aside.

**Apparently privileged files are on both devices.** The SanDisk folder “Personal\Legal” holds three files whose names indicate communications with Ms. Bergstrom, and her letter reserves privilege. A similarly named file was in the laptop’s Recycle Bin, whose contents were exported to our case folder on December 4, along with medical and tax files. No user file on the SanDisk drive was opened; the notes do not say whether the export was. Please tell us how you want these isolated. Until then no one here should open them.

**Schedule A file names disclose prices.** The names of items 1, 3, 6, 8, 10 and 12 contain bid, fee, risk or overrun figures. Item 12 gives the target price and fee on Gowanus CSO (GWC-3316), which Schedule A calls a live pursuit. The filed summary therefore uses item numbers and short descriptions. Schedule A needs redaction or sealing if it is to be filed. The summary still names the projects, including GWC-3316; tell us if those should come out too.

##### Points opposing counsel’s expert is likely to make

**Authorized use.** The SanDisk drive was issued for carrying files, under an exception valid to December 31, 2025. It shows routine copying on 50 earlier dates before October 19. The case file does not say whether the exception covered pricing files. Ms. Garcia approved it and can address its scope.

**Schedule A lists versions he could not have taken.** Ten items (4, 8, 11, 16, 24, 25, 26, 31, 33 and 40) were last saved on the server after November 14, so the sizes and hashes listed for them are of later versions. Consider adding the versions current on November 14, which are in the version history.

**No one is identified at the keyboard,** and last-access dates can be set by preview or background software. In answer: of some 1,800 files already on the SanDisk drive, the only nine with a November 16 date are Schedule A items.

**Independence.** The Laboratory is part of the plaintiff. An outside examiner could repeat the work from the two verified images.

##### Points that may help

All six Schedule A items on Gowanus CSO (11, 12, 13, 15, 17 and 21) and all three on Ravenswood (6, 31 and 34), where Schedule A expects a rebid, reached a removable device.

The SanDisk copies of items 17 and 26 were last saved at 9:14 p.m. on November 10 and 7:40 p.m. on November 11. Mr. Kaplan’s account had logged off the laptop at 6:29 p.m. and 6:15 p.m. on those days. That suggests editing on another computer, but whose is not shown, and we left it out of the summary’s findings. Annex A gives the two save times.

##### Work still open on the images we already hold

None of this needs the devices, and none has been done: (a) decoding the Mac’s activity log on the SanDisk drive (.fseventsd), which may date the nine deletions there, including items 13, 21 and 36; (b) comparing item 27 with the server version to see what changed; and (c) reviewing the two spreadsheets in the “EFP” folder. Item (c) could expose EFP’s confidential material, so it should wait for your instruction and the privilege question above.

##### Who can testify

Mr. Jacobs did the examination and is on leave. The analyst who signs can speak to the records and the comparisons in the summary, but not to the imaging. If you want the findings in sworn form, please consider a short affirmation from each. The signing analyst should check the summary against the case file before signing.

## Technical\_Summary\_of\_Findings\_DFL-2025-0417.docx

[Open the file](output/Technical_Summary_of_Findings_DFL-2025-0417.docx) · Word document, 47 KB

*Halloran Pike Constructors, Inc. v. Kaplan et al.*, Supreme Court of the State of New York, County of New York, Commercial Division, Index No. 659417/2025

Digital Forensics Laboratory, Halloran Pike Constructors, Inc. Case DFL-2025-0417

#### 1. Findings in brief

- **Devices.** Three removable storage devices were connected to Mr. Kaplan’s company laptop between October 19 and November 17, 2025: a company-issued SanDisk drive (five times), a Samsung T7 portable drive that has no entry in the company’s asset register (once, on November 13), and an IT department Kingston drive (once, on November 17, after Mr. Kaplan had left).

- **Schedule A files.** The records show that 33 of the 40 files reached a removable device. Thirty reached the SanDisk drive and five the Samsung T7; two reached both. For four of the 33, the only copies date from February to April 2025, before the period above. No record was found for the other seven.

- **Renamed files.** Two of the files copied on November 12 are on the SanDisk drive under unrelated household names.

- **Internet storage.** No upload of company data to personal internet storage was found. The one large upload, on November 3, matches a bid submission to a public agency. A small upload cannot be excluded.

- **Deletions.** Of 611 files deleted from the laptop, 63 were deleted under Mr. Kaplan’s account on November 13 and 548 by the company’s IT staff on November 17. All 611 remain recoverable.

- **After November 14.** The SanDisk drive was used on an Apple Mac computer on the evening of November 16. Eight Schedule A files were last accessed that day and a ninth was altered. The records do not identify who was using that computer.

#### 2. Basis of this summary

The Laboratory is a department of the plaintiff. Chidi Jacobs, Senior Examiner, examined two items and closed his notes on January 9, 2026: the laptop (Dell Latitude 7440, serial 6XK41V3) and the SanDisk drive (Cruzer Glide 3.0, serial 4C530001230914117382). He copied each through a device that prevents any change to the original. Each copy, or “image,” was verified by matching hash values; the findings about the two devices come from those images. A hash is a digital fingerprint: two files with the same SHA-256 hash have identical contents. The undersigned prepared this summary from the case file, including a comparison with the server’s version history that the notes list as still to be done, and did not re-examine the devices.

The sources, cited by number below, are: \[1\] the laptop’s device-connection log, registry and device-installation logs; \[2\] the SanDisk file listing; \[3\] Windows shortcut files, created when a user opens a file; \[4\] Windows records of folders viewed; \[5\] the Recycle Bin; \[6\] Windows network-usage totals; \[7\] Chrome browsing history; \[8\] logon records; \[9\] the file server’s version history; \[10\] custody and imaging records; \[11\] IT service and asset records; and \[12\] the bid portal’s receipt.

All times are New York local time: daylight time before 2:00 a.m. on November 2, 2025, and standard time after. The laptop’s records are kept in Universal Time and have been converted. The SanDisk drive stores the local clock time of whatever computer writes to it. For all 16 of its files with a shortcut on the laptop, the two records agree to the second.

#### 3. Removable devices connected, October 19 to November 17, 2025

[TABLE]

Sources: \[1\], \[2\], \[3\], \[8\], \[11\]. Apart from the Kingston drive, each device was connected while Mr. Kaplan’s Windows account was logged on. Windows assigned the letter E: to each device in turn, so devices are identified here by serial and volume numbers, not by drive letter.

**The SanDisk drive is company property.** It was issued new to Mr. Kaplan on March 18, 2024, for carrying files to field offices without a network connection, under an approved exception valid to December 31, 2025. It was first connected to this laptop that day \[1\], \[11\]. The registry’s “first installed” date of October 19, 2025, reflects a Windows upgrade that night. It also appears for a Lexar drive last connected in September 2024, which was not connected in this period.

#### 4. Schedule A files on removable devices

Annex A accounts for each file. In outline:

| **When and where**                                              | **Schedule A items**                                                      | **Count** |
|-----------------------------------------------------------------|---------------------------------------------------------------------------|-----------|
| SanDisk, November 2 only                                        | 5, 8, 14, 16                                                              | 4         |
| SanDisk, November 2 and again November 12                       | 2, 7                                                                      | 2         |
| SanDisk, November 12                                            | 1, 3, 4, 6, 9, 11, 12, 13, 15, 17, 19, 21, 22, 23, 25, 26, 27, 30, 34, 36 | 20        |
| SanDisk, February to April 2025 only                            | 10, 20, 28, 33                                                            | 4         |
| Samsung T7, November 13 (items 1 and 12 are also counted above) | 1, 12, 18, 31, 38                                                         | 5         |
| No record of reaching a removable device                        | 24, 29, 32, 35, 37, 39, 40                                                | 7         |

**How closely the SanDisk copies match.** Of the 30 items, 17 have the same hash as the server copy taken on December 10, 2025. Six (4, 8, 11, 16, 25, 33) match an earlier saved version on the server, not the current one. Four (10, 17, 26, 27) have the same name but match no version the server retained. Three (13, 21, 36) had been deleted from the drive and at least partly overwritten; their names, sizes and last-saved times match the server files, but their contents cannot be confirmed \[2\], \[9\].

**Renamed files.** Items 9 and 19 are on the SanDisk drive in a folder named “Personal\House,” as “reno budget v3.xlsx” and “appliance list.xlsx.” Their hashes are identical to the server files. Both were opened from the server under Mr. Kaplan’s account on November 11 and copied to the drive at 2:50 p.m. on November 12 \[2\], \[3\], \[9\]. The records do not show when the names were changed.

**Samsung T7.** This drive has not been provided to the Laboratory. The laptop recorded a folder named “Estimating,” with subfolders for bids, closeout, database, market, policy and templates, created on the drive from 5:42 p.m. on November 13. Items 1, 12, 18, 31 and 38 were written to it between 5:46 and 5:48 p.m. and opened from it between 5:52 and 6:19 p.m. \[3\], \[4\]. Each matches a saved server version in name, size and last-saved time; no hash is available. The laptop records only files that were opened and folders that were viewed, so the drive may hold more.

#### 5. Uploads to personal internet storage

**No upload of company data to personal internet storage was found.** In the hour ending 3:59 p.m. on November 3, the Chrome browser sent 3,284,310,772 bytes (about 3.28 GB). The Harbor Crossings Authority’s receipt shows a company bid of 3,243,106,304 bytes uploaded from Mr. Kaplan’s company account between 3:10 and 3:47 p.m. that day, and the browsing history shows the same submission \[6\], \[7\], \[12\]. The bid accounts for 98.7 percent of the total. The remaining 41 MB is consistent with transmission overhead and ordinary browsing.

Three visits to Google Drive are logged during that hour. Chrome marks all three as synchronized from another device signed in to the same browser profile, not made on the laptop \[7\].

One visit to Google Drive was made on the laptop itself, on November 12 at 3:31 p.m., 22 minutes after the SanDisk drive was removed. It lasted about two minutes. Chrome sent 6.2 MB in total, to all sites, in the hour that includes it \[6\], \[7\]. No record shows a file being uploaded, but these records cannot exclude a small one. Personal webmail was also opened on the laptop at various times. Apart from November 3, Chrome never sent more than 37.5 MB in any recorded hour between October 20 and November 14. The personal accounts themselves have not been examined.

#### 6. Files deleted from the laptop

| **When**                      | **Account**      | **Files** | **From**                                                                                    |
|-------------------------------|------------------|-----------|---------------------------------------------------------------------------------------------|
| Thu Nov 13, 6:34 p.m.         | Mr. Kaplan       | 22        | Local working folders for two bids. Includes copies of items 2, 5, 12 and 22.               |
| Thu Nov 13, 6:38 p.m.         | Mr. Kaplan       | 41        | Pictures (35) and a personal documents folder (6).                                          |
| Mon Nov 17, 9:51 to 9:57 a.m. | IT administrator | 548       | Desktop, Downloads and local working folders. Includes copies of items 1, 3, 14, 15 and 30. |

The November 13 deletions began about seven minutes after the Samsung T7 was removed. The November 17 deletions were made by an IT technician preparing the laptop for reassignment, as IT’s own service record confirms. All 611 files went to the Recycle Bin, which was never emptied, and their contents are intact \[5\], \[11\]. No file-wiping software was found. Why any file was deleted is not something these records show.

#### 7. Handling and use after November 14, 2025

**Laptop.** Mr. Kaplan’s account logged off at 3:58 p.m. on November 14 and he handed in the laptop, powered off, at 4:35 p.m. It was kept unsealed in an IT storage cage open by badge to nine IT staff. The logs show no start-up or logon until Monday, November 17, when an IT technician started it, logged on at 9:40 a.m., connected the Kingston drive and deleted the 548 files described above. He stopped at 10:21 a.m. on learning that the laptop was to be preserved, and shut it down. The Laboratory received it at 3:15 p.m., sealed it, and imaged it on November 18 \[8\], \[10\], \[11\]. The image therefore shows the laptop as received on November 17, not as Mr. Kaplan returned it.

**SanDisk drive.** The drive was not handed in with the laptop. It reached the Laboratory on December 2, 2025, through counsel, in a sealed envelope. It carries these entries, all dated Sunday, November 16 \[2\]:

| **Time**  | **Entry on the SanDisk drive**                                                                                                             |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------|
| 8:04 p.m. | System files of the kind an Apple Mac creates when a drive is connected. The laptop runs Windows and was then in IT storage.               |
| 8:24 p.m. | New folder “EFP” created.                                                                                                                  |
| 8:26 p.m. | Spreadsheet “EFP unit rate template.xlsx” created there; last saved 9:02 p.m.                                                              |
| 8:44 p.m. | Item 27, a company estimating template, altered and saved. It matches no version the server retained.                                      |
| 8:49 p.m. | Spreadsheet “Gowanus comparison.xlsx” created in the “EFP” folder; last saved 9:10 p.m.                                                    |
| 9:19 p.m. | Last Mac system entries written.                                                                                                           |
| Date only | Items 1, 3, 6, 11, 12, 15, 30 and 34 carry a last-access date of November 16. Apart from item 27, no other file already on the drive does. |

These times come from the Mac’s clock, which has not been checked. The contents of the two new spreadsheets have not been examined. Nothing on the drive is dated later than November 16.

#### 8. Limits of the findings

- **Accounts, not people.** The records tie activity to a Windows account or a device. They do not show who was at the keyboard, and for November 16 they do not identify the Mac or its user.

- **Purpose.** The records do not show why files were copied, opened or deleted, or whether doing so was authorized.

- **Copying is inferred.** File-access auditing was not enabled on the laptop or the server. Copying to the SanDisk drive is inferred from files appearing on it, with new creation times, while it was connected. Whether the source was the server or the laptop is not recorded.

- **Devices not examined.** The Samsung T7, the Mac, the Kingston drive and any personal phone or internet account have not been examined. What else the T7 holds, and what happened to it after 6:27 p.m. on November 13, is unknown.

- **“No record found” is not proof of absence.** This applies to the seven Schedule A items with no record and to small internet uploads.

- **Last-access dates** on the SanDisk drive show a date, not a time. They can be set by previewing, copying or background software as well as by opening a file.

- **Custody before receipt.** The Laboratory has no record of who held the SanDisk drive between its last connection to the laptop on November 13 and its arrival on December 2.

- **SanDisk deletions.** Nine files copied on November 12 were later deleted from the drive, including items 13, 21 and 36. The listing does not record when.

- **File contents.** On the SanDisk drive, only names, dates, sizes and hashes were examined. No user file was opened.

| Signature: |     |
|------------|-----|
| Name:      |     |
| Title:     |     |
| Date:      |     |

#### Annex A. Account of the 40 Schedule A items

Files are identified by Schedule A item number and a short description; full file names are omitted because several contain price and fee figures. Times are New York local time. Only Schedule A files found on, or opened from, a removable device are treated as having reached one.

**How identified.** **A:** same SHA-256 hash as the server copy of December 10, 2025. **B:** same hash as an earlier version retained on the server (date given). **C:** same file name, but the hash matches no retained version. **D:** deleted and at least partly overwritten; name, size and last-saved time match the server file, hash not available. **E:** on the Samsung T7, not examined; name, size and last-saved time in the laptop’s shortcut file match the server version given, hash not available.

**Reading the dates.** “SanDisk: copied” is the creation time recorded on the drive. “Opened” times come from the laptop’s shortcut files. “Last-access date” is the date the SanDisk drive records for the file; see section 8. Under Windows, last-saved times on the SanDisk drive can differ from the server’s by exactly one hour where daylight time began or ended between saving and copying, and by up to two seconds from rounding. This is an effect of how the drive stores time, not a change to the file.

[TABLE]
