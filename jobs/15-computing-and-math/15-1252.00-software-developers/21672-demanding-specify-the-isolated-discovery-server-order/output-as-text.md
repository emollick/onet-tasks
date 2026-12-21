# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SSL-2291\_harbor\_equipment\_memo.docx

[Open the file](output/SSL-2291_harbor_equipment_memo.docx) · Word document, 39 KB

**Memo: equipment for the Lackawanna Harbor matter**

To: Cheryl Wright From: Dev queue, ticket SSL-2291 Date: December 14, 2026

**Order a 24-core server and the parts in the workbook, for \$53,872.58 with freight and tax.** That is \$627.42 under the client's \$54,500. It has the first tranche loaded about January 26, three days before Marcus's date. Joyce's bundle is not the right answer: several parts do not meet paragraph 9 of the Protective Order, and with the OCR software it goes over the limit. **Before you sign on Thursday, the certificate numbers for five encrypting products have to be checked** (see the last section).

#### What we're buying

| **What**                                    | **Main parts**                                                         | **Amount**      |
|---------------------------------------------|------------------------------------------------------------------------|-----------------|
| Server, controller, memory, 3-year warranty | CV-R24, RC-480, 256 GB, WR-3N, WR-KD                                   | \$16,076        |
| Encrypted drives inside it                  | 7 x 16 TB disk, 2 x 3.84 TB flash, boot kit                            | \$7,770         |
| Backup                                      | Tape drive, adapter, 10 tapes, cleaning tape, case, VaultLine software | \$8,083         |
| Production drives                           | 6 x 4 TB keypad drives (two parties, three productions)                | \$2,832         |
| Battery unit and closed network             | UP-2200, 8-port switch, cables                                         | \$1,939         |
| Review seats and logins                     | 2 computers, 2 4K monitors, 10 security keys                           | \$2,926         |
| Windows Server and user licenses            | 24 cores, 10 users                                                     | \$2,222         |
| OCR software (Lectoris)                     | 3 core packs, offline key                                              | \$7,305         |
| Freight, one order                          | Scajaquada                                                             | \$385           |
| Sales tax, 8.75% on all of it               |                                                                        | \$4,334.58      |
| **Total we really pay**                     | **Scajaquada \$45,928.39, Lectoris \$7,944.19**                        | **\$53,872.58** |

#### Why this server

The first tranche is the hard one: about 4.4 million page images, of which 2 million need OCR. Ama's tests give these dates if both orders go out Thursday.

| **Server**              | **First tranche loaded** | **Whole order** | **Verdict**                                    |
|-------------------------|--------------------------|-----------------|------------------------------------------------|
| R16H, 16 cores          | February 5               | \$48,509        | A week late                                    |
| R24, 24 cores           | January 26               | \$53,873        | In time and under the limit                    |
| R32, 32 cores (Joyce's) | January 24               | \$60,113        | In time, \$5,613 over                          |
| R64, 64 cores           | Not tested               | \$83,353        | Needs 240 volts, which the floor does not have |

The workstation and the refurbished server cannot lock encrypted drives. A leased server has to go back, and the client is to own the equipment. Cheaper unencrypted drives with software encryption would slow the R24 enough to miss January 29. For backup, tape costs about \$6,700 with its drive; portable encrypted drives for the same three sets would cost \$14,400.

#### What's wrong with Joyce's bundle

- **Encryption.** The flash and boot drives have none. The 12 TB drives and the 2 TB production drives are validated to the older standard, FIPS 140-2. Those validations stopped being active after September 21, 2026, and her compliance sheet is from August. (That date is from NIST's published schedule. I could not get online to check the list itself.) The controller she quoted also leaves encrypted drives unlocked.

- **Custody.** Her warranty sends failed drives back to her. Paragraph 9(h) forbids that, so we add the Keep Your Drive option.

- **Size.** Memory is too small for the 36 x 48 drawings (192 GB; her server needs 227). One tape holds 18 TB of our data, not 45, so each backup takes three tapes and the three sets take nine.

- **Fit.** The battery unit's plug does not fit any outlet on our floor, and the Windows license covers half the server.

- **Cost.** Her quote is \$41,254. With tax and OCR for 32 cores it is \$55,287, before fixing any of this.

#### What we're going without

- **A second server.** About \$35,100 more, and the server room's one circuit cannot safely carry it. Instead, two disks can fail without losing data, a spare disk takes over by itself, repair is next business day, and there is a full backup every week.

- **Helping with Marcus's other matters.** Paragraph 9(a) does not allow it, even in slow weeks, until the case is over and the final certificate is given.

- **4K monitors for everyone.** Ngozi's two drawing seats each get one. A pair at all six seats would cost \$4,328 more.

- **Using all seven spare computers.** Three have processors too old for Windows 11 support, which paragraph 9(f) requires. We use four and buy two. Marcus and Tuan have logins but no seat of their own. One could be added by giving up the spare disk, for \$171 more in total.

#### What could still bite us

- **The certificates.** We have only Joyce's word, four months old, that the five encrypting products are validated. Paragraph 9(d) looks at the day we switch them on. Tuan should get the numbers from Joyce and look them up on NIST's public list by Wednesday, then again before case data goes on. Deepa should not sign the statement to the court until then. Tuan should also ask Joyce whether the controller saves its cache to flash when the power fails. If it does, we turn write caching off.

- **Late delivery.** The server is due January 7. One business day late still works. Two does not, because a weekend falls in between. Joyce must have the order by close of business Friday, when her prices also expire.

- **One server, running day and night.** The plan assumes 70% of test speed, as on our last three matters. Below about 58% we miss January 29. A breakdown of more than three days would do the same.

- **No room for extras.** A second order costs \$385 in freight alone. If Kessel & Vail wants its own copy of each production, that is \$1,540 more and does not fit. The OCR license runs 12 months; a renewal is not in this figure.

- **The source media arriving January 8.** Once here they come under paragraph 9 too. We need Deepa to tell us how they are encrypted. They cannot simply be sent back afterwards.

The workbook has the sizing, the order list, the item-by-item paragraph 9 sheet, and my assumptions.

## SSL-2291\_harbor\_equipment\_workbook.xlsx

[Open the file](output/SSL-2291_harbor_equipment_workbook.xlsx) · Excel workbook, 90 KB

**Sheet: Summary**

| Lackawanna Harbor: what to buy |   |   |   |   |
|---|---|---|---|---|
| Ticket SSL-2291. For Cheryl Wright. The sizing is on sheets 1 to 3, in order; each one feeds the next. |   |   |   |   |
| Order the 24-core R24 server and the parts on the Order list. Do not sign Joyce's bundle as quoted. Before you sign, the five encryption certificates have to be checked (Paragraph 9 sheet, part 2). |   |   |   |   |
| Money | Amount |   |   |   |
| PO 1, Scajaquada, with freight and tax | 45928.4 |   |   |   |
| PO 2, Lectoris, with tax | 7944.19 |   |   |   |
| What we really pay | 53872.6 |   |   |   |
| Client's limit | 54500 |   |   |   |
| Left under the limit | 627.42 |   |   |   |
| Does it work? | What we need | What we get | Result | Where from |
| Tranche A loaded by the end of | 2027-01-29 | 2027-01-26 21:37 | OK | Sheet 2. Starts January 12 |
| Tranche B loaded by the end of | 2027-03-12 | 2027-02-05 00:33 | OK | Sheet 2 |
| Tranche C loaded by the end of | 2027-04-16 | 2027-02-10 17:28 | OK | Sheet 2 |
| Memory, GB | 202.12 | 256 | OK | Sheet 3. All 24 workers on the biggest drawings |
| Big array, TB | 53.8231 | 64 | OK | Sheet 3. Under 80% full with all three tranches |
| Flash, TB | 2.1783 | 3.84 | OK | Sheet 3 |
| Backup tapes | 9 | 10 | OK | Sheet 3. Three full sets and a spare tape |
| Power on the circuit, watts (limit / ours) | 1920 | 1372 | OK | Sheet 3. Includes the old rack |
| Battery minutes at full load | 14 | 19.49 | OK | Sheet 3 |
| Total against the limit | 54500 | 53872.6 | OK | Order list |
| Sheet | What is on it |   |   |   |
| Order list | Part numbers, quantities, prices, arrival dates and the total, split into the two POs |   |   |   |
| Paragraph 9 | For Deepa: each clause, then each item |   |   |   |
| 1 Pages | From the collection list to pages |   |   |   |
| 2 Speed and dates | From pages to hours to calendar dates |   |   |   |
| 3 Capacity | Memory, storage, tapes, production drives, power, seats |   |   |   |
| 4 Server options | The six servers side by side |   |   |   |
| 5 Joyce quote | Her bundle line by line |   |   |   |
| 6 Left out | Second server, other matters, monitors and more, with costs |   |   |   |
| 7 Assumptions | What I assumed and what is still open |   |   |   |
| Data sheets | Prices, collection list and benchmark runs, copied from the files |   |   |   |

**Sheet: Order list**

| Order list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Two purchase orders, both to go out Thursday, December 17, 2026. Prices are from the price book and the Lectoris list; freight and 8.75% sales tax are included at the bottom. |   |   |   |   |   |   |   |
| PO 1: Scajaquada Systems, Inc., attention Joyce Grant. She must have it by close of business Friday, December 18. |   |   |   |   |   |   |   |
| Part | What it is | Qty | Price each | Amount | Lead, business days | At our door by end of | What it is for, and why this many |
| CV-R24 | Corvane R24 server, 24 cores, 8 + 4 drive bays, two power supplies, rails | 1 | 9480 | 9480 | 8 | 2027-01-07 | The cheapest tested server that loads tranche A in time |
| MEM-32R | 32 GB server memory module | 8 | 612 | 4896 | 4 | 2026-12-23 | 256 GB. The big drawings need 202 GB at full speed. All eight slots filled |
| RC-480 | Drive controller with key management (replaces RC-400) | 1 | 465 | 465 | 5 | 2027-01-04 | Turns on the locking in the encrypted drives. The standard controller leaves them unlocked. Must be ordered with the server |
| HD-16S | 16 TB encrypted hard drive | 7 | 628 | 4396 | 7 | 2027-01-06 | Six in RAID 6 for 64 TB usable, plus one hot spare that takes over by itself |
| NV-38S | 3.84 TB encrypted flash drive | 2 | 1390 | 2780 | 6 | 2027-01-05 | Mirrored pair for scratch space, database and search index |
| BT-2S | Boot kit, two 480 GB encrypted drives | 1 | 594 | 594 | 6 | 2027-01-05 | Windows writes page files and temporary copies here, so it has to be encrypted too |
| TD-9H | LTO-9 tape drive, external | 1 | 5180 | 5180 | 7 | 2027-01-06 | Weekly full backup. We use it only as a writer; the encryption is done by BK-VL before data reaches it |
| HBA-8E | Adapter card for the tape drive | 1 | 372 | 372 | 4 | 2026-12-23 | The tape drive needs it |
| TM-9 | LTO-9 tape, 18 TB real capacity | 10 | 104 | 1040 | 3 | 2026-12-22 | Three sets of three, plus one spare |
| TM-CL | Cleaning tape | 1 | 62 | 62 | 3 | 2026-12-22 | Keeps the drive reading and writing |
| TC-10 | Locking transport case, 10 tapes | 1 | 89 | 89 | 3 | 2026-12-22 | For the weekly trip to 40 Court Street |
| BK-VL | VaultLine Server backup software | 1 | 1340 | 1340 | 1 | 2026-12-18 | Encrypts every backup with a module on the current standard. Installs without the internet |
| PD-4S | 4 TB keypad-encrypted USB drive | 6 | 472 | 2832 | 4 | 2026-12-23 | Three productions x two receiving parties. Each party keeps its drive |
| UP-2200 | Battery unit (UPS), 2200 VA, 20-amp plug | 1 | 1695 | 1695 | 3 | 2026-12-22 | About 19 minutes at full load, and it fits our outlet. Shutdown cable is included |
| SW-8 | 8-port network switch | 1 | 148 | 148 | 2 | 2026-12-21 | The closed network: six seats and the server use seven ports. No internet link |
| CB-KIT | Network cable kit | 1 | 96 | 96 | 2 | 2026-12-21 | Patch cables for the seats. Tuan runs the 80 ft link |
| PC-M5 | Desktop, Windows 11 Pro | 2 | 785 | 1570 | 4 | 2026-12-23 | Four of our spares can take Windows 11; six seats are needed |
| MN-27K | 27 in 4K monitor | 2 | 398 | 796 | 3 | 2026-12-22 | One for each of the two drawing seats |
| SK-5 | Hardware security key | 10 | 56 | 560 | 2 | 2026-12-21 | Nine people with logins, plus one spare |
| WS25-16 | Windows Server 2025 Standard, 16 cores | 1 | 1176 | 1176 | 1 | 2026-12-18 | Every core has to be licensed: 16 here |
| WS25-2 | Windows Server 2025 Standard, 2 more cores | 4 | 147 | 588 | 1 | 2026-12-18 | and 8 here, for 24 |
| WSC-U5 | Windows Server user licenses, pack of 5 | 2 | 229 | 458 | 1 | 2026-12-18 | Nine named people; they come in fives |
| WR-3N | Server warranty, 3 years, next business day on site | 1 | 890 | 890 | 1 | 2026-12-18 | Our only safety net for parts with one server. Covers the drives inside |
| WR-KD | Keep Your Drive option | 1 | 345 | 345 | 1 | 2026-12-18 | Failed drives stay here, as paragraph 9(h) requires. Can only be bought with the server |
| FREIGHT | Flat freight, one order | 1 | 385 | 385 |   |   | Flat for one order, so put everything on it. A second order costs another \$385 |
| PO 1 before tax |   |   |   | 42233 |   |   |   |
| Sales tax, 8.75% |   |   |   | 3695.39 |   |   |   |
| PO 1 total |   |   |   | 45928.4 |   |   |   |
| PO 2: Lectoris (OCR software). Put both lines on one order, because the key is programmed with the licenses. |   |   |   |   |   |   |   |
| Part | What it is | Qty | Price each | Amount | Lead, business days | At our door by end of | What it is for, and why this many |
| LX-C8 | OCR license, 8-core pack, 12 months | 3 | 2280 | 6840 | 7 | 2026-12-29 | All 24 cores must be covered. Cheaper than buying by the page (sheet 1) |
| LX-HK | Offline hardware key | 1 | 465 | 465 | 7 | 2026-12-29 | Lets the OCR software run with no internet connection |
| PO 2 before tax |   |   |   | 7305 |   |   |   |
| Sales tax, 8.75% |   |   |   | 639.19 |   |   |   |
| PO 2 total |   |   |   | 7944.19 |   |   |   |
| What we really pay, both orders |   |   |   | 53872.6 |   |   |   |
| Client's limit (Deepa, December 10) |   |   |   | 54500 |   |   |   |
| Left under the limit |   |   |   | 627.42 |   |   |   |

**Sheet: Paragraph 9**

| How the equipment meets paragraph 9 of the Protective Order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lackawanna Harbor Constructors v. Erie Basin Terminal Partners, No. 1:26-cv-09971, Dkt. 41. Prepared for Kessel &amp; Vail LLP. |   |   |   |   |   |   |   |
| Please read first: five of the items below do the encrypting. Scajaquada's sheet of August 14, 2026 lists all five as validated to FIPS 140-3, active. That is the supplier's word and it is four months old. Nobody has yet checked NIST's own list. Please do not sign the statement to the court until … |   |   |   |   |   |   |   |
| Part 1. Paragraph 9, clause by clause |   |   |   |   |   |   |   |
| Clause | How it is met |   |   | What Swan Street still has to do |   |   |   |
| 9(a) Dedicated | All servers, storage and backup equipment are bought new for this case. The existing Swan Street server is not used. The client owns the equipment at the end. |   |   | Use it for nothing else until the paragraph 16 certificate is given. That includes quiet weeks. |   |   |   |
| 9(b) Isolation | One server, six review computers and one switch form a network of their own. No firewall or router is bought because there is nothing to connect to. The OCR software uses an offline key and the backup software activates offline. |   |   | Never connect it to the office network. Turn off or remove wireless in all six computers. Bring in updates by hand on checked media. Leave the spare network ports empty. |   |   |   |
| 9(c) No cloud | Processing, review, OCR and backup all run in our own rooms. |   |   | Nothing. |   |   |   |
| 9(d) Encryption | Every drive in the server, including the one Windows runs from, encrypts itself. The RC-480 controller locks them. Backups are encrypted in software before they reach a tape. Production drives encrypt themselves. |   |   | Fill in the certificate numbers (part 2). Turn on drive locking before any case data arrives. Keep the keys and passphrases away from the drives and tapes. Confirm the controller cache question in part 2. |   |   |   |
| 9(e) Access | Nine named people, each with an account and a physical security key. One spare key. |   |   | Set up one account for each person. No shared or generic logins, the server administrator included. |   |   |   |
| 9(f) Workstations | Two new computers and four existing ones, all on Windows 11 with processors that Microsoft supports. Three other spares were rejected because theirs are too old. The kiosk image writes nothing to the local disk, so 9(d) does not apply to them. |   |   | Wipe and re-image the four existing ones (SS-014, SS-015, SS-019, SS-021), keep all six for this case, and install security updates. |   |   |   |
| 9(g) Backup | Three sets of three tapes. One set is being written while the two most recent stay whole, one here and one in the Kessel &amp; Vail vault at 40 Court Street, Buffalo, in Erie County. A full backup takes about 40 hours. |   |   | Back up everything at least every seven days. Take the newest set to the vault and bring back the older one. Lock our set in the server room. |   |   |   |
| 9(h) Custody | Keep Your Drive means a failed drive is not returned to Scajaquada. Only backup tapes and production drives ever leave. |   |   | List every drive and tape by serial number on arrival. Nothing is thrown out, returned or repaired off site without a NIST 800-88 wipe or destruction and a certificate. This covers the source media too. |   |   |   |
| 9(i) Premises | Server, drives and tapes are in the existing locked server room, which has an entry log. |   |   | Keep the log going. |   |   |   |
| 11 Productions | Six encrypted 4 TB drives: two opposing parties, three productions. Each party keeps its drive. |   |   | Hand delivery or tracked courier. Send the PIN separately. |   |   |   |
| Part 2. Every item we are buying |   |   |   |   |   |   |   |
| Part and quantity | Item | Will it hold Protected Material? | How it squares with paragraph 9 | Module standard (supplier, Aug 14) | CMVP certificate number (to fill in) | Active on NIST list, date checked | Result |
| CV-R24 x 1 | Server | In its drives (listed below) | 9(a) new and for this case only. 9(i) locked room |   |   |   | Meets |
| MEM-32R x 8 | Memory | Only while switched on | Not a permanent medium, so 9(d) does not apply |   |   |   | Meets |
| RC-480 x 1 | Drive controller | In its cache | 9(d): locks the encrypted drives; the key is not kept in clear text on them |   |   |   | Meets, once Scajaquada confirms the cache is not saved to flash on power loss, or write caching is turned off |
| HD-16S x 7 | Hard drives | Yes | 9(d): AES-256 in the drive. 9(h): stay here if they fail | FIPS 140-3, level 2 |   |   | Meets 9(d) once the certificate is confirmed |
| NV-38S x 2 | Flash drives | Yes | 9(d): AES-256 in the drive. Holds scratch, database and index | FIPS 140-3, level 2 |   |   | Meets 9(d) once the certificate is confirmed |
| BT-2S x 1 | Boot drives | Yes, briefly (page file, crash dumps, temporary files) | 9(d): AES-256 in the drive. "However short a time" brings this one in | FIPS 140-3, level 2 |   |   | Meets 9(d) once the certificate is confirmed |
| TD-9H x 1 | Tape drive | Passes through, already encrypted | 9(a), 9(g). Its own encryption is FIPS 140-2 and is not relied on | Not relied on |   |   | Meets |
| HBA-8E x 1 | Adapter card | Passes through | 9(a) |   |   |   | Meets |
| TM-9 x 10 | Backup tapes | Yes | 9(d) and 9(g): everything on them is encrypted by BK-VL first | See BK-VL |   |   | Meets, with BK-VL |
| TM-CL x 1 | Cleaning tape | No | No data on it |   |   |   | Meets |
| TC-10 x 1 | Transport case | Carries tapes | 9(g): locked on the way to the vault |   |   |   | Meets |
| BK-VL x 1 | Backup software | Encrypts it | 9(d): AES-256 before data leaves the server. 9(b), 9(c): offline, no cloud | FIPS 140-3, level 1 |   |   | Meets 9(d) once the certificate is confirmed |
| PD-4S x 6 | Production drives | Yes | 9(d), 11: AES-256 in the drive, keypad PIN, one for each party and production | FIPS 140-3, level 3 |   |   | Meets 9(d) once the certificate is confirmed |
| UP-2200 x 1 | Battery unit | No | Not data equipment. Gives time for a clean stop |   |   |   | Meets |
| SW-8 x 1 | Network switch | Passes through | 9(b): its own switch, joined to nothing else |   |   |   | Meets |
| CB-KIT x 1 | Network cables | Passes through | 9(b): used on this network only |   |   |   | Meets |
| PC-M5 x 2 | Review computers | On screen only | 9(f): new, supported Windows 11, nothing written to the local disk |   |   |   | Meets |
| MN-27K x 2 | Monitors | On screen only | No storage |   |   |   | Meets |
| SK-5 x 10 | Security keys | No | 9(e): the physical authenticator |   |   |   | Meets |
| WS25-16 x 1 | Windows Server | No | Supported release. Its own disk encryption is not relied on |   |   |   | Meets |
| WS25-2 x 4 | Windows Server, extra cores | No | As above |   |   |   | Meets |
| WSC-U5 x 2 | User licenses | No | 9(e): one license for each named person |   |   |   | Meets |
| WR-3N x 1 | Warranty | No | 9(h): allowed only together with WR-KD |   |   |   | Meets, with WR-KD |
| WR-KD x 1 | Keep Your Drive | No | 9(h): failed drives are never sent back |   |   |   | Meets |
| LX-C8 x 3 | OCR software | Processes it | 9(b), 9(c): runs on our server, offline |   |   |   | Meets |
| LX-HK x 1 | OCR offline key | No | 9(b): no need to contact the maker over the internet |   |   |   | Meets |
| Part 3. Encrypted products we turned down, in case the defendants ask |   |   |   |   |   |   |   |
| Part | Product and status |   |   | Why not |   |   |   |
| HD-12F, NV-38F, PD-2, NAS-8 | 12 TB drive, 3.84 TB flash, 2 TB keypad drive, storage box. FIPS 140-2, "validated, active" on August 14, 2026 |   |   | FIPS 140-2 validations moved to NIST's historical list after September 21, 2026. They would not be active on the day we start. |   |   |   |
| NV-76P | 7.68 TB flash. FIPS 140-3, "Modules in Process" |   |   | Not validated yet. The maker expects it in 2027. |   |   |   |
| HD-20S | 20 TB drive. FIPS 140-3, active |   |   | Compliant, but backordered until about February 1. |   |   |   |
| Windows disk encryption | Comes with Windows Server |   |   | Scajaquada has not assessed it, and it slows the work too much to meet January 29. |   |   |   |

**Sheet: 1 Pages**

| 1. How many pages the machine has to handle |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item counts come from the collection list, the rates from Kessel &amp; Vail's sampling. Yellow cells are inputs; everything else is calculated. |   |   |   |   |   |   |   |   |
| What was collected (items) |   |   |   |   |   |   |   |   |
| Category | Code | Tranche A | Tranche B | Tranche C | Total | Kept after cull | Pages per kept item | How it is produced (ESI Order, Dkt. 42) |
| E-mail | EML | 900000 | 760000 | 610001 | 2270001 | 0.34 | 2.4 | Page images; text already there, no OCR |
| Office files | OFF | 160001 | 118001 | 92000 | 370002 | 0.41 | 7.8 | Page images; 3% need OCR |
| PDF other than drawings | PDF | 331000 | 236002 | 171000 | 738002 | 0.52 | 11.6 | Page images; 47% need OCR |
| Hard copy scans | HCP | 150001 | 64001 | 38000 | 252002 | 1 | 6.4 | Page images; all need OCR |
| Spreadsheets | XLS | 95999 | 81001 | 58000 | 235000 | 0.44 | 1 | Native, with one slip sheet each (5.1, 5.2). The 38.2 printed pages per file in the sampling do not apply |
| Drawings | DRW | 81000 | 52000 | 27000 | 160000 | 0.71 | 1.3 | One full-size color image per sheet (4.3), and every sheet is OCRed (6.3) |
| Photographs | PHO | 120000 | 93000 | 61000 | 274000 | 0.58 | 1 | One color image each, no OCR (6.4) |
| Video and audio | VID | 2100 | 1800 | 1500 | 5400 | 0.83 | 1 | Native, with one slip sheet each |
| BIM models and databases | MDL | 1901 | 1300 | 800 | 4001 | 0.9 | 1 | Native, with one slip sheet each |
| Total |   | 1842002 | 1407105 | 1059301 | 4308408 |   |   |   |
| Sampling shares |   |   |   |   |   |   |   |   |
| Category | Code | Pages with color | Pages needing OCR |   |   |   |   |   |
| E-mail | EML | 0.06 | 0 |   |   |   |   |   |
| Office files | OFF | 0.17 | 0.03 |   |   |   |   |   |
| PDF other than drawings | PDF | 0.21 | 0.47 |   |   |   |   |   |
| Hard copy scans | HCP | 0.04 | 1 |   |   |   |   |   |
| Drawing sheets that are 24 x 36 in |   | 0.62 |   |   |   |   |   |   |
| Drawing sheets that are 36 x 48 in |   | 0.38 |   |   |   |   |   |   |
| Pages to process |   |   |   |   |   |   |   |   |
| Job |   | Tranche A | Tranche B | Tranche C | Total |   |   | How |
| Black and white letter pages, with slip sheets |   | 3,659,640.34 | 2,452,307.37 | 1,787,914.33 | 7,899,862.03 |   |   | Kept items x pages x share without color, plus one slip sheet for each native file |
| Color letter pages, with photographs |   | 658335 | 470635 | 341599 | 1,470,568.94 |   |   | Kept items x pages x share with color, plus photographs |
| Drawing sheets 24 x 36 |   | 46353.1 | 29757.5 | 15451 | 91561.6 |   |   | Kept drawings x 1.3 sheets x 62% |
| Drawing sheets 36 x 48 |   | 28409.9 | 18238.5 | 9469.98 | 56118.4 |   |   | Kept drawings x 1.3 sheets x 38% |
| All page images |   | 4,392,738.06 | 2,970,938.10 | 2,154,434.82 | 9,518,110.98 |   |   |   |
| Letter pages to OCR |   | 1,913,755.14 | 1,090,002.53 | 736818 | 3,740,575.98 |   |   | Pages with no extractable text |
| Drawing sheets to OCR |   | 74763 | 47996 | 24921 | 147680 |   |   | Every sheet |
| Pages Lectoris would bill under page packs |   | 2,212,807.14 | 1,281,986.53 | 836502 | 4,331,295.98 |   |   | An image over 11 x 17 in counts as four |
| OCR license: by core or by page? |   |   |   |   |   |   |   |   |
| Choice |   | Packs | Price each | Cost |   |   |   | Why |
| Core packs for the 24-core server |   | 3 | 2280 | 6840 |   |   |   | Buy these. No page limit, so re-running OCR on redacted pages costs nothing more |
| Page packs for this volume |   | 9 | 1490 | 13410 |   |   |   | Costs more before a single page is run twice |

**Sheet: 2 Speed and dates**

| 2. How fast, and is it done in time? |   |   |   |   |   |
|---|---|---|---|---|---|
| Rates are Ama's loaner tests at one worker per physical core, with disks read for real (cached re-runs left out). Hours for image-making and OCR are added, because both use the same workers. |   |   |   |   |   |
| Pages per hour for the whole machine |   |   |   |   |   |
| Job | R16H, 16 cores | R24, 24 cores | R32, 32 cores | R24 with software encryption on scratch | Note |
| Image: black and white letter | 115050 | 138942 | 165473 | 97358.7 | Measured |
| Image: color letter and photos | 52721.5 | 63782.7 | 76049.6 | 44294.1 | Measured |
| Image: 24 x 36 drawing | 4220.67 | 5115.65 | 6005.45 | 3580.11 | R32 estimated: its 64 GB loaner ran out of memory above 16 workers, so the 16-worker rate is scaled up by the letter-page gain from 16 to 32 |
| Image: 36 x 48 drawing | 2077.35 | 2528.48 | 3006.89 | 1778.84 | R24 estimated: the 12-worker rate scaled up by the gain the 24 x 36 drawings showed from 12 to 24. R32 as above |
| OCR: letter | 12752.7 | 15481.2 | 18238.5 | 10845.1 | Measured |
| OCR: 24 x 36 drawing | 1236.08 | 1491.37 | 1783.41 | 1038.31 | R32 estimated: its 64 GB loaner ran out of memory above 16 workers, so the 16-worker rate is scaled up by the letter-page gain from 16 to 32 |
| OCR: 36 x 48 drawing | 616.564 | 734.48 | 870.655 | 517.765 | R24 estimated: the 12-worker rate scaled up by the gain the 24 x 36 drawings showed from 12 to 24. R32 as above |
| Hours for tranche A, the tight one |   |   |   |   |   |
| Job | R16H | R24 | R32 | R24 with software encryption | Pages from sheet 1 |
| Image: black and white letter | 31.8092 | 26.3392 | 22.1163 | 37.5893 | 3,659,640.34 |
| Image: color letter and photos | 12.487 | 10.3215 | 8.6566 | 14.8628 | 658335 |
| Image: 24 x 36 drawing | 10.9824 | 9.061 | 7.7185 | 12.9474 | 46353.1 |
| Image: 36 x 48 drawing | 13.676 | 11.236 | 9.4483 | 15.9711 | 28409.9 |
| OCR: letter | 150.067 | 123.618 | 104.929 | 176.463 | 1,913,755.14 |
| OCR: 24 x 36 drawing | 37.5002 | 31.0809 | 25.9912 | 44.6427 | 46353.1 |
| OCR: 36 x 48 drawing | 46.0778 | 38.6803 | 32.6305 | 54.8703 | 28409.9 |
| Hours at benchmark speed | 302.6 | 250.337 | 211.491 | 357.346 | If nothing ever stopped |
| Share of benchmark speed we really get | 0.7 | 0.7 | 0.7 | 0.7 | Ama's figure from the last three matters |
| Hours on the clock, day and night | 432.285 | 357.625 | 302.13 | 510.494 |   |
| Dates for tranche A |   |   |   |   |   |
| Step | R16H | R24 | R32 | R24 with software encryption | Note |
| Orders go out | 2026-12-17 | 2026-12-17 | 2026-12-17 | 2026-12-17 | The day Cheryl signs |
| Lead time of the server, business days | 12 | 8 | 8 | 8 | The server is the last box to land; our drives and tape drive take 7 days or less |
| Last box lands | 2027-01-13 | 2027-01-07 | 2027-01-07 | 2027-01-07 | Skips weekends and the closure from December 24 to January 1 |
| Full days to set up | 4 | 4 | 4 | 4 | Ama's rule: burn-in, keys, array, install, restore test |
| First real job starts (midnight, start of) | 2027-01-18 | 2027-01-12 | 2027-01-12 | 2027-01-12 | The source media come to us January 8, inside the set-up days |
| Tranche A fully loaded | 2027-02-05 00:17 | 2027-01-26 21:37 | 2027-01-24 14:07 | 2027-02-02 06:29 |   |
| Must be loaded by the end of | 2027-01-29 | 2027-01-29 | 2027-01-29 | 2027-01-29 | Marcus, December 11 |
| Days to spare | -6.0119 | 3.099 | 5.4113 | -3.2706 | Negative means late |
| In time? | LATE | OK | OK | LATE |   |
| Share of benchmark speed needed to make it | 1.0507 | 0.5795 | 0.4896 | 0.8272 | The lower this is, the more room for bad days |
| Tranches B and C on the R24 |   |   |   |   |   |
| Step | Tranche A | Tranche B | Tranche C |   |   |
| Hours at benchmark speed | 250.337 | 153.252 | 95.8376 |   |   |
| Hours on the clock | 357.625 | 218.931 | 136.911 |   |   |
| Starts | 2027-01-12 | 2027-01-26 21:37 | 2027-02-05 00:33 |   | Each tranche starts when the one before is done |
| Fully loaded | 2027-01-26 21:37 | 2027-02-05 00:33 | 2027-02-10 17:28 |   |   |
| Must be loaded by the end of | 2027-01-29 | 2027-03-12 | 2027-04-16 |   | Marcus, December 11 |
| Days to spare | 3.099 | 35.9768 | 65.2722 |   |   |
| What if the last box is late? |   |   |   |   |   |
| Last box lands | First real job | Tranche A loaded | Days to spare | In time? | Note |
| 2027-01-07 | 2027-01-12 | 2027-01-26 21:37 | 3.099 | OK | As planned |
| 2027-01-08 | 2027-01-13 | 2027-01-27 21:37 | 2.099 | OK | One business day late |
| 2027-01-11 | 2027-01-16 | 2027-01-30 21:37 | -0.901 | LATE | Two business days late, because a weekend is in between |
| 2027-01-13 | 2027-01-18 | 2027-02-01 21:37 | -2.901 | LATE | The R16H lead time, for comparison |
| Running two workers per core would add about 10% on letter pages. Ama does not plan on it, so it is not counted here. It is the first thing to try if we fall behind, but not on the big drawings: 48 of those would need more memory than we are buying (sheet 3). |   |   |   |   |   |
| Days Scajaquada is closed |   |   |   |   |   |
| Reason | Date |   |   |   |   |
| Warehouse and carrier closed | 2026-12-24 |   |   |   |   |
| Warehouse and carrier closed | 2026-12-25 |   |   |   |   |
| Warehouse and carrier closed | 2026-12-28 |   |   |   |   |
| Warehouse and carrier closed | 2026-12-29 |   |   |   |   |
| Warehouse and carrier closed | 2026-12-30 |   |   |   |   |
| Warehouse and carrier closed | 2026-12-31 |   |   |   |   |
| Warehouse and carrier closed | 2027-01-01 |   |   |   |   |

**Sheet: 3 Capacity**

| 3. Memory, storage, backup, power and desks |   |   |   |   |   |
|---|---|---|---|---|---|
| Rules are from Ama's sizing notes. TB here is what drive makers mean by it: 1,000 GB. |   |   |   |   |   |
| Memory (GB) |   |   |   |   |   |
| Item | R16H | R24 | R32 | R64 | How |
| Database, review app and cache | 64 | 64 | 64 | 64 | Ama |
| Search index | 40 | 40 | 40 | 40 | Ama |
| Windows, antivirus, backup agent | 24 | 24 | 24 | 24 | Ama |
| Workers (one per core) | 16 | 24 | 32 | 64 |   |
| Each worker on a 36 x 48 sheet | 3.0883 | 3.0883 | 3.0883 | 3.0883 | 0.6 GB, plus four bitmaps of 10,800 x 14,400 pixels at 4 bytes. The benchmark measured about 3.05 |
| Needed if every worker has a 36 x 48 sheet | 177.413 | 202.12 | 226.826 | 325.652 | Any mix can be in flight, and if memory runs out the batch starts again |
| Fitted | 192 | 256 | 256 | 384 | One size of module in every slot: R24 = 8 x 32 GB. Six modules (192 GB) would be too little for the R24 |
| Enough? | OK | OK | OK | OK |   |
| Big array (TB) |   |   |   |   |   |
| Item | Tranche A | Tranche B | Tranche C | Total | How |
| Size on media, as listed (GB) | 6594.6 | 4878 | 3709.8 | 15182.4 | Windows Explorer counts 1 GB as 1,073,741,824 bytes |
| Source as received | 7.0809 | 5.2377 | 3.9834 | 16.302 | Never deleted |
| Expanded working copy | 8.8511 | 6.5471 | 4.9792 | 20.3775 | 1.25 x source |
| Base images | 1.461 | 0.9639 | 0.5691 | 2.994 | 52 / 430 / 9,600 / 19,100 KB a page by type |
| Production sets | 1.5426 | 1.0885 | 0.754 | 3.385 | 45% of base images again, plus 10% of the expanded copy for natives |
| Everything on line together | 18.9356 | 13.8373 | 10.2856 | 43.0585 |   |
| Array size needed, to stay under 80% full |   |   |   | 53.8231 |   |
| Six 16 TB drives in RAID 6 |   |   |   | 64 | Two drives can fail without losing anything. A seventh drive sits ready as a hot spare; the server has 8 bays |
| How full |   |   |   | 0.6728 |   |
| Enough? |   |   |   | OK |   |
| Stress test: every kept native file is produced and every image is endorsed |   |   |   | 0.7754 | This collection is heavy in video and models, so I checked the worst case too. It stays under 80%, and still fits on three tapes a set |
| Flash, mirrored pair (TB) |   |   |   |   |   |
| Item |   |   |   | Size | How |
| Scratch |   |   |   | 1.4 | Ama |
| Database and search index |   |   |   | 0.3427 | 36 KB a page |
| Needed, to stay under 80% full |   |   |   | 2.1783 | Too big for Joyce's 1.92 TB pair |
| Two 3.84 TB drives, mirrored |   |   |   | 3.84 |   |
| Enough? |   |   |   | OK |   |
| Backup tapes |   |   |   |   |   |
| Item |   |   |   | Figure | How |
| One complete backup (TB) |   |   |   | 43.4011 | The array, plus the database and index. Scratch holds only temporary copies |
| One LTO-9 tape holds (TB) |   |   |   | 18 | The "45 TB" on the box assumes the data shrinks 2.5 to 1. Encrypted data and JPEG images do not shrink |
| Tapes in one set |   |   |   | 3 |   |
| Sets |   |   |   | 3 | The last two complete backups must survive while a new one is written: one at 40 Court Street, one here, one being written |
| Tapes needed |   |   |   | 9 | We order one more than this as a spare. Later, one \$104 tape would cost \$385 in freight |
| Hours to write one full set |   |   |   | 40.1862 | At 300 MB a second. Someone has to change the tape twice |
| Same three sets on 8 TB keypad drives (PD-8S) |   |   |   | 14364 | Drives only. Not chosen |
| Tape drive, adapter, tapes, cleaning tape |   |   |   | 6654 | Chosen. The NAS box cannot go to the vault each week, and its own encryption is on the old standard |
| Production drives (TB on each) |   |   |   |   |   |
| Item | Tranche A | Tranche B | Tranche C | Drives | How |
| Size of one production | 1.5426 | 1.0885 | 0.754 |   | From the array table above |
| Worst case: every kept native goes out | 3.5879 | 2.6534 | 2.0612 |   | Still fits on one 4 TB drive each time |
| 4 TB drives needed | 2 | 2 | 2 | 6 | One for each of two receiving parties, for each production (Protective Order 11, ESI Order 10.1) |
| Power, battery and cooling |   |   |   |   |   |
| Item | With the R24 | With the R32 | With a second R24 |   | How |
| Server, every bay filled (W) | 640 | 760 | 1280 |   | Price book maximum |
| Tape drive, switch, console screen (W) | 77 | 77 | 77 |   | Price book maximum |
| Load on the new battery unit (W) | 717 | 837 | 1357 |   |   |
| Old rack at its busiest (W) | 655 | 655 | 655 |   | Tuan's meter, one week |
| Total on the one circuit (W) | 1372 | 1492 | 2012 |   |   |
| Safe steady load (W) | 1920 | 1920 | 1920 |   | 120 V x 20 A, and the usual 80% limit for loads that run all day |
| Circuit OK? | OK | OK | No |   |   |
| Minutes on the 2200 VA battery unit | 19.49 | 16.075 | 7.92 |   | From the UPS sheet, reading between the lines of the table |
| Minutes a clean stop can take | 14 | 14 | 14 |   | Ama. The 1500 VA unit gives about 7 minutes. The 3000 VA unit has a 30-amp plug that fits nothing on our floor |
| Battery OK? | OK | OK | No |   |   |
| Heat, old and new (BTU an hour) | 4681.26 | 5090.7 | 6864.94 |   | The wall unit handles 12,000 |

… (12 more rows in the original file)

**Sheet: 4 Server options**

| 4. Which server, and why not the others |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each column swaps in a different server and whatever has to change with it. Everything else on the order stays the same. |   |   |   |   |   |   |
|   | R24 (chosen) | R16H | R32 (in Joyce's quote) | R64 | T24W workstation | R228 refurbished |
| Server price | 9480 | 8640 | 12350 | 19800 | 4290 | 5150 |
| Cores | 24 | 16 | 32 | 64 | 24 | 28 |
| Memory modules, 32 GB | 8 | 6 | 8 | 12 | n/a | n/a |
| Windows Server licenses | 1764 | 1176 | 2352 | 4704 | n/a | n/a |
| OCR core packs | 6840 | 4560 | 9120 | 18240 | 6840 | 9120 |
| Total for the whole order, with tax | 53872.6 | 48509 | 60112.7 | 83352.5 | not priced | not priced |
| Under the \$54,500 limit? | OK | OK | OVER by \$5,613 | OVER by \$28,853 | n/a | n/a |
| Tranche A loaded (due Jan 29) | 2027-01-26 21:37 | 2027-02-05 00:17 | 2027-01-24 14:07 | not tested | not tested | not tested |
| In time? | OK | LATE | OK | unknown | unknown | unknown |
| Runs on our 120 V circuit? | OK | OK | OK | No, needs 200-240 V | OK | OK |
| Can hold enough memory? | OK | OK | OK | OK | No, 128 GB at most, needs 202 | OK, comes with 256 GB |
| Can lock the encrypted drives? | OK | OK | OK | OK | No, will not take the RC-480 | No, will not take the RC-480 |
| Result | Order this one | Late. Arrives from Reno two weeks into January and is also the slowest | Works, but breaks the limit. Finishes a few days earlier than we need | Cannot be plugged in here, and far over the limit | Fails paragraph 9(d) and runs out of memory. Desktop Windows does not run the OCR engine either | Fails paragraph 9(d). Four OCR packs, 90-day parts warranty, never tested |
| Other routes I ruled out |   |   |   |   |   |   |
| •  Keep cheaper unencrypted drives and encrypt in software: 9(d) needs a validated module, and Scajaquada has not assessed the one in Windows. It also slows the R24 enough to miss January 29 (sheet 2, last column). |   |   |   |   |   |   |
| •  Lease a server: it goes back to Scajaquada at the end, but the client is to own the equipment, and drives may not leave our custody. |   |   |   |   |   |   |
| •  Use the server we already own: it carries other matters, so 9(a) rules it out. It is also about a quarter of the speed of the R24. |   |   |   |   |   |   |
| •  Order 20 TB drives: backordered, about February 1. |   |   |   |   |   |   |
| •  Wait for a bigger circuit: \$2,350, not before February 15. |   |   |   |   |   |   |

**Sheet: 5 Joyce quote**

| 5. Joyce's bundle, line by line |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quotation SQ-61184, December 11, 2026. Every price matches her price book and the addition is right. The trouble is what is in it. |   |   |   |   |   |   |
| Part | What it is | Qty | Price each | Amount | Keep it? | We order instead |
| CV-R32 | R32 server, 32 cores | 1 | 12350 | 12350 | No. Works, but the extra cores add a fourth OCR pack and more Windows licenses, and the corrected order goes over the limit | CV-R24 |
| MEM-32R | 32 GB memory | 6 | 612 | 3672 | No. 192 GB; 32 workers on 36 x 48 drawings need 227 GB. The "under 1 GB" test was on letter pages | 8 modules, 256 GB |
| HD-12F | 12 TB encrypted drive | 6 | 418 | 2508 | No. Validated to FIPS 140-2, which stopped counting after September 21, 2026. In RAID 5, which Ama has ruled out; in RAID 6 it would be 90% full | HD-16S x 7, RAID 6 and hot spare |
| NV-19 | 1.92 TB flash | 2 | 545 | 1090 | No. Not encrypted, and too small to stay under 80% | NV-38S x 2 |
| BT-1 | Boot kit | 1 | 268 | 268 | No. Not encrypted, and Windows writes temporary copies there | BT-2S |
| TD-9H | LTO-9 tape drive | 1 | 5180 | 5180 | Yes. Its own encryption is FIPS 140-2, so we do not rely on it | TD-9H |
| HBA-8E | Tape adapter | 1 | 372 | 372 | Yes | HBA-8E |
| TM-9 | LTO-9 tape | 3 | 104 | 312 | No. One tape holds 18 TB of this data, not 45, so a set takes three tapes | 10 |
| BK-VL | Backup software | 1 | 1340 | 1340 | Yes. This is what makes the backups comply | BK-VL |
| UP-3000 | 3000 VA battery unit | 1 | 1980 | 1980 | No. 30-amp plug; there is no such outlet on the floor | UP-2200 |
| SW-24P | 24-port powered switch | 1 | 689 | 689 | No. We use seven ports and nothing needs powering over the cable | SW-8 |
| PC-M5 | Desktop | 6 | 785 | 4710 | Partly. Four of our spares can be used | 2 |
| MN-27K | 27 in 4K monitor | 6 | 398 | 2388 | Partly. Only the two drawing seats need them | 2 |
| WS25-16 | Windows Server, 16 cores | 1 | 1176 | 1176 | No. Covers half of a 32-core server, and there are no user licenses | WS25-16, WS25-2 x 4, WSC-U5 x 2 |
| WR-3N | Warranty | 1 | 890 | 890 | Partly. "Parts exchange" means failed drives go back to them, which 9(h) forbids | WR-3N with WR-KD |
| PD-2 | 2 TB keypad drive | 6 | 268 | 1608 | No. Also FIPS 140-2 | PD-4S x 6 |
| SK-5 | Security key | 6 | 56 | 336 | Partly. Nine people have logins | 10 |
| FREIGHT | Freight | 1 | 385 | 385 | Yes | Same |
| (missing) | Controller that can lock the drives (RC-480) |   |   |   | The RC-400 in the R32 treats encrypted drives as ordinary ones, so nothing is locked | RC-480 |
| Her total before tax |   |   |   | 41254 |   |   |
| OCR for 32 cores: four packs and the key |   |   |   | 9585 |   |   |
| Sales tax, 8.75% |   |   |   | 4448.42 |   |   |
| Her bundle as quoted, all in |   |   |   | 55287.4 |   |   |
| Over the limit by |   |   |   | 787.42 |   |   |
| Our order with her R32 in it, everything else fixed |   |   |   | 60112.7 |   |   |
| Over the limit by |   |   |   | 5612.65 |   |   |

**Sheet: 6 Left out**

| 6. What we are going without |   |   |   |
|---|---|---|---|
| Costs include 8.75% sales tax. |   |   |   |
| Wish | Extra cost | Total would be | Why not |
| A second server to fail over to, ready to run | 35112.1 | 88984.7 | Far over the limit. It would also overload the one circuit in the server room and cut the battery time below 14 minutes (sheet 3). Instead: two drives can fail without harm, a spare drive takes over by itself, two power supplies, next-day repair, and a weekly backup with a tested restore. |
| The same, without OCR installed on it | 27167.9 | 81040.5 | Still far over, with the same power problem. |
| Using the new server for Marcus's other matters | 0 | 53872.6 | Not a money question. Paragraph 9(a) says this equipment does this case and nothing else until the final certificate, and 9(b) keeps it off every other network. Even in slow weeks. |
| A pair of 4K monitors at all six seats | 4328.25 | 58200.8 | Ten more monitors. The limit leaves room for one. The two drawing seats get theirs. |
| A seventh seat, for Marcus, Tuan or whoever runs the pipeline | 853.688 | 54726.3 | They share a reviewer's seat or use the server console. If you would rather have the seat, give up the hot spare drive for it (next line). |
| Swap the hot spare drive for that seventh seat | 170.738 | 54043.3 | This would fit. I kept the spare drive because everything sits on one server. Tell Joyce before the PO goes if you want the swap. |
| A spare production drive | 513.3 | 54385.9 | This would fit, if you want it. Useful if a drive is lost or damaged, but it would use up most of what is left. |
| Four-hour repair instead of next day | 1707.38 | 55580 | Over the limit. |
| A separate electrical circuit | 2350 | 56222.6 | Not before February 15, so no help for tranche A. (Tax not added.) |
| Also not on the order because we do not need them: a firewall (nothing connects to the internet), an accelerator card (the OCR software does not use one), a network card for the battery unit (it shuts the server down by USB cable), and rack-and-stack service (Tuan can do it). |   |   |   |

**Sheet: 7 Assumptions**

| 7. What I assumed, and what is still open |   |   |   |
|---|---|---|---|
| # | Assumption | If it is wrong | Source |
| 1 | Both vendors receive their orders on Thursday, December 17. | One day later still works. Two business days later does not. | Cheryl's ticket; sheet 2 |
| 2 | Every item takes its full lead time. | Earlier is a bonus. | Price book terms |
| 3 | FIPS 140-2 certificates moved to the historical list after September 21, 2026, so they are no longer active. Joyce's sheet is older than that (August 14). | If one were still active, we would have bought a newer part than we had to. Nothing else changes. | NIST's published transition schedule, from general knowledge. I had no internet to check the list itself |
| 4 | The FIPS 140-3 parts are still active on the day we switch them on. | That item cannot be used. This must be checked before the PO is signed. | Compliance sheet rev C |
| 5 | We get 70% of benchmark speed, day and night. | We make tranche A down to about 58%. | Ama's notes |
| 6 | One worker per core, and the 36 x 48 rate at 24 workers is an estimate. | The estimated jobs are about 50 of the 250 hours. They could take twice as long and we would just make it. | Ama's notes; sheet 2 |
| 7 | Sampling rates are the same in all three tranches. | More pages, longer runs. | Inventory, Sampling sheet |
| 8 | Spreadsheets, databases, models, video and audio each get one slip sheet, not page images. | Printing the spreadsheets instead would add about 3.8 million pages. | ESI Order 5.1 and 5.2 |
| 9 | Sizes in the collection list are Windows gigabytes (1,024-based). | If not, we need about 7% less space. | Inventory, About sheet |
| 10 | Average page sizes are in units of 1,000 bytes. | Under 1% more space. | Ama's notes |
| 11 | Steady load on the circuit should stay under 80% of its rating. | We are at about 57%. | Common electrical practice |
| 12 | Lectoris charges no freight. | \$40 of freight would be \$44 with tax. There is room. | Licensing guide 6, "prepaid courier" |
| 13 | Nine people log in. Each gets one security key and there is one spare. | A tenth person would use the spare key. The user licenses cover ten. | Marcus; Ama's notes |
| 14 | Two copies of each production go out, one for each opposing party. Kessel &amp; Vail has not asked for its own. | A copy for Kessel &amp; Vail means three more 4 TB drives, about \$1,540 with tax. That does not fit. | Protective Order 11; ESI Order 10.1 |
| 15 | Patch cables come from the kit and Tuan has bulk cable for the 80 ft run. | A small local purchase. | Tuan's e-mail |
| 16 | The PC-M5 and its built-in graphics can run a 4K monitor. | Ask Joyce. Not stated in her price book. | Open |
| Open items, in date order |   |   |   |
| # | What | Who and when | Why |
| 1 | Get the certificate number for HD-16S, NV-38S, BT-2S, BK-VL and PD-4S from Joyce, and look each one up on NIST's public list. | Tuan, by Wednesday, December 16, before you sign | 9(d). Fill in the yellow cells on the Paragraph 9 sheet |
| 2 | Ask Joyce whether the RC-480 saves its cache to flash memory when the power fails. | Tuan, by Wednesday, December 16 | If it does, that flash would also come under 9(d), and write caching has to be turned off |
| 3 | Ask for written delivery dates for the server, the drives and the tape drive. | Joyce, when the PO goes out | Only one business day can slip |
| 4 | Sign Exhibit A if that has not been done. | Cheryl, before January 8 | Protective Order 3 |
| 5 | Ask how the source media coming on January 8 are encrypted. Once here they come under paragraph 9, and they cannot go back without being wiped or destroyed with a certificate. | Deepa, before January 8 | 9(d), 9(h); ESI Order 2.2 |
| 6 | Look the certificates up again on the day the server goes into use, and keep a printout. | Tuan, before any case data goes on it, about January 11 | 9(d) is tested on that day |
| 7 | Write down every drive and tape serial number as it arrives. | Tuan, on delivery | 9(h) and 16 |
| 8 | Book the weekly trip to 40 Court Street. | From the first week of processing | 9(g) |

**Sheet: Data prices**

| Prices used |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from Scajaquada's price book of December 11, 2026 and the Lectoris US price list of November 2026. Encryption columns are from Scajaquada's compliance sheet rev C, August 14, 2026. |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Price each | Lead time (business days) | Max watts | Notes | Encryption | Standard | Level | Status on sheet date | Comment |
| CV-R16H | Corvane R16H 2U, one 16-core 4.1 GHz CPU, 8 memory slots on 8 channels, 8 LFF + 4 U.2 NVMe bays, two 1100 W power supplies, RC-400 controller, rails. No memory, drives or OS | 8640 | 12 | 540 | Allocation item, arrives from Reno. Tested as loaner LN-16 |   |   |   |   |   |
| CV-R24 | Corvane R24 2U, one 24-core 3.3 GHz CPU, 8 memory slots on 8 channels, 8 LFF + 4 U.2 NVMe bays, two 1100 W power supplies, RC-400 controller, rails. No memory, drives or OS | 9480 | 8 | 640 | Tested as loaner LN-24 |   |   |   |   |   |
| CV-R32 | Corvane R32 2U, one 32-core 3.0 GHz CPU, 8 memory slots on 8 channels, 8 LFF + 4 U.2 NVMe bays, two 1100 W power supplies, RC-400 controller, rails. No memory, drives or OS | 12350 | 8 | 760 | Tested as loaner LN-32 |   |   |   |   |   |
| CV-R64 | Corvane R64 2U, one 64-core 2.4 GHz CPU, 12 memory slots on 12 channels, 8 LFF + 4 U.2 NVMe bays, two 1600 W power supplies (200-240 V only), RC-400 controller, rails. No memory, drives or OS | 19800 | 15 | 1250 | No loaner available |   |   |   |   |   |
| CV-T24W | Corvane T24W tower workstation, 24-core hybrid CPU (8P+16E), 4 non-ECC DIMM slots, 128 GB maximum, 4 SATA bays, one 750 W power supply, Windows 11 Pro | 4290 | 4 | 610 | Does not take RC-400/RC-480 |   |   |   |   |   |
| CV-R228-RF | Refurbished Corvane R228 2U, two 14-core 2.6 GHz CPUs, 2019 build, 12 LFF bays, 256 GB DDR4 included | 5150 | 3 | 720 | 90-day parts warranty. No WR-series coverage. Built-in controller, does not take RC-400 or RC-480. No loaner |   |   |   |   |   |
| MEM-16R | 16 GB DDR5 ECC registered DIMM for R16H/R24/R32/R64 | 338 | 4 |   | One capacity per server |   |   |   |   |   |
| MEM-32R | 32 GB DDR5 ECC registered DIMM for R16H/R24/R32/R64 | 612 | 4 |   | One capacity per server |   |   |   |   |   |
| MEM-64R | 64 GB DDR5 ECC registered DIMM for R16H/R24/R32/R64 | 1295 | 6 |   | One capacity per server |   |   |   |   |   |
| MEM-32U | 32 GB DDR5 unbuffered DIMM for T24W | 389 | 3 |   |   |   |   |   |   |   |
| RC-400 | RC-400 tri-mode RAID controller, internal, RAID 0/1/5/6/10, 4 GB protected cache. Passes self-encrypting drives through as ordinary drives | 0 | with server |   | Included with R-series servers |   |   |   |   |   |
| RC-480 | RC-480 tri-mode RAID controller, internal, RAID 0/1/5/6/10, 8 GB protected cache, local key management for self-encrypting drives on every internal bay and the M.2 carrier. Replaces RC-400 | 465 | 5 |   | Price is the upgrade at time of order |   |   |   |   |   |
| HBA-8E | SAS host adapter, 8 external ports, for tape and external enclosures | 372 | 4 |   |   |   |   |   |   |   |
| GPU-20A | Accelerator card, 20 GB, 2-slot | 2780 | 10 | 200 | R-series only |   |   |   |   |   |
| HD-12F | 12 TB 7,200 rpm LFF SAS, self-encrypting | 418 | 3 | 9 | See Compliance sheet | AES-256, in drive | FIPS 140-2 | 2 | Validated, active |   |
| HD-16 | 16 TB 7,200 rpm LFF SAS, not self-encrypting | 436 | 3 | 9 |   |   |   |   |   |   |
| HD-16S | 16 TB 7,200 rpm LFF SAS, self-encrypting | 628 | 7 | 9 | See Compliance sheet | AES-256, in drive | FIPS 140-3 | 2 | Validated, active |   |
| HD-20S | 20 TB 7,200 rpm LFF SAS, self-encrypting | 742 | 25 | 9 | See Compliance sheet. Backordered | AES-256, in drive | FIPS 140-3 | 2 | Validated, active |   |
| NV-19 | 1.92 TB U.2 NVMe, mixed use, not self-encrypting | 545 | 3 | 14 |   |   |   |   |   |   |
| NV-38F | 3.84 TB U.2 NVMe, mixed use, self-encrypting | 985 | 3 | 16 | See Compliance sheet | AES-256, in drive | FIPS 140-2 | 2 | Validated, active | Best seller |
| NV-38S | 3.84 TB U.2 NVMe, mixed use, self-encrypting | 1390 | 6 | 16 | See Compliance sheet | AES-256, in drive | FIPS 140-3 | 2 | Validated, active |   |
| NV-76P | 7.68 TB U.2 NVMe, mixed use, self-encrypting | 1615 | 5 | 18 | See Compliance sheet | AES-256, in drive | FIPS 140-3 | 2 | Modules in Process | Manufacturer expects listing in 2027 |
| BT-1 | Boot kit: two 480 GB M.2 on carrier, mirrored, not self-encrypting | 268 | 3 | 8 |   |   |   |   |   |   |
| BT-2S | Boot kit: two 480 GB M.2 on carrier, self-encrypting | 594 | 6 | 8 | See Compliance sheet | AES-256, in drive | FIPS 140-3 | 2 | Validated, active |   |
| NAS-8 | 8-bay network storage appliance, dual 10 GbE, built-in volume encryption, no drives | 2890 | 5 | 120 | See Compliance sheet | AES-256, appliance software | FIPS 140-2 | 1 | Validated, active |   |
| TD-9H | LTO-9 half-height tape drive, external SAS, up to 300 MB/s native. Write up to 45 TB per cartridge with 2.5:1 compression | 5180 | 7 | 45 | See Compliance sheet. Needs HBA-8E | AES-256, in tape drive | FIPS 140-2 | 1 | Validated, active |   |
| TM-9 | LTO-9 data cartridge, 45 TB compressed | 104 | 3 |   | 18 TB native. Labels included |   |   |   |   |   |
| TM-CL | LTO universal cleaning cartridge | 62 | 3 |   |   |   |   |   |   |   |
| TC-10 | Locking transport case, 10 cartridges | 89 | 3 |   |   |   |   |   |   |   |
| BK-VL | VaultLine Server backup software, one server, perpetual with one year of support. Writes disk, tape and removable targets, source-side encryption | 1340 | 1 |   | See Compliance sheet. Installs and activates offline | AES-256, in backup software before data leaves the server | FIPS 140-3 | 1 | Validated, active | Works with any target |
| PD-2 | 2 TB portable USB drive, keypad, hardware encrypted | 268 | 2 |   | See Compliance sheet | AES-256, in drive | FIPS 140-2 | 3 | Validated, active |   |
| PD-4S | 4 TB portable USB drive, keypad, hardware encrypted | 472 | 4 |   | See Compliance sheet | AES-256, in drive | FIPS 140-3 | 3 | Validated, active |   |
| PD-8S | 8 TB portable USB drive, keypad, hardware encrypted | 798 | 4 |   | See Compliance sheet | AES-256, in drive | FIPS 140-3 | 3 | Validated, active |   |
| UP-1500 | UPS 2U line-interactive 1500 VA / 1350 W, plug NEMA 5-15P | 985 | 3 |   | Runtime on UPS sheet |   |   |   |   |   |
| UP-2200 | UPS 2U line-interactive 2200 VA / 1980 W, plug NEMA 5-20P | 1695 | 3 |   | Runtime on UPS sheet |   |   |   |   |   |
| UP-3000 | UPS 2U line-interactive 3000 VA / 2700 W, plug NEMA L5-30P | 1980 | 3 |   | Runtime on UPS sheet |   |   |   |   |   |
| UP-NMC | Network management card for UP series | 312 | 3 |   | USB shutdown cable is included with every UP unit |   |   |   |   |   |
| SW-8 | 8-port gigabit managed switch, fanless | 148 | 2 | 10 |   |   |   |   |   |   |
| SW-16 | 16-port gigabit managed switch, rack mount, fanless | 262 | 2 | 18 |   |   |   |   |   |   |
| SW-24P | 24-port gigabit managed PoE+ switch, 370 W | 689 | 3 | 60 |   |   |   |   |   |   |
| FW-60 | Security gateway, one-year threat subscription | 1140 | 4 | 25 |   |   |   |   |   |   |
| CB-KIT | Patch cable kit, ten 25 ft and four 7 ft, Cat 6, white | 96 | 2 |   |   |   |   |   |   |   |
| PC-M5 | Corvane M5 desktop, 6-core, 16 GB, 256 GB SSD, TPM 2.0, Windows 11 Pro, keyboard and mouse | 785 | 4 | 65 |   |   |   |   |   |   |
| PC-M7 | Corvane M7 desktop, 12-core, 32 GB, 1 TB SSD, TPM 2.0, Windows 11 Pro, keyboard and mouse | 1240 | 4 | 120 |   |   |   |   |   |   |
| MN-27K | 27 in 4K IPS monitor, height adjustable | 398 | 3 | 38 |   |   |   |   |   |   |
| MN-32K | 32 in 4K IPS monitor, height adjustable | 569 | 3 | 52 |   |   |   |   |   |   |
| MN-24 | 24 in 1080p monitor | 139 | 2 | 22 |   |   |   |   |   |   |
| SK-5 | Hardware security key, USB-A/C, FIDO2 and PIV | 56 | 2 |   |   |   |   |   |   |   |
| PF-27 | Privacy filter, 27 in | 78 | 3 |   |   |   |   |   |   |   |
| WS25-16 | Windows Server 2025 Standard, 16-core license | 1176 | 1 |   | Perpetual |   |   |   |   |   |
| WS25-2 | Windows Server 2025 Standard, additional 2-core license | 147 | 1 |   | Perpetual |   |   |   |   |   |
| WS25-DC16 | Windows Server 2025 Datacenter, 16-core license | 6771 | 1 |   | Perpetual |   |   |   |   |   |
| WSC-U5 | Windows Server 2025 user CAL, pack of 5 | 229 | 1 |   | Perpetual |   |   |   |   |   |
| WSC-D5 | Windows Server 2025 device CAL, pack of 5 | 229 | 1 |   | Perpetual |   |   |   |   |   |
| WR-3N | Server hardware warranty, 3 years, next business day on site, parts exchange | 890 | 1 |   | Per R-series server, covers its internal drives |   |   |   |   |   |
| WR-3F | Server hardware warranty, 3 years, 4-hour on site, parts exchange | 2460 | 1 |   | Per R-series server, covers its internal drives |   |   |   |   |   |
| WR-KD | Keep Your Drive option for WR-3N / WR-3F: failed drives are not returned | 345 | 1 |   | Per server, must be bought with the server |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Data inventory**

| Collection list, version 6 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from LHC\_collection\_inventory\_v6.xlsx, Sources sheet. All 192 lines. |   |   |   |   |   |   |   |   |   |
| Line | Source ID | Custodian or location | Tranche | Category | Category description | Items | Size on media (GB) | Media label | Notes |
| 1 | LHC-101 | Project Manager, piling | A | EML | E-mail messages (PST/OST) | 35087 | 8.9 | KV-M43 | Two PSTs, one password protected, password supplied |
| 2 | LHC-101 | Project Manager, piling | A | OFF | Word processing, presentations, other office files | 21973 | 41.7 | KV-M43 |   |
| 3 | LHC-101 | Project Manager, piling | A | PDF | PDF, other than drawings | 13390 | 71.9 | KV-M43 |   |
| 4 | LHC-101 | Project Manager, piling | A | XLS | Spreadsheets and delimited data | 11007 | 18.1 | KV-M43 |   |
| 5 | LHC-102 | Project Manager, dock wall | A | EML | E-mail messages (PST/OST) | 45968 | 11.1 | KV-M44 | Archive PST plus live mailbox |
| 6 | LHC-102 | Project Manager, dock wall | A | OFF | Word processing, presentations, other office files | 14772 | 30.3 | KV-M44 |   |
| 7 | LHC-102 | Project Manager, dock wall | A | PDF | PDF, other than drawings | 61929 | 342.3 | KV-M44 |   |
| 8 | LHC-102 | Project Manager, dock wall | A | XLS | Spreadsheets and delimited data | 11029 | 15 | KV-M44 |   |
| 9 | LHC-103 | Chief Estimator | A | EML | E-mail messages (PST/OST) | 132551 | 32 | KV-M44 |   |
| 10 | LHC-103 | Chief Estimator | A | OFF | Word processing, presentations, other office files | 26738 | 66.4 | KV-M44 |   |
| 11 | LHC-103 | Chief Estimator | A | PDF | PDF, other than drawings | 41744 | 239 | KV-M44 | Mostly submittals and RFIs |
| 12 | LHC-103 | Chief Estimator | A | XLS | Spreadsheets and delimited data | 5243 | 7.5 | KV-M44 |   |
| 13 | LHC-103 | Chief Estimator | A | PHO | Photographs | 4673 | 29.6 | KV-M44 | Camera originals |
| 14 | LHC-104 | Field Engineer 1 | A | EML | E-mail messages (PST/OST) | 190950 | 40.9 | KV-M44 | Two PSTs, one password protected, password supplied |
| 15 | LHC-104 | Field Engineer 1 | A | OFF | Word processing, presentations, other office files | 10685 | 26.8 | KV-M44 |   |
| 16 | LHC-104 | Field Engineer 1 | A | PDF | PDF, other than drawings | 13054 | 69.5 | KV-M44 |   |
| 17 | LHC-104 | Field Engineer 1 | A | XLS | Spreadsheets and delimited data | 7366 | 10.1 | KV-M44 |   |
| 18 | LHC-104 | Field Engineer 1 | A | DRW | Drawings (CAD files and plotted sets) | 22910 | 201.6 | KV-M44 | Revision clouds in red |
| 19 | LHC-105 | Field Engineer 2 | A | EML | E-mail messages (PST/OST) | 41078 | 9.6 | KV-M45 |   |
| 20 | LHC-105 | Field Engineer 2 | A | OFF | Word processing, presentations, other office files | 8546 | 20.7 | KV-M45 | Includes OneDrive export |
| 21 | LHC-105 | Field Engineer 2 | A | PDF | PDF, other than drawings | 11992 | 67.9 | KV-M45 |   |
| 22 | LHC-105 | Field Engineer 2 | A | XLS | Spreadsheets and delimited data | 4997 | 8.4 | KV-M45 |   |
| 23 | LHC-105 | Field Engineer 2 | A | DRW | Drawings (CAD files and plotted sets) | 9954 | 90 | KV-M45 | Full-size sets |
| 24 | LHC-106 | Design Coordinator | A | EML | E-mail messages (PST/OST) | 47338 | 9.9 | KV-M45 |   |
| 25 | LHC-106 | Design Coordinator | A | OFF | Word processing, presentations, other office files | 10636 | 24.6 | KV-M45 |   |
| 26 | LHC-106 | Design Coordinator | A | PDF | PDF, other than drawings | 17153 | 79.5 | KV-M45 |   |
| 27 | LHC-106 | Design Coordinator | A | XLS | Spreadsheets and delimited data | 3435 | 4.5 | KV-M45 | Pile driving logs, very wide sheets |
| 28 | LHC-106 | Design Coordinator | A | DRW | Drawings (CAD files and plotted sets) | 13520 | 132.2 | KV-M45 | CAD files and PDF plot sets mixed |
| 29 | LHC-106 | Design Coordinator | A | PHO | Photographs | 34622 | 193.7 | KV-M45 |   |
| 30 | LHC-107 | Superintendent, marine | A | EML | E-mail messages (PST/OST) | 83706 | 17.1 | KV-M45 |   |
| 31 | LHC-107 | Superintendent, marine | A | OFF | Word processing, presentations, other office files | 10021 | 19 | KV-M45 |   |
| 32 | LHC-107 | Superintendent, marine | A | PDF | PDF, other than drawings | 27563 | 152.7 | KV-M45 |   |
| 33 | LHC-107 | Superintendent, marine | A | XLS | Spreadsheets and delimited data | 9417 | 12.5 | KV-M45 |   |
| 34 | LHC-108 | Superintendent, earthwork | A | EML | E-mail messages (PST/OST) | 43227 | 10.2 | KV-M46 |   |
| 35 | LHC-108 | Superintendent, earthwork | A | OFF | Word processing, presentations, other office files | 9661 | 20.4 | KV-M46 |   |
| 36 | LHC-108 | Superintendent, earthwork | A | PDF | PDF, other than drawings | 12460 | 57.3 | KV-M46 |   |
| 37 | LHC-108 | Superintendent, earthwork | A | XLS | Spreadsheets and delimited data | 15225 | 25.8 | KV-M46 | Includes daily quantity logs |
| 38 | LHC-108 | Superintendent, earthwork | A | PHO | Photographs | 22614 | 132.5 | KV-M46 |   |
| 39 | LHC-109 | Document Controller | A | EML | E-mail messages (PST/OST) | 40158 | 9.5 | KV-M46 | Two PSTs, one password protected, password supplied |
| 40 | LHC-109 | Document Controller | A | OFF | Word processing, presentations, other office files | 12832 | 27.7 | KV-M46 |   |
| 41 | LHC-109 | Document Controller | A | PDF | PDF, other than drawings | 15673 | 69.4 | KV-M46 |   |
| 42 | LHC-109 | Document Controller | A | XLS | Spreadsheets and delimited data | 3933 | 6 | KV-M46 |   |
| 43 | LHC-109 | Document Controller | A | PHO | Photographs | 9770 | 54.8 | KV-M46 | Camera originals |
| 44 | LHC-110 | QA/QC Manager | A | EML | E-mail messages (PST/OST) | 139743 | 33.1 | KV-M46 |   |
| 45 | LHC-110 | QA/QC Manager | A | OFF | Word processing, presentations, other office files | 10061 | 24.4 | KV-M46 |   |
| 46 | LHC-110 | QA/QC Manager | A | PDF | PDF, other than drawings | 51690 | 265.2 | KV-M46 |   |
| 47 | LHC-110 | QA/QC Manager | A | XLS | Spreadsheets and delimited data | 6248 | 9.3 | KV-M46 | Pile driving logs, very wide sheets |
| 48 | LHC-111 | VP Operations | A | EML | E-mail messages (PST/OST) | 31122 | 7.7 | KV-M47 |   |
| 49 | LHC-111 | VP Operations | A | OFF | Word processing, presentations, other office files | 8791 | 19 | KV-M47 |   |
| 50 | LHC-111 | VP Operations | A | PDF | PDF, other than drawings | 40521 | 224.1 | KV-M47 |   |
| 51 | LHC-111 | VP Operations | A | XLS | Spreadsheets and delimited data | 9262 | 15.4 | KV-M47 |   |
| 52 | LHC-112 | Scheduler | A | EML | E-mail messages (PST/OST) | 69072 | 14.7 | KV-M47 |   |
| 53 | LHC-112 | Scheduler | A | OFF | Word processing, presentations, other office files | 15285 | 34.5 | KV-M47 |   |
| 54 | LHC-112 | Scheduler | A | PDF | PDF, other than drawings | 23831 | 114.6 | KV-M47 |   |
| 55 | LHC-112 | Scheduler | A | XLS | Spreadsheets and delimited data | 8837 | 11.9 | KV-M47 | Includes daily quantity logs |
| 56 | LHC-112 | Scheduler | A | PHO | Photographs | 25668 | 186.3 | KV-M47 |   |
| 57 | LHC-113 | As-built mark-ups | A | DRW | Drawings (CAD files and plotted sets) | 10775 | 90.4 | KV-M47 | Full-size sets |

… (135 more rows in the original file)

… (1 more sheets in the original file: Data benchmarks)
