Latoya,

The Plant 07 import package is ready: 629 documents are in the load file, 31 are on hold and 24 are left out on purpose. That ties to the 684 items Cajon delivered (681 index lines plus 3 images with no index line).

**Control totals:** 4,640 pages, 299,629,204 bytes, and 540 documents with NOTIFY = Y.

**Holds by person** (the list is sorted and can be filtered by name)

| Who | Holds | What |
|---|---|---|
| Peter | 11 | 4 page count mismatches, 3 images with no index line, 2 index lines with no image, 2 dates later than the scan date |
| Walter | 18 | 6 MISC, 5 with no date, 4 where no home was found, 3 where the serial and order number point to different homes |
| Latoya | 2 | Images over 50 MB: CIS07-000024 and CIS07-000527 |

**Left out on purpose:** 14 batch cover sheets, 6 images replaced by rescans and 4 duplicate images.

**Please note**
- **Possible Plant 03 document:** CIS07-000669 has a Plant 03 serial (RH03OR009533) and may be misfiled. It is on Walter's list.
- **Serial repairs:** Where the keyed serial was blank, unreadable or not in the master, I matched on the order number, per rule 2. Letter O and I in the last six characters were read as 0 and 1, per rule 1.
- **Order numbers not in the master:** Where the serial was good, I ignored these and used the master's order number, also per rule 2.
- **Missing boxes:** For the 3 images with no index line, the box shown is the one for their batch, because Cajon gave none.

**What was checked:** I built the load file from the index, manifest, master and class tables. Field lengths, empty fields and duplicate checksums were checked as it was built. I did not open the images or check them against staging, and the directory groups come from the class tables, not the live directory. If the job has a validate-only mode, run it before Thursday night.

Don't open and re-save the .txt file. Any change breaks the checksum in the control file.

Files are in output/:
- RHC07_20260917_01.txt
- RHC07_20260917_01.ctl
- RHC07_20260917_01_holds.xlsx
