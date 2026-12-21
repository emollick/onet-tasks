# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Millrace\_Capture\_and\_Storage\_Standard\_v1.0.docx

[Open the file](output/1_Millrace_Capture_and_Storage_Standard_v1.0.docx) · Word document, 57 KB

**Version 1.0. Effective Monday, August 3, 2026.** Covers every item in the FY27 register: 2,257 items for Headwaters, Coteau and Arrowhead.

| **Kept by**     | Systems. Changes are made here, with a new version number, and nowhere else.                                                                                          |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Approved by** | Carol Price, General Manager Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_                                 |
| **Goes with**   | FY27 storage and schedule workbook. Its Items sheet lists all 2,257 items with folder name, station, deck and master file. Filter it by batch and work down the list. |

#### 1. The rules

If you only read one page, read this one. The rest says how.

|        | **Rule**                                                                                                                                           | **Section** |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **1**  | **Capture to the station's own disk.** Never to M:, never straight to the NAS. The scanner writes to its own scratch drive.                        | 3           |
| **2**  | **Use the deck, output, station and file type in section 2.** ProRes and other lossy files are never masters.                                      | 2           |
| **3**  | **A star (✱) means the client has to say yes in writing first.** No reply is a no.                                                                 | 2, 11       |
| **4**  | **Make the checksum on the station, before the file moves.** Anything on the NAS is only ever compared with it.                                    | 3           |
| **5**  | **Copy, never drag or move.** The station copy stays until the NAS copy has matched.                                                               | 3           |
| **6**  | **File names start with the MR number.** The client's ID goes in the folder name, the file's metadata and the manifest.                            | 4           |
| **7**  | **A person watches or listens to the head, the middle and the last minute, right to the final frame.**                                             | 5           |
| **8**  | **Tape jobs read from the NAS only between 6:30 pm and 7:00 am.** Only the tape operator starts one.                                               | 7           |
| **9**  | **Two vault tapes are written and read back in full before a batch is delivered.**                                                                 | 7           |
| **10** | **The NAS stays under 80% full.** At 75% call Systems. At 78% no new batch starts.                                                                 | 6           |
| **11** | **Nothing client-owned is deleted until the client's review is over and the release form has two signatures.** Then it goes within 3 working days. | 9           |

##### Who does what

| **Job**                        | **Who** | **What it means here**                                                                                          |
|--------------------------------|---------|-----------------------------------------------------------------------------------------------------------------|
| **Schedule and batch records** | Kenneth | Runs the dates in section 10, keeps the batch record, logs each client's receipt and acceptance, signs releases |
| **Film**                       | Evelyn  | Scanner, FS1, film inspection and prep                                                                          |
| **Audio**                      | Carl    | A1, A2, A3                                                                                                      |
| **Video**                      | Arjun   | V1 to V4                                                                                                        |
| **Tape operator**              | Arjun   | TP1, both drives, vault labels, the Friday pickup. Signs the tape half of each release                          |
| **NAS and this document**      | Systems | Creates and releases batch datasets, approves any exception in writing                                          |

The names come from who is doing the work today. Carol confirms them at the June 29 walk-through. A backup tape operator still needs naming.

#### 2. What each format becomes

Find the format, follow the row. If a tape or reel does not match its row, stop and ask Kenneth before playing it.

##### Video (Coteau)

| **Format (count)**       | **Deck and output**                                         | **Station**             | **Master file**                                         | **Watch for**                                                                                   |
|--------------------------|-------------------------------------------------------------|-------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| **3/4" U-matic (214)**   | VO-9850, **Y/C-688** through the TBC to SDI. Not composite. | V1                      | FFV1 in MKV, 10-bit 4:2:2, 720 x 486                    | Captions on line 21. 66 are logged as 4 channel; U-matic has 2. Capture what is there, note it. |
| **Betacam SP (238)**     | PVW-2800, **component** to SDI. 11 PAL tapes: PVW-2800P     | V1, V2 or V4            | Same. PAL is 720 x 576, 25 fps, and stays PAL           | Captions. All 4 channels where recorded.                                                        |
| **VHS (29)**             | SR-VS30, **Y/C** through the TBC to SDI                     | V2                      | FFV1 in MKV, 10-bit 4:2:2, 720 x 486                    | Long tapes, up to 2 hours.                                                                      |
| **Digital Betacam (94)** | DVW-A500, SDI. 3 PAL tapes: DVW-A500P                       | V3                      | FFV1 in MKV, 10-bit 4:2:2                               | All 4 channels.                                                                                 |
| **HDCAM (37)**           | HDW-M2000, HD-SDI                                           | **V3 only**             | FFV1 in MKV, 10-bit 4:2:2, 1920 x 1080 interlaced       | V1 and V2 drop frames on HD: they encode at 0.7 of real time.                                   |
| **DVCAM (112) ✱**        | DSR-1800, **i.LINK (FireWire)**. Not SDI.                   | V1 or V2                | The tape's own DV stream in MKV, copied, not re-encoded | Sound stays inside the stream as recorded.                                                      |
| **DVCPRO (58) ✱**        | AJ-SD93, **IEEE 1394 (FireWire)**. Not SDI.                 | V2                      | Same as DVCAM                                           | Same                                                                                            |
| **HDV (21) ✱**           | HVR-M35U, **i.LINK (FireWire)**. Not HD-SDI.                | V1 (deck moves from V4) | The tape's own HDV stream, saved as .m2t                | Do not rewrap: the timecode can be lost. V3 and V4 have no FireWire.                            |

- **One capture at a time on each station.** V1 and V2 run SD at about twice real time, which leaves nothing for a second deck.

- **Sound:** every channel on the tape, 48 kHz / 24-bit, no mixing down. DV and HDV keep their own sound.

- **Full picture.** 486 lines on NTSC, so line 21 is in the file. No crop, scaling or deinterlacing. TBC set to pass line 21, with noise reduction and sharpening off.

- **Timecode:** take it from the tape. Never regenerate it. Put the start timecode in the file, and write a \_tc.csv list for any tape logged "TC breaks".

##### Film (Arrowhead)

| **Format (count)**                     | **Scan**                                                  | **Station** | **Master file**                                                                                                             | **Watch for**                                                                                       |
|----------------------------------------|-----------------------------------------------------------|-------------|-----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **16mm (211) ✱**                       | 2K full aperture, 2048 x 1556, 10-bit log RGB DPX, flat   | FS1         | Each reel's DPX frames wrapped losslessly as one FFV1/MKV with RAWcooked. The original DPX files come back out bit for bit. | 10 reels at 1.4% shrinkage: capstan transport only, no sprocketed winders or cleaners, no wet gate. |
| **Super 8 (126) ✱**                    | Same                                                      | FS1         | Same                                                                                                                        | Tape splices, brittle reels.                                                                        |
| **35mm (36) ✱**                        | 4K full aperture, 4096 x 3112, 10-bit log RGB DPX, flat   | FS1         | Same                                                                                                                        | Gate on site October 19 to November 13 only.                                                        |
| **Optical and mag tracks (174 reels)** | 24-bit, 48 kHz, starting on the same frame as the picture | FS1         | Separate Broadcast WAV, not inside the MKV                                                                                  | See section 13: prove how these are captured before August 3.                                       |

No grading, stabilizing, dust removal or sharpening, ever.

##### Audio (Headwaters)

| **Format (count)**         | **Source**                                          | **Station** | **Master file (Broadcast WAV)**                                      | **Watch for**                                                                                       |
|----------------------------|-----------------------------------------------------|-------------|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **1/4" open reel (415)**   | Analog                                              | A1          | 96 kHz / 24-bit. Mono is one channel.                                | 54 sticky reels: bake first. Each side is a file.                                                   |
| **Compact cassette (372)** | Analog                                              | A1 or A3    | 96 kHz / 24-bit                                                      | Each side is a file.                                                                                |
| **Lacquer disc (68)**      | Turntable and preamp                                | A3          | 96 kHz / 24-bit, 2 channels even when mono                           | 12 are "play once". Playback curve only, and note it. If the curve is unknown, go flat and note it. |
| **DAT (158) ✱**            | SV-3800, AES/EBU digital                            | A2          | The tape's own rate, 16-bit: 48 kHz (97), 44.1 kHz (36), 32 kHz (25) | Project rate must match the tape. If the rate changes mid-tape, start a new file.                   |
| **CD-R (46) ✱**            | CD drive, digital extraction, two passes that match | A2          | 44.1 kHz / 16-bit, one file per disc                                 | Loose labels: run at low speed.                                                                     |
| **MiniDisc (22) ✱**        | MDS-E12, S/PDIF digital                             | A2          | 44.1 kHz / 24-bit                                                    | Digital output, never analog.                                                                       |

No level changes, EQ beyond playback curves, or noise reduction after capture. Nothing in the register reaches the 4 GB WAV limit; if a file ever does, save it as RF64.

#### 3. The working day

##### Video and audio stations

| **Step** | **Do this**                                                                                                                              |
|----------|------------------------------------------------------------------------------------------------------------------------------------------|
| **1**    | Check the MR number on the item against the Items sheet. Read the bench note and follow Appendix A.                                      |
| **2**    | Make the item's folder on the station's local capture disk, with the folder name from the Items sheet.                                   |
| **3**    | Capture to that folder. Stay with the head of the tape until it is tracking.                                                             |
| **4**    | If the software reports a dropped frame, stop, note it, and capture again from the start. A file with drops is not a master.             |
| **5**    | Make the frame checksums (video) and the file checksums on the station. Appendix B has the commands.                                     |
| **6**    | Copy the folder to the batch folder on M:. This can be done at any hour, because captures no longer depend on the network.               |
| **7**    | Run the compare on TP1. It reads the NAS copy back and checks it against the station's list. It has to say OK for every file.            |
| **8**    | Log the result. Only now may the station copy be deleted. If it does not match, copy again. Never make a new checksum from the NAS copy. |

##### Film scanner

| **When**         | **Do this**                                                                                                                                                         |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Morning**      | Start with an empty scratch drive. If last night's reels are not confirmed on the NAS, they stay; there is room for one day's scans plus the night's files.         |
| **Day**          | Scan DPX to scratch, one folder per reel. Compare the frame count with the footage: 40 frames a foot for 16mm, 72 for Super 8, 16 for 35mm. Within 2% is fine.      |
| **6:00 pm**      | Make the MD5 list of every DPX frame, then start RAWcooked with its full check on. A full day of Super 8 takes about 3.5 hours to wrap and the same again to check. |
| **Overnight**    | FS1 checks each MKV by unpacking it and comparing every frame with the DPX, makes the file MD5s, copies to the NAS and runs the compare.                            |
| **Next morning** | Read the overnight log. All OK: clear those DPX folders. Any failure: keep the DPX and wrap that reel again.                                                        |

#### 4. Names and folders

Client IDs cannot be used as file names here. Arrowhead's have colons and Coteau's have slashes, which Windows will not accept. Five pairs of Headwaters IDs differ only by a capital letter, and the NAS treats them as the same name. The MR number is unique and safe everywhere.

[TABLE]

- No spaces, no capitals after the MR number, no "final" or "v2". A redo replaces the bad file and the reason goes in the log.

- The true client ID, colon and all, goes in the delivery manifest and inside the file: the bext Description for WAV, the title tag for MKV.

- Headwaters WAVs carry the Center's item ID, originator Millrace, date, and coding history in the bext chunk.

#### 5. Checks before delivery

| **Check**                   | **Video**                                                                                                                    | **Film**                                                                                    | **Audio**                                                                                           |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **By machine, every file**  | File opens and decodes end to end. Format, size, rate and channels match section 2. Length within 2 minutes of the register. | RAWcooked check clean. Frame count within 2% of footage. Sound and picture the same length. | Format, rate and channels match section 2. bext filled in. Length within 2 minutes of the register. |
| **By a person, every item** | Head, middle, and the last minute to the final frame, with sound                                                             | Head, middle and tail of the MKV, with sound in sync                                        | Head, middle, and the last minute to the end                                                        |
| **On the record**           | Output used, dropouts, timecode breaks, captions seen or not                                                                 | Splices, damage, shrinkage, A-D reading                                                     | Speed, curve, baking, deck                                                                          |

The person who checks is not the person who captured it. Length outside the limit is not a fail by itself: find out why and write it down. A fail goes back to the start of section 3. F1 needs its checks done as reels finish, so that any rescan happens before Evelyn leaves on December 14.

#### 6. The NAS

millnas1 shows sizes in binary units. Go by the percentage.

| **Pool is at**                 | **What you do**                                                                                                   |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Under 75%**                  | Carry on.                                                                                                         |
| **75% (52.6T used on screen)** | Call Systems the same day. The plan passes 75% in two weeks only: November 2 (75%) and March 8 (77%).             |
| **78% (54.8T)**                | No new batch starts until one is released. Captures already under way may finish on local disk.                   |
| **80% (56.2T)**                | Stop all copies to the NAS. Past this point it slows to a third of its speed, and the vendor will not support it. |

- **Every Monday** Kenneth writes the pool percentage in the last column of the workbook's NAS by week sheet. More than 3 points over the forecast: call Systems.

- **One dataset per batch.** Systems makes tank/masters/V1 and so on before a batch starts. Daily snapshots, kept 30 days, protect live work.

- **Deleting files is not enough.** Snapshots hold deleted space for 30 days, which is why the 9 TB cleared on March 20 did not show until April 19. Releasing a batch removes its dataset and its snapshots together, and the space comes back at once.

- **Masters and their sidecars only.** No DPX folders, access copies, or work in progress.

#### 7. Tape

| **Set**                                                                        | **Cartridge**                         | **Drive**        | **Who can read it**                                   |
|--------------------------------------------------------------------------------|---------------------------------------|------------------|-------------------------------------------------------|
| **Vault copy 1 (our vault) and copy 2 (Granite City, St. Cloud), all clients** | LTO-8                                 | Either           | Both our drives                                       |
| **Delivery to Coteau**                                                         | LTO-8                                 | Either           | Their LTO-8 drive                                     |
| **Delivery to Arrowhead**                                                      | **LTO-7, with an L7 label, never M8** | **Drive 1 only** | Their LTO-7 drive. It cannot read LTO-8, LTO-9 or M8. |
| **Delivery to Headwaters**                                                     | None. USB drives the Center supplies  |                  |                                                       |

| **Step** | **Do this**                                                                                                                                                                                                |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**    | Start a set when every item going on it has passed section 5. One batch per set. Never put two clients, or two batches, on a cartridge.                                                                    |
| **2**    | Fill LTO-7 to 5.5 TB and LTO-8 to 11 TB. Ignore the "compressed" figure on the box. Keep each item folder whole on one cartridge.                                                                          |
| **3**    | Format as LTFS. Queue the job for 6:30 pm: vault copy 1, vault copy 2, then delivery. One job per drive. If a job is still reading the NAS at 7:00 am, let it finish and start nothing else until evening. |
| **4**    | Next day, eject, reload, and read the whole cartridge back against the checksum lists. This reads tape only, so it can run in working hours.                                                               |
| **5**    | Enter barcode, batch, date and read-back date in the tape shelf register. Carry on the existing numbers: MR0142AL8 for copy 1, MR0142BL8 for copy 2, D for a delivery tape.                                |
| **6**    | Copy 2 goes out with the Friday pickup. Keep the receipt with the batch record.                                                                                                                            |
| **7**    | When the client's review ends, set "keep until" to that date plus 5 years, rounded up to the month end.                                                                                                    |

**Once a year** read back one off-site cartridge per client in full. **No drive leaves the building** until every cartridge still in term that it reads can be read by another drive we own.

#### 8. Delivery

|                          | **Headwaters**                                       | **Coteau**                                            | **Arrowhead**                                                                |
|--------------------------|------------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------------------------|
| **Medium**               | Their USB drive, exFAT, one folder per instalment    | One LTO-8 set per delivery                            | LTO-7 set                                                                    |
| **What goes**            | WAV masters. MP3 access copies in a separate folder. | Master, access copy and QC record per tape; inventory | MKV and sound WAV per reel, in a folder carrying the item ID; DPX frame MD5s |
| **Checksums**            | SHA-256 text file                                    | MD5 per file, frame MD5 per master                    | MD5 per file, manifest per reel with the true ID                             |
| **Access copy**          | MP3, 192 kb/s                                        | H.264 MP4                                             | None                                                                         |
| **Receiving**            | 5 days' notice for originals                         | Andrew Nguyen                                         | Tuesday to Friday, 10 to 4. Call ahead. One shipment a week at most.         |
| **Review, from receipt** | 45 days                                              | 30 days                                               | 60 days                                                                      |
| **Last delivery due**    | February 26, 2027                                    | April 30, 2027                                        | March 31, 2027                                                               |

Before it leaves, read the delivery copy back against the checksum list. **Get a dated receipt.** The review clock starts the day they receive it, and Kenneth enters that date in the workbook. MP3 and MP4 settings are our choice; the agreements do not name any.

#### 9. When we may delete

A batch leaves the NAS when every box on its release form (Appendix D) is ticked:

- The review period has ended, or the client has accepted in writing. Day one is the day after receipt; the day after the last day is the first day we may delete.

- Kenneth has checked for a written rejection and there is none open.

- Both vault copies have been read back in full, and the dates are in the shelf register.

- Copy 2 has been collected, and we have the receipt.

- Kenneth and the tape operator have both signed.

Systems then removes the batch dataset, checks that the percentage dropped, and signs. **All within 3 working days of the review ending.** The plan depends on it: if every batch came off a week late, the NAS would pass 80% in November.

**If a client rejects something,** call Systems the same day. For Coteau and Arrowhead the whole batch stays on the NAS until they accept it. For Headwaters only the items being redone stay, and their 45 days start again.

Station copies go after the NAS compare (section 3). Vault tapes go only after their "keep until" date and a yes from Carol.

#### 10. FY27 dates

These replace draft 3. Six film batches moved. Every Headwaters and Coteau date, and both 35mm batches, are as Kenneth had them. What is in each batch has not changed.

| **Batch** | **Client** | **Capture**      | **Delivered** | **Review ends** | **Off the NAS by** | **TB** | **Draft 3 capture**      |
|-----------|------------|------------------|---------------|-----------------|--------------------|--------|--------------------------|
| **A1**    | Headwaters | Aug 3 to Aug 28  | Sep 4, 2026   | Oct 19, 2026    | Oct 22, 2026       | 0.3    | same                     |
| **F4**    | Arrowhead  | Aug 3 to Aug 14  | Aug 21, 2026  | Oct 20, 2026    | Oct 23, 2026       | 7.5    | **was Oct 5 to Oct 16**  |
| **V1**    | Coteau     | Aug 10 to Aug 28 | Sep 4, 2026   | Oct 4, 2026     | Oct 7, 2026        | 4.4    | same                     |
| **F7**    | Arrowhead  | Aug 17 to Sep 4  | Sep 11, 2026  | Nov 10, 2026    | Nov 16, 2026       | 11.8   | **was Nov 16 to Dec 4**  |
| **A2**    | Headwaters | Aug 31 to Sep 25 | Oct 2, 2026   | Nov 16, 2026    | Nov 19, 2026       | 0.4    | same                     |
| **V2**    | Coteau     | Aug 31 to Sep 25 | Oct 2, 2026   | Nov 1, 2026     | Nov 4, 2026        | 4.6    | same                     |
| **A3**    | Headwaters | Sep 28 to Oct 23 | Oct 30, 2026  | Dec 14, 2026    | Dec 17, 2026       | 0.2    | same                     |
| **V3**    | Coteau     | Sep 28 to Oct 16 | Oct 23, 2026  | Nov 22, 2026    | Nov 25, 2026       | 3.8    | same                     |
| **F5**    | Arrowhead  | Oct 19 to Oct 30 | Nov 6, 2026   | Jan 5, 2027     | Jan 8, 2027        | 7.4    | same                     |
| **V4**    | Coteau     | Oct 19 to Nov 13 | Nov 20, 2026  | Dec 20, 2026    | Dec 23, 2026       | 5.3    | same                     |
| **A4**    | Headwaters | Oct 26 to Nov 20 | Nov 27, 2026  | Jan 11, 2027    | Jan 14, 2027       | 0.3    | same                     |
| **F6**    | Arrowhead  | Nov 2 to Nov 13  | Nov 20, 2026  | Jan 19, 2027    | Jan 22, 2027       | 6.9    | same                     |
| **V5**    | Coteau     | Nov 16 to Dec 11 | Dec 18, 2026  | Jan 17, 2027    | Jan 21, 2027       | 3.5    | same                     |
| **F1**    | Arrowhead  | Nov 18 to Dec 11 | Dec 18, 2026  | Feb 16, 2027    | Feb 19, 2027       | 11.2   | **was Aug 3 to Aug 21**  |
| **A5**    | Headwaters | Jan 4 to Jan 29  | Feb 5, 2027   | Mar 22, 2027    | Mar 25, 2027       | 0.3    | same                     |
| **V6**    | Coteau     | Jan 4 to Jan 29  | Feb 5, 2027   | Mar 7, 2027     | Mar 10, 2027       | 5.9    | same                     |
| **F2**    | Arrowhead  | Jan 11 to Jan 29 | Feb 5, 2027   | Apr 6, 2027     | Apr 9, 2027        | 10.5   | **was Aug 24 to Sep 11** |
| **V7**    | Coteau     | Feb 1 to Feb 26  | Mar 5, 2027   | Apr 4, 2027     | Apr 7, 2027        | 2.8    | same                     |
| **F3**    | Arrowhead  | Feb 15 to Mar 5  | Mar 12, 2027  | May 11, 2027    | May 14, 2027       | 12.1   | **was Sep 14 to Oct 2**  |
| **V8**    | Coteau     | Mar 1 to Mar 26  | Apr 2, 2027   | May 2, 2027     | May 5, 2027        | 3.2    | same                     |
| **F8**    | Arrowhead  | Mar 8 to Mar 12  | Mar 19, 2027  | May 18, 2027    | May 21, 2027       | 4.3    | **was Dec 7 to Dec 11**  |

- **Why film moves:** Arrowhead keeps 60 days to review and wants every file on disk until then. The NAS has room for little more than half the film at once, with nothing else on it.

- **The scanner stands idle September 8 to October 16 and February 1 to 12.** Use the time to inspect, clean and splice every remaining reel.

- **F1 starts Wednesday, November 18** to leave two days to take the 35mm gate off and set up. It needs 13 scanning days and has 16. Aim to finish by December 8.

- **A4 is delivered the day after Thanksgiving.** Check that the Center is open; November 25 or 30 also works.

- Scanner days assume we are shut on federal holidays and November 27.

- To change a date, change it in the workbook first. If it stays under 80% and the Check column says OK, Kenneth can make the change and tell Systems.

#### 11. When something is not ready or goes wrong

##### No written yes from a client

[TABLE]

##### Other trouble

| **If**                                                    | **Then**                                                                                                                         |
|-----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **A station's local disk is nearly full**                 | Finish the copies and compares. Do not capture to M:.                                                                            |
| **The NAS is down**                                       | Keep capturing to local disk. V1 and V2 hold more than one full day of SD; FS1 holds one day.                                    |
| **Drive 1 fails**                                         | Call Systems the same day. Vault and Coteau tapes move to Drive 2. Arrowhead deliveries stop: nothing else here can write LTO-7. |
| **An acetate reel reads 2.0 or higher on an A-D strip**   | Isolate it. Kenneth reports it to Arrowhead within two business days.                                                            |
| **A Coteau tape is at risk unless you act now**           | Act, then tell Coteau within one business day.                                                                                   |
| **You need to do something this document does not allow** | Ask Systems. The yes is in writing and goes in the batch record.                                                                 |

#### 12. How to tell it was followed

Each batch has one record folder, house\records\V1 and so on. It stays after the masters are released. It holds the item log, checksum lists, client approvals, delivery receipt, pickup receipt and release form. The item log has one line per item: operator, station, date, time the checksum was made, time the NAS copy matched, machine check, who watched it, and the three barcodes. The workbook has a blank one to copy (Item log).

**A 15-minute check.** Pick a batch and any five items. Every answer should be yes.

|        | **Look at**                | **Question**                                                      |
|--------|----------------------------|-------------------------------------------------------------------|
| **1**  | Item log and checksum list | Was the checksum made before the file reached the NAS?            |
| **2**  | Item log                   | Is there a later time when the NAS copy matched?                  |
| **3**  | Item log                   | Did someone other than the operator watch the tail?               |
| **4**  | The file itself            | Does it match its row in section 2, and does it play to the end?  |
| **5**  | Starred formats            | Is the client's written approval dated before the first capture?  |
| **6**  | Folder names               | Do they match the Items sheet exactly?                            |
| **7**  | Shelf register             | Were both vault copies read back before the delivery date?        |
| **8**  | Shelf register             | One batch per cartridge, LTO-8 in the vault, LTO-7 for Arrowhead? |
| **9**  | Monday NAS sheet           | Every week filled in, none at 80% or over?                        |
| **10** | Release form               | Signed twice, after the review ended, and within 3 working days?  |

#### 13. Before August 3

| **Done by** | **Job**                                                                                                                                                                                                                         | **Who**       |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| **Jun 30**  | Send the three client requests. Place the tape order.                                                                                                                                                                           | Carol, Peter  |
| **Jul 10**  | Move the HDV deck to V1. Capture one DVCAM, one DVCPRO and one HDV tape over FireWire. All of May's tests used SDI, so this is new here. Send Coteau the results.                                                               | Arjun         |
| **Jul 10**  | Show how optical and mag tracks get captured. The equipment list shows no sound reader on the scanner, and 174 reels have sound.                                                                                                | Evelyn        |
| **Jul 17**  | Point the capture software on all seven stations at the local disk. M: is for copies only.                                                                                                                                      | Arjun, Carl   |
| **Jul 17**  | Replace A2's single 96/24 template with three: 48, 44.1 and 32 kHz.                                                                                                                                                             | Carl          |
| **Jul 17**  | Play one captioned tape through the TBC and confirm line 21 is in the file.                                                                                                                                                     | Arjun         |
| **Jul 17**  | NAS: switch off the 6:30 pm checksum script. Set alerts at 75% and 78%. Set a 40.5T quota on masters, so it stops short of 80%. Make a test dataset, check that FS1 and TP1 can see it, release it, and watch the space return. | Systems       |
| **Jul 24**  | Power up the two PAL decks. The first PAL tapes are in V1.                                                                                                                                                                      | Arjun         |
| **Jul 24**  | Take one reel and one tape from start to finish, including tape and read-back. Time the tape job: the plan counts on 250 MB/s.                                                                                                  | Evelyn, Arjun |
| **Jul 24**  | Mail Arrowhead a test LTO-7 and Coteau a test LTO-8. Ask them to read them.                                                                                                                                                     | Arjun         |
| **Jul 31**  | Put the commands for each station on a desktop shortcut, with a printed card.                                                                                                                                                   | Systems       |
| **Jul 31**  | Sign version 1.0.                                                                                                                                                                                                               | Carol         |

#### Appendix A. Bench notes: what to do

| **Note in the register**                    | **Count**   | **Do this**                                                                                                                                                                                        |
|---------------------------------------------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **sticky - bake first**                     | 70          | Bake, rest a day, capture within two weeks. Log the bake.                                                                                                                                          |
| **CC on line 21**                           | 48          | Check the captions show in the file. Check every other NTSC analog tape too; the note may be missing.                                                                                              |
| **TC breaks / drop-frame TC**               | 78 / 40     | Keep the tape's timecode and drop-frame flag. Write the \_tc.csv list for breaks.                                                                                                                  |
| **edge damage at head**                     | 53          | Expect a rough start. Do not stop for it. Note where it clears.                                                                                                                                    |
| **splices dry / leader missing**            | 44 / 22     | Re-splice, add leader, before playing.                                                                                                                                                             |

… (the rest is in the original file)

## 2\_FY27\_storage\_and\_schedule\_workbook.xlsx

[Open the file](output/2_FY27_storage_and_schedule_workbook.xlsx) · Excel workbook, 380 KB

**Sheet: Summary**

| FY27 storage and schedule workbook |   |   |   |   |   |
|---|---|---|---|---|---|
| The numbers behind the Millrace Capture and Storage Standard 1.0. Prepared June 26, 2026, from the June 11 register and the May tests. |   |   |   |   |   |
| Does it fit? |   | What each client comes to |   |   |   |
| Fullest the NAS gets | 0.7703 | Client | Items | TB, house standard | TB, contracts as written |
| In the week of | 2027-03-08 | Headwaters | 1081 | 1.4828 | 1.9384 |
| Ceiling | 0.8 | Coteau | 803 | 33.3789 | 43.805 |
| Room to spare that week, TB | 2.2928 | Arrowhead | 373 | 71.638 | 114.619 |
| Weeks over the ceiling | 0 | Total | 2257 | 106.5 | 160.363 |
| Schedule problems | 0 |   |   |   |   |
| Last review ends | 2027-05-18 |   |   |   |   |
| NAS back to its starting level | 2027-05-21 |   |   |   |   |
| To try a change |   |   |   |   |   |
| 1. Go to Schedule and type over a yellow date. Watch the Check column there. |   |   |   |   |   |
| 2. Come back here: the top box and the chart show what it does to the NAS. "NAS by week" shows which batches are in the way. |   |   |   |   |   |
| 3. If a client turns us down, flip the switch on Inputs (Coteau, Headwaters) or set Film kept as to DPX on Schedule (Arrowhead). |   |   |   |   |   |
| 4. Approvals shows the new last day to ask each client. Tape shows the cartridges. |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are yours to change. Everything else in the workbook follows from them, the Schedule dates and the Items list. |   |   |   |   |   |   |   |
| Switches | Value |   |   |   |   | What it does |   |
| DV and HDV tapes (Coteau) | Native |   |   |   |   | Native = the tape's own stream over FireWire (needs Coteau's written OK). SDI = decoded over SDI to FFV1, as Schedule A reads. |   |
| DAT, CD-R, MiniDisc (Headwaters) | Native |   |   |   |   | Native = the carrier's own rate (needs Headwaters' written OK). 96/24 = as section 3.1 reads. |   |
| Working days allowed for release after review ends | 3 |   |   |   |   | Standard section 9: a batch comes off the NAS within 3 working days of its review period ending. |   |
| Extra days snapshots hold deleted space | 0 |   |   |   |   | 0 when each batch has its own dataset and is released with its snapshots. 30 = the way millnas1 is set today. |   |
| Days from last capture to delivery | 7 |   |   |   |   | Kenneth's one week. Friday to Friday. |   |
| NAS (millnas1), decimal TB | Value |   |   |   |   | Source |   |
| Bytes used, June 10, 2026 | 21880281392742 |   |   |   |   | millnas1 config dump, zfs list -Hp |   |
| Bytes available, June 10, 2026 | 55305434877132 |   |   |   |   | same |   |
| Pool size, TB | 77.1857 |   |   |   |   | The "70.2T" on the NAS screen is binary; 70.2 TiB = 77.2 TB. Files, tapes and this workbook are in decimal TB. |   |
| What is on there now and stays, TB | 21.8803 |   |   |   |   | House library, images, calibration scans |   |
| Ceiling, share of pool | 0.8 |   |   |   |   | Vendor support, ticket 88213, and the fio test: total throughput drops by two thirds or more between 78% and 87% full |   |
| Room for client jobs under the ceiling, TB | 39.8683 |   |   |   |   |   |   |
| Call Systems at, share of pool | 0.75 |   |   |   |   | Standard section 6 |   |
| Clients | Headwaters | Coteau | Arrowhead |   |   | Source |   |
| Review period, calendar days from delivery | 45 | 30 | 60 |   |   | Headwaters 5.1, Coteau 3.1, Arrowhead Art. 6. Fixed, per Carol. |   |
| Last delivery due | 2027-02-26 | 2027-04-30 | 2027-03-31 |   |   | Headwaters 2.1, Coteau 1.2, Arrowhead Art. 2 |   |
| Business days' notice for a change request | 10 | 15 | 20 |   |   | Headwaters 7.1, Coteau 6.1, Arrowhead Art. 9 |   |
| Scanner | Value |   |   |   |   | Source |   |
| Small gauge, feet per working day | 2400 |   |   |   |   | Draft 3: 12,000 ft a week |   |
| 35mm, feet per working day | 1700 |   |   |   |   | Draft 3: 8,500 ft a week |   |
| 35mm gate on from | 2026-10-19 |   |   |   |   | Rental, paid, non-refundable |   |
| 35mm gate on until | 2026-11-13 |   |   |   |   |   |   |
| Evelyn out from | 2026-12-14 |   |   |   |   | Nobody else is signed off on the scanner |   |
| Evelyn out until | 2027-01-08 |   |   |   |   |   |   |
| Tape | LTO-7 | LTO-8 | LTO-9 |   |   | Source |   |
| Native capacity, TB | 6 | 12 | 18 |   |   | Printed "compressed" figures do not apply: our files are already compressed or will not compress |   |
| We fill to, TB | 5.5 | 11 | 16.5 |   |   | Leaves room for LTFS overhead and whole reels |   |
| Price each | 56 | 61 | 92 |   |   | Twin Ports Q-26-3318, good through June 30, 2026 |   |
| Blank on the shelf | 0 | 3 | 1 |   |   | Equipment list, June 8 |   |
| To order | 30 | 60 | 0 |   |   | LTO-7: covers the plan, spares, and Arrowhead saying no. 40 left at the supplier, then gone. |   |
| Tape speed for planning, MB/s | 250 |   |   |   |   | Drives are about 300 MB/s native; the March job ran at 290 when it was running well |   |
| File sizes by format | Seconds per min, or frames per ft | Picture bytes per unit, in use | Picture bytes, house standard | Picture bytes, contract as written | Audio bytes per unit per channel, in use | Basis | Audio, contract as written |
| 3/4" U-matic | 60 | 14500000 | 14500000 | 14500000 | 144000 | FFV1, May tests P001-P005 average 14.4 MB/s, rounded up | 144000 |
| Betacam SP | 60 | 12500000 | 12500000 | 12500000 | 144000 | FFV1, P006-P012 average 12.5. PAL runs slightly smaller; same rate used | 144000 |
| VHS | 60 | 15300000 | 15300000 | 15300000 | 144000 | FFV1, P013 and P015 average 15.2, rounded up | 144000 |
| Digital Betacam | 60 | 10800000 | 10800000 | 10800000 | 144000 | FFV1, P016-P020 average 10.7, rounded up | 144000 |
| HDCAM | 60 | 69700000 | 69700000 | 69700000 | 144000 | FFV1, P031-P036 average 69.6, rounded up | 144000 |
| DVCAM | 60 | 3600000 | 3600000 | 11200000 | 0 | Native DV stream: 120,000 bytes a frame, sound included. SDI column: P021-P024 | 144000 |
| DVCPRO | 60 | 3600000 | 3600000 | 11200000 | 0 | Native DVCPRO25 stream, same size as DV. SDI column: P025, P027 | 144000 |
| HDV | 60 | 3500000 | 3500000 | 68000000 | 0 | Native HDV 1080i stream, about 28 Mb/s. SDI column: P028, P030 | 144000 |
| 16mm film | 40 | 7908065 | 7908065 | 12754944 | 6000 | 12,754,944-byte DPX frame x 0.62 (tests 0.58 to 0.65, average 0.61) | 6000 |
| Super 8 film | 72 | 8928461 | 8928461 | 12754944 | 6000 | Same frame x 0.70 (tests 0.67 to 0.73, average 0.70) | 6000 |
| 35mm film | 16 | 29067264 | 29067264 | 50995200 | 6000 | 50,995,200-byte DPX frame x 0.57 (tests 0.56 to 0.59, average 0.57) | 6000 |
| Analog audio | 60 | 0 | 0 | 0 | 288000 | 96 kHz / 24-bit, per channel | 288000 |
| Lacquer disc | 60 | 0 | 0 | 0 | 288000 | 96 kHz / 24-bit, stereo pickup so always 2 channels | 288000 |
| DAT 48k/16 | 60 | 0 | 0 | 0 | 96000 | 48 kHz / 16-bit | 288000 |
| DAT 44.1k/16 | 60 | 0 | 0 | 0 | 88200 | 44.1 kHz / 16-bit | 288000 |
| DAT 32k LP/12nl | 60 | 0 | 0 | 0 | 64000 | 32 kHz; the deck decodes 12-bit nonlinear to 16-bit | 288000 |
| CD-R (audio) | 60 | 0 | 0 | 0 | 88200 | 44.1 kHz / 16-bit extraction | 288000 |
| MiniDisc | 60 | 0 | 0 | 0 | 132300 | Deck output at 44.1 kHz, kept as 24-bit | 288000 |
| Film: the Schedule sheet chooses MKV or DPX batch by batch. |   |   |   |   |   |   |   |
| Days off | Federal holiday | We are shut |   |   |   | Note |   |
| Juneteenth | 2026-06-19 | 2026-06-19 |   |   |   | Column B counts for notice periods. Column C counts for capture days. I assumed we are shut on every federal holiday; if you work Columbus or Veterans Day, clear it in column C and you gain a day. |   |
| Independence Day (observed) | 2026-07-03 | 2026-07-03 |   |   |   |   |   |
| Labor Day | 2026-09-07 | 2026-09-07 |   |   |   |   |   |
| Columbus Day | 2026-10-12 | 2026-10-12 |   |   |   |   |   |
| Veterans Day | 2026-11-11 | 2026-11-11 |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Schedule**

| Schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a yellow date and the NAS, tape and approval sheets follow. Film is listed in the order it runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Client | Contents | Items | Film, feet | Film kept as | Capture starts | Capture ends | Delivered | Review days | Review ends | Off the NAS by | TB on the NAS | Working days | Scanner days needed | Check |
| A1 | Headwaters | 139 1/4" open reel, 69 Compact cassette, 35 Lacquer disc | 243 |   |   | 2026-08-03 | 2026-08-28 | 2026-09-04 | 45 | 2026-10-19 | 2026-10-22 | 0.3238 | 20 |   | OK |
| A2 | Headwaters | 126 1/4" open reel, 114 Compact cassette | 240 |   |   | 2026-08-31 | 2026-09-25 | 2026-10-02 | 45 | 2026-11-16 | 2026-11-19 | 0.3811 | 19 |   | OK |
| A3 | Headwaters | 96 DAT, 50 1/4" open reel, 33 Lacquer disc | 179 |   |   | 2026-09-28 | 2026-10-23 | 2026-10-30 | 45 | 2026-12-14 | 2026-12-17 | 0.1723 | 19 |   | OK |
| A4 | Headwaters | 110 Compact cassette, 46 CD-R (audio), 22 MiniDisc | 178 |   |   | 2026-10-26 | 2026-11-20 | 2026-11-27 | 45 | 2027-01-11 | 2027-01-14 | 0.2726 | 19 |   | OK |
| A5 | Headwaters | 100 1/4" open reel, 79 Compact cassette, 62 DAT | 241 |   |   | 2027-01-04 | 2027-01-29 | 2027-02-05 | 45 | 2027-03-22 | 2027-03-25 | 0.333 | 19 |   | OK |
| V1 | Coteau | 90 3/4" U-matic, 34 Betacam SP | 124 |   |   | 2026-08-10 | 2026-08-28 | 2026-09-04 | 30 | 2026-10-04 | 2026-10-07 | 4.3532 | 15 |   | OK |
| V2 | Coteau | 41 DVCAM, 30 DVCPRO, 29 3/4" U-matic, 29 VHS | 129 |   |   | 2026-08-31 | 2026-09-25 | 2026-10-02 | 30 | 2026-11-01 | 2026-11-04 | 4.5777 | 19 |   | OK |
| V3 | Coteau | 63 3/4" U-matic, 43 Betacam SP | 106 |   |   | 2026-09-28 | 2026-10-16 | 2026-10-23 | 30 | 2026-11-22 | 2026-11-25 | 3.8241 | 14 |   | OK |
| V4 | Coteau | 45 Digital Betacam, 17 HDCAM | 62 |   |   | 2026-10-19 | 2026-11-13 | 2026-11-20 | 30 | 2026-12-20 | 2026-12-23 | 5.2553 | 19 |   | OK |
| V5 | Coteau | 57 Betacam SP, 32 3/4" U-matic | 89 |   |   | 2026-11-16 | 2026-12-11 | 2026-12-18 | 30 | 2027-01-17 | 2027-01-21 | 3.4749 | 18 |   | OK |
| V6 | Coteau | 40 DVCAM, 29 Digital Betacam, 20 HDCAM | 89 |   |   | 2027-01-04 | 2027-01-29 | 2027-02-05 | 30 | 2027-03-07 | 2027-03-10 | 5.8742 | 19 |   | OK |
| V7 | Coteau | 51 Betacam SP, 28 DVCPRO, 21 HDV | 100 |   |   | 2027-02-01 | 2027-02-26 | 2027-03-05 | 30 | 2027-04-04 | 2027-04-07 | 2.8197 | 19 |   | OK |
| V8 | Coteau | 53 Betacam SP, 31 DVCAM, 20 Digital Betacam | 104 |   |   | 2027-03-01 | 2027-03-26 | 2027-04-02 | 30 | 2027-05-02 | 2027-05-05 | 3.1998 | 20 |   | OK |
| F4 | Arrowhead | 27 16mm film, 15 Super 8 film | 42 | 20046 | MKV | 2026-08-03 | 2026-08-14 | 2026-08-21 | 60 | 2026-10-20 | 2026-10-23 | 7.4928 | 10 | 9 | OK |
| F7 | Arrowhead | 42 16mm film, 25 Super 8 film | 67 | 32528 | MKV | 2026-08-17 | 2026-09-04 | 2026-09-11 | 60 | 2026-11-10 | 2026-11-16 | 11.7548 | 15 | 14 | OK |
| F5 | Arrowhead | 18 35mm film | 18 | 15908 | MKV | 2026-10-19 | 2026-10-30 | 2026-11-06 | 60 | 2027-01-05 | 2027-01-08 | 7.3994 | 10 | 10 | OK |
| F6 | Arrowhead | 18 35mm film | 18 | 14808 | MKV | 2026-11-02 | 2026-11-13 | 2026-11-20 | 60 | 2027-01-19 | 2027-01-22 | 6.888 | 9 | 9 | OK |
| F1 | Arrowhead | 44 16mm film, 24 Super 8 film | 68 | 30491 | MKV | 2026-11-18 | 2026-12-11 | 2026-12-18 | 60 | 2027-02-16 | 2027-02-19 | 11.1544 | 16 | 13 | OK |
| F2 | Arrowhead | 43 16mm film, 22 Super 8 film | 65 | 29333 | MKV | 2027-01-11 | 2027-01-29 | 2027-02-05 | 60 | 2027-04-06 | 2027-04-09 | 10.5495 | 14 | 13 | OK |
| F3 | Arrowhead | 41 16mm film, 30 Super 8 film | 71 | 31934 | MKV | 2027-02-15 | 2027-03-05 | 2027-03-12 | 60 | 2027-05-11 | 2027-05-14 | 12.1162 | 14 | 14 | OK |
| F8 | Arrowhead | 14 16mm film, 10 Super 8 film | 24 | 11355 | MKV | 2027-03-08 | 2027-03-12 | 2027-03-19 | 60 | 2027-05-18 | 2027-05-21 | 4.283 | 5 | 5 | OK |
|   |   | Total | 2257 | 186403 |   |   |   |   |   |   |   | 106.5 |   |   |   |
| Batch contents are exactly Kenneth's; only dates moved. Coteau, Headwaters and the two 35mm batches keep their draft 3 dates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered follows capture end by a week. Type over it if a delivery goes another day; the client's clock starts the day they receive it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A4: the QC week is Thanksgiving week and delivery lands on Fri Nov 27. Check the Center is open; Wed Nov 25 or Mon Nov 30 also works for the NAS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F1 needs 13 scanner days and has 16 before Evelyn leaves. Aim to finish scanning by Tue Dec 8 so any rescan happens while she is still here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: NAS by week**

| NAS by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TB on millnas1 at the fullest point of each week: everything captured by Friday, plus every batch not yet released on Monday. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Client jobs, TB | Everything on the NAS, TB | Percent full | Room left under the ceiling, TB | Status | A1 | A2 | A3 | A4 | A5 | V1 | V2 | V3 | V4 | V5 |
| 2026-08-03 | 3.8274 | 25.7076 | 0.3331 | 36.0409 | ok | 0.081 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-08-10 | 9.1058 | 30.9861 | 0.4014 | 30.7625 | ok | 0.1619 | 0 | 0 | 0 | 0 | 1.4511 | 0 | 0 | 0 | 0 |
| 2026-08-17 | 14.556 | 36.4363 | 0.4721 | 25.3122 | ok | 0.2429 | 0 | 0 | 0 | 0 | 2.9021 | 0 | 0 | 0 | 0 |
| 2026-08-24 | 20.0063 | 41.8866 | 0.5427 | 19.862 | ok | 0.3238 | 0 | 0 | 0 | 0 | 4.3532 | 0 | 0 | 0 | 0 |
| 2026-08-31 | 25.2295 | 47.1098 | 0.6103 | 14.6388 | ok | 0.3238 | 0.1003 | 0 | 0 | 0 | 4.3532 | 1.2047 | 0 | 0 | 0 |
| 2026-09-07 | 26.2735 | 48.1538 | 0.6239 | 13.5948 | ok | 0.3238 | 0.1805 | 0 | 0 | 0 | 4.3532 | 2.1684 | 0 | 0 | 0 |
| 2026-09-14 | 27.5784 | 49.4587 | 0.6408 | 12.2899 | ok | 0.3238 | 0.2808 | 0 | 0 | 0 | 4.3532 | 3.3731 | 0 | 0 | 0 |
| 2026-09-21 | 28.8834 | 50.7636 | 0.6577 | 10.9849 | ok | 0.3238 | 0.3811 | 0 | 0 | 0 | 4.3532 | 4.5777 | 0 | 0 | 0 |
| 2026-09-28 | 30.2945 | 52.1747 | 0.676 | 9.5738 | ok | 0.3238 | 0.3811 | 0.0453 | 0 | 0 | 4.3532 | 4.5777 | 1.3658 | 0 | 0 |
| 2026-10-05 | 31.7055 | 53.5858 | 0.6942 | 8.1627 | ok | 0.3238 | 0.3811 | 0.0907 | 0 | 0 | 4.3532 | 4.5777 | 2.7315 | 0 | 0 |
| 2026-10-12 | 28.4813 | 50.3615 | 0.6525 | 11.387 | ok | 0.3238 | 0.3811 | 0.1269 | 0 | 0 | 0 | 4.5777 | 3.8241 | 0 | 0 |
| 2026-10-19 | 33.6093 | 55.4895 | 0.7189 | 6.259 | ok | 0.3238 | 0.3811 | 0.1723 | 0 | 0 | 0 | 4.5777 | 3.8241 | 1.383 | 0 |
| 2026-10-26 | 30.9471 | 52.8273 | 0.6844 | 8.9212 | ok | 0 | 0.3811 | 0.1723 | 0.0717 | 0 | 0 | 4.5777 | 3.8241 | 2.766 | 0 |
| 2026-11-02 | 36.2284 | 58.1087 | 0.7528 | 3.6399 | watch | 0 | 0.3811 | 0.1723 | 0.1435 | 0 | 0 | 4.5777 | 3.8241 | 4.149 | 0 |
| 2026-11-09 | 35.8758 | 57.7561 | 0.7483 | 3.9925 | ok | 0 | 0.3811 | 0.1723 | 0.2009 | 0 | 0 | 0 | 3.8241 | 5.2553 | 0 |
| 2026-11-16 | 27.2495 | 49.1297 | 0.6365 | 12.6188 | ok | 0 | 0.3811 | 0.1723 | 0.2726 | 0 | 0 | 0 | 3.8241 | 5.2553 | 0.9652 |
| 2026-11-23 | 29.539 | 51.4193 | 0.6662 | 10.3293 | ok | 0 | 0 | 0.1723 | 0.2726 | 0 | 0 | 0 | 3.8241 | 5.2553 | 1.5444 |
| 2026-11-30 | 30.1659 | 52.0462 | 0.6743 | 9.7024 | ok | 0 | 0 | 0.1723 | 0.2726 | 0 | 0 | 0 | 0 | 5.2553 | 2.5096 |
| 2026-12-07 | 34.6169 | 56.4972 | 0.732 | 5.2514 | ok | 0 | 0 | 0.1723 | 0.2726 | 0 | 0 | 0 | 0 | 5.2553 | 3.4749 |
| 2026-12-14 | 34.6169 | 56.4972 | 0.732 | 5.2514 | ok | 0 | 0 | 0.1723 | 0.2726 | 0 | 0 | 0 | 0 | 5.2553 | 3.4749 |
| 2026-12-21 | 34.4446 | 56.3249 | 0.7297 | 5.4237 | ok | 0 | 0 | 0 | 0.2726 | 0 | 0 | 0 | 0 | 5.2553 | 3.4749 |
| 2026-12-28 | 29.1893 | 51.0695 | 0.6616 | 10.679 | ok | 0 | 0 | 0 | 0.2726 | 0 | 0 | 0 | 0 | 0 | 3.4749 |
| 2027-01-04 | 30.8227 | 52.703 | 0.6828 | 9.0456 | ok | 0 | 0 | 0 | 0.2726 | 0.0876 | 0 | 0 | 0 | 0 | 3.4749 |
| 2027-01-11 | 28.8245 | 50.7048 | 0.6569 | 11.0438 | ok | 0 | 0 | 0 | 0.2726 | 0.1753 | 0 | 0 | 0 | 0 | 3.4749 |
| 2027-01-18 | 32.8728 | 54.7531 | 0.7094 | 6.9955 | ok | 0 | 0 | 0 | 0 | 0.2454 | 0 | 0 | 0 | 0 | 3.4749 |
| 2027-01-25 | 27.9111 | 49.7914 | 0.6451 | 11.9572 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-02-01 | 28.6531 | 50.5334 | 0.6547 | 11.2152 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-02-08 | 29.3952 | 51.2754 | 0.6643 | 10.4731 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-02-15 | 33.4506 | 55.3308 | 0.7169 | 6.4177 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-02-22 | 27.3654 | 49.2457 | 0.638 | 12.5029 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-03-01 | 32.4926 | 54.3728 | 0.7044 | 7.3757 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-03-08 | 37.5755 | 59.4557 | 0.7703 | 2.2928 | watch | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-03-15 | 32.5012 | 54.3815 | 0.7046 | 7.3671 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-03-22 | 33.3011 | 55.1814 | 0.7149 | 6.5672 | ok | 0 | 0 | 0 | 0 | 0.333 | 0 | 0 | 0 | 0 | 0 |
| 2027-03-29 | 32.9681 | 54.8484 | 0.7106 | 6.9002 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-04-05 | 32.9681 | 54.8484 | 0.7106 | 6.9002 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-04-12 | 19.5989 | 41.4792 | 0.5374 | 20.2694 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-04-19 | 19.5989 | 41.4792 | 0.5374 | 20.2694 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-04-26 | 19.5989 | 41.4792 | 0.5374 | 20.2694 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-05-03 | 19.5989 | 41.4792 | 0.5374 | 20.2694 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-05-10 | 16.3991 | 38.2794 | 0.4959 | 23.4692 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-05-17 | 4.283 | 26.1632 | 0.339 | 35.5853 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-05-24 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-05-31 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-06-07 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-06-14 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-06-21 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-06-28 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-07-05 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-07-12 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-07-19 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-07-26 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-08-02 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-08-09 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-08-16 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-08-23 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027-08-30 | 0 | 21.8803 | 0.2835 | 39.8683 | ok | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (4 more rows and more columns in the original file)

**Sheet: What if**

| What if |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The same weeks under other choices. Plan columns follow the Schedule sheet; draft 3 columns use Kenneth's dates of June 9. |   |   |   |   |   |   |
| Case | Peak, client jobs TB | Peak, percent full | Fullest week | Weeks over the ceiling | Fits? |   |
| Case 1. This plan, as the workbook is set now | 37.5755 | 0.7703 | 2027-03-08 | 0 | yes |   |
| Case 2. Draft 3 dates, contracts taken as written, snapshots as they are today | 119.403 | 1.8304 | 2026-11-23 | 27 | NO |   |
| Case 3. Draft 3 dates, house file types, prompt release | 60.5052 | 1.0674 | 2026-10-26 | 13 | NO |   |
| Case 4. This plan, but snapshots left at 30 days | 51.3986 | 0.9494 | 2026-11-16 | 17 | NO |   |
| Case 5. This plan, Arrowhead says no (DPX) | 53.3239 | 0.9743 | 2026-11-09 | 25 | NO |   |
| Case 6. This plan, Coteau says no (DV and HDV over SDI), no reorder | 45.303 | 0.8704 | 2027-03-08 | 3 | NO |   |
| Over 100% means the files would not physically fit. Cases 2 to 6 ignore the switches on Inputs, except the review and release days. |   |   |   |   |   |   |
| Tests already run on this plan (June 26) | Peak, client jobs TB | Peak, percent full | Fullest week | Weeks over the ceiling | Fits? |   |
| Every reel compresses as badly as the worst one in May (0.65, 0.73, 0.59) | 38.8 | 0.787 | 2027-03-08 | 0 | yes |   |
| Every batch is released a week late (8 working days) | 40.5 | 0.808 | 2026-11-09 | 1 | NO |   |
| Every batch is released two weeks late (13 working days) | 46.1 | 0.881 | 2026-11-30 | 7 | NO |   |
| Arrowhead answers a week late: F4 Aug 10-21, F7 Aug 24-Sep 11 | 39 | 0.789 | 2026-11-16 | 0 | yes |   |
| Arrowhead answers two weeks late: F8 Aug 17-21, F7 Aug 24-Sep 11, F4 Mar 8-18 | 39 | 0.789 | 2026-11-16 | 0 | yes |   |
| Coteau says no: DV switch to SDI, and V6, V8, V5, V7 run in that order from Nov 16 | 39.3 | 0.792 | 2027-03-08 | 0 | yes |   |
| Coteau says no and Arrowhead answers a week late, together | 40.6 | 0.81 | 2026-10-26 | 2 | NO |   |
| Fixed results, not live. To repeat one, make the change named on Schedule or Inputs and read Case 1 above. |   |   |   |   |   |   |
| Week starting | Case 1 | Case 2 | Case 3 | Case 4 | Case 5 | Case 6 |
| 2026-08-03 | 0.3331 | 0.3599 | 0.3327 | 0.3331 | 0.3601 | 0.3331 |
| 2026-08-10 | 0.4014 | 0.455 | 0.4007 | 0.4014 | 0.4555 | 0.4014 |
| 2026-08-17 | 0.4721 | 0.5502 | 0.4687 | 0.4721 | 0.5549 | 0.4721 |
| 2026-08-24 | 0.5427 | 0.6466 | 0.5374 | 0.5427 | 0.6544 | 0.5427 |
| 2026-08-31 | 0.6103 | 0.7475 | 0.6031 | 0.6103 | 0.7509 | 0.6178 |
| 2026-09-07 | 0.6239 | 0.8283 | 0.6557 | 0.6239 | 0.7644 | 0.6372 |
| 2026-09-14 | 0.6408 | 0.9338 | 0.7249 | 0.6408 | 0.7813 | 0.6615 |
| 2026-09-21 | 0.6577 | 1.0394 | 0.7942 | 0.6577 | 0.7982 | 0.6858 |
| 2026-09-28 | 0.676 | 1.1397 | 0.8648 | 0.676 | 0.8165 | 0.7041 |
| 2026-10-05 | 0.6942 | 1.2427 | 0.937 | 0.6942 | 0.8348 | 0.7224 |
| 2026-10-12 | 0.6525 | 1.3251 | 0.9383 | 0.7089 | 0.793 | 0.6806 |
| 2026-10-19 | 0.7189 | 1.4285 | 1.0048 | 0.7753 | 0.8956 | 0.7471 |
| 2026-10-26 | 0.6844 | 1.5317 | 1.0674 | 0.8421 | 0.8432 | 0.7126 |
| 2026-11-02 | 0.7528 | 1.6379 | 0.9913 | 0.9105 | 0.949 | 0.781 |
| 2026-11-09 | 0.7483 | 1.6664 | 0.9867 | 0.9089 | 0.9743 | 0.7483 |
| 2026-11-16 | 0.6365 | 1.772 | 1.0587 | 0.9494 | 0.7914 | 0.6365 |
| 2026-11-23 | 0.6662 | 1.8304 | 0.9598 | 0.8827 | 0.8363 | 0.6662 |
| 2026-11-30 | 0.6743 | 1.7088 | 0.9813 | 0.9404 | 0.8699 | 0.6743 |
| 2026-12-07 | 0.732 | 1.7201 | 1.0493 | 0.9387 | 0.953 | 0.732 |
| 2026-12-14 | 0.732 | 1.7201 | 0.8923 | 0.9387 | 0.953 | 0.732 |
| 2026-12-21 | 0.7297 | 1.5007 | 0.8901 | 0.7815 | 0.9508 | 0.7297 |
| 2026-12-28 | 0.6616 | 1.4511 | 0.7249 | 0.732 | 0.8827 | 0.6616 |
| 2027-01-04 | 0.6828 | 1.478 | 0.7461 | 0.7531 | 0.9039 | 0.688 |
| 2027-01-11 | 0.6569 | 1.2611 | 0.6714 | 0.8231 | 0.8335 | 0.6674 |
| 2027-01-18 | 0.7094 | 1.2774 | 0.6848 | 0.8769 | 0.9081 | 0.724 |
| 2027-01-25 | 0.6451 | 1.2362 | 0.5717 | 0.8787 | 0.8043 | 0.665 |
| 2027-02-01 | 0.6547 | 1.1139 | 0.5813 | 0.8884 | 0.8139 | 0.6939 |
| 2027-02-08 | 0.6643 | 0.9747 | 0.5909 | 0.8021 | 0.8236 | 0.7228 |
| 2027-02-15 | 0.7169 | 0.993 | 0.4463 | 0.8511 | 0.9009 | 0.7908 |
| 2027-02-22 | 0.638 | 0.8204 | 0.4004 | 0.7825 | 0.7715 | 0.7313 |
| 2027-03-01 | 0.7044 | 0.8342 | 0.4108 | 0.849 | 0.8689 | 0.8012 |
| 2027-03-08 | 0.7703 | 0.8479 | 0.4212 | 0.9148 | 0.9656 | 0.8704 |
| 2027-03-15 | 0.7046 | 0.623 | 0.3554 | 0.9252 | 0.8998 | 0.7882 |
| 2027-03-22 | 0.7149 | 0.5505 | 0.3658 | 0.791 | 0.9102 | 0.802 |
| 2027-03-29 | 0.7106 | 0.5505 | 0.3615 | 0.791 | 0.9059 | 0.7976 |
| 2027-04-05 | 0.7106 | 0.5505 | 0.3615 | 0.791 | 0.9059 | 0.7976 |
| 2027-04-12 | 0.5374 | 0.4545 | 0.3249 | 0.7149 | 0.6549 | 0.551 |
| 2027-04-19 | 0.5374 | 0.4545 | 0.3249 | 0.7149 | 0.6549 | 0.551 |
| 2027-04-26 | 0.5374 | 0.4485 | 0.3249 | 0.7106 | 0.6549 | 0.551 |
| 2027-05-03 | 0.5374 | 0.4485 | 0.3249 | 0.7106 | 0.6549 | 0.551 |

… (20 more rows in the original file)

(1 chart on this sheet)

**Sheet: Batch sizes**

| Batch sizes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TB of masters by batch and format, added up from the Items sheet with the switches as they are set now. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | 1/4" open reel | Compact cassette | Lacquer disc | DAT | CD-R (audio) | MiniDisc | 3/4" U-matic | Betacam SP | VHS | Digital Betacam | HDCAM | DVCAM | DVCPRO | HDV | 16mm film |
| A1 | 0.1693 | 0.1423 | 0.0122 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | 0.1559 | 0.2252 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | 0.06 | 0 | 0.0125 | 0.0998 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | 0 | 0.2159 | 0 | 0 | 0.0323 | 0.0244 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5 | 0.1202 | 0.1531 | 0 | 0.0597 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V1 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8713 | 1.4819 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V2 | 0 | 0 | 0 | 0 | 0 | 0 | 0.919 | 0 | 2.6777 | 0 | 0 | 0.6821 | 0.2989 | 0 | 0 |
| V3 | 0 | 0 | 0 | 0 | 0 | 0 | 1.97 | 1.8541 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.6697 | 3.5856 | 0 | 0 | 0 | 0 |
| V5 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0311 | 2.4438 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0459 | 4.1392 | 0.689 | 0 | 0 | 0 |
| V7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.2375 | 0 | 0 | 0 | 0 | 0.3141 | 0.2682 | 0 |
| V8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.0213 | 0 | 0.7048 | 0 | 0.4737 | 0 | 0 | 0 |
| F4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5.229 |
| F7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8.8787 |
| F5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8.1897 |
| F2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8.0558 |
| F3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8.1563 |
| F8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.9251 |
| Total TB | 0.5054 | 0.7364 | 0.0247 | 0.1595 | 0.0323 | 0.0244 | 6.7913 | 10.0386 | 2.6777 | 3.4204 | 7.7249 | 1.8449 | 0.613 | 0.2682 | 41.4345 |
| Items | 415 | 372 | 68 | 158 | 46 | 22 | 214 | 238 | 29 | 94 | 37 | 112 | 58 | 21 | 211 |

… (more columns in the original file)

**Sheet: Tape**

| Tape |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One closed set of cartridges per batch, never shared between batches or clients. Vault copies on LTO-8; Arrowhead deliveries on LTO-7; Coteau deliveries on LTO-8; Headwaters takes USB drives. |   |   |   |   |   |   |   |   |   |
| Batch | Client | Delivered | TB | Vault copy 1, LTO-8 | Vault copy 2, LTO-8 | Delivery set, LTO-8 | Delivery set, LTO-7 | Hours to write all sets | Hours to read them back |
| A1 | Headwaters | 2026-09-04 | 0.3238 | 1 | 1 |   |   | 0.7196 | 0.7196 |
| A2 | Headwaters | 2026-10-02 | 0.3811 | 1 | 1 |   |   | 0.8468 | 0.8468 |
| A3 | Headwaters | 2026-10-30 | 0.1723 | 1 | 1 |   |   | 0.3829 | 0.3829 |
| A4 | Headwaters | 2026-11-27 | 0.2726 | 1 | 1 |   |   | 0.6058 | 0.6058 |
| A5 | Headwaters | 2027-02-05 | 0.333 | 1 | 1 |   |   | 0.74 | 0.74 |
| V1 | Coteau | 2026-09-04 | 4.3532 | 1 | 1 | 1 |   | 14.5106 | 14.5106 |
| V2 | Coteau | 2026-10-02 | 4.5777 | 1 | 1 | 1 |   | 15.2591 | 15.2591 |
| V3 | Coteau | 2026-10-23 | 3.8241 | 1 | 1 | 1 |   | 12.747 | 12.747 |
| V4 | Coteau | 2026-11-20 | 5.2553 | 1 | 1 | 1 |   | 17.5178 | 17.5178 |
| V5 | Coteau | 2026-12-18 | 3.4749 | 1 | 1 | 1 |   | 11.5829 | 11.5829 |
| V6 | Coteau | 2027-02-05 | 5.8742 | 1 | 1 | 1 |   | 19.5807 | 19.5807 |
| V7 | Coteau | 2027-03-05 | 2.8197 | 1 | 1 | 1 |   | 9.399 | 9.399 |
| V8 | Coteau | 2027-04-02 | 3.1998 | 1 | 1 | 1 |   | 10.6659 | 10.6659 |
| F4 | Arrowhead | 2026-08-21 | 7.4928 | 1 | 1 |   | 2 | 24.9761 | 24.9761 |
| F7 | Arrowhead | 2026-09-11 | 11.7548 | 2 | 2 |   | 3 | 39.1826 | 39.1826 |
| F5 | Arrowhead | 2026-11-06 | 7.3994 | 1 | 1 |   | 2 | 24.6646 | 24.6646 |
| F6 | Arrowhead | 2026-11-20 | 6.888 | 1 | 1 |   | 2 | 22.9599 | 22.9599 |
| F1 | Arrowhead | 2026-12-18 | 11.1544 | 2 | 2 |   | 3 | 37.1813 | 37.1813 |
| F2 | Arrowhead | 2027-02-05 | 10.5495 | 1 | 1 |   | 2 | 35.1651 | 35.1651 |
| F3 | Arrowhead | 2027-03-12 | 12.1162 | 2 | 2 |   | 3 | 40.3873 | 40.3873 |
| F8 | Arrowhead | 2027-03-19 | 4.283 | 1 | 1 |   | 1 | 14.2765 | 14.2765 |
| Total |   |   | 106.5 | 24 | 24 | 8 | 18 | 353.351 | 353.351 |
| Order | LTO-7 | LTO-8 | LTO-9 |   |   |   |   |   |   |
| Needed for the plan | 18 | 56 | 0 |   |   |   |   |   |   |
| Needed if Arrowhead says no (DPX) | 27 | 64 | 0 |   |   |   |   |   |   |
| On the shelf | 0 | 3 | 1 |   |   |   |   |   |   |
| To order | 30 | 60 | 0 |   |   |   |   |   |   |
| Spare after the plan | 12 | 7 | 1 |   |   |   |   |   |   |
| Cost | 1680 | 3660 | 0 |   |   |   |   |   |   |
| Price per native TB | 9.3333 | 5.0833 | 5.1111 |   |   |   |   |   |   |
| Order total | 5340 |   |   |   |   |   |   |   |   |
| Peter's draft: one 20-pack of LTO-9, \$1,780. 20 x 18 TB native is 360 TB, not 900: our files do not compress on tape. Neither client can read LTO-9. |   |   |   |   |   |   |   |   |   |
| Arrowhead's only drive is an LTO-7. It reads LTO-7 cartridges formatted as LTO-7. It cannot read LTO-8, LTO-9, or LTO-7 cartridges formatted as M8. |   |   |   |   |   |   |   |   |   |
| Only Drive 1 (LTO-8) can write LTO-7. Drive 2 (LTO-9) reads and writes LTO-8 and LTO-9 only. LTO-8 is the one generation both our drives handle, so the vault goes on LTO-8. |   |   |   |   |   |   |   |   |   |
| Cartridge counts checked by packing whole reels and tapes onto cartridges; the rounded-up counts hold for every batch. |   |   |   |   |   |   |   |   |   |

**Sheet: Approvals**

| Approvals |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Dates move with the Schedule. "Latest" is the last day the request can reach the client under its own agreement, counted in weekdays less federal holidays. |   |   |   |   |   |   |   |   |   |
| Client | What we ask | First batch affected | Its capture starts | Business days' notice | Latest day to reach them | Send by | Answer needed by | If there is no written yes | Items |
| Arrowhead (Albert Goldberg) | Keep and deliver each reel as one lossless FFV1/MKV wrapped from its DPX scans, with the MD5 of every DPX frame; write the colon in an item ID as an underscore in folder names only. | F4 | 2026-08-03 | 20 | 2026-07-06 | 2026-06-30 | 2026-07-31 | No film is scanned. Standard section 11 has the fallback dates to Friday, August 14. After that Systems has to re-plan. | 373 |
| Coteau (Andrew Nguyen) | DVCAM, DVCPRO and HDV kept as the tape's own digital stream over FireWire, with its own sound, instead of 10-bit 4:2:2 video and 24-bit sound. | V2 | 2026-08-31 | 15 | 2026-08-10 | 2026-06-30 | 2026-08-28 | V2 runs its U-matic and VHS first. Still nothing by Fri Sep 11: capture over SDI to FFV1 and run V6, V8, V5, V7 in that order from Nov 16. | 191 |
| Headwaters (Charlotte Gardner) | DAT, CD-R and MiniDisc kept at the rate on the carrier instead of converted to 96/24. | A3 | 2026-09-28 | 10 | 2026-09-14 | 2026-06-30 | 2026-09-25 | Capture at the carrier's rate anyway, keep that file, and make the 96/24 delivery file from it on the computer. No second pass of the tape. | 226 |
| Silence is not a yes with any of the three. Keep the written approval with the batch record of the first batch it covers. |   |   |   |   |   |   |   |   |   |

**Sheet: Items**

| Items |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every item in the June 11 register, with where it goes and what it becomes. Filter by batch or format. Sizes are per item, in TB. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| \* needs the client's written approval first; see Approvals.  Folder name: MR number, two underscores, then the client's ID with / and : written as \_ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MR No. | Client | Client item ID | Folder name | Batch | Format | Length | Unit | TV std | Sound / channels | Digital mode | Bench note | Size row | Channels | Station | Deck and output |
| M26-10001 | Headwaters | HFC-R-0001 | M26-10001\_\_HFC-R-0001 | A2 | 1/4" open reel | 30 | min |   | mono half-track |   | sticky - bake first | Analog audio | 1 | A1 | Open reel deck |
| M26-10002 | Headwaters | HFC-R-0002 | M26-10002\_\_HFC-R-0002 | A2 | 1/4" open reel | 64 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10003 | Headwaters | HFC-R-0003 | M26-10003\_\_HFC-R-0003 | A2 | 1/4" open reel | 62 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10004 | Headwaters | HFC-R-0004 | M26-10004\_\_HFC-R-0004 | A2 | 1/4" open reel | 95 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10005 | Headwaters | HFC-R-0005 | M26-10005\_\_HFC-R-0005 | A2 | 1/4" open reel | 65 | min |   | mono full-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10006 | Headwaters | HFC-R-0006 | M26-10006\_\_HFC-R-0006 | A2 | 1/4" open reel | 65 | min |   | mono half-track |   | leader missing | Analog audio | 1 | A1 | Open reel deck |
| M26-10007 | Headwaters | HFC-R-0007 | M26-10007\_\_HFC-R-0007 | A3 | 1/4" open reel | 63 | min |   | mono full-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10008 | Headwaters | HFC-R-0008 | M26-10008\_\_HFC-R-0008 | A2 | 1/4" open reel | 64 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10009 | Headwaters | HFC-R-0009 | M26-10009\_\_HFC-R-0009 | A5 | 1/4" open reel | 49 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10010 | Headwaters | HFC-R-0010 | M26-10010\_\_HFC-R-0010 | A5 | 1/4" open reel | 63 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10011 | Headwaters | HFC-R-0011 | M26-10011\_\_HFC-R-0011 | A2 | 1/4" open reel | 63 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10012 | Headwaters | HFC-R-0012 | M26-10012\_\_HFC-R-0012 | A2 | 1/4" open reel | 64 | min |   | mono half-track |   | sticky - bake first | Analog audio | 1 | A1 | Open reel deck |
| M26-10013 | Headwaters | HFC-R-0013 | M26-10013\_\_HFC-R-0013 | A5 | 1/4" open reel | 46 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10014 | Headwaters | HFC-R-0014 | M26-10014\_\_HFC-R-0014 | A3 | 1/4" open reel | 31 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10015 | Headwaters | HFC-R-0015 | M26-10015\_\_HFC-R-0015 | A2 | 1/4" open reel | 30 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10016 | Headwaters | HFC-R-0016 | M26-10016\_\_HFC-R-0016 | A2 | 1/4" open reel | 96 | min |   | mono full-track |   | splices dry | Analog audio | 1 | A1 | Open reel deck |
| M26-10017 | Headwaters | HFC-R-0017 | M26-10017\_\_HFC-R-0017 | A2 | 1/4" open reel | 62 | min |   | mono half-track |   | sticky - bake first | Analog audio | 1 | A1 | Open reel deck |
| M26-10018 | Headwaters | HFC-R-0018 | M26-10018\_\_HFC-R-0018 | A3 | 1/4" open reel | 46 | min |   | mono half-track |   | sticky - bake first | Analog audio | 1 | A1 | Open reel deck |
| M26-10019 | Headwaters | HFC-R-0019 | M26-10019\_\_HFC-R-0019 | A2 | 1/4" open reel | 64 | min |   | stereo |   | leader missing | Analog audio | 2 | A1 | Open reel deck |
| M26-10020 | Headwaters | HFC-R-0020 | M26-10020\_\_HFC-R-0020 | A5 | 1/4" open reel | 63 | min |   | mono full-track |   | splices dry | Analog audio | 1 | A1 | Open reel deck |
| M26-10021 | Headwaters | HFC-R-0021 | M26-10021\_\_HFC-R-0021 | A1 | 1/4" open reel | 64 | min |   | stereo |   | splices dry | Analog audio | 2 | A1 | Open reel deck |
| M26-10022 | Headwaters | HFC-R-0022 | M26-10022\_\_HFC-R-0022 | A2 | 1/4" open reel | 33 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10023 | Headwaters | HFC-R-0023 | M26-10023\_\_HFC-R-0023 | A1 | 1/4" open reel | 64 | min |   | mono half-track |   | leader missing | Analog audio | 1 | A1 | Open reel deck |
| M26-10024 | Headwaters | HFC-R-0024 | M26-10024\_\_HFC-R-0024 | A1 | 1/4" open reel | 47 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10025 | Headwaters | HFC-R-0025 | M26-10025\_\_HFC-R-0025 | A1 | 1/4" open reel | 97 | min |   | mono full-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10026 | Headwaters | HFC-R-0026 | M26-10026\_\_HFC-R-0026 | A1 | 1/4" open reel | 33 | min |   | stereo |   | leader missing | Analog audio | 2 | A1 | Open reel deck |
| M26-10027 | Headwaters | HFC-R-0027 | M26-10027\_\_HFC-R-0027 | A5 | 1/4" open reel | 64 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10028 | Headwaters | HFC-R-0028 | M26-10028\_\_HFC-R-0028 | A1 | 1/4" open reel | 46 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10029 | Headwaters | HFC-R-0029 | M26-10029\_\_HFC-R-0029 | A5 | 1/4" open reel | 48 | min |   | mono full-track |   | vinegar odor, light | Analog audio | 1 | A1 | Open reel deck |
| M26-10030 | Headwaters | HFC-R-0030 | M26-10030\_\_HFC-R-0030 | A5 | 1/4" open reel | 47 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10031 | Headwaters | HFC-R-0031 | M26-10031\_\_HFC-R-0031 | A1 | 1/4" open reel | 63 | min |   | mono full-track |   | leader missing | Analog audio | 1 | A1 | Open reel deck |
| M26-10032 | Headwaters | HFC-R-0032 | M26-10032\_\_HFC-R-0032 | A2 | 1/4" open reel | 62 | min |   | stereo |   | sticky - bake first | Analog audio | 2 | A1 | Open reel deck |
| M26-10033 | Headwaters | HFC-R-0033 | M26-10033\_\_HFC-R-0033 | A1 | 1/4" open reel | 48 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10034 | Headwaters | HFC-R-0034 | M26-10034\_\_HFC-R-0034 | A2 | 1/4" open reel | 31 | min |   | mono half-track |   | splices dry | Analog audio | 1 | A1 | Open reel deck |
| M26-10035 | Headwaters | HFC-R-0035 | M26-10035\_\_HFC-R-0035 | A3 | 1/4" open reel | 97 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10036 | Headwaters | HFC-R-0036 | M26-10036\_\_HFC-R-0036 | A2 | 1/4" open reel | 64 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10037 | Headwaters | HFC-R-0037 | M26-10037\_\_HFC-R-0037 | A5 | 1/4" open reel | 62 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10038 | Headwaters | HFC-R-0038 | M26-10038\_\_HFC-R-0038 | A1 | 1/4" open reel | 30 | min |   | mono half-track |   | sticky - bake first | Analog audio | 1 | A1 | Open reel deck |
| M26-10039 | Headwaters | HFC-R-0039 | M26-10039\_\_HFC-R-0039 | A5 | 1/4" open reel | 48 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10040 | Headwaters | HFC-R-0040 | M26-10040\_\_HFC-R-0040 | A2 | 1/4" open reel | 65 | min |   | mono full-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10041 | Headwaters | HFC-R-0041 | M26-10041\_\_HFC-R-0041 | A1 | 1/4" open reel | 95 | min |   | mono full-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10042 | Headwaters | HFC-R-0042 | M26-10042\_\_HFC-R-0042 | A5 | 1/4" open reel | 63 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10043 | Headwaters | HFC-R-0043 | M26-10043\_\_HFC-R-0043 | A5 | 1/4" open reel | 64 | min |   | stereo |   | splices dry | Analog audio | 2 | A1 | Open reel deck |
| M26-10044 | Headwaters | HFC-R-0044 | M26-10044\_\_HFC-R-0044 | A3 | 1/4" open reel | 31 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10045 | Headwaters | HFC-R-0045 | M26-10045\_\_HFC-R-0045 | A1 | 1/4" open reel | 33 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10046 | Headwaters | HFC-R-0046 | M26-10046\_\_HFC-R-0046 | A1 | 1/4" open reel | 63 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10047 | Headwaters | HFC-R-0047 | M26-10047\_\_HFC-R-0047 | A1 | 1/4" open reel | 62 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10048 | Headwaters | HFC-R-0048 | M26-10048\_\_HFC-R-0048 | A2 | 1/4" open reel | 64 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10049 | Headwaters | HFC-R-0049 | M26-10049\_\_HFC-R-0049 | A5 | 1/4" open reel | 64 | min |   | mono half-track |   |   | Analog audio | 1 | A1 | Open reel deck |
| M26-10050 | Headwaters | HFC-R-0050 | M26-10050\_\_HFC-R-0050 | A3 | 1/4" open reel | 47 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10051 | Headwaters | HFC-R-0051 | M26-10051\_\_HFC-R-0051 | A1 | 1/4" open reel | 97 | min |   | mono half-track |   | leader missing | Analog audio | 1 | A1 | Open reel deck |
| M26-10052 | Headwaters | HFC-R-0052 | M26-10052\_\_HFC-R-0052 | A3 | 1/4" open reel | 64 | min |   | mono full-track |   | leader missing | Analog audio | 1 | A1 | Open reel deck |
| M26-10053 | Headwaters | HFC-R-0053 | M26-10053\_\_HFC-R-0053 | A2 | 1/4" open reel | 96 | min |   | mono half-track |   | splices dry | Analog audio | 1 | A1 | Open reel deck |
| M26-10054 | Headwaters | HFC-R-0054 | M26-10054\_\_HFC-R-0054 | A1 | 1/4" open reel | 32 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |
| M26-10055 | Headwaters | HFC-R-0055 | M26-10055\_\_HFC-R-0055 | A1 | 1/4" open reel | 49 | min |   | mono half-track |   | splices dry | Analog audio | 1 | A1 | Open reel deck |
| M26-10056 | Headwaters | HFC-R-0056 | M26-10056\_\_HFC-R-0056 | A1 | 1/4" open reel | 48 | min |   | stereo |   |   | Analog audio | 2 | A1 | Open reel deck |

… (2,201 more rows and more columns in the original file)

**Sheet: Item log**

| Item log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blank. Copy this sheet once per batch, paste in the MR numbers from Items, and keep it in the batch record folder (standard, section 12). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MR No. | Batch | Operator | Station | Captured on | Checksum made on station (date, time) | NAS copy matched (date, time) | Machine check OK? | Watched or heard by | Last minute seen to the end? | Vault 1 barcode | Vault 2 barcode | Delivery barcode | Notes: output used, dropouts, captions, baking, redo |

**Sheet: Calc**

| Working sheet. Nothing here to change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | Share captured by Friday, plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | A1 | A2 | A3 | A4 | A5 | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 | F4 | F7 |
| TB, as set now | 0.3238 | 0.3811 | 0.1723 | 0.2726 | 0.333 | 4.3532 | 4.5777 | 3.8241 | 5.2553 | 3.4749 | 5.8742 | 2.8197 | 3.1998 | 7.4928 | 11.7548 |
| TB, house standard | 0.3238 | 0.3811 | 0.1723 | 0.2726 | 0.333 | 4.3532 | 4.5777 | 3.8241 | 5.2553 | 3.4749 | 5.8742 | 2.8197 | 3.1998 | 7.4928 | 11.7548 |
| TB, contract as written | 0.3238 | 0.3811 | 0.3966 | 0.3746 | 0.4623 | 4.3532 | 6.7515 | 3.8241 | 5.2553 | 3.4749 | 7.408 | 8.4887 | 4.2493 | 11.6667 | 18.4263 |
| Off NAS: plan | 2026-10-22 | 2026-11-19 | 2026-12-17 | 2027-01-14 | 2027-03-25 | 2026-10-07 | 2026-11-04 | 2026-11-25 | 2026-12-23 | 2027-01-21 | 2027-03-10 | 2027-04-07 | 2027-05-05 | 2026-10-23 | 2026-11-16 |
| Off NAS: plan, 30-day snapshots | 2026-11-21 | 2026-12-19 | 2027-01-16 | 2027-02-13 | 2027-04-24 | 2026-11-06 | 2026-12-04 | 2026-12-25 | 2027-01-22 | 2027-02-20 | 2027-04-09 | 2027-05-07 | 2027-06-04 | 2026-11-22 | 2026-12-16 |
| Capture starts | 2026-08-03 | 2026-08-31 | 2026-09-28 | 2026-10-26 | 2027-01-04 | 2026-08-10 | 2026-08-31 | 2026-09-28 | 2026-10-19 | 2026-11-16 | 2027-01-04 | 2027-02-01 | 2027-03-01 | 2026-08-03 | 2026-08-17 |
| Capture ends | 2026-08-28 | 2026-09-25 | 2026-10-23 | 2026-11-20 | 2027-01-29 | 2026-08-28 | 2026-09-25 | 2026-10-16 | 2026-11-13 | 2026-12-11 | 2027-01-29 | 2027-02-26 | 2027-03-26 | 2026-08-14 | 2026-09-04 |
| Week starting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-08-03 | 0.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 0 |
| 2026-08-10 | 0.5 | 0 | 0 | 0 | 0 | 0.3333 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-08-17 | 0.75 | 0 | 0 | 0 | 0 | 0.6667 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.3333 |
| 2026-08-24 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.6667 |
| 2026-08-31 | 1 | 0.2632 | 0 | 0 | 0 | 1 | 0.2632 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-09-07 | 1 | 0.4737 | 0 | 0 | 0 | 1 | 0.4737 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-09-14 | 1 | 0.7368 | 0 | 0 | 0 | 1 | 0.7368 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-09-21 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-09-28 | 1 | 1 | 0.2632 | 0 | 0 | 1 | 1 | 0.3571 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-10-05 | 1 | 1 | 0.5263 | 0 | 0 | 1 | 1 | 0.7143 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-10-12 | 1 | 1 | 0.7368 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-10-19 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0.2632 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-10-26 | 1 | 1 | 1 | 0.2632 | 0 | 1 | 1 | 1 | 0.5263 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-11-02 | 1 | 1 | 1 | 0.5263 | 0 | 1 | 1 | 1 | 0.7895 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-11-09 | 1 | 1 | 1 | 0.7368 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2026-11-16 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0.2778 | 0 | 0 | 0 | 1 | 1 |
| 2026-11-23 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0.4444 | 0 | 0 | 0 | 1 | 1 |
| 2026-11-30 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0.7222 | 0 | 0 | 0 | 1 | 1 |
| 2026-12-07 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 2026-12-14 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 2026-12-21 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 2026-12-28 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 2027-01-04 | 1 | 1 | 1 | 1 | 0.2632 | 1 | 1 | 1 | 1 | 1 | 0.2632 | 0 | 0 | 1 | 1 |
| 2027-01-11 | 1 | 1 | 1 | 1 | 0.5263 | 1 | 1 | 1 | 1 | 1 | 0.5263 | 0 | 0 | 1 | 1 |
| 2027-01-18 | 1 | 1 | 1 | 1 | 0.7368 | 1 | 1 | 1 | 1 | 1 | 0.7368 | 0 | 0 | 1 | 1 |
| 2027-01-25 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| 2027-02-01 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.2632 | 0 | 1 | 1 |
| 2027-02-08 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5263 | 0 | 1 | 1 |
| 2027-02-15 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.7368 | 0 | 1 | 1 |
| 2027-02-22 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 2027-03-01 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.25 | 1 | 1 |
| 2027-03-08 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.5 | 1 | 1 |
| 2027-03-15 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.75 | 1 | 1 |
| 2027-03-22 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-03-29 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-04-05 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-04-12 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-04-19 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-04-26 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-05-03 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-05-10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-05-17 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-05-24 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-05-31 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-06-07 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-06-14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-06-21 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-06-28 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2027-07-05 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

… (13 more rows and more columns in the original file)

## 3\_Cover\_note\_to\_Carol.docx

[Open the file](output/3_Cover_note_to_Carol.docx) · Word document, 38 KB

**To:** Carol Price **From:** Systems **Date:** June 26, 2026 **Subject:** One house standard, version 1.0

Carol, everything in the register can be done with what is in the building, inside all three clients' deadlines. It takes three things: Arrowhead's yes to a lossless film file, six film batches on new dates, and files deleted within three working days of each review ending. The NAS then peaks at 77% full, in the week of March 8. Draft 3 with the contracts read literally would need 183% of it.

##### What I decided

- **Film (Kenneth: DPX. Arjun: ProRes).** Neither. Each reel's DPX frames are wrapped in one lossless file, 38% smaller, that unpacks to the identical DPX. Plain DPX does not fit. ProRes is lossy and the contract bars it.

- **Film before Christmas (Kenneth).** Not possible, because Arrowhead's files stay on disk for 60 days. Five of the eight batches ship by December 18, with both 35mm batches on their rental dates. The other three run January to March, the last delivered March 19. No video or audio date moved.

- **Video (Arjun: everything over SDI).** Yes for analog, Digital Betacam and HDCAM. DVCAM, DVCPRO and HDV go over FireWire, which copies the tape's own data exactly.

- **Audio (Carl: 96/24 on everything).** Yes for analog. DAT, CD and MiniDisc stay at their own rate.

- **March 19 (Kenneth: the switch. Arjun: the full NAS).** It was the full NAS plus the tape job. The switch was half idle. So: capture to local disk (Evelyn is right), tape at night, NAS under 80%.

##### What I need from you

| **By**         | **What**                                                                                                                                                                                                    | **If not**                                                                                                                                                 |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tue Jun 30** | **Sign and send the three client requests** (drafts in file 4). Last day each can arrive: Arrowhead **Mon Jul 6**, Coteau **Mon Aug 10**, Headwaters **Mon Sep 14**. Silence is not a yes with any of them. | Coteau and Headwaters have fallbacks that fit. Arrowhead does not: no yes by Aug 14 means no film scanned and a new plan, probably the \$14,900 NAS shelf. |
| **Tue Jun 30** | **Change Peter's order** before he sends it (below).                                                                                                                                                        | The quote ends that day.                                                                                                                                   |
| **Fri Jul 31** | **Sign the standard.** Confirm who does what, and name a backup tape operator.                                                                                                                              |                                                                                                                                                            |

##### What Peter should order

**30 LTO-7 (\$1,680) and 60 LTO-8 (\$3,660), \$5,340 in all, instead of the \$1,780 LTO-9 pack.** Arrowhead's drive reads LTO-7 and Coteau's reads LTO-8; neither can read LTO-9. Our files do not compress, so 20 LTO-9s hold 360 TB, not 900. LTO-8 costs the same per TB and works in both our drives. The plan uses 18 LTO-7 and 56 LTO-8. The extra LTO-7s are because Twin Ports has only 40 left, and DPX would take 27.

##### What else you should know

- **Cash.** Arrowhead pays on acceptance. About 39% of its footage will now be accepted in April and May, not by mid-February.

- **We hold 30 tapes we cannot read.** We traded in the LTO-6 drive in March. Six past clients' projects are on LTO-6 and due to be kept until 2027 to 2029. I would get a quote to copy them to LTO-8. No off-site tape has ever been read back since it was written.

- **Drive 1 is six years old and the only one that reads or writes LTO-7.** If it fails, Arrowhead's deliveries stop. Is it under a service contract?

- **The plan has little slack.** Room is 2.3 TB at the peak. If Arrowhead rejects a shipment and it has to stay on disk, or releases run a week late, we can pass 80%. The standard says to call Systems the same day.

- **The scanner will be idle** September 8 to October 16 and February 1 to 12. Evelyn can use that time to prep film.

- **Not yet proven here:** FireWire capture, and how film sound is captured (174 reels have it, and the equipment list shows no reader). Both are due July 10.

- **Assumed:** we are shut on federal holidays and the day after Thanksgiving.

## 4\_Client\_requests\_for\_signature\_DRAFT.docx

[Open the file](output/4_Client_requests_for_signature_DRAFT.docx) · Word document, 42 KB

Millrace Audiovisual Preservation, Minneapolis

June 30, 2026

Albert Goldberg, Archivist, Arrowhead Moving Image Archive, Duluth

**Agreement AR-2291, Article 9: request to vary Schedule 2**

**One lossless file per reel in place of loose DPX frames**

Dear Albert,

We ask to vary Schedule 2 for all 373 reels, 16mm, Super 8 and 35mm. Scanning of the first film is planned for Monday, August 3, 2026.

**What changes**

- We scan exactly as Schedule 2 says: flat, full aperture, 10-bit log RGB DPX, 2K for small gauge and 4K for 35mm.

- We then wrap each reel's DPX frames in a single FFV1/Matroska (.mkv) file using RAWcooked. This is mathematically lossless. The free RAWcooked tool unpacks it to the original DPX files, one per frame, bit for bit.

- That file is the master we keep on disk during your review, deliver to you on LTO-7, and hold on tape. The manifest for each reel lists the MD5 of the file and of every original DPX frame, so you can prove the match yourself.

- On disk and tape, the colon in an item ID is written as an underscore in the reel folder name, because tape and Windows file names cannot safely carry a colon. None of your IDs contains an underscore. The true ID, with its colon, is in every manifest.

**What stays the same:** the scan itself, sound as separate 24-bit WAV, your sixty days, a complete verified copy on our disks until you accept, and delivery by March 31, 2027.

**Why.** As loose DPX the collection is about 115 TB. Under your review terms we could not keep every shipment on disk until you accept it and still meet March 31. Wrapped, it is about 72 TB, and we can. One file per reel also writes to tape and restores far faster than tens of thousands of small ones.

**Evidence.** In May we wrapped 13 samples from 13 of your reels and unpacked them again. Every frame matched. The results are on the next page. We will gladly send a sample on LTO-7 for your committee.

We would be grateful for a written answer by **Friday, July 31**. We will not scan any film until we have it.

Sincerely,

Carol Price, General Manager

**Approved for the client:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Albert Goldberg Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Test results, May 12 to 15, 2026.** DPX to FFV1/MKV with RAWcooked and back.

| **Run**  | **Item ID** | **Gauge** | **Frames** | **DPX, GB** | **Wrapped, GB** | **Size** | **Frames matched** |
|----------|-------------|-----------|------------|-------------|-----------------|----------|--------------------|
| **P037** | 16.0155:2   | 16mm      | 4,800      | 61.2        | 38.5            | 63%      | All                |
| **P039** | 16.0078:1   | 16mm      | 4,800      | 61.2        | 38.1            | 62%      | All                |
| **P041** | 16.0084:1   | 16mm      | 4,800      | 61.2        | 35.4            | 58%      | All                |
| **P042** | 16.0253:1   | 16mm      | 7,200      | 91.8        | 56.6            | 62%      | All                |
| **P043** | 16.0092:1   | 16mm      | 2,400      | 30.6        | 19.8            | 65%      | All                |
| **P044** | 16.0230:1   | 16mm      | 4,800      | 61.2        | 35.5            | 58%      | All                |
| **P045** | S8.0311:1   | Super 8   | 2,400      | 30.6        | 21.5            | 70%      | All                |
| **P047** | S8.0294:1   | Super 8   | 2,400      | 30.6        | 20.6            | 67%      | All                |
| **P049** | S8.0060:1   | Super 8   | 4,800      | 61.2        | 41.0            | 67%      | All                |
| **P050** | S8.0058:1   | Super 8   | 4,800      | 61.2        | 44.7            | 73%      | All                |
| **P051** | 35.0367:1   | 35mm      | 2,400      | 122.4       | 69.0            | 56%      | All                |
| **P053** | 35.0343:1   | 35mm      | 4,800      | 244.8       | 137.6           | 56%      | All                |
| **P055** | 35.0354:1   | 35mm      | 2,400      | 122.4       | 71.8            | 59%      | All                |

Millrace Audiovisual Preservation, Minneapolis

June 30, 2026

Andrew Nguyen, Director of Engineering, Coteau Public Television, Watertown

**Agreement CPT-2026-014, section 6.1: request to deviate from Schedule A, items A1, A3 and A5**

**Keep DVCAM, DVCPRO and HDV as the stream on the tape**

Dear Andrew,

We ask to capture 191 digital tapes as the data recorded on them, not as 10-bit 4:2:2 video. They are 112 DVCAM, 58 DVCPRO and 21 HDV, listed on the next page. The first are planned for capture on Monday, August 31, 2026.

**What changes for these tapes**

- **A1, video:** the tape's own DV or HDV stream, copied over FireWire (i.LINK / IEEE 1394) without decoding or re-encoding. That is 8-bit 4:1:1 for DVCAM and DVCPRO, and 8-bit 4:2:0 MPEG-2 for HDV.

- **A3, audio:** all channels, left as recorded in the stream (16-bit, or 12-bit on 4-channel DV tapes; MPEG audio on HDV), not converted to 24-bit.

- **A5, container:** MKV for DVCAM and DVCPRO. HDV stays as the transport stream (.m2t), an open, published format, so that its timecode is kept.

**Technical reason.** These tapes already hold compressed digital video. SDI gives us a decoded copy: chroma is resampled to 4:2:2, 8 bits are padded to 10, and HDV is scaled from 1440 to 1920 pixels across. That adds nothing, and the original data is lost. Your Schedule A says the intent is to lose nothing the tape has, and to use the best output available. For these formats that is FireWire. The files are also far smaller.

**What stays the same:** every other tape is captured as Schedule A says, as FFV1 in MKV. Source timecode, MD5 for files and frames, 100% checking, and dates do not change.

All of our May tests on these formats used SDI. We will capture one tape of each over FireWire by July 10 and send you the results.

We would be grateful for a written answer by **Friday, August 7**. If we do not have your approval, we will capture these tapes over SDI to FFV1, as Schedule A reads.

Sincerely,

Carol Price, General Manager

**Approved for the client:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Andrew Nguyen Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Tapes covered, 191.** Coteau item IDs, with the batch planned for each.

**DVCAM, batch V2 (41):** KCTE/SP/2007-0547, KCTE/SP/2004-0551, KCTE/PA/1999-0553, KCTE/PA/2004-0554, KCTE/NR/1999-0556, KCTE/NR/1998-0557, KCTE/SP/2005-0564, KCTE/PA/2004-0565, KCTE/SP/2005-0567, KCTE/SP/2006-0576, KCTE/NR/1999-0578, KCTE/SP/2005-0580, KCTE/NR/2004-0584, KCTE/NR/2001-0585, KCTE/NR/2007-0586, KCTE/SP/2005-0587, KCTE/SP/2008-0588, KCTE/NR/2004-0590, KCTE/PA/2005-0592, KCTE/SP/1998-0594, KCTE/SP/1999-0596, KCTE/SP/2002-0602, KCTE/NR/2006-0609, KCTE/NR/2007-0610, KCTE/NR/2002-0612, KCTE/PA/2006-0613, KCTE/SP/2000-0615, KCTE/PA/2007-0616, KCTE/PA/2003-0623, KCTE/PA/2005-0624, KCTE/PA/1999-0625, KCTE/PA/2005-0627, KCTE/SP/2001-0629, KCTE/SP/2004-0630, KCTE/NR/2008-0632, KCTE/SP/2006-0633, KCTE/SP/2007-0634, KCTE/SP/2004-0645, KCTE/NR/1998-0653, KCTE/NR/2006-0655, KCTE/SP/2008-0656

**DVCAM, batch V6 (40):** KCTE/SP/1998-0548, KCTE/SP/2001-0550, KCTE/PA/2006-0555, KCTE/SP/2000-0558, KCTE/NR/2001-0559, KCTE/PA/2004-0561, KCTE/NR/2004-0563, KCTE/NR/2001-0566, KCTE/SP/2001-0568, KCTE/SP/2003-0569, KCTE/PA/2005-0570, KCTE/PA/1998-0571, KCTE/NR/2002-0572, KCTE/SP/2006-0573, KCTE/SP/2007-0577, KCTE/SP/2008-0582, KCTE/NR/2004-0597, KCTE/SP/2002-0599, KCTE/SP/2005-0600, KCTE/PA/2005-0603, KCTE/SP/2002-0606, KCTE/PA/2004-0607, KCTE/PA/2008-0611, KCTE/PA/2001-0620, KCTE/SP/2003-0626, KCTE/PA/2008-0635, KCTE/NR/1999-0636, KCTE/PA/1999-0638, KCTE/SP/2007-0639, KCTE/SP/1999-0640, KCTE/PA/2003-0641, KCTE/PA/1999-0642, KCTE/SP/1999-0643, KCTE/SP/2000-0644, KCTE/SP/2003-0646, KCTE/SP/2006-0650, KCTE/SP/1998-0651, KCTE/SP/2005-0652, KCTE/NR/2000-0654, KCTE/NR/2003-0657

**DVCAM, batch V8 (31):** KCTE/SP/2002-0549, KCTE/PA/1998-0552, KCTE/PA/2008-0560, KCTE/NR/1998-0562, KCTE/SP/2004-0574, KCTE/SP/2002-0575, KCTE/PA/2000-0579, KCTE/PA/2001-0581, KCTE/SP/2004-0583, KCTE/PA/1999-0589, KCTE/PA/2004-0591, KCTE/NR/2004-0593, KCTE/PA/1998-0595, KCTE/SP/2004-0598, KCTE/PA/2004-0601, KCTE/NR/2005-0604, KCTE/NR/1998-0605, KCTE/NR/2004-0608, KCTE/NR/2000-0614, KCTE/PA/2003-0617, KCTE/PA/1998-0618, KCTE/NR/2007-0619, KCTE/SP/2002-0621, KCTE/NR/2003-0622, KCTE/NR/1999-0628, KCTE/NR/2008-0631, KCTE/SP/2001-0637, KCTE/PA/2002-0647, KCTE/NR/2000-0648, KCTE/NR/2000-0649, KCTE/NR/2008-0658

**DVCPRO, batch V2 (30):** KCTE/SP/1999-0659, KCTE/SP/2000-0660, KCTE/NR/2000-0663, KCTE/NR/2002-0667, KCTE/NR/2001-0668, KCTE/PA/1999-0670, KCTE/PA/2002-0671, KCTE/NR/2001-0672, KCTE/NR/2004-0673, KCTE/SP/2002-0674, KCTE/PA/2005-0676, KCTE/NR/2007-0677, KCTE/PA/2000-0678, KCTE/PA/2000-0679, KCTE/SP/2007-0681, KCTE/NR/2000-0686, KCTE/SP/2003-0688, KCTE/PA/1999-0691, KCTE/NR/2008-0693, KCTE/NR/2005-0695, KCTE/PA/2005-0696, KCTE/NR/1998-0698, KCTE/NR/2007-0701, KCTE/NR/2002-0702, KCTE/NR/2003-0706, KCTE/NR/2007-0707, KCTE/PA/2001-0708, KCTE/SP/2003-0709, KCTE/NR/2001-0713, KCTE/PA/2001-0715

**DVCPRO, batch V7 (28):** KCTE/NR/2007-0661, KCTE/SP/1999-0662, KCTE/SP/2006-0664, KCTE/NR/2006-0665, KCTE/NR/2007-0666, KCTE/PA/2006-0669, KCTE/PA/2002-0675, KCTE/SP/1999-0680, KCTE/PA/2008-0682, KCTE/PA/1998-0683, KCTE/SP/2001-0684, KCTE/PA/1998-0685, KCTE/PA/2001-0687, KCTE/NR/2004-0689, KCTE/SP/2000-0690, KCTE/PA/1998-0692, KCTE/NR/2006-0694, KCTE/PA/2005-0697, KCTE/SP/2002-0699, KCTE/SP/2002-0700, KCTE/SP/1998-0703, KCTE/NR/1999-0704, KCTE/NR/2001-0705, KCTE/NR/2007-0710, KCTE/SP/1999-0711, KCTE/SP/2003-0712, KCTE/PA/1999-0714, KCTE/SP/2001-0716

**HDV, batch V7 (21):** KCTE/PA/2009-0717, KCTE/PA/2007-0718, KCTE/SP/2011-0719, KCTE/PA/2011-0720, KCTE/PA/2013-0721, KCTE/PA/2008-0722, KCTE/SP/2011-0723, KCTE/SP/2005-0724, KCTE/PA/2012-0725, KCTE/SP/2006-0726, KCTE/PA/2010-0727, KCTE/NR/2009-0728, KCTE/SP/2005-0729, KCTE/SP/2010-0730, KCTE/PA/2011-0731, KCTE/SP/2008-0732, KCTE/NR/2009-0733, KCTE/SP/2010-0734, KCTE/SP/2011-0735, KCTE/SP/2005-0736, KCTE/PA/2005-0737

Millrace Audiovisual Preservation, Minneapolis

June 30, 2026

Charlotte Gardner, Collections Manager, Headwaters Folklife Center, Bemidji

**Agreement HFC-26-07, section 7.1: request to depart from section 3.1**

**Keep digital recordings at the rate on the carrier**

Dear Charlotte,

We ask to keep 226 digital items at their own sampling rate, not convert them to 96 kHz / 24-bit. The first, the DATs in our third instalment, are planned for capture on Monday, September 28, 2026.

| **Items**                           | **Count** | **Now**         | **We propose**                                                             |
|-------------------------------------|-----------|-----------------|----------------------------------------------------------------------------|
| **DAT: all HFC-D items**            | 158       | 96 kHz / 24-bit | The tape's own rate, 16-bit: 48 kHz (97 tapes), 44.1 kHz (36), 32 kHz (25) |
| **Recordable CD: all HFC-CD items** | 46        | 96 kHz / 24-bit | 44.1 kHz / 16-bit, extracted digitally                                     |
| **MiniDisc: all HFC-M items**       | 22        | 96 kHz / 24-bit | 44.1 kHz / 24-bit, from the deck's digital output                          |

**Why.** These carriers already hold digital audio. Copied at their own rate, the DAT and CD files are the samples on the carrier. Converting them to 96 kHz makes new samples by calculation. It adds no information, and the file no longer matches the original. Section 1.2 asks for recordings "as they are, faithful to the carrier" and consistent with IASA-TC 04, which advises keeping digital originals at their own rate.

**What stays the same:** all open reels, cassettes and lacquer discs are still 96 kHz / 24-bit. These items are still Broadcast Wave, uncompressed, with the same metadata, SHA-256 checksums and MP3 copies. Dates and prices do not change.

We would be grateful for a written answer by **Friday, September 11**. If we do not have your approval, we will deliver 96 kHz / 24-bit files for these items, as section 3.1 reads.

Sincerely,

Carol Price, General Manager

**Approved for the client:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Charlotte Gardner Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
