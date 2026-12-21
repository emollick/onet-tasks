# Fix a failed digital show-file release

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › demanding assignment for O\*NET task 15715

> **O\*NET task:** Transfer digital media, such as music, video, or software, to customers via the Internet.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from server logs which schools really received their purchased music files, then prepare the corrective send, customer messages and a memo. |
|:---|:---|
| Employer (invented) | Cross Bayou Field Music, Shreveport, LA |
| To hand over | Excel status workbook, CSV load file, Word messages and one-page Word memo |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **29 minutes**, so 97.8% of a person's time is saved (three judges: 23 minutes, 29 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Medina, Director of Digital Delivery, Cross Bayou Field Music  
> **To:** Sergio Espinoza  
> **Date:** Wednesday, June 10, 2026, 5:05 PM  
> **Subject:** 2026 show files: who has what, and the send to fix it
>
> Sergio,
>
> The 2026 shows have been out nine days. The portal says 95 percent of the links are downloaded. The support queue does not sound like 95 percent, and I have the owners asking me on Monday.
>
> I want every school that bought a 2026 show to have a good, working copy of everything they paid for before the date they need it. Work out where each one stands and set up the send that gets them there. Everything through last night is in the folder. Eric and Mei have stopped answering delivery tickets until they hear from you.
>
> By noon Friday, please send me four things:
>
> 1. **delivery_status.xlsx**. One line for every file every school is owed. What they actually have today, what that is based on, and what we are doing about it. I should be able to filter to one school and answer the phone from it.
>
> 2. **portal_load.csv**. The batch for Marvin, in the portal's format, ready to load Monday at 9. It should cover everything that needs to go out or be closed between now and the middle of July, so we only do this once.
>
> 3. **customer_messages.docx**. The messages that go with the batch, one for each situation, each headed with its code. Band directors read these on a phone between rehearsals. Each should tell them what to do and leave them with no reason to call us.
>
> 4. **memo.docx**. One page to me. Where we really stand, what you decided and why, and anything you need from me, Marvin, Deepa or Zachary, with the day you need it. Deepa has a question in her email. Answer it in here. Tell me too what we change so the next release does not go this way.
>
> Nothing goes to a customer before I have read it, so do not mail anyone yourself. There is no money for more transfer this month and I am not going to ask for any.
>
> Kavita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [digital\_delivery\_terms\_2026.pdf](inputs/digital_delivery_terms_2026.pdf) · PDF, 3 KB
- [dl\_access\_20260601-20260609.log](inputs/dl_access_20260601-20260609.log) · log, 470 KB
- [email\_carr\_server.eml](inputs/email_carr_server.eml) · email, 1 KB
- [email\_rahman\_cartographer.eml](inputs/email_rahman_cartographer.eml) · email, 1 KB
- [master\_files.xlsx](inputs/master_files.xlsx) · Excel workbook, 10 KB
- [pack\_contents.csv](inputs/pack_contents.csv) · CSV table, 272 KB
- [permissions\_register\_CB26-05.xlsx](inputs/permissions_register_CB26-05.xlsx) · Excel workbook, 6 KB
- [portal\_links\_export\_2026-06-10.csv](inputs/portal_links_export_2026-06-10.csv) · CSV table, 27 KB
- [portal\_load\_spec.pdf](inputs/portal_load_spec.pdf) · PDF, 4 KB
- [production\_log\_2026.docx](inputs/production_log_2026.docx) · Word document, 37 KB
- [release\_orders\_2026.xlsx](inputs/release_orders_2026.xlsx) · Excel workbook, 14 KB
- [support\_tickets\_2026-06-01\_to\_06-09.txt](inputs/support_tickets_2026-06-01_to_06-09.txt) · text, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [customer\_messages.docx](output/customer_messages.docx) · Word document, 45 KB
- [delivery\_status.xlsx](output/delivery_status.xlsx) · Excel workbook, 55 KB
- [friday\_hand\_keys.csv](output/friday_hand_keys.csv) · CSV table, 1 KB
- [memo.docx](output/memo.docx) · Word document, 38 KB
- [portal\_load.csv](output/portal_load.csv) · CSV table, 7 KB

customer\_messages.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="customer_messages.docx, page 1" width="300"></a>

memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kavita, the four files are ready, plus one small file for Marvin. Nothing has gone to a customer.
>
> **Two things need you today**
> - **By 2:00, OK the three entries in `friday_hand_keys.csv` and the NFFULL message.** Marvin has to key these by hand today, because they can't wait for Monday's load.
>   - Two entries get Flat River its click track and sound pack before percussion starts Monday morning.
>   - The third closes Marrowbone's sound pack link. The pack contains movement 3, and they have no permission number.
> - **By 5:00, OK the other messages,** so they can go to Marvin with the batch.
>
> **Where we stand:** schools have good copies of 182 of the 256 files we owe, about 71 percent. Only 24 of 69 schools have everything. The portal's 95 percent counts school mail filters and downloads that stopped part way.
>
> **For the owners on Monday**
> - **Timing:** everything on order reaches schools before their need date, with four exceptions. Marrowbone, Bogue Falaya and South Bistineau are waiting on movement 3 permission. Post Oak Grove needs a new contact at the school.
> - **Transfer:** the June sends fit, with 10.7 GB to spare. Seven schools with July camps get their sound packs on July 1, when the meter resets. If Monday's meter reads over 648 GB, Marvin should also load the "Closures if over" sheet in the workbook.
>
> **What I assumed**
> - The portal puts the download links under the message text, and replies reach the support desk.
> - Tensas Bend and Gasconade have Ableton Live, or can get it, on their Windows computers. Zachary needs to confirm which version when he is back on the 17th.
> - The server log stops at midnight June 9. I have not seen anything downloaded since, so I'll recheck Marrowbone before Deepa writes to Tallgrass on Tuesday.
>
> The last page of the messages file is a reply to Post Oak Grove's former director. It goes out through his support ticket, not the batch.
>
> Files are in /work/output:
> - delivery_status.xlsx
> - portal_load.csv
> - customer_messages.docx
> - memo.docx
> - friday_hand_keys.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The file-by-file findings, Monday's batch and the customer messages are sound and can be used. Only the follow-up for three schools awaiting permission is unfinished, and as written it could exhaust June's download allowance.
  - Write the missing email for the three schools awaiting movement 3 permission, give it a portal code, and name that code in the memo and status sheet. (15 minutes)
  - Change the memo and status sheet so sound packs released by a late permission wait until July 1, or go sooner only if the download allowance has room. (8 minutes)
- **29 minutes** (counts). The findings, batch file and messages are sound and can go ahead. But follow-up sends for three schools have no message and could use up June's data allowance, and nobody is assigned to handle Windows replies.
  - Write the missing message, with its code, for the three schools waiting on movement 3 permission, and get it approved with the others. (15 minutes)
  - Change the memo so large movement 3 sound packs wait until July 1, or go in June only if the data allowance clearly has room. (6 minutes)
  - Say in the memo who handles schools replying WINDOWS, including sending the right version and cancelling any Mac version already scheduled. (8 minutes)
- **40 minutes**. The school-by-school findings, Monday's batch and nearly all messages are sound and usable. But the follow-up for three schools awaiting permission could shut downloads off in June and has no email, and Windows replies have no owner.
  - Change the memo so the big sound packs for the three schools awaiting permission go out from July 1, or only after checking June's remaining download allowance. (10 minutes)
  - Write the missing email, with its own code, telling those three schools permission has arrived and giving their remaining files, with wording that suits Marrowbone, which already has some. (20 minutes)
  - Tell the support staff and Marvin what to do when a school replies WINDOWS: send the Windows version and cancel any Mac version already scheduled. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo has Marvin send movement 3 files and sound packs as soon as each permission arrives. If all three come in June, that adds 14.4 GB against a 10.7 GB cushion and could shut down downloads. They should wait for July 1 or be budgeted. *(reasoning or advice)*
2. Three schools are promised an email with movement 3 and the sound pack once permission arrives, but no such message was written. The portal needs a matching message code, so these sends would stall just before July camps. *(missing)*

Slips that would do no harm:

1. The memo says only the permission sends and Friday's three entries fall outside the batch. Yet eight messages offer a Windows version on reply, and nobody is told to handle replies or stop the Mac version already scheduled. *(reasoning or advice)*
2. Several messages covering multiple files say 'You have 12 hours from your first press.' Only the sound packs get 12 hours; the click, score and audio links allow 4. These files are small, so few schools would notice. *(fact or figure)*
3. The status sheet undercounts mail-filter requests on several rows. For example, it says 2 for Quitman Pass's sound pack when the log shows 4. The conclusion that nobody at the school opened the link is still right. *(fact or figure)*

The verdict: The work correctly establishes what each school really has and provides a sound batch with clear, specific messages. Its weak spot is the three schools awaiting movement 3 permission: their later sends are not budgeted for June and have no message written.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It works out from the server log what each school really has, then matches each problem with a specific fix, message and send date. | It works out from the server log what each school truly has, then matches each problem to a fitting fix, date and plain message. | It works out from the server log what each school really has, then fixes each case within the transfer limit, with a batch matching the portal's format. |
| What holds it back | Follow-up sends for the three permission schools have no message written and no June transfer budget, so they could stall or overrun the cap. | Movement 3 files released as permissions arrive in June could break the transfer limit, and no message was written for those sends. | Movement 3 sends are left to go as permissions arrive, with no message written and no warning that June sends could exceed the transfer cap. |
| Why this grade | It catches traps most people would miss: false downloads, stale files, Windows computers, the data cap and a Monday-morning deadline. The batch and messages are nearly ready to use. The permission follow-up gap affects three schools and is easily fixed. | It catches traps most people would miss: mail-filter downloads, stale network copies, the wrong click inside packs, and Friday's urgent school. The batch looks ready to load. The permission-send gap affects three schools and is easily fixed. | It finds problems most people would miss, such as mail filters counted as downloads and packs still holding the wrong click. Everything asked for is usable. The permission follow-up gap affects three schools and is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 256 owed files and the 4 refunded Kettle Creek files from the orders and packages. No lines are missing or extra.
- Reclassified all 257 links from the raw access log by scanner, partial download, joined ranges and stale edge copy. Every status line in the workbook agrees, including Tallassee Ferry (mixed versions), Sequatchie Point (missing section) and Lake Corsair (Zscaler proxy, a real download).
- Headline figures are right: 182 of 256 files good, 24 of 69 schools complete, portal about 95 percent.
- Checked portal\_load.csv (107 rows) and friday\_hand\_keys.csv (3 rows) against the spec. Columns, object keys, link ownership, time limits, dates and message codes are all valid, with no duplicate link closures.
- Recalculated June transfer: 72.5 GB available, 61.8 GB planned, 10.7 GB cushion. The arithmetic is right.
- Added up the permission-triggered sends that sit outside the batch: 14.4 GB, which is more than the cushion.
- Checked the click\_master.wav checksums and patch paths in pack\_contents.csv. The Night Freight and Meridian Line repair steps are right.
- Checked the movement 3 answer against the log, register and tickets. Only Marrowbone has it without a number, as the memo says.
- Compared the message wording with the batch settings. The 12-hour promise does not match the 240-minute rows.
- Looked at the memo page, the first workbook page and five pages of the messages file. The memo is one page, and nothing overlaps or is cut off.

Inspector 2:

- Rebuilt the owed-file list from orders, packages and add-ons: 260 lines (256 owed plus 4 refunded). It matches the Status sheet exactly. Schools, states and need dates also match.
- Rebuilt every download from the access log, with mail scanners removed and resumes and sections joined: 182 good files, 24 of 69 schools complete. Both match.
- Checked Meridian Line pack versions by byte size: seven schools on 1.0, plus Gasconade. Three of the seven downloaded after the fix. All match.
- Checked the Night Freight click version by edge server and 24-hour cache. Every old/new call is right, including Caddo Prairie, Ouachita Narrows and Matagorda Reach.
- Checked special cases: Sequatchie Point (279 MB gap), Tallassee Ferry (mixed old and new file), Guadalupe Breaks (four cities), Sabine Ridge and Bayou Scie (one-hour cut-offs). All correct.
- Checked pack\_contents.csv: the old click is inside both Night Freight packs, and the folder paths in the swap and patch messages are right.
- Checked portal\_load.csv and friday\_hand\_keys.csv against the spec: header, columns, keys, link IDs against account, order and file, time-to-live, session and attempt limits, 31-day limit, codes. No bad rows.
- Recalculated June transfer: 72.5 GB available, 61.8 GB planned, 10.7 GB spare, 49.4 GB in July. All correct.
- Checked movement 3 exposure: only Marrowbone holds it without a number. Correct.
- Compared message wording with the load settings, and the memo's follow-up sends with the messages supplied. Found gaps, listed below.
- Viewed the memo page image and a sample of the messages and workbook page images. The memo fits one page and nothing overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All findings come from the raw access log joined to the portal link list, not from the portal status.
   - The work **agrees**
2. HOW TO READ THE LOG. Log times are UTC; the other files are Central (UTC minus 5). Fix times in UTC: Meridian sound pack June 3 19:20, Night Freight click June 4 14:05. Each delivery location ('edge') keeps its copy for 24 hours, so after a replacement a 'Hit' serves whatever that location last fetched. A download is complete only if its byte ranges cover the file end to end in one version.
   - The work **agrees**
3. POSITION. 257 links; Kettle Creek's 4 drop out (refunded) and 3 files never had a link (Teague Crossing click and sound pack on order 26-2417, Loggy Creek click on 26-2423), so 256 files are owed. Good: 187. Night Freight sound packs complete but with the bad click inside: 10. Complete but old version: 17 (8 Meridian sound packs, 9 Night Freight clicks). Scanner only: 17. Incomplete or corrupt: 12. Never opened: 10. No link: 3. A worker who counts the 10 Night Freight packs as delivered gets 197 (77 percent), acceptable if the fault is stated. 45 of 69 schools need something. The 10 unopened are Coldwater Bend (4), South Bistineau (4), Marrowbone SND and Tensas Bend SND. The 12 incomplete are Sabine Ridge, Tallassee Ferry, Magnolia Fork, Sequatchie Point, Bayou Scie, Post Oak Grove, Flat River, Tallow Branch, Trinity Breaks and Moccasin Bend (all SND), Nolichucky Valley REH and Pearl Fork SCR.
   - The work **differs, and the work is right**: 182, not 187: it openly sets aside Marrowbone's two unlicensed files and Post Oak Grove's three held by the ex-director.
4. MERIDIAN OLD COPIES AFTER THE FIX. DFW56 rechecked June 3 15:05 UTC and served 1.0 until 15:05 on June 4: Caney Lake (June 3 21:40) and Blackland Central (June 4 14:10) got 1.0. IAH50 rechecked June 3 13:20: Anahuac Bend (June 4 12:55) got 1.0. Confirmed by size: 7,456,975,669 bytes for 1.0, 7,575,381,885 for 1.1. Support told Blackland Central it had the fixed file; that was wrong. Tallassee Ferry began at 18:58 on a stored 1.0, dropped, and resumed at 19:41 after ATL59's copy had expired, so the rest came from 1.1.
   - The work **agrees**
5. NIGHT FREIGHT CLICK. DFW56 rechecked June 4 13:10 UTC, so it served the old click until June 5 13:10: Ouachita Narrows (June 4 20:30) and Caddo Prairie (June 5 12:40) got the old one. Cimarron Junction (June 5 14:20, Miss) and Lone Pecan (15:35, Hit on the new copy) got the new one. IAH50 fetched June 4 13:40, so Matagorda Reach (18:00) got the old one. ATL59's copy had expired, so Lookout Shoals (16:00, Miss) and Noxapater Creek (17:30) got the new one. Both versions are 142,272,044 bytes. Bluebonnet Trail, Vermilion Cove and the others downloaded before the fix.
   - The work **agrees**
6. TRANSFER. 1,000 - 543.2 = 456.8 GB left at the end of June 9; 21 days x 18.3 = 384.3 GB of ordinary traffic; 72.5 GB for this send. The reference June send is 61.8 GB and July is 48.8 GB, 110.6 GB together. Patching the seven Meridian schools in place of full packs saves 49 GB, and swapping the click in place of resending ten Night Freight packs saves about 81 GB.
   - The work **agrees**
7. REFERENCE SENDS (file names shortened by dropping 'CB26-').<br>By hand Friday June 12: Flat River HS (A-1716): 04\_CLK.wav, 04\_SND.zip.001, 04\_SND.zip.002, 04\_SND.zip.003, 04\_SND.zip.004, 04\_SND.zip.005.<br>Monday June 15: Cypress Landing HS (A-1678): 02\_SND\_patch\_1.0-1.1.zip; Haralson Mill HS (A-1733): 02\_SND\_patch\_1.0-1.1.zip; Rock Elm HS (A-1350): 02\_SND\_patch\_1.0-1.1.zip; Pointe Aux Herbes HS (A-1255): 02\_SND\_patch\_1.0-1.1.zip; Caney Lake HS (A-1676): 02\_SND\_patch\_1.0-1.1.zip; Blackland Central HS (A-1752): 02\_SND\_patch\_1.0-1.1.zip; Anahuac Bend HS (A-1783): 02\_SND\_patch\_1.0-1.1.zip; Tallassee Ferry HS (A-1136): 02\_SND.zip; Quitman Pass HS (A-1616): 02\_CLK.wav, 02\_SND.zip; Ten Mile HS (A-1626): 02\_SCR.zip; Sabine Ridge HS (A-1925): 01\_SND.zip; Coldwater Bend HS (A-1365): 01\_SCR.zip, 01\_REH.zip, 01\_CLK.wav; Teague Crossing HS (A-1440): 01\_CLK.wav, 01\_SND.zip; Bonne Idee HS (A-1949): 01\_SCR.zip, 01\_REH.zip; Bayou Scie HS (A-1504): 03\_SND.zip.001, 03\_SND.zip.002, 03\_SND.zip.003, 03\_SND.zip.004; Nolichucky Valley HS (A-1196): 03\_REH.zip; Loggy Creek Academy (A-1904): 03\_CLK.wav; Pecan Gap HS (A-1373): 03\_CLK.wav, 03\_SND.zip; Dry Prong Central HS (A-1653): 04\_CLK.wav; Chattooga Ridge HS (A-1587): 04\_CLK.wav; Bluebonnet Trail HS (A-1316): 04\_CLK.wav; Ouachita Narrows HS (A-1338): 04\_CLK.wav; Caddo Prairie HS (A-1303): 04\_CLK.wav; Sangamon Flats HS (A-1820): 04\_CLK.wav; Matagorda Reach HS (A-1680): 04\_CLK.wav; Vermilion Cove HS (A-1555): 04\_CLK.wav; Tallow Branch HS (A-1828): 04\_CLK.wav; Big Sunflower HS (A-1966): 05\_SCR.zip, 05\_REH.zip, 05\_CLK.wav; Trinity Breaks HS (A-1831): 05\_SND.zip; Bogue Falaya Christian School (A-1864): 05\_SCR\_M1-2-4.zip, 05\_REH\_M1-2-4.zip, 05\_CLK.wav; South Bistineau HS (A-1867): 05\_SCR\_M1-2-4.zip, 05\_REH\_M1-2-4.zip, 05\_CLK.wav; Tensas Bend HS (A-1204): 06\_SND-LIVE.zip; Pearl Fork HS (A-1188): 06\_SCR.zip.<br>June 24: Big Cypress HS (A-1907): 06\_CLK.wav (the school's auto-reply says no email until then; a link lasts at most 7 days, so one sent on June 15 would expire first. June 24 or later is right).<br>July 1: Magnolia Fork HS (A-1962): 02\_SND.zip; Sequatchie Point HS (A-1283): 02\_SND.zip; Gasconade HS (A-1918): 02\_SND-LIVE.zip; Coldwater Bend HS (A-1365): 01\_SND.zip; Post Oak Grove HS (A-1446): 03\_SND.zip; Tallow Branch HS (A-1828): 04\_SND.zip; Big Sunflower HS (A-1966): 05\_SND.zip; Moccasin Bend Academy (A-1697): 06\_SND.zip (Post Oak Grove only once the school names a new contact; leaving it out of the batch and saying so is equally good).
   - The work **differs, and the work is right**: Only Flat River differs: one file with a 12-hour resumable session, keeping to three Friday entries. Pieces are the fallback.
8. MESSAGES WITH NO FILE (NOTE rows). Cimarron Junction, Lone Pecan, Lookout Shoals, Noxapater Creek: click swap inside the sound pack. Cotton Gin Road: flash drive. Walnut Prairie: the director has the rehearsal audio and may post his own copy to the class site; the link ran out because students shared it. Marrowbone: stop using movement 3. Guadalupe Breaks: link closed, please get in touch. Red Oak Trace: optional, has both versions and should use the newer.
   - The work **agrees**
9. LINKS TO CLOSE. Kettle Creek PEY57XU76, GK9JJGYQQ, BVRYTR7CB, AHJQXDVSY; Guadalupe Breaks SND H57KBQCUX; Post Oak Grove SND 4M64DUFKM; Marrowbone SND BRRJWPUR3, and its SCR X25ZQGT8K and REH S8GVTEAUW; Bogue Falaya SCR 5N8HU923K, REH EKD6AR3KB, SND 49YY4JQ6F; South Bistineau SCR R3AGHJ8F2, REH QTSK43ZNX, SND A6UJTM75U; Tensas Bend MainStage SND DMMSSHB5B. Closing an old link through old\_link\_id on a SEND row counts. Closing all the unlicensed Cartographer links on Friday is better still.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Segments for Sabine Ridge. Any July date that lands before the need date. Holding Tallow Branch's Night Freight pack for Zachary's rebuild after June 17 (needed July 27). Sending the fixed click to all 14 click owners if the memo says who already had it. Deferring patches or small files to July if the need date allows. Flat River as one file if the session is long and the message has them use a download manager that resumes. Noting that the log stops on June 9 and should be checked again before loading is a plus, not a requirement.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Mail scanners fetched links within seconds of mailing and the portal counted them as downloads (access log plus portal export). A professional discounts them by network owner and timing, keeps the real Zscaler school, and uses the button page.
- Two files were replaced under the same name and delivery locations kept old copies for up to 24 hours (production log, Marvin's email, portal spec, access log). A professional dates each location's stored copy instead of assuming that a later download is the new version. The two clicks are the same size, so size proves nothing there.
- The Meridian patch works only on a complete 1.0. Tallassee Ferry has a mix of two versions and Sequatchie Point has a hole, though both add up to a whole file (access log). Both need the full pack.
- The Night Freight sound packs contain the old click, shown by checksum (pack\_contents.csv against master\_files.xlsx), while the production log says the show is sorted. A professional has every pack holder swap the file and asks for a rebuild.
- The whole send does not fit in June's transfer allowance (Marvin's email, file sizes, need dates). A professional patches where possible and dates the packs not needed until mid-July for July 1.
- Several failures would repeat on a resend: session limit on slow lines, FAT32 flash drive, Mac-only MainStage, a line that keeps dropping (tickets plus log plus trade knowledge). Each needs its own remedy.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Files fetched only by mail security scanners are marked as not delivered. | Status workbook shows these 17 files at 8 schools as not received although the portal says Downloaded: Bonne Idee SCR, REH; Quitman Pass CLK, SND; Ten Mile SCR; Pecan Gap CLK, SND; Flat River CLK; Big Sunflower SCR, REH, CLK, SND; Bogue Falaya SCR, REH, CLK, SND; Big Cypress CLK. The basis given is a Microsoft or Proofpoint fetch within about four minutes of mailing. Lake Corsair, whose traffic comes through Zscaler, is correctly shown as having its files. |
| c2 | 10 | Finds all seven schools holding a complete old Meridian Line sound pack and sends them the patch. | These seven hold a complete version 1.0 (7,456,975,669 bytes) and get CB26-02\_SND\_patch\_1.0-1.1.zip: Cypress Landing, Haralson Mill, Rock Elm, Pointe Aux Herbes, Caney Lake, Blackland Central, Anahuac Bend. The last three downloaded AFTER the June 3 2:20 pm fix and still got the old file from a delivery server's stored copy. San Bernard Valley, Wolf Bayou, Osage Bluff and Red Oak Trace are shown as already having 1.1 and are sent nothing. |
| c3 | 8 | Tallassee Ferry and Sequatchie Point are found to have unusable Meridian packs and get the full pack. | Tallassee Ferry: first 5,661,150,000 bytes came from 1.0 and the rest from 1.1, so the bytes add up to a full file but it is a corrupt mix; nobody had complained. Sequatchie Point: bytes sent add up to about 103 percent, but one of 16 segments was cut short and another was sent twice, so there is a hole. Both get the full CB26-02\_SND.zip and not the patch. |
| c4 | 8 | Sorts Night Freight click tracks into old and fixed, though both versions are the same size. | Old click, send the fixed one (9): Dry Prong Central, Chattooga Ridge, Bluebonnet Trail, Ouachita Narrows, Caddo Prairie, Sangamon Flats, Matagorda Reach, Vermilion Cove, Tallow Branch. Already fixed (4): Cimarron Junction, Lone Pecan, Lookout Shoals, Noxapater Creek. Ouachita Narrows, Caddo Prairie and Matagorda Reach downloaded after the fix but got a stored old copy. Flat River has no click at all. The basis given is download time plus server location and cache result. |
| c5 | 10 | Finds the bad click inside every Night Freight sound pack and tells every holder how to fix it. | Says the Night Freight MainStage and Live packs still contain the old click (click\_master.wav in the pack matches the checksum of click 1.0), contrary to the production log. All 12 pack schools are told to rename the fixed click click\_master.wav and put it in the pack's Media folder in place of the old one: the 10 that have the pack (including Cimarron Junction, Lone Pecan, Lookout Shoals and Noxapater Creek, whose loose click is already right) plus Flat River and Tallow Branch. Zachary is asked for a rebuilt pack after June 17. |
| c6 | 10 | Works out June transfer left and splits large sends between June and July by need date. | Room for this send in June is about 72.5 GB (1,000 - 543.2 - 21 days x 18.3). Sending everything needs about 111 GB, so it will not fit. Every sound pack needed in June goes in the June send (total about 57 to 70 GB with some room left for repeat downloads). Packs not needed until July 13 or later are dated July 1 or after: Magnolia Fork, Sequatchie Point, Gasconade, Coldwater Bend, Tallow Branch, Big Sunflower, Moccasin Bend, and Post Oak Grove if sent. One or two of these in June is fine if the total still fits. |
| c7 | 12 | Five schools whose trouble a plain resend would not cure each get the right remedy. | (1) Sabine Ridge: slow line hits the 60-minute session; session\_minutes 90 or more, or segments. (2) Bayou Scie: 1.1 Mbps with the network off 5 pm to 7 am cannot pull 6.07 GB (about 12 hours) in one day; send the 2 GB segments .001 to .004 with session of about 300 minutes or more. (3) Cotton Gin Road: the download was good; the flash drive is FAT32 with a 4 GB file limit; reformat as exFAT, no resend. (4) Gasconade: MainStage does not run on Windows; send SND-LIVE and not the patch. (5) Tensas Bend: Windows only; send SND-LIVE in June. About 2.4 points each. |
| c8 | 7 | Handles the Cartographer movement 3 schools correctly and answers Deepa's question. | Memo tells Deepa that only Marrowbone really has movement 3 without a number (score and rehearsal audio, downloaded June 2). Bogue Falaya's copies went only to a mail scanner and South Bistineau opened nothing. Marrowbone is told to stop using movement 3 and its unused sound pack link is closed. Bogue Falaya and South Bistineau get the M1-2-4 score and rehearsal packs plus the click, no sound pack. Big Sunflower is cleared (TG-26-0433) and gets everything. |
| c9 | 5 | Picks out what cannot wait for Monday at 9 and asks Marvin to key it by Friday 3 pm. | Memo asks Marvin to key in by Friday June 12, 3 pm: Flat River's click and sound pack (its percussion camp starts Monday June 15), and closing Marrowbone's live sound pack link (its director says he will download it this week). Flat River's pack goes as 2 GB segments, or with a long session and a download manager that resumes, because its line drops every few minutes. |
| c10 | 4 | Links are sent behind the button page so mail scanners cannot use them up. | button\_page is Y on every SEND row, or at least on every school where a Microsoft or Proofpoint scanner fetched links on June 1, and the memo or workbook says this is why. |
| c11 | 4 | Closes links that should not stay open, and treats each school fairly. | REVOKE rows for Guadalupe Breaks' sound pack (H57KBQCUX; four full copies through four different regions), Kettle Creek's four links (refunded), and Post Oak Grove's sound pack (4M64DUFKM). Guadalupe Breaks is asked about it without being accused. Post Oak Grove's departed director is refused, because the license is the school's, and the pack waits for a new school contact. |
| c12 | 4 | portal\_load.csv would load: it meets every rule in the portal spec. | Header has the 11 columns in the spec's order. SEND rows use exact server file names, real account, order and link numbers, times with an offset, lifetime 168 or less, session 15 to 720, attempts 1 to 10. Add-on rows use orders 26-2417 (Teague Crossing) and 26-2423 (Loggy Creek). NOTE and REVOKE rows leave the right cells blank. Every msg\_code has a message in the Word file. |
| c13 | 6 | Messages are short, kind and tell a band director exactly what to do on a phone. | Each message says what is wrong in plain words, which file to take, what to do with it step by step, and when. The Meridian and Night Freight messages say how to tell a good copy from a bad one (exact size for Meridian; checksum or listening into F in Coupling for the click, since size is the same). No cache, 403 or ASN talk. Schools waiting until July 1 are told the date. Marrowbone's is firm but not threatening. |
| c14 | 4 | Memo gives the true delivery position and changes that would stop this happening again. | States the gap between 95 percent and reality: about 187 of 256 files owed are good (about 73 percent), or a clearly defined figure within three points. Asks for a new file name for every new version (or clearing the delivery servers' stored copies on replacement), and for Downloaded to count complete human downloads only. |

Fatal mistakes:

- The load file sends any Cartographer file containing movement 3 (full SCR, full REH, or a sound pack) to Bogue Falaya, South Bistineau or Marrowbone.
- Delivery status is taken from the portal's Downloaded flag, so schools that received nothing are reported as served.
- The load file schedules more than about 80 GB in June without saying so, which would stop all downloads and store previews until July 1.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
