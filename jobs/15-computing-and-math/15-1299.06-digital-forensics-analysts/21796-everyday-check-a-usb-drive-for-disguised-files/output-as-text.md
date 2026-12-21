# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-0412\_E003\_signature\_analysis.xlsx

[Open the file](output/CR-2026-0412_E003_signature_analysis.xlsx) · Excel workbook, 33 KB

**Sheet: Summary**

| File signature analysis |   |
|---|---|
| Matter | CR-2026-0412, Saline Valley Building Supply, Inc. (vendor payments review) |
| Item | E003, SanDisk Cruzer Glide 16 GB USB drive, S/N 4C530001180922117432, volume label JK WORK |
| Examined | Logical export CR-2026-0412\_E003\_logical\_export.zip: active files only. Deleted files and unallocated space are not covered. |
| Examiner | Tunde Phillips |
| Date | September 14, 2026 |
| Prepared for | Alexis Mendoza; copy to Diane Elliott |
| Method | WI-07 File Signature Analysis, rev. 3; File Signature Reference Table, rev. 9 (July 2026) |
| Tools used | Python 3.13.18 (zipfile and hashlib; scripts for header comparison, OLE, JPEG, PE and MP3 structure); openpyxl 3.1.5, python-docx 1.2.0, Pillow 13.0.0 and PyMuPDF 2.2 to open documents and pictures; LibreOffice 24.2.7.2 and Poppler pdftotext to read them; file-5.45 as a second check on type. |
| Hash verification |   |
| Export ZIP, SHA-256 | 1aa4a83ffa3fe2c4065093ade2b90df2873fd14c1b3f10b1d4d2749d80af8d49 |
| Custody record | Same value. The ZIP is the one released by E. Maldonado. |
| Files extracted | 228 |
| MD5 verified | 228 |
| MD5 not matching | 0 |
| Other checks | SHA-1 and size also agree with the file listing for all 228 files; total 2,437,715 bytes, as on the custody record. |
| Files by status |   |
| Match | 159 |
| Text | 29 |
| Alias | 34 |
| Bad signature | 3 |
| Unknown | 2 |
| Empty | 1 |
| Total | 228 |
| Exceptions by disposition |   |
| Refer | 8 |
| Unresolved | 2 |
| Explained | 31 |
| Total | 41 |
| Reconciliation | The 41 exceptions are the 40 files that are not Match or Text, plus item 144, a Match with a ZIP archive added after its end marker. |
| Working copies |   |
| Files | 28 |
| Check | 27 are renamed copies whose MD5 equals the original. The other, 0144\_IMG\_3318.jpg.zip, is the archive copied out of item 144. |
| Archive from item 144, MD5 | f56bd66a72adabb186f5c46b7a6670e1 |
| Archive from item 144, SHA-256 | 32822a7ca9133acd5912b2930397853355b6ebf1308070e1dae5cb18ade95bf2 |
| Working copies ZIP, SHA-256 | 2897522485c08e5a9b607732c673e0ab108a6d6cbe5b5fd04ada23a6b8244314 |

**Sheet: Exceptions**

| Item | Path | Size (bytes) | Header (hex) | Type expected from extension | Type found | Status | Disposition | Reason | Working copy name |
|---|---|---|---|---|---|---|---|---|---|
| 126 | \\Drivers\\HP LaserJet M404\\hpmsys64.sys | 1905 | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | Windows executable (PE) | PDF document | Alias | Refer | Bank statement (PDF) named as a printer driver file. Hot Spring County Bank, account \*\*\*\*2096 of Ouachita Grade &amp; Haul LLC, July 2026; authorized signer J Knight. | 0126\_hpmsys64.sys.pdf |
| 128 | \\Drivers\\HP LaserJet M404\\hpzids64.dll | 5565 | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Windows executable (PE) | Excel workbook (Office Open XML) | Alias | Refer | Excel workbook named as a printer driver file. One sheet, "OGH": 12 invoices between OGH-1015 and OGH-1039, with amounts billed, dates paid, and columns headed "JK 60%" and "Cash to R". | 0128\_hpzids64.dll.xlsx |
| 133 | \\Drivers\\HP LaserJet M404\\x64\\hpcui190.dll | 16693 | FF D8 FF E0 00 10 4A 46 49 46 00 01 01 01 00 64 | Windows executable (PE) | JPEG image | Alias | Refer | Scanned document (JPEG) named as a printer driver file. Certificate of Organization, State of Arkansas, for Ouachita Grade &amp; Haul LLC, filed 08/19/2025; agent R. Knight. | 0133\_hpcui190.dll.jpg |
| 144 | \\Personal\\Deer Camp\\IMG\_3318.jpg | 20681 | FF D8 FF E0 00 10 4A 46 49 46 00 01 01 00 00 01 | JPEG image | JPEG image, with ZIP archive added after the end | Match | Refer | Deer camp photograph with a ZIP archive added after the end of the picture. The archive is not protected and holds an Excel workbook, "OGH 2025 payouts.xlsx" (2025 amounts for R Knight and J Knight), and a PDF, "OGH operating agreement.pdf" (Ouachita Grade &amp; Haul LLC, members J. Knight and R. … | 0144\_IMG\_3318.jpg.zip |
| 154 | \\Personal\\Music\\track06.mp3 | 35151 | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 AD 52 | MP3 audio | Word document (Office Open XML) | Alias | Refer | Word letter named as a music track. Typed note to "R" signed "J" about use of the PO box, load tickets and deposits. | 0154\_track06.mp3.docx |
| 159 | \\Personal\\Recipes\\Chess Pie.docx | 5273 | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Word document (Office Open XML) | Excel workbook (Office Open XML) | Alias | Refer | Excel workbook named as a pie recipe in Word format. Blank invoice form of Ouachita Grade &amp; Haul LLC, billed to Saline Valley Building Supply, Inc., numbered "OGH-####". | 0159\_Chess Pie.docx.xlsx |
| 210 | \\Purchasing\\Price Lists\\Thumbs.db | 6656 | D0 CF 11 E0 A1 B1 1A E1 00 00 00 00 00 00 00 00 | Windows thumbnail cache (OLE) | Excel 97-2003 workbook (OLE) | Alias | Refer | Excel workbook named as a Windows thumbnail cache. One sheet, "rates": yard rate against billed rate for hauling, grading and debris removal, and loads "Ran" against "Billed" by month, September 2025 to February 2026. | 0210\_Thumbs.db.xls |
| 225 | \\Temp\\ckscan.log | 1645 | 89 50 4E 47 0D 0A 1A 0A 00 00 00 0D 49 48 44 52 | Log text | PNG image | Alias | Refer | Picture (PNG) of a handwritten signature over the typed name "C. Lynch", named as a log file in the Temp folder. | 0225\_ckscan.log.png |
| 104 | \\AP\\Invoices\\Scans\\SCN\_0015.jpg | 20562 | 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 | JPEG image | Not identified (all zero bytes) | Bad signature | Unresolved | Every byte is zero (20,562 bytes). The name and size fit the other scans in the folder, but there is no picture or other content, and nothing in the file shows why. For the evidence custodian to check against the E01 image. | None |
| 135 | \\Personal\\Backup\\jk\_archive.dat | 327680 | 99 E2 4A F5 ED 39 8B 81 27 71 F5 C1 5D D8 A9 90 | No fixed signature (application data) | Not identified | Unknown | Unresolved | No known header and no recognizable structure. All 327,680 bytes look random (entropy 7.9994 of 8 bits per byte), which is consistent with an encrypted file or container but does not prove it. If it is encrypted, it is protected; no password was tried. For the evidence custodian. | None |
| 1 | \\\$RECYCLE.BIN\\\$I4KQ2ZB.pdf | 110 | 02 00 00 00 00 00 00 00 67 08 00 00 00 00 00 00 | PDF document | Recycle Bin index record | Alias | Explained | Windows by-product: Recycle Bin record for item 3. Original file E:\\AP\\Invoices\\2026\\DeltaFast\_DF8286.pdf, 2,151 bytes; stored deletion time 2026-07-30 09:22:10. | None |
| 2 | \\\$RECYCLE.BIN\\\$IV81MDT.xlsx | 90 | 02 00 00 00 00 00 00 00 7E 13 00 00 00 00 00 00 | Excel workbook (Office Open XML) | Recycle Bin index record | Alias | Explained | Windows by-product: Recycle Bin record for item 4. Original file E:\\Purchasing\\truck count.xlsx, 4,990 bytes; stored deletion time 2026-08-21 17:58:00. | None |
| 6 | \\AP\\Aging 2026-06 JK copy.xlsx | 9728 | D0 CF 11 E0 A1 B1 1A E1 00 00 00 00 00 00 00 00 | Excel workbook (Office Open XML) | Password-protected Office 2007+ file (OLE) | Alias | Explained | Office password protection. The file is protected: Office stores a password-protected file in an OLE container, which is why the header is not the usual .xlsx one. The content, and which Office program it belongs to, cannot be confirmed without the password. No password was tried. | None |
| 7 | \\AP\\Bank\\Activity\_2026-01.xls | 2761 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for January 2026. | 0007\_Activity\_2026-01.xls.html |
| 8 | \\AP\\Bank\\Activity\_2026-02.xls | 3224 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for February 2026. | 0008\_Activity\_2026-02.xls.html |
| 9 | \\AP\\Bank\\Activity\_2026-03.xls | 2381 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for March 2026. | 0009\_Activity\_2026-03.xls.html |
| 10 | \\AP\\Bank\\Activity\_2026-04.xls | 2474 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for April 2026. | 0010\_Activity\_2026-04.xls.html |
| 11 | \\AP\\Bank\\Activity\_2026-05.xls | 3327 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for May 2026. | 0011\_Activity\_2026-05.xls.html |
| 12 | \\AP\\Bank\\Activity\_2026-06.xls | 2765 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for June 2026. | 0012\_Activity\_2026-06.xls.html |
| 13 | \\AP\\Bank\\Activity\_2026-07.xls | 3141 | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | Excel 97-2003 workbook (OLE) | HTML document | Alias | Explained | Bank export: online banking saves an HTML table under an .xls name. Arkansas Summit Bank, operating account \*\*\*\*4471, activity for July 2026. | 0013\_Activity\_2026-07.xls.html |
| 85 | \\AP\\Invoices\\2026\\Trinity\_credit memo.pdf | 0 | (empty) | PDF document | Empty | Empty | Explained | Save or copy that did not complete is the usual cause of a zero-byte file. There is nothing to open, so the credit memo itself is not in this file. | None |
| 96 | \\AP\\Invoices\\Scans\\SCN\_0007.tif | 20864 | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | TIFF image | PDF document | Alias | Explained | Scanner setting: page saved as PDF under a .tif name. Scanned Delta Fastener Supply delivery ticket 70964, 01/04/2026. | 0096\_SCN\_0007.tif.pdf |
| 101 | \\AP\\Invoices\\Scans\\SCN\_0012.jpg | 3192 | 49 49 2A 00 C2 0B 00 00 26 A0 4A 0D FF FF FF FF | JPEG image | TIFF image | Alias | Explained | Scanner setting: page saved as TIFF under a .jpg name. Scanned Arkoma Lumber &amp; Truss delivery ticket 41777, 05/10/2026. | 0101\_SCN\_0012.jpg.tif |
| 119 | \\AP\\Vendor Setup\\\~\$Vendor List.xlsx | 165 | 0C 4A 65 72 72 79 20 4B 6E 69 67 68 74 20 20 20 | Excel workbook (Office Open XML) | Office owner (lock) file | Bad signature | Explained | Office by-product: Excel owner (lock) file for item 114, Vendor List.xlsx. Holds only the user name Jerry Knight. | None |
| 158 | \\Personal\\Phone\\image0 | 14789 | FF D8 FF E0 00 10 4A 46 49 46 00 01 01 00 00 01 | None (no extension) | JPEG image | Alias | Explained | iPhone export: photo attachment saved under the phone's default name, with no extension. Woodland photo, iPhone 12, taken 2025-11-16. | 0158\_image0.jpg |
| 173 | \\Purchasing\\Photos\\.\_IMG\_1021.jpg | 4096 | 00 05 16 07 00 02 00 00 4D 61 63 20 4F 53 20 58 | JPEG image | AppleDouble companion file | Alias | Explained | macOS by-product: companion file written beside IMG\_1021.jpg (item 177) when it was copied from a Mac. Holds no picture. | None |
| 174 | \\Purchasing\\Photos\\.\_IMG\_1024.jpg | 4096 | 00 05 16 07 00 02 00 00 4D 61 63 20 4F 53 20 58 | JPEG image | AppleDouble companion file | Alias | Explained | macOS by-product: companion file written beside IMG\_1024.jpg (item 178) when it was copied from a Mac. Holds no picture. | None |
| 175 | \\Purchasing\\Photos\\.\_IMG\_1027.jpg | 4096 | 00 05 16 07 00 02 00 00 4D 61 63 20 4F 53 20 58 | JPEG image | AppleDouble companion file | Alias | Explained | macOS by-product: companion file written beside IMG\_1027.jpg (item 179) when it was copied from a Mac. Holds no picture. | None |
| 176 | \\Purchasing\\Photos\\.\_IMG\_1033.jpg | 4096 | 00 05 16 07 00 02 00 00 4D 61 63 20 4F 53 20 58 | JPEG image | AppleDouble companion file | Alias | Explained | macOS by-product: companion file written beside IMG\_1033.jpg (item 181) when it was copied from a Mac. Holds no picture. | None |
| 182 | \\Purchasing\\Photos\\IMG\_1036.jpg | 40478 | 89 50 4E 47 0D 0A 1A 0A 00 00 00 0D 49 48 44 52 | JPEG image | PNG image | Alias | Explained | Photo re-saved as PNG by an app that kept the .jpg name. Lumber yard photo, LOT 8836; the same picture is in the folder's thumbnail cache (item 189). | 0182\_IMG\_1036.jpg.png |
| 185 | \\Purchasing\\Photos\\IMG\_1085.jpg | 6202 | 52 49 46 46 32 18 00 00 57 45 42 50 56 50 38 20 | JPEG image | WebP image | Alias | Explained | Photo saved as WebP by a website or app that kept the .jpg name. Lumber yard photo. | 0185\_IMG\_1085.jpg.webp |
| 209 | \\Purchasing\\Price Lists\\OzarkRoof 2026.xls | 6203 | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel 97-2003 workbook (OLE) | Excel workbook (Office Open XML) | Alias | Explained | Vendor saved the list in the current Excel format under the old .xls extension. Ozark Roofing Wholesale price list, as named. | 0209\_OzarkRoof 2026.xls.xlsx |
| 213 | \\Purchasing\\Quotes\\DeltaFast quote 12622.doc | 28483 | 7B 5C 72 74 66 31 5C 61 6E 73 69 5C 64 65 66 66 | Word 97-2003 document (OLE) | Rich Text Format | Alias | Explained | Vendor quoting system saves RTF under a .doc name. Delta Fastener Supply quotation 12622, as named. | 0213\_DeltaFast quote 12622.doc.rtf |
| 214 | \\Purchasing\\Quotes\\GrandPrairie quote 11961.doc | 26849 | 7B 5C 72 74 66 31 5C 61 6E 73 69 5C 64 65 66 66 | Word 97-2003 document (OLE) | Rich Text Format | Alias | Explained | Vendor quoting system saves RTF under a .doc name. Grand Prairie Concrete Products quotation 11961, as named. | 0214\_GrandPrairie quote 11961.doc.rtf |
| 216 | \\Purchasing\\Quotes\\Trinity quote 18759.doc | 26818 | 7B 5C 72 74 66 31 5C 61 6E 73 69 5C 64 65 66 66 | Word 97-2003 document (OLE) | Rich Text Format | Alias | Explained | Vendor quoting system saves RTF under a .doc name. Trinity Paint &amp; Sundry quotation 18759, as named. | 0216\_Trinity quote 18759.doc.rtf |
| 218 | \\Purchasing\\Screenshots\\logo\_sv.png | 4653 | FF D8 FF E0 00 10 4A 46 49 46 00 01 01 00 00 01 | PNG image | JPEG image | Alias | Explained | Image tool saved JPEG under a .png name. Saline Valley Building Supply logo. | 0218\_logo\_sv.png.jpg |
| 220 | \\Purchasing\\Screenshots\\osb price history.png | 20465 | FF D8 FF E0 00 10 4A 46 49 46 00 01 01 00 00 01 | PNG image | JPEG image | Alias | Explained | Screen capture tool saved JPEG under a .png name. Screenshot of 7/16 OSB weekly prices, as named. | 0220\_osb price history.png.jpg |
| 222 | \\Purchasing\\Statement | 1633 | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | None (no extension) | PDF document | Alias | Explained | Report download saved without its extension. Trinity Paint &amp; Sundry statement of account, 06/22/2026. | 0222\_Statement.pdf |
| 224 | \\System Volume Information\\WPSettings.dat | 12 | 0C 00 00 00 9E 41 D2 7B 05 C8 F3 16 | No fixed signature (application data) | Windows storage settings | Unknown | Explained | Windows by-product: storage settings file that Windows writes to System Volume Information on removable drives. 12 bytes, as listed on sheet 3 of the reference table. Not user activity. | None |
| 227 | \\Temp\\\~\$ceiving draft.docx | 162 | 0C 4A 65 72 72 79 20 4B 6E 69 67 68 74 00 00 00 | Word document (Office Open XML) | Office owner (lock) file | Bad signature | Explained | Office by-product: Word owner (lock) file for a document whose name ends "ceiving draft.docx", which is not among the active files. Holds only the user name Jerry Knight. | None |
| 228 | \\Temp\\\~WRL0003.tmp | 35125 | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 AD 52 | No fixed signature (temporary file) | Word document (Office Open XML) | Alias | Explained | Word by-product: recovery copy that Word keeps while a document is open. Draft of "Yard 2 Receiving", three paragraphs. | 0228\_\~WRL0003.tmp.docx |

**Sheet: All Files**

| Item | Path | Extension | Size (bytes) | MD5 verified (Y/N) | First 16 bytes (hex) | Type found | Status | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | \\\$RECYCLE.BIN\\\$I4KQ2ZB.pdf | pdf | 110 | Y | 02 00 00 00 00 00 00 00 67 08 00 00 00 00 00 00 | Recycle Bin index record | Alias | See Exceptions. |
| 2 | \\\$RECYCLE.BIN\\\$IV81MDT.xlsx | xlsx | 90 | Y | 02 00 00 00 00 00 00 00 7E 13 00 00 00 00 00 00 | Recycle Bin index record | Alias | See Exceptions. |
| 3 | \\\$RECYCLE.BIN\\\$R4KQ2ZB.pdf | pdf | 2151 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. In the Recycle Bin; original name DeltaFast\_DF8286.pdf (item 1). |
| 4 | \\\$RECYCLE.BIN\\\$RV81MDT.xlsx | xlsx | 4990 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. In the Recycle Bin; original name truck count.xlsx (item 2). |
| 5 | \\\$RECYCLE.BIN\\desktop.ini | ini | 129 | Y | 5B 2E 53 68 65 6C 6C 43 6C 61 73 73 49 6E 66 6F | Settings | Text | Read: standard Windows Recycle Bin settings. |
| 6 | \\AP\\Aging 2026-06 JK copy.xlsx | xlsx | 9728 | Y | D0 CF 11 E0 A1 B1 1A E1 00 00 00 00 00 00 00 00 | Password-protected Office 2007+ file (OLE) | Alias | EncryptionInfo and EncryptedPackage streams. Protected; not opened. See Exceptions. |
| 7 | \\AP\\Bank\\Activity\_2026-01.xls | xls | 2761 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 8 | \\AP\\Bank\\Activity\_2026-02.xls | xls | 3224 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 9 | \\AP\\Bank\\Activity\_2026-03.xls | xls | 2381 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 10 | \\AP\\Bank\\Activity\_2026-04.xls | xls | 2474 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 11 | \\AP\\Bank\\Activity\_2026-05.xls | xls | 3327 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 12 | \\AP\\Bank\\Activity\_2026-06.xls | xls | 2765 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 13 | \\AP\\Bank\\Activity\_2026-07.xls | xls | 3141 | Y | 3C 68 74 6D 6C 3E 3C 68 65 61 64 3E 3C 6D 65 74 | HTML document | Alias | See Exceptions. |
| 14 | \\AP\\Bank\\OPER4471\_202605.qbo | qbo | 2114 | Y | 4F 46 58 48 45 41 44 45 52 3A 31 30 30 0D 0A 44 | Bank download (OFX) | Text | Read: OFXHEADER, account download. |
| 15 | \\AP\\Bank\\OPER4471\_202606.qbo | qbo | 2118 | Y | 4F 46 58 48 45 41 44 45 52 3A 31 30 30 0D 0A 44 | Bank download (OFX) | Text | Read: OFXHEADER, account download. |
| 16 | \\AP\\Bank\\OPER4471\_202607.qbo | qbo | 2118 | Y | 4F 46 58 48 45 41 44 45 52 3A 31 30 30 0D 0A 44 | Bank download (OFX) | Text | Read: OFXHEADER, account download. |
| 17 | \\AP\\Check Runs\\Check Run 2025-08.xlsx | xlsx | 5281 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 18 | \\AP\\Check Runs\\Check Run 2025-09.xlsx | xlsx | 5343 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 19 | \\AP\\Check Runs\\Check Run 2025-10.xlsx | xlsx | 5331 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 20 | \\AP\\Check Runs\\Check Run 2025-11.xlsx | xlsx | 5335 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 21 | \\AP\\Check Runs\\Check Run 2025-12.xlsx | xlsx | 5326 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 22 | \\AP\\Check Runs\\Check Run 2026-01.xlsx | xlsx | 5330 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 23 | \\AP\\Check Runs\\Check Run 2026-02.xlsx | xlsx | 5339 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 24 | \\AP\\Check Runs\\Check Run 2026-03.xlsx | xlsx | 5337 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 25 | \\AP\\Check Runs\\Check Run 2026-04.xlsx | xlsx | 5339 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 26 | \\AP\\Check Runs\\Check Run 2026-05.xlsx | xlsx | 5346 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 27 | \\AP\\Check Runs\\Check Run 2026-06.xlsx | xlsx | 5338 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 28 | \\AP\\Check Runs\\Check Run 2026-07.xlsx | xlsx | 5331 | Y | 50 4B 03 04 14 00 00 00 08 00 00 00 21 00 65 90 | Excel workbook (Office Open XML) | Match | xl/ parts found. No data after end record. |
| 29 | \\AP\\Check Runs\\positive pay 2025-09.csv | csv | 361 | Y | 61 63 63 6F 75 6E 74 2C 63 68 65 63 6B 5F 6E 6F | Comma-separated values | Text | Read: positive pay file, rows of check data. |
| 30 | \\AP\\Check Runs\\positive pay 2025-12.csv | csv | 344 | Y | 61 63 63 6F 75 6E 74 2C 63 68 65 63 6B 5F 6E 6F | Comma-separated values | Text | Read: positive pay file, rows of check data. |
| 31 | \\AP\\Check Runs\\positive pay 2026-03.csv | csv | 352 | Y | 61 63 63 6F 75 6E 74 2C 63 68 65 63 6B 5F 6E 6F | Comma-separated values | Text | Read: positive pay file, rows of check data. |
| 32 | \\AP\\Check Runs\\positive pay 2026-06.csv | csv | 350 | Y | 61 63 63 6F 75 6E 74 2C 63 68 65 63 6B 5F 6E 6F | Comma-separated values | Text | Read: positive pay file, rows of check data. |
| 33 | \\AP\\Check Runs\\QB import 2026-04.iif | iif | 889 | Y | 21 54 52 4E 53 09 54 52 4E 53 54 59 50 45 09 44 | QuickBooks import | Text | Read: tab-separated, first line starts !TRNS. |
| 34 | \\AP\\Check Runs\\QB import 2026-05.iif | iif | 909 | Y | 21 54 52 4E 53 09 54 52 4E 53 54 59 50 45 09 44 | QuickBooks import | Text | Read: tab-separated, first line starts !TRNS. |
| 35 | \\AP\\Check Runs\\QB import 2026-06.iif | iif | 887 | Y | 21 54 52 4E 53 09 54 52 4E 53 54 59 50 45 09 44 | QuickBooks import | Text | Read: tab-separated, first line starts !TRNS. |
| 36 | \\AP\\Check Runs\\QB import 2026-07.iif | iif | 895 | Y | 21 54 52 4E 53 09 54 52 4E 53 54 59 50 45 09 44 | QuickBooks import | Text | Read: tab-separated, first line starts !TRNS. |
| 37 | \\AP\\Invoices\\2025\\Arkoma\_ALT-4469.pdf | pdf | 2171 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 38 | \\AP\\Invoices\\2025\\Arkoma\_ALT-4520.pdf | pdf | 2131 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 39 | \\AP\\Invoices\\2025\\DeltaFast\_DF7971.pdf | pdf | 2059 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 40 | \\AP\\Invoices\\2025\\DeltaFast\_DF7983.pdf | pdf | 2113 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 41 | \\AP\\Invoices\\2025\\DeltaFast\_DF8040.pdf | pdf | 2125 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 42 | \\AP\\Invoices\\2025\\GrandPrairie\_2589.pdf | pdf | 2189 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 43 | \\AP\\Invoices\\2025\\GrandPrairie\_2601.pdf | pdf | 2068 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 44 | \\AP\\Invoices\\2025\\GrandPrairie\_2654.pdf | pdf | 2128 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 45 | \\AP\\Invoices\\2025\\MidSouth\_MSG-8603.pdf | pdf | 2092 | Y | 25 50 44 46 2D 31 2E 35 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 46 | \\AP\\Invoices\\2025\\MidSouth\_MSG-8610.pdf | pdf | 2147 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 47 | \\AP\\Invoices\\2025\\MidSouth\_MSG-8651.pdf | pdf | 2149 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 48 | \\AP\\Invoices\\2025\\OGH\_OGH-1015.pdf | pdf | 2082 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 49 | \\AP\\Invoices\\2025\\OGH\_OGH-1019.pdf | pdf | 2061 | Y | 25 50 44 46 2D 31 2E 37 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 50 | \\AP\\Invoices\\2025\\OzarkRoof\_ORW3062.pdf | pdf | 2209 | Y | 25 50 44 46 2D 31 2E 35 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 51 | \\AP\\Invoices\\2025\\OzarkRoof\_ORW3097.pdf | pdf | 2125 | Y | 25 50 44 46 2D 31 2E 35 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 52 | \\AP\\Invoices\\2025\\OzarkRoof\_ORW3126.pdf | pdf | 2084 | Y | 25 50 44 46 2D 31 2E 35 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 53 | \\AP\\Invoices\\2025\\Trinity\_T3766.pdf | pdf | 2169 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 54 | \\AP\\Invoices\\2025\\Trinity\_T3787.pdf | pdf | 2195 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 55 | \\AP\\Invoices\\2025\\Trinity\_T3827.pdf | pdf | 2188 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 56 | \\AP\\Invoices\\2025\\Trinity\_T3876.pdf | pdf | 2075 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 57 | \\AP\\Invoices\\2026\\Arkoma\_ALT-4531.pdf | pdf | 2198 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 58 | \\AP\\Invoices\\2026\\Arkoma\_ALT-4590.pdf | pdf | 2114 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |
| 59 | \\AP\\Invoices\\2026\\Arkoma\_ALT-4626.pdf | pdf | 2087 | Y | 25 50 44 46 2D 31 2E 34 0A 25 C2 B5 C2 B6 0A 25 | PDF document | Match | No data after end marker. |

… (169 more rows in the original file)

## CR-2026-0412\_E003\_working\_copies.zip

[Open the file](output/CR-2026-0412_E003_working_copies.zip) · ZIP archive, 210 KB

```
CR-2026-0412_E003_working_copies/0007_Activity_2026-01.xls.html  (2,761 bytes)
CR-2026-0412_E003_working_copies/0008_Activity_2026-02.xls.html  (3,224 bytes)
CR-2026-0412_E003_working_copies/0009_Activity_2026-03.xls.html  (2,381 bytes)
CR-2026-0412_E003_working_copies/0010_Activity_2026-04.xls.html  (2,474 bytes)
CR-2026-0412_E003_working_copies/0011_Activity_2026-05.xls.html  (3,327 bytes)
CR-2026-0412_E003_working_copies/0012_Activity_2026-06.xls.html  (2,765 bytes)
CR-2026-0412_E003_working_copies/0013_Activity_2026-07.xls.html  (3,141 bytes)
CR-2026-0412_E003_working_copies/0096_SCN_0007.tif.pdf  (20,864 bytes)
CR-2026-0412_E003_working_copies/0101_SCN_0012.jpg.tif  (3,192 bytes)
CR-2026-0412_E003_working_copies/0126_hpmsys64.sys.pdf  (1,905 bytes)
CR-2026-0412_E003_working_copies/0128_hpzids64.dll.xlsx  (5,565 bytes)
CR-2026-0412_E003_working_copies/0133_hpcui190.dll.jpg  (16,693 bytes)
CR-2026-0412_E003_working_copies/0144_IMG_3318.jpg.zip  (5,689 bytes)
CR-2026-0412_E003_working_copies/0154_track06.mp3.docx  (35,151 bytes)
CR-2026-0412_E003_working_copies/0158_image0.jpg  (14,789 bytes)
CR-2026-0412_E003_working_copies/0159_Chess Pie.docx.xlsx  (5,273 bytes)
CR-2026-0412_E003_working_copies/0182_IMG_1036.jpg.png  (40,478 bytes)
CR-2026-0412_E003_working_copies/0185_IMG_1085.jpg.webp  (6,202 bytes)
CR-2026-0412_E003_working_copies/0209_OzarkRoof 2026.xls.xlsx  (6,203 bytes)
CR-2026-0412_E003_working_copies/0210_Thumbs.db.xls  (6,656 bytes)
CR-2026-0412_E003_working_copies/0213_DeltaFast quote 12622.doc.rtf  (28,483 bytes)
CR-2026-0412_E003_working_copies/0214_GrandPrairie quote 11961.doc.rtf  (26,849 bytes)
CR-2026-0412_E003_working_copies/0216_Trinity quote 18759.doc.rtf  (26,818 bytes)
CR-2026-0412_E003_working_copies/0218_logo_sv.png.jpg  (4,653 bytes)
CR-2026-0412_E003_working_copies/0220_osb price history.png.jpg  (20,465 bytes)
CR-2026-0412_E003_working_copies/0222_Statement.pdf  (1,633 bytes)
CR-2026-0412_E003_working_copies/0225_ckscan.log.png  (1,645 bytes)
CR-2026-0412_E003_working_copies/0228_~WRL0003.tmp.docx  (35,125 bytes)
```
