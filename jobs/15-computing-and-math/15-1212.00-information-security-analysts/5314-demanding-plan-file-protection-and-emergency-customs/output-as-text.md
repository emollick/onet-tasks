# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ERCB Plan - Files and Filings - for Dec 18.docx

[Open the file](output/ERCB%20Plan%20-%20Files%20and%20Filings%20-%20for%20Dec%2018.docx) · Word document, 116 KB

For Susan Ivanova to approve or decline on Friday, December 18, 2026

**The decision: spend \$16,124 in the first twelve months and \$15,202 a year after that.** Both are inside the limits Jacqueline set, \$18,000 and \$15,500, with tax.

For that, if the servers or the whole office are gone, we are filing with Customs again **about 6 hours** after the outage starts, and within 10 if it goes slowly. Marisol starts missing vessels at 12. At most 15 minutes of typing is lost. This is true from January 30, once we have tested it. The one hour in the brochure is only the time to switch the servers on; checking the data and reconnecting to Customs takes about three hours more.

[TABLE]

**Three things cannot wait for Friday.** They are free and should be done Monday, December 14:

1.  **DocVault is set to erase 135,863 documents on Saturday, January 2,** for good, while Gary is away. They include the powers of attorney for 52 current clients and the files behind Dana's three open matters with Customs. Gary switches it off.

2.  **This year's scans have had no backup since September 18.** The job has been skipping them and reporting success. Gary copies them to a disk.

3.  **The shred truck stops.** For scans since mid-August, the paper in the boxes is the only other copy. Dana calls them.

By signing, you also let Ngozi or Marisol declare an emergency without reaching you first. That starts a charge of \$180 a day, up to \$420 with the whole office running. Jacqueline is told the same day.

[TABLE]

#### 1. Where we stand today

Gary's restore test in August passed, and a backup runs every night. The trouble is in what that test did not cover. The logs he exported show five gaps. Getting a copy out of the building, on its own, would not have fixed the first four.

| **What we found**                                       | **What it means**                                                                                                                                                                                                                                                              | **What fixes it**                                                                            |
|---------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| **This year's scans are not backed up**                 | The drive with the 2026 scans was skipped on all 82 nights from September 19 to December 9, and logged as "Success (1 warning)". The older copies have since expired or been overwritten. Scans from January to mid-August now exist in one place only: the paper is shredded. | Copy on Monday, repair on Tuesday. Alerts on warnings, not only on failures.                 |
| **DocVault is about to erase old records**              | The November upgrade switched on a rule that counts five years from the day a scan was stored, not from the entry date. It knows nothing of open cases or live powers of attorney. The first run is January 2 at 11 pm. No undo.                                               | Switch it off Monday. Proper rules by March 31, with Dana.                                   |
| **The filing database only goes back to last Saturday** | If the main database server dies on a Friday, we lose almost a week: 400 to 500 filings. PortMark's own 2 am job makes our nightly backups depend on a file that it overwrites the next night, on the same server.                                                             | A small change to that job on Wednesday. No cost.                                            |
| **One password opens everything**                       | Whoever steals an admin password can wipe the servers and every backup attached to them. And only Gary knows the password that unlocks the backups.                                                                                                                            | Sealed envelopes before he goes. Separate backup logins in January. A locked copy in Oregon. |
| **Every copy is in this suite**                         | A fire or a flood takes the servers, the backups and both USB disks together.                                                                                                                                                                                                  | One disk leaves on Thursday. The Oregon copy starts in January.                              |

#### 2. How each set of files is protected

Once this is in place, everything that matters exists three times: live, on the backup box in our closet, and in Hermiston, Oregon. The PortMark servers also have a running standby there. The workbook has a row for every share.

[TABLE]

- **Lost.** The Oregon copy is locked for 90 days. Nobody can shorten that, not Gary, not Tidewater, not someone holding Gary's password. Tidewater uses a weaker lock unless told otherwise when the vault is created, so it is a condition on the order.

- **Changed.** We keep versions for 13 months, so a file altered or deleted in March can be brought back in December. The three open matters, Tolovana Seafoods, Sandpoint Cycle Works and Kettle Range Outdoor, are put on hold in DocVault on Monday, and nothing of theirs is deleted.

- **Seen by the wrong people.** Two folders are closed before Gary leaves: the one with draft powers of attorney and 5106s, which holds social security numbers and is open to all staff, and the one with bank details. Data is encrypted before it leaves the building. If client numbers do get out, Customs must be told within 72 hours; Dana does that.

- **Kept in the United States.** Hermiston, not the cheaper site in Vancouver.

**Five years.** Dana asked for backups kept five years. We recommend against it. It would cost about \$7,750 a year in storage, half of the yearly limit, and a backup is a poor place to look for an entry. The five-year duty belongs to DocVault itself, with rules that count from the entry date, keep powers of attorney until five years after they are revoked, and respect holds. The backup is there to bring DocVault back.

#### 3. Getting back to filing

**Who decides.** Whoever sees the problem rings Ngozi, or Marisol if Ngozi does not answer. If PortMark is not back within two hours, they declare. From there:

(picture: Timeline: two hours to decide, servers up at hour 3, Customs connection at hour 5, database check done by about 5.4, first live filing at about hour 6. The limit is hour 12.)

First filing at about hour 6. If nothing overlaps, hour 10. The times come from the two vendors, from Gary's August test and from what happened in March.

| **Who**                   | **Does what**                                                                                                                                                 |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Ngozi**                 | Declares with Tidewater. Rings PortMark for the licence and the Customs connection. Makes sure the office copy is off, so that two copies never send at once. |
| **Marisol and one other** | Compare PortMark with ACE: what went to Customs and what did not. Set the entry, ISF and batch numbers forward.                                               |
| **Jacqueline**            | Checks in ACE that no duty statement is authorized twice or missed.                                                                                           |
| **Dana**                  | Decides on Commencement Bay. Speaks to Customs if entries will be late.                                                                                       |
| **Tidewater**             | Starts the three PortMark servers within an hour, at any hour. Builds the others from the next business day.                                                  |

**Do not skip the numbers.** A restored PortMark picks up its counters from before the outage. Left alone, it would give new entries numbers that Customs already has. Replies from Customs that came in after the copy was taken are not sent again either; they have to be read in ACE. The checks are on the Recovery tab.

##### What comes back, and when

| **Order** | **System**                                   | **The desks need it**              | **We plan**                            | **Per day** |
|-----------|----------------------------------------------|------------------------------------|----------------------------------------|-------------|
| 1         | PortMark                                     | 12 hours                           | About 6 hours                          | \$180       |
| 2         | Scans: last four months first, then the rest | Next working day; older, two weeks | Next business day; older, one day more | \$60        |
| 3         | Shares: ISF worksheets and Dispatch first    | 2 working days                     | 2 business days                        | \$60        |
| 4         | EDI                                          | 3 working days                     | 3 business days                        | \$60        |
| 5         | Accounting                                   | 1 week                             | 3 business days                        | \$60        |

Email, Teams, phones and payroll are hosted elsewhere and stay up. Staff work from their laptops. There are 31 for 36 people, so the ocean, ISF and air desks get theirs first.

##### What the desks do in the meantime

- **Ocean and ISF.** One shared list in Teams: client, vessel, loading time, what is missing. Work it in order of loading time.

- **Air.** List what is sitting at SEA. Fish first, then whatever is running up storage.

- **Dispatch.** Carrier and terminal websites. **EDI clients.** Keyed by hand.

- **Accounting.** Duty statements are authorized in PortMark, so on the 15th working day PortMark matters most. The next ones are December 21 and January 25. Jacqueline should authorize December's on the 18th if it is ready, and ask Customs now what they accept if PortMark is down that day.

##### Commencement Bay

The 2023 letter is worth keeping, but it is smaller than it looks. They may file only for clients whose power of attorney lets us appoint a sub-agent. That is 39 of our 96 clients and **35% of our filings**. In August it would have been about 16 of 48 ISFs a day. They stop at 45 filings a day for five days, and they are closed on Sundays, when Asia's Monday starts. None of our four biggest clients is covered: Alki, Cascade Ridge, Interbay and Ballard. Riders from those four would take it to 70%. Dana should ring them this week to check the letter still stands, and say yes or no to using it. If she says yes, Marisol rings them at hour 4 of any outage that might reach hour 12, ISFs first. They charge \$38 an ISF and \$95 an entry, so at most \$4,275 a day.

##### Until January 30

The standby cannot reach Customs before January 25, whoever signs what. PortMark makes no connection changes from December 19 to January 3, and then needs 15 business days. In the meantime:

- **If a PortMark server fails but the office is fine,** Tidewater or Gary restores it onto our second machine, as in August. About 10 hours. It needs a licence from PortMark, and until we hold the standby licence, their temporary key works once, for 72 hours, and is given out on weekdays only.

- **If the office is gone,** we have an encrypted disk at Ngozi's home with this year's scans, the filing database as of December 16 and everything else as of November 1. From about December 27 the database is in Oregon too, up to date. We cannot send. Commencement Bay takes the third they can; those clients' ISFs go first. The rest have to be told the same day to find another filer.

#### 4. What to buy, and what not

| **Buy**                                  | **Why**                                                                  | **Year 1**   | **Year 2**   |
|------------------------------------------|--------------------------------------------------------------------------|--------------|--------------|
| **Standby servers (Tidewater C)**        | Three servers. The only offer that beats 12 hours on a night or a Sunday | \$6,276      | \$6,368      |
| **Standby licence (PortMark)**           | Without it the standby opens read-only                                   | \$2,150      | \$2,150      |
| **Second Customs connection (PortMark)** | Customs accepts us only from an address it knows                         | \$1,680      | \$780        |
| **Vault in Oregon (Tidewater B1)**       | 12 TB in year 1, 14 TB in year 2. The quote has a 10 TB minimum          | \$2,736      | \$3,192      |
| **Seed disk (Tidewater H)**              | The first copy would take seven weeks over our line                      | \$450        | \$0          |
| **Microsoft 365 backup (Tidewater F)**   | 44 mailboxes. Client instructions are often found nowhere else           | \$2,112      | \$2,112      |
| **Restore test (Tidewater I)**           | Scans and shares, which August left out                                  | \$600        | \$600        |
| **Two security keys**                    | Spare Microsoft 365 admin. Our estimate                                  | \$120        | \$0          |
| **Total**                                | **Left under the limits: \$1,876 and \$298**                             | **\$16,124** | **\$15,202** |

**The first three stand or fall together.** Drop any one and we still cannot file. Year 2 is tight. In year 3 storage growth would go over, unless we keep older versions for fewer months, which costs nothing.

| **Not buying**                                   | **Who asked** | **Why not**                                                                                                                                               |
|--------------------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Local appliance, \$15,580 in year 1**          | Gary          | It takes most of the money and sits in the same closet. The backup box we own is a little over half full and does the same job.                           |
| **New server for VH02, \$18,600**                | Gary          | More than the whole first-year limit. It is out of warranty, and if it fails its servers can run in Oregon at \$60 each a day. Put it in the next budget. |
| **Back in one hour**                             | Susan         | Nobody offers it. See page 1.                                                                                                                             |
| **Five years of backups**                        | Dana          | Section 2. She gets the five years, in DocVault.                                                                                                          |
| **Resilience Plus, \$29,458**                    | Tidewater     | Over the limit, stores records in Canada, and as sold it could not send a single entry: no licence and no Customs connection.                             |
| **Fiber, \$6,360 in year 1**                     | Tidewater     | Not needed. PortMark's nightly job would have swamped our line, at two and a half times what it can carry. With that job changed, we use about a sixth.   |
| **Tukwila cabinet, \$5,450 in year 1**           | Tidewater     | Susan asked why not. It is seven miles away: the same earthquake, windstorm or power failure gets both. We would also have to buy the equipment.          |
| **Trade show video and old PC images in Oregon** | Malia, Gary   | Not worth \$19 a month for each TB. They stay on the office backup.                                                                                       |

**If we declare,** the charge is \$180 a day for PortMark and \$420 for everything. Three weeks, like the forwarder you read about, would be \$3,780 to \$8,820. That is outside the limits above.

#### 5. What happens when

Gary's part is spelled out, step by step, on the "Gary by Dec 18" tab. These are the dates that matter.

| **When**            | **Who**              | **What**                                                                                                                                                                                         |
|---------------------|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon Dec 14**      | Gary                 | Switches off the DocVault purge and enters the three holds. Copies this year's scans to a disk. Stops the USB job, which would overwrite that disk on January 1.                                 |
|                     | Dana                 | Stops the shred truck.                                                                                                                                                                           |
| **Dec 14 to 17**    | Ngozi                | Gets the two vendors' answers in writing (section 7). If either is wrong, the numbers on page 1 change and you hear before Friday.                                                               |
| **Tue Dec 15**      | Gary                 | Repairs the scan backup. Turns on warning alerts.                                                                                                                                                |
| **Wed Dec 16**      | Gary                 | Changes the PortMark job. Runs a fresh full backup that evening.                                                                                                                                 |
| **Thu Dec 17**      | Gary                 | Checks the backups. Two sealed envelopes with the passwords: Susan's home and Jacqueline's fire drawer. A second Microsoft 365 admin. Closes the two folders. Gives the encrypted disk to Ngozi. |
|                     | Dana                 | Rings Commencement Bay.                                                                                                                                                                          |
| **Fri Dec 18**      | Susan                | Signs this plan, both orders, and the form that lets Tidewater work while Gary is away.                                                                                                          |
|                     | Dana                 | Signs the letter to Customs for the second connection.                                                                                                                                           |
|                     | Gary                 | Hands over to Ngozi and Marisol. Last day until January 5. No changes today.                                                                                                                     |
| **Dec 19 to Jan 4** | Ngozi                | Reads the backup report every working day. On January 2, checks that nothing was erased.                                                                                                         |
| **Tue Dec 22**      | Ngozi                | Sends PortMark the complete request, once Tidewater gives us the Oregon address. December 31 is the last working day that keeps January 25.                                                      |
| **Dec 23 to Jan 5** | Tidewater            | Creates the vault, loads the first copy onto the seed disk, takes it to Oregon.                                                                                                                  |
| **Jan 5 to 15**     | Gary                 | Takes the backups off the shared passwords. Encrypts the nine desktops. Has the battery unit shut the servers down cleanly.                                                                      |
| **Wed Jan 20**      | Tidewater            | Standby servers running.                                                                                                                                                                         |
| **Mon Jan 25**      | PortMark             | Second Customs connection ready. Not used that day: it is duty statement day.                                                                                                                    |
| **Sat Jan 30**      | Ngozi, Gary, Marisol | **Full test,** up to a test message to Customs from Oregon. The plan counts from here.                                                                                                           |
| **Sat Feb 6**       | Gary, Tidewater      | Restore scans and shares using only what is in the envelope. If it works, shredding starts again.                                                                                                |
| **By Mar 31**       | Dana, Gary           | Proper DocVault rules. Riders from the four big clients signed.                                                                                                                                  |
| **Every month**     | Ngozi                | Restores a scan, a file and an email, and signs the log.                                                                                                                                         |
| **August**          | Ngozi, Gary, Marisol | Second full test.                                                                                                                                                                                |

If you do not sign, everything up to December 17 still goes ahead. The standby then waits: each working day after December 31 that PortMark waits for our request puts January 25 back by a day. Tidewater's prices hold to January 15.

#### 6. What we are living with

- **Six weeks of exposure,** to January 30, described in section 3.

- **Most of a working day without PortMark** in a real outage, not an hour.

- **An attack that goes unnoticed for more than seven days.** The standby only goes back that far. We would rebuild from the locked vault, starting the next business day, and miss the 12 hours.

- **One internet line.** If it fails for long, we declare and work from hotspots, as in March.

- **An eight-year-old server, VH02,** carrying EDI, accounting and the shares.

- **Two people who can declare,** and an IT department of one.

#### 7. What we assumed

The workbook lists all 17, with who can confirm each. The ones that could change the answer:

- One PortMark standby licence is enough, and their Customs link works at Tidewater with no extra equipment. A second licence would break the year 2 limit. **Ngozi gets both answers in writing before the orders go.**

- Tidewater's 90-day lock also covers older data that later copies rely on. Also in writing before signing.

- Dana is the licensed broker who qualifies the company, so hers is the signature Customs needs.

- No older backup of this year's scans survives anywhere. The logs say none does. Gary looks on Monday.

- PortMark will let us use the standby licence on our own second machine until January.

- The record-keeping rules quoted here are from general knowledge of the Customs regulations. Dana should confirm them.

## ERCB Plan Workbook - Files and Filings.xlsx

[Open the file](output/ERCB%20Plan%20Workbook%20-%20Files%20and%20Filings.xlsx) · Excel workbook, 73 KB

**Sheet: Start here**

| Keeping our files and filings going: the workings |   |   |
|---|---|---|
| Goes with the Word plan for Susan's decision on Friday, December 18, 2026. Figures are as of the logs to December 9. |   |   |
| The main numbers |   | Value |
| Cost | First twelve months (limit \$18,000) | 16124 |
|   | Each year after (limit \$15,500) | 15202.4 |
| If we declare | PortMark only, per day | 180 |
|   | Whole office, per day | 420 |
| Back to filing | Hours from the outage, steps overlapping as planned | 5.92 |
|   | Hours if nothing overlaps (limit 12) | 9.92 |
| Dates | Standby servers live | 2027-01-20 |
|   | Second CBP connection live | 2027-01-25 |
|   | Full test: the plan is real from here | 2027-01-30 |
| Tab | What is in it | For |
| Costs | Every quoted line, bought or not, with totals against the limits, the daily meter and the other packages | Jacqueline |
| Sizing | Why 12 TB, why a seed disk, why the line is enough | Jacqueline, Gary |
| Protection | Each set of files: copies, how often, how long, who can open it | Gary, desk heads |
| Job settings | Every backup job: today, change to, how to check. SQL script | Gary |
| Recovery | Steps and hours, the checks before the first filing, desks, phone list | Print for the envelope |
| Dates | Who does what when, the Tidewater order conditions | Everyone |
| Gary by Dec 18 | Sixteen items before he leaves | Gary |
| Accounts | Logins, passwords and keys | Gary, Ngozi |
| Commencement Bay | Which clients they could file for | Dana, Marisol |
| POAs at risk | The 76 that the January 2 purge would erase | Dana |
| Evidence | Where each finding comes from | Anyone who doubts it |
| Assumptions | What to confirm, and with whom | Ngozi |
| Yellow with blue text | A number or choice you can change. Everything else is worked out. |   |

**Sheet: Costs**

| What it costs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Prices are from Tidewater TSG-26-1187 r2 (holds to Jan 15, 2027) and PortMark case 26-118204 (good to Mar 31, 2027). Both include sales tax. Yellow cells can be changed: set Buy to Yes or No, or change a quantity, and every total follows. |   |   |   |   |   |   |   |   |   |   |
| Limits agreed with Susan |   |   |   |   |   |   |   |   |   |   |
|   | First twelve months, everything in | 18000 |   |   |   |   |   |   |   |   |
|   | Each year after that | 15500 |   |   |   |   |   |   |   |   |
| Line by line |   |   |   |   |   |   |   |   |   |   |
| Line | What it is | Buy? | One time price | Monthly unit price | Unit | Quantity year 1 | Year 1 cost | Quantity year 2 | Year 2 cost | Why, or why not |
| B1 | Vault storage, Hermiston, Oregon | Yes | 0 | 19 | TB | 12 | 2736 | 14 | 3192 | The locked copy of everything, inside the US. Minimum charge is 10 TB. Sized on the Sizing tab. |
| C | Standby servers, Hermiston: server charge (DC01, SQL01, APP01) | Yes | 0 | 145 | server | 3 | 5220 | 3 | 5220 | The only option quoted that beats Marisol's 12 hours, nights and Sundays included. |
| C | Standby servers, Hermiston: protected data | Yes | 0 | 0.11 | GB | 800 | 1056 | 870 | 1148.4 | Quote used 650 GB. That leaves out SQL01's L: log drive, whose size is not in the server list, so 120 GB is allowed for it, plus growth. |
| F | Microsoft 365 backup | Yes | 0 | 4 | mailbox | 44 | 2112 | 44 | 2112 | Clients' original instructions are often an email and nowhere else. |
| H | Seed disk for the first copy | Yes | 450 | 0 | trip | 1 | 450 | 0 | 0 | First copy is about 5.9 TB. Over our line it would take seven weeks of nights and weekends. |
| I | Assisted restore test | Yes | 600 | 0 | test | 1 | 600 | 1 | 600 | For scans and shares, which the August test left out. Two PortMark failover tests a year are already in line C. |
| PM-1 | PortMark standby licence (\$2,150 a year) | Yes | 2150 | 0 | year | 1 | 2150 | 1 | 2150 | Without it the standby opens read-only. |
| PM-2 | Second CBP connection: set-up | Yes | 900 | 0 | once | 1 | 900 | 0 | 0 | Without it the standby cannot reach Customs. |
| PM-2 | Second CBP connection: monthly | Yes | 0 | 65 | line | 1 | 780 | 1 | 780 | As above. |
| Own | Two security keys for the spare Microsoft 365 admin | Yes | 60 | 0 | key | 2 | 120 | 0 | 0 | Our estimate, not quoted. Tidewater's own portal keys are free. |
| A | Local backup appliance, 36 TB | No | 13900 | 140 | unit | 1 | 0 | 1 | 0 | Takes \$15,580 of the \$18,000 and sits in the same rack as everything else. The NAS we own is 57% full and does this job. |
| B2 | Vault storage, Vancouver, B.C. | No | 0 | 12 | TB | 12 | 0 | 14 | 0 | Outside the United States. |
| D | New host to replace VH02 | No | 18600 | 0 | host | 1 | 0 | 0 | 0 | More than the whole first-year limit. If VH02 fails, its servers run in Hermiston at \$60 a day each. |
| E | Fiber line 500/500 | No | 1200 | 430 | line | 1 | 0 | 1 | 0 | Not needed once the nightly index rebuild stops and the first copy goes by disk. |
| G | Half cabinet, Tukwila | No | 350 | 425 | cabinet | 1 | 0 | 1 | 0 | Seven miles away: same earthquake, same windstorm, same power region. We would also have to buy the equipment. |
|   | Total to buy |   |   |   |   |   | 16124 |   | 15202.4 |   |
|   | Limit |   |   |   |   |   | 18000 |   | 15500 |   |
|   | Left under the limit |   |   |   |   |   | 1876 |   | 297.6 | Not requested. If a line changes, it comes out of this. |
|   | Inside the limit? |   |   |   |   |   | Yes |   | Yes | Year 3: storage grows by about 2 TB a year (\$456). Left alone, that passes \$15,500 in year 3. The fix costs nothing: keep older versions six to nine months instead of thirteen (Sizing tab). |
| The lines that only work together |   |   |   |   |   |   |   |   |   |   |
|   | Standby servers, standby licence and second CBP connection: year 1 |   |   |   |   |   | 10106 |   | 9298.4 | Buying one or two of the three does not get a single filing out. |
| If we declare: the meter (outside the limit, for information) |   |   |   |   |   |   |   |   |   |   |
|   | What |   | Servers | Per server per day |   |   | Per day |   | 21 days | Note |
|   | PortMark running in Hermiston (DC01, SQL01, APP01) |   | 3 | 60 |   |   | 180 |   | 3780 | From the day we declare. |
|   | ... plus scanned documents (DOC01) |   | 4 | 60 |   |   | 240 |   | 5040 | From the next business day. |
|   | ... plus department shares (FS01) |   | 5 | 60 |   |   | 300 |   | 6300 |   |
|   | ... plus EDI and accounting (EDI01, ACCT01): the whole office |   | 7 | 60 |   |   | 420 |   | 8820 | The most we would run. |
|   | Commencement Bay, full day, all ISFs |   | 45 | 38 |   |   | 1710 |   |   | Their limit is 45 filings a day for five business days. |
|   | Commencement Bay, full day, all entries |   | 45 | 95 |   |   | 4275 |   |   |   |
|   | Getting data back from the vault; the two failover tests |   |   |   |   |   | 0 |   |   | No charge. |
| The other packages, for comparison |   |   |   |   |   |   |   |   |   |   |
|   | Package |   |   |   |   |   | Year 1 |   | Year 2 | What is wrong with it |
|   | Tidewater "Resilience Plus" as quoted (A, B2, C, E) |   |   |   |   |   | 29458 |   | 14358 | Over the limit, stores our records in Canada, and as sold could not save or send an entry: no standby licence and no second CBP connection. Our sum matches their \$29,458. |
|   | Resilience Plus made to work (adds PortMark licence and connection) |   |   |   |   |   | 33288 |   | 17288 | As above. Still in Canada. |
|   | Gary's list: appliance and VH02 replacement (A, D) |   |   |   |   |   | 34180 |   | 1680 | Nothing leaves the building. Does not help if the office is gone. |
|   | Five years of backup versions in the vault (Dana's request), storage only, once five years have built up |   |   |   |   |   |   |   | 7752 | One full copy plus five years of changes. A backup is also a poor place to find a record. DocVault keeps records for five years by rule. |

**Sheet: Sizing**

| How big, how fast |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The sums behind the storage quantity, the seed disk and the line. Yellow cells are inputs; the source is beside each one. |   |   |   |   |   |   |
| Data | In use (GB) | Goes to the vault? | Stored size ratio | First copy (GB) | Raw size on seed disk (GB) | Source and note |
| DC01 | 48 | Yes | 0.7 | 33.6 | 48 | Server list. Ratio from JOB-VM (written / read). |
| SQL01 C: | 62 | Yes | 0.7 | 43.4 | 62 | Server list. |
| PMBROKER and DOCVAULT | 428 | Yes | 0.543 | 232.404 | 428 | 382 + 46 GB. Ratio 226.5 / 417 from JOB-SQL-FULL. |
| APP01 | 112 | Yes | 0.7 | 78.4 | 112 | Server list. |
| DOC01 D: scans moved over in 2021, plus 2021-2023 | 1770 | Yes | 1 | 1770 | 1770 | Scans do not compress (JOB-DOC01 read = written). |
| DOC01 E: scans 2024-2025 | 1440 | Yes | 1 | 1440 | 1440 |   |
| DOC01 F: scans 2026 | 730 | Yes | 1 | 730 | 730 | No backup of this drive since Sep 18. |
| FS01 shares worth protecting | 1366 | Yes | 0.8 | 1092.8 | 1092.8 | 1,860 less the three shares below. Ratio from JOB-FS01. |
| FS01 Old\_PC\_Images, Marketing\_Video, Software\_ISO | 494 | No | 0.8 | 0 | 0 | 310 + 96 + 88. Stay on the NAS backup only. |
| EDI01 | 158 | Yes | 0.7 | 110.6 | 110.6 | Server list. |
| ACCT01 | 92 | Yes | 0.7 | 64.4 | 64.4 | Server list. |
| Total | 6700 |   |   | 5595.6 | 5857.8 | Standby servers travel uncompressed; the rest is compressed. |
| Fits one 8 TB seed disk? |   |   |   |   | Yes, one trip |   |
| Vault size to budget |   |   |   |   |   |   |
| Item | TB |   |   |   |   | Note |
| First copy | 5.5956 |   |   |   |   |   |
| Versions after a year, as share of first copy | 1 |   |   |   |   | Tidewater note 5: a year of versions usually adds about the same again. |
| End of year 1 | 11.1912 |   |   |   |   |   |
| New data a year (TB) | 0.996 |   |   |   |   | DOC01 took in 2.4 GB a day from Sep 1 to 18, the last days F: was backed up. 120 GB for everything else. |
| End of year 2 | 13.1832 |   |   |   |   |   |
| Budgeted on the Costs tab, year 1 / year 2 | 12 | 14 |   |   | Enough | We are charged for what is stored, 10 TB at least, so the early months should come in under. |
| The line |   |   |   |   |   |   |
| Measure | Value | Unit |   |   |   | Note |
| Up, measured | 7.0962 | GB/hour |   |   |   | 24.6 GB, 21:10 to 00:38, nothing else running. Gary, Sep 15. |
| Down, measured | 34.3256 | GB/hour |   |   |   | 24.6 GB, 06:02 to 06:45. Gary, Sep 16. |
| Most we could send in 24 hours flat out | 170.308 | GB/day |   |   |   |   |
| Database log written per day now | 210.5 | GB/day |   |   |   | Average of 35 days, msdb export Nov 5 to Dec 9, both databases, before compression. |
| of which the 2 am index rebuild | 202.7 | GB/day |   |   |   | Log backups at 03:00, 04:00 and 05:00. |
| Data pages rewritten per day now | 212.2 | GB/day |   |   |   | Average size of the 9 pm differentials, both databases. |
| Standby traffic if nothing changes | 422.7 | GB/day |   |   |   | Blocks written on D: and L:. The nightly backup file on E: would add about 244 GB more if E: were left in. |
| Times the line's daily capacity | 2.482 | times |   |   |   | The standby would never catch up. Tidewater assumed 16 GB a day. |
| Standby traffic once the rebuild stops | 16.4 | GB/day |   |   |   | Normal log counted twice (log and data pages), plus APP01 and DC01. Very close to Tidewater's 16. |
| Busiest hour once the rebuild stops | 2.4 | GB/hour |   |   |   | Highest working-hour log, about 1.2 GB with both databases, doubled. Roughly 5 megabits a second. |
| Everything else going up at night | 10.7 | GB/day |   |   |   | FS01, DOC01, EDI01, ACCT01. Gary's daily change figures. |
| Share of the line used per day, after | 0.1591 |   |   |   |   | Daytime cap 8 megabits a second, 7 am to 6 pm on weekdays, so the phones stay clear. |
| First copy over the line instead of a disk | 7.3052 | weeks |   |   |   | Using 6 pm to 7 am on weekdays and whole weekends. |
| Getting data back |   |   |   |   |   |   |
| What | GB | In Hermiston at 100 MB/s (hours) | Over our line (hours) |   |   | Note |
| Scans for shipments in progress (about four months) | 300 | 0.8333 | 8.7398 |   |   | 120 days at about 2.4 GB a day |
| All 2026 scans (F:) | 730 | 2.0278 | 21.2669 |   |   |   |
| All scans | 3940 | 10.9444 | 114.783 |   |   | Seven days over our line at best: run DOC01 in Hermiston meanwhile |
| FS01 Dispatch and ISF worksheets | 276 | 0.7667 | 8.0407 |   |   |   |
| FS01 all protected shares | 1366 | 3.7944 | 39.7954 |   |   |   |

**Sheet: Protection**

| How each set of files is protected |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per set of files. "Vault" is Tidewater line B1, Hermiston, Oregon. "Standby" is line C, also Hermiston. "NAS" is NAS01 in our own rack. Times to return count from the decision to declare. |   |   |   |   |   |   |   |   |   |
| Files | GB | Owner | What is sensitive in it | Copies and how often | How long copies are kept | Most we lose: need / plan | Needed back | Planned back if the office is gone | Who can open it: change to make |
| PMBROKER: entries, ISFs, clients, duty authorizations, CBP messages (SQL01) | 382 | Marisol, Sharon | Importer numbers, some of them SSNs. Duty payments. | Live. Standby, every 15 min. NAS: full Saturday, differential nightly, log every 15 min. Vault: from the standby side, log every 15 min. | Standby 7 days. NAS 35 days. Vault 13 months, first 90 days locked. | 1 hour / 15 min | 12 hours | About 4 hours from declaring, 6 from the outage | PortMark logins only. .bak files are not encrypted today: encrypt them in January. |
| DOCVAULT index (SQL01) | 46 | Dana | Which scan belongs to which shipment | Same jobs as PMBROKER, always restored to the same point. | As PMBROKER | 1 hour / 15 min | 12 hours | With PMBROKER | As above |
| Login and PortMark program servers (DC01, APP01) | 160 | Gary | Every account | Standby, every 15 min. NAS nightly image. Vault nightly from the standby side. | Standby 7 days. NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 15 min | 12 hours | First servers up | Domain Admins down to two named admin accounts |
| Scans, this year (DOC01 F:) | 730 | Dana | 5106s, POAs, invoices. Paper is shredded at 120 days. | NAS nightly. Vault HOURLY on weekdays 7 am to 7 pm. This is the gap: nothing since Sep 18. | NAS 35 days. Vault 13 months, first 90 days locked. | 1 hour / 1 hour | End of next working day (last 4 months) | End of next business day | DocVault logins. Review who has delete rights by Mar 31. |
| Scans, older (DOC01 D: and E:) | 3210 | Dana | As above, plus the three open matters | NAS and vault nightly. Job set to the WHOLE SERVER, so a new 2027 drive is picked up by itself. | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 2 weeks | 2 business days | As above |
| Ops\\Dispatch | 212 | Marisol | Delivery orders | NAS and vault nightly (8 pm) | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 2 working days | 2 business days | Ops only. Today every user can change it. |
| Ops\\ISF\_Worksheets | 64 | Marisol | Client shipment data | NAS nightly. Vault hourly in the working day, with F:. | NAS 35 days. Vault 13 months, first 90 days locked. | 1 hour / 1 hour | With the scans (assumed) | End of next business day | Ops only. Today every user can change it. |
| Ops\\Air\_Desk | 88 | Sharon | Working files | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 2 working days (assumed) | 2 business days | No change |
| Client\_POA\_Working | 19 | Dana | SSNs on 5106s and draft POAs | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 2 working days (assumed) | 2 business days | BEFORE DEC 19: Compliance and the account desks only. Today all 36 staff can read and change it. |
| Clients | 338 | Account desks | Correspondence, instructions | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | End of next working day (assumed) | 2 business days | Ops and Compliance only. Today every user can change it. |
| Class\_Database | 41 | Dana | Tariff notes | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 1 week (assumed) | 2 business days | No change |
| Compliance | 73 | Dana | Penalties, protests, the three open matters | NAS and vault nightly. Nothing for Tolovana, Sandpoint or Kettle Range is to be deleted. | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 1 week (assumed) | 2 business days | Keep Ops at Read |
| Rates | 12 | Sharon | Carrier contracts | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 1 week | 2 business days | No change |
| Accounting, and the accounting server (ACCT01) | 218 | Jacqueline | AP/AR, statements | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 1 week. Duty statement day runs on PortMark, so it follows PortMark. | 3 business days | No change |
| Accounting\\ACH | 6 | Jacqueline | Bank details, ours and clients' | NAS and vault nightly (inside Accounting) | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 1 week | 3 business days | BEFORE DEC 19: Accounting only. Today every user can read it. |
| HR and Management | 55 | Susan | Personnel files, board papers | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 2 weeks | 3 business days | No change |
| Users (home folders) | 276 | Each person | Mixed | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 1 week (assumed) | 3 business days | No change |
| IT: runbooks, licences, password file | 34 | Gary | Every password we have | NAS and vault nightly. Password file and runbook ALSO on the off-site disk and printed. | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | Hour 0 | In the sealed envelope | Master password in two sealed envelopes. Today only Gary knows it. |
| Scans\_Inbox | 22 | All | Unfiled scans | NAS and vault nightly | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | Not needed back; re-scan | With FS01 | No change. Keep clearing weekly. |
| EDI01 | 158 | Gary | Client EDI messages | NAS nightly image. Vault nightly. | NAS 35 days. Vault 13 months, first 90 days locked. | 1 day / 1 day | 3 working days | 3 business days | No change |
| Email, Teams, OneDrive, SharePoint (44 mailboxes) | 850 | Everyone | Client instructions found nowhere else | Tidewater line F, daily or better (they set the timing: confirm). Stored in Hermiston or Quincy, Washington. | As long as we subscribe | 1 day / 1 day (assumed) | Stays up without us | Stays up | Second admin account before Dec 19 |
| Old\_PC\_Images, Marketing\_Video, Software\_ISO | 494 | Gary, Malia | Old PCs may hold client data | NAS nightly only. NOT in the vault. | NAS 35 days | None | Not needed | Not recovered | Gary to delete the installers and, with Dana, decide on the old PC images by Mar 31. |
| DC02 | 45 | Gary | Second login server | Not backed up; rebuilt from DC01 | None | None | Not needed first | Rebuilt later | No change |
| Three rules that apply to every row |   |   |   |   |   |   |   |   |   |
| •  United States only. The vault order must say line B1, Hermiston. Not B2. |   |   |   |   |   |   |   |   |   |
| •  The vault is created in COMPLIANCE lock mode, 90 days. It cannot be changed afterwards, and the default is the weaker mode (Governance). Each night's copy must also re-lock the older blocks it still depends on: get that in writing from Tidewater. |   |   |   |   |   |   |   |   |   |
| •  A breach of client importer numbers must be reported to CBP within 72 hours of finding it (19 CFR 111.21). Dana sends it. Ngozi rings Dana first. |   |   |   |   |   |   |   |   |   |

**Sheet: Job settings**

| Backup jobs: today and after |   |   |   |   |   |
|---|---|---|---|---|---|
| What each job is set to now, what to set it to, and how to tell it worked. |   |   |   |   |   |
| Job | Today | Change to | By | Who | It worked if |
| PM\_Nightly\_Maintenance, step 1 | Full backup of both databases to E:, 2 am. Overwrites itself every night. Because it is a normal full, every 9 pm differential on the NAS is tied to it and not to Saturday's full. | Add COPY\_ONLY. See the script below. | 2026-12-16 | Gary | Check query below: the differential's parent is a file on \\\\NAS01 |
| PM\_Nightly\_Maintenance, step 2 | Rebuilds every index every night. Writes about 203 GB of log. | Skip it. From February, rebuild only indexes over 30% fragmented, at most 20 GB in a night, Saturday only. | 2026-12-16 | Gary | 4 am log backup drops from about 122 GB to under 1 GB |
| PM\_Nightly\_Maintenance, step 3 | Statistics nightly | Keep. PortMark asks for weekly at least. | 2026-12-16 | Gary | Job history |
| JOB-SQL-FULL | Saturday 22:00, keep 35 days | Same. Run it ONCE out of turn at 18:30 on the day of the change, so the 21:00 differential has a parent on the NAS. | 2026-12-16 | Gary | Two .bak files dated that day |
| JOB-SQL-DIFF | Sun-Fri 21:00, keep 35 days. All 30 since Nov 5 depend on a file that no longer exists by the next morning. | Same schedule. They become usable, and far smaller. | 2026-12-17 | Gary | Well under 111 GB |
| JOB-SQL-LOG | Hourly, keep 72 hours | Every 15 minutes, keep 35 days (840 hours). CHANGE THE FILE NAME to include minutes: it uses the hour only, so four runs an hour would overwrite each other. | 2026-12-16 | Gary | Four files per database per hour |
| JOB-DOC01 | Nightly 23:00, D:, E:, F: listed. F: skipped 82 nights running, Sep 19 to Dec 9. | Fix shadow storage for F:. Select the whole server instead of listed drives. Keep nightly to the NAS. | 2026-12-15 | Gary | Log shows about 730 GB for F:, no warning; 20 scans from 2026 restored and opened |
| JOB-DOC01 to vault | None | F: and Ops\\ISF\_Worksheets hourly, weekdays 7 am to 7 pm. D: and E: nightly. | 2027-01-05 | Tidewater | Newest copy under an hour old |
| JOB-FS01 | Nightly 20:00, 35 days | Same to the NAS. Vault nightly, leaving out Old\_PC\_Images, Marketing\_Video, Software\_ISO. | 2027-01-05 | Tidewater | Vault report |
| JOB-VM | Nightly 01:00, 35 days | Same to the NAS. Vault nightly for EDI01 and ACCT01. DC01, SQL01 C: and APP01 go from the standby side. | 2027-01-05 | Tidewater | Vault report |
| JOB-USB | 1st of the month 06:30, two disks in turn, not encrypted, overwrites the older disk | DISABLE. The Jan 1 run would overwrite the disk. Retire it when the vault passes its test in February. | 2026-12-14 | Gary | No run on Jan 1 |
| Standby (line C) | None | DC01, SQL01, APP01. Leave SQL01 E: out. Alarm if it falls more than 30 minutes behind. | 2027-01-20 | Tidewater | Lag under 15 minutes for five working days |
| Microsoft 365 backup (line F) | None | All 44 mailboxes, OneDrive, SharePoint, Teams. | 2026-12-23 | Tidewater | One deleted test email restored |
| Alerts | Email only when a job says Failed. F: said "Success (1 warning)". | Email on Failed, on Warning, and on no run. To Gary and Ngozi. Ngozi reads them every working day Dec 19 to Jan 4. | 2026-12-15 | Gary | Test alert arrives |
| Line speed cap | None | 8 megabits a second for copies, 7 am to 6 pm weekdays. No cap otherwise. | 2026-12-23 | Tidewater | Phones clear |
| Encryption | NAS images and files: yes. SQL .bak files: no. USB disks: no. | Disk A: BitLocker now. SQL backups: encrypt with a certificate in January, after the certificate is in both envelopes. | 2027-01-15 | Gary | A restore on VH02 using the envelope |
| SQL changes, Wednesday December 16, in this order. Not run anywhere yet: read through first, then run by hand. |   |   |   |   |   |
| -- 1. Step 1 becomes a side copy that no longer takes over the differentials |   |   |   |   |   |
| EXEC msdb.dbo.sp\_update\_jobstep @job\_name = N'PM\_Nightly\_Maintenance', @step\_id = 1, |   |   |   |   |   |
| @command = N'EXEC PMUtil.dbo.usp\_ForEachUserDB @cmd = N'' |   |   |   |   |   |
| BACKUP DATABASE \[?\] |   |   |   |   |   |
| TO DISK = N''''E:\\PMMaint\\Backup\\?\_nightly.bak'''' |   |   |   |   |   |
| WITH COPY\_ONLY, INIT, COMPRESSION, CHECKSUM, STATS = 10;''', |   |   |   |   |   |
| @on\_success\_action = 4, @on\_success\_step\_id = 3;   -- and jump over step 2, the index rebuild |   |   |   |   |   |
| -- 2. In JOB-SQL-LOG, change the file name from hour to hour and minute, then keep\_hours from 72 to 840 |   |   |   |   |   |
| --    from:  FORMAT(GETDATE(), 'HH') + N'00'      with @d char(13) |   |   |   |   |   |
| --    to:    FORMAT(GETDATE(), 'HHmm')            with @d char(13) |   |   |   |   |   |
| --    then set the schedule to every 15 minutes |   |   |   |   |   |
| -- 3. At 18:30, a fresh full on the NAS. Must finish before the 21:00 differential. |   |   |   |   |   |
| EXEC msdb.dbo.sp\_start\_job @job\_name = N'JOB-SQL-FULL'; |   |   |   |   |   |
| -- 4. Thursday morning. Every row dated Dec 16 or later must show a parent on \\\\NAS01, not E: |   |   |   |   |   |
| SELECT d.database\_name, d.backup\_start\_date, m.physical\_device\_name AS parent\_full |   |   |   |   |   |
| FROM msdb.dbo.backupset d |   |   |   |   |   |
| JOIN msdb.dbo.backupset f ON f.backup\_set\_uuid = d.differential\_base\_guid |   |   |   |   |   |
| JOIN msdb.dbo.backupmediafamily m ON m.media\_set\_id = f.media\_set\_id |   |   |   |   |   |
| WHERE d.type = 'I' AND d.backup\_start\_date &gt; '2026-12-10' |   |   |   |   |   |
| ORDER BY d.backup\_start\_date DESC; |   |   |   |   |   |

**Sheet: Recovery**

| Getting back to filing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hours from the moment someone notices. Change a yellow duration and the later steps move. Print this tab: it belongs in the envelope. |   |   |   |   |   |   |
| A. Servers or office gone, filing from Hermiston (from January 30, 2027, once tested) |   |   |   |   |   |   |
| Step | What | Who | Takes (hours) | Starts (hour) | Ends (hour) | How, and where the time comes from |
| 1 | Find out, try to fix, decide. At hour 2, if PortMark is not back, declare. | Ngozi, or Marisol | 2 | 0 | 2 | Set by us. Servers off and expected to stay off: do not wait for hour 2. |
| 2 | Shut off the office PortMark for good. Stop the copying if it is an attack. | Whoever is on site | 0 | 2 | 2 | Two live copies sending under one filer code is worse than none. If the office is gone, skip. |
| 3 | Ring Tidewater and declare. Servers powered on. | Ngozi | 1 | 2 | 3 | Quote, section 3: within one hour. If it is an attack, pick a point from before it started (up to 7 days). |
| 4 | Switch on the PortMark standby licence. Keep sending switched off. | Ngozi, PortMark desk | 0.25 | 3 | 3.25 | PortMark letter, item 1: about 15 minutes, any hour. |
| 5 | Ring PortMark's connection desk. CBP tunnel comes up in Hermiston. | Ngozi | 2 | 3 | 5 | PortMark letter, item 2: up to two hours. |
| 6 | Check both databases for damage. | Ngozi, Tidewater | 2.17 | 3.25 | 5.42 | 2 h 10 in the August test. |
| 7 | Compare PortMark with ACE: what went to CBP and what did not. Note CBP replies we missed; they are not sent again. | Marisol and one other | 2 | 3.25 | 5.25 | Two people, two hours in March, with nothing lost. ACE works from any browser. |
| 8 | Move the three counters forward. Check duty payments already authorized. | Marisol; Jacqueline for duty | 0.25 | 5.42 | 5.67 | See the checks below. |
| 9 | Test message to CBP and back. Then switch sending on, ISFs first by sailing time. | Marisol, PortMark desk | 0.25 | 5.67 | 5.92 | PortMark letter: about 15 minutes. |
|   | First live filing, hours after the outage began |   |   |   | 5.92 | Marisol's limit is 12. |
|   | Same steps with nothing overlapping |   |   |   | 9.92 | Still inside 12. |
|   | Hours from declaring to first live filing |   |   |   | 3.92 |   |
| B. Before the first live filing: do not skip |   |   |   |   |   |   |
| ☐ | COUNTERS. The next entry number, ISF sequence and batch control number sit in PMBROKER (dbo.SeqControl), so a restored copy is behind and would use numbers CBP already has. Find the highest of each in ACE or in anyone's sent messages. Under Setup, Numbering, set each to that number plus 200. If the … |   |   |   |   |   |
| ☐ | REPLIES. CBP responses that arrived after the restore point will not come again. Look them up in ACE: holds, exams, rejected entries. |   |   |   |   |   |
| ☐ | DUTY. Before authorizing any statement, check in ACE whether it was already authorized. The restored copy may not know. |   |   |   |   |   |
| ☐ | SCANS. The index can be up to an hour ahead of the images. List documents indexed after the last image copy and re-scan them from the boxes. |   |   |   |   |   |
| ☐ | ONE COPY LIVE. Confirm the office servers are off, or their connection is unplugged. |   |   |   |   |   |
| C. Until January 30: PortMark server fails but the office is fine. Restore from the NAS onto VH02 |   |   |   |   |   |   |
| Step | What | Who | Takes (hours) | Starts (hour) | Ends (hour) | How |
| 1 | Decide | Ngozi, or Marisol | 2 | 0 | 2 |   |
| 2 | DC01 from image | Tidewater or Gary | 0.33 | 2 | 2.33 | 20 min in August |
| 3 | SQL01 C: from image | Tidewater or Gary | 0.25 | 2.33 | 2.58 | 15 min in August |
| 4 | Databases: latest full | Tidewater or Gary | 0.97 | 2.58 | 3.55 | 58 min in August |
| 5 | Databases: latest differential, then logs to the last 15 min | Tidewater or Gary | 0.5 | 3.55 | 4.05 | Estimate. NOT tested in August. Needs the Dec 16 change. |
| 6 | Consistency check, both databases | Tidewater or Gary | 2.17 | 4.05 | 6.22 | 2 h 10 in August |
| 7 | APP01 from image | Tidewater or Gary | 0.47 | 6.22 | 6.69 | 28 min in August |
| 8 | PortMark services and screens | Tidewater or Gary | 0.58 | 6.69 | 7.27 | 35 min in August |
| 9 | Licence for VH02 | Ngozi, PortMark desk | 0.25 | 7.27 | 7.52 | Standby licence if PortMark will issue it to VH02 first (asked Dec 14). Otherwise the temporary key: weekdays 5 am to 5 pm only, 72 hours, once a year. |
| 10 | Compare with ACE | Marisol and one other | 2 | 7.52 | 9.52 |   |
| 11 | Counters, duty check, test message | Marisol | 0.5 | 9.52 | 10.02 | Section B. Uses the office line, so no CBP change is needed. |
|   | First live filing |   |   |   | 10.02 | Inside 12 only if someone starts at once and the licence desk is open. |
|   | If the OFFICE is gone before January 25, nothing of ours can send to CBP from anywhere. Commencement Bay is the only route. |   |   |   |   |   |
| D. What comes back, in order |   |   |   |   |   |   |
| Order | System | Needed by | Servers | \$ per day |   | Plan |
| 1 | DC01, then SQL01, then APP01: PortMark | 12 hours | 3 | 180 |   | On standby. Declare by phone, any hour. |
| 2 | DOC01: last four months first, then the rest of 2026, then older | End of next working day | 1 | 60 |   | Ask in the same phone call. Tidewater starts next business day. 300 GB loads in about an hour. |
| 3 | FS01: ISF worksheets, Dispatch, Clients, then the rest | 2 working days | 1 | 60 |   | Same call. Dispatch uses carrier websites until then. |
| 4 | EDI01 | 3 working days | 1 | 60 |   | Desks key by hand until then. |
| 5 | ACCT01 | 1 week | 1 | 60 |   | Duty statements run on PortMark, not on this. |
| - | Email, Teams, phones, payroll | Stay up |   |   |   | Hosted elsewhere. Staff log in from laptops through Tidewater's VPN (50 users included). |
| E. What the desks do in the meantime |   |   |   |   |   |   |
|   | Desk | Who leads |   |   |   | First twelve hours and after |
|   | Ocean and ISF | Marisol |   |   |   | Stop keying. Keep one shared list in Teams: client, vessel, loading time, data in or missing. Sort by loading time. At hour 4, if sending is not certain by hour 12, ring Commencement Bay for ISFs on clients marked Y on the Commencement Bay tab. |
|   | Air | Sharon |   |   |   | List freight at SEA by what spoils first: fish, then storage charges. Tell the clients. Air entries get what is left of the 45 a day after ISFs. |
|   | Dispatch | Marisol |   |   |   | Carrier and terminal websites. Two days is fine. |
|   | Compliance | Dana |   |   |   | Says yes or no to Commencement Bay. Rings CBP if entries will be late. If client numbers may have been seen: 72 hours to tell CBP. |
|   | Accounting | Jacqueline |   |   |   | If it is a duty statement day, tell Dana at hour 1. Ask now what CBP accepts if PortMark is down that day. Pay nothing twice: see the duty check. |
|   | EDI clients | Gary or Ngozi |   |   |   | Email the 11 clients and 4 carriers. Desks key by hand. |
|   | Going home afterwards | Ngozi, Gary |   |   |   | On a Saturday, never midweek. Copy Hermiston back, shut Hermiston, ring PortMark to switch the connection, then do section B again. |
| F. Who to ring. Numbers were not in the papers: Ngozi fills these in by December 18. |   |   |   |   |   |   |
|   | Who | For |   |   |   | Number, and what they will ask for |
|   | Tidewater, declare line (all hours) | Standby servers |   |   |   | Number: \_\_\_\_\_\_\_\_\_\_\_\_   They need: caller on our approved list (Ngozi, Marisol, Susan, Gary) |
|   | PortMark connection desk (all hours) | CBP tunnel |   |   |   | Number: \_\_\_\_\_\_\_\_\_\_\_\_   Contract PM-40771, support PIN from the envelope |
|   | PortMark support desk | Licence, temporary key |   |   |   | Number: \_\_\_\_\_\_\_\_\_\_\_\_   Contract PM-40771, support PIN |
|   | Commencement Bay duty broker | Filing for us, weekdays 7 to 6 |   |   |   | Number: on the back of their card. Dana to confirm it is current: \_\_\_\_\_\_\_\_\_\_\_\_ |

… (1 more rows in the original file)

**Sheet: Dates**

| What happens when |   |   |   |   |
|---|---|---|---|---|
| Vendor dates are worked out from the holiday list at the bottom. If Susan signs on another day, change the yellow cell and everything that depends on it moves. |   |   |   |   |
| Susan signs | 2026-12-18 |   |   |   |
| When | Date | Who | What | Depends on, or note |
| Free, before signature | 2026-12-14 | Gary | Switch off the DocVault retention module and enter three holds. See the Gary tab, items 1 and 2. | Purge is set for Sat Jan 2, 11 pm, while he is away. |
| Free | 2026-12-14 | Dana | Stop the shred truck until further notice. | For scans since mid-August the boxes are the only second copy. Every truck removes more. |
| Free | 2026-12-14 | Gary | Copy F: (2026 scans) to USB disk A. Turn off JOB-USB. | Gary tab, items 3 and 4. |
| Free | 2026-12-14 | Ngozi | Asks PortMark: does one standby licence cover us, may it sit on VH02 until January, does the tunnel work at Tidewater with no extra equipment? Asks Tidewater: does the lock renew, is SQL01's L: drive billed? Answers in writing by Thursday. | If an answer changes the cost, Susan hears before Friday. |
| Free | 2026-12-15 | Gary | Repair the F: backup. Encrypt disk A. Turn on warning alerts. | Gary tab, items 5 to 7. |
| Free | 2026-12-16 | Gary | SQL job changes, fresh full backup at 18:30. | Gary tab, items 8 and 9. |
| Free | 2026-12-17 | Gary, Ngozi | Check the databases. Sealed envelopes, spare admin account, share permissions, disk A leaves the building. | Gary tab, items 10 to 14. |
| Free | 2026-12-17 | Dana | Ring Commencement Bay: is the 2023 letter still good, are the prices and the duty number current? Decide yes or no. | The letter ends on 30 days' notice. Nobody has checked since 2023. |
| Signature | 2026-12-18 | Susan | Signs this plan, the Tidewater order, form TSG-40 and the PortMark order. | Tidewater order must carry the conditions listed below. |
| Same day | 2026-12-18 | Dana | Signs the CBP letter of authorization for the second connection. | Only the licensed broker who qualifies us can sign. Assumed to be Dana. |
| Same day | 2026-12-18 | Jacqueline | Authorizes December duty early if the statement is ready. | The 15th working day is Mon Dec 21, Gary's first working day away. |
| Gary away | 2026-12-19 | Ngozi | Covers IT through Jan 4. Reads the backup report every working morning. Makes no changes on duty statement day, Dec 21. | Gary is back Tue Jan 5. |
| Vendor | 2026-12-22 | Tidewater | Gives us the fixed address in Hermiston. TSG-40 takes effect. PortMark issues the standby licence. | Two business days each. |
| Vendor | 2026-12-22 | Ngozi | Sends the complete connection request to PortMark: address plus Dana's letter. | Thu Dec 31 is the last working day that keeps the date. Each working day after that moves it a day. |
| Vendor | 2026-12-23 | Tidewater | Creates the vault (Compliance, 90 days). Starts Microsoft 365 backup. Loads the seed disk in our office, about 26 hours. | Assumes the disk arrives from Tukwila the day before. |
| Vendor | 2026-12-24 | Tidewater | Over the holiday: latest database full goes up the line (about 34 hours), then logs every 15 minutes. | Puts the filing database out of the building before the seed disk is loaded. |
| Vendor | 2026-12-28 | Ngozi | Hands the seed disk to Tidewater and gets a receipt. |   |
| Dec 19 to Jan 3 | 2027-01-02 | Ngozi | Looks at DocVault that evening and on Sunday: no purge has run. | Retention, Schedule should be off. |
| Vendor | 2027-01-04 | PortMark | Count starts on the connection request. | Freeze ends Sun Jan 3. |
| Vendor | 2027-01-05 | Tidewater | Seed disk loaded in Hermiston. Nightly vault copies begin. | Five business days from arrival. |
| January | 2027-01-05 | Gary | Back. Goes through the morning reports with Ngozi. Closes the Tidewater temporary account. |   |
| January | 2027-01-08 | Gary | Takes BKP01 out of the domain. Local logins on NAS01, domain logins off. svc\_backup out of Domain Admins, new password. | Not before he leaves: if it goes wrong, backups stop with nobody here. |
| January | 2027-01-15 | Gary | Encrypts the nine desktops and the SQL backup files. UPS set to shut servers down cleanly after 15 minutes. Remaining share permissions. | UPS lasts about 25 minutes. |
| January | 2027-01-15 | Dana | Sends sub-agent riders to Alki, Cascade Ridge, Interbay and Ballard. | Commencement Bay tab. |
| Vendor | 2027-01-20 | Tidewater | Standby servers live. | Ten business days from loading. |
| Vendor | 2027-01-25 | PortMark | Second CBP connection live. Not used that day. | Also the January duty statement day. |
| Proof | 2027-01-30 | Ngozi, Gary, Marisol | Full test on a Saturday: declare, start, licence, counters, test message to CBP from Hermiston, then switch back. Time every step. | Counts as one of the two free tests. No live filings. |
| Proof | 2027-02-06 | Gary, Tidewater | Restore test of scans and shares from the vault, using only what is in the envelope (line I). | When it passes: shredding restarts, USB disks are wiped and retired. |
| Every month | 2027-02-26 | Ngozi | Picks one scan from this month, one shared file and one deleted email, and has them restored. Signs the log. Then the last Friday of each month. | This is what would have caught the 2026 scans in September. |
| Spring | 2027-03-31 | Dana, Gary | Proper DocVault rules: five years from ENTRY date, POAs never until revoked plus five years, holds tested. Then, and only then, the module goes back on. | Run the preview and have Dana read it first. |
| Summer | 2027-08-14 | Ngozi, Gary, Marisol | Second failover test. Review the plan and the costs. |   |
| Conditions to write on the Tidewater order |   |   |   |   |
| ☐  Line B1 (Hermiston), not B2. |   |   |   |   |
| ☐  Vault in Compliance lock mode, 90 days, set when the bucket is created. Versions kept 13 months. Older blocks still in use are re-locked. |   |   |   |   |
| ☐  SQL01 drive E: left out of the standby. |   |   |   |   |
| ☐  A separate local portal login with its own hardware key, two of them. Not our Microsoft 365 sign-in, which may be down or taken over. |   |   |   |   |
| ☐  Callers who may declare: Ngozi, Marisol, Susan, Gary. |   |   |   |   |
| ☐  DOC01, FS01, EDI01 and ACCT01 can be built on request from the vault. |   |   |   |   |
| ☐  We hold the encryption key. Data returned and destroyed when we leave. |   |   |   |   |
| ☐  Ask for the same prices in year 2. |   |   |   |   |
| Holidays used | Date |   |   |   |
| Christmas Day | 2026-12-25 |   |   |   |
| New Year's Day | 2027-01-01 |   |   |   |
| Martin Luther King Jr. Day | 2027-01-18 |   |   |   |
| Presidents' Day | 2027-02-15 |   |   |   |
| Memorial Day | 2027-05-31 |   |   |   |
| Juneteenth (observed) | 2027-06-18 |   |   |   |
| Independence Day (observed) | 2027-07-05 |   |   |   |
| Labor Day | 2027-09-06 |   |   |   |
| Thanksgiving Day | 2027-11-25 |   |   |   |

**Sheet: Gary by Dec 18**

| Gary: before you leave on Friday, December 18 |   |   |   |   |   |
|---|---|---|---|---|---|
| In order of what hurts most if it is missed. Items 1 to 4 on Monday. None of it needs Susan's signature. The only cost is two security keys, about \$120. No changes on Friday. |   |   |   |   |   |
| No. | Day | Takes | What to do | It worked if | Done |
| 1 | 2026-12-14 | 10 min | DocVault: Retention, Schedule: switch the module OFF. It is set to overwrite 135,863 documents (400 GB) at 11 pm on Saturday, January 2, and they cannot be brought back. | New config export shows module\_enabled false and no next\_run. Send it to Ngozi and Dana. | ☐ |
| 2 | 2026-12-14 | 15 min | DocVault: Retention, Holds: add whole-client holds for TOLO01 (Tolovana Seafoods), SAND01 (Sandpoint Cycle Works) and KETT01 (Kettle Range Outdoor). | Export lists three holds. Dana agrees the names. | ☐ |
| 3 | 2026-12-14 | Overnight | Get disk A from Jacqueline's fire drawer. After 6 pm copy all of DOC01 F: to it in a new folder, leaving what is there:<br>robocopy F:\\ X:\\F\_2026 /E /COPY:DAT /R:2 /W:5 /LOG:X:\\F\_2026.log<br>About 730 GB; the disk has about 3 TB free. | File count and size match F:. Open 20 scans, some from each of January to September. | ☐ |
| 4 | 2026-12-14 | 10 min | Disable JOB-USB. Unplug disk B and put it in the fire drawer. | No run set for January 1. No USB disk plugged into BKP01 except while copying. | ☐ |
| 5 | 2026-12-15 | Overnight | F: backup. The error (0x8004231f) is not enough room for the shadow copy. See how it is set: vssadmin list shadowstorage. If F: is nearly full, put its shadow storage on a drive with room:<br>vssadmin add shadowstorage /For=F: /On=E: /MaxSize=100GB   (use resize if one already exists)<br>or extend … | Log shows F: with about 730 GB and no warning. Restore 20 scans from 2026 to a scratch folder and open them. First check whether the backup browser still has any F: restore point; by the settings the last one expired around October 23. | ☐ |
| 6 | 2026-12-15 | Overnight | Turn on BitLocker for disk A. | Recovery key written down for the envelope (item 11). | ☐ |
| 7 | 2026-12-15 | 20 min | Backup alerts: email on warning, on failure, and when a job does not run. To you and Ngozi. | A test warning reaches both. | ☐ |
| 8 | 2026-12-16 | 1 hour | SQL jobs: the four changes on the Job settings tab. | Thursday's check query shows the parent on \\\\NAS01. | ☐ |
| 9 | 2026-12-16 | Evening | 18:30: run JOB-SQL-FULL once, out of turn. It takes about 85 minutes and must finish before 21:00. | Two .bak files dated Dec 16 on the NAS. | ☐ |
| 10 | 2026-12-17 | 2 hours | Copy Wednesday's two .bak files, ercb.kdbx and the Runbooks folder to disk A. Give the disk to Ngozi, who keeps it at home. | Ngozi signs for it. It holds client numbers: never left in a car. | ☐ |
| 11 | 2026-12-17 | 45 min | Two sealed envelopes: one to Susan to keep at home, one in Jacqueline's fire drawer. Never together with disk A. In each: KeePass master password, backup file password, disk A recovery key, PortMark PIN, firewall and NAS logins, printed Recovery tab. | With you watching, Ngozi opens a copy of ercb.kdbx on her laptop using only the envelope. Re-seal. | ☐ |
| 12 | 2026-12-17 | 45 min | Second Microsoft 365 global admin: cloud-only, not synced from our domain, with a security key. One key to Ngozi, one to Susan. | Ngozi signs in with it. Today the only admin needs your phone. | ☐ |
| 13 | 2026-12-17 | 10 min | Entra sync: check that password hash sync is on. | If it is off, staff may lose email when DC01 is down. Tell Ngozi. | ☐ |
| 14 | 2026-12-17 | 30 min | Shares: Client\_POA\_Working to Compliance and account desks only. Accounting\\ACH to Accounting only. Those two now, the rest in January. | An ops login is refused on both. | ☐ |
| 15 | 2026-12-18 | 30 min | TSG-40: list exactly what Tidewater may do while you are away: install the standby and vault agents, load the seed disk, the settings marked Tidewater on the Job settings tab, and an emergency restore onto VH02 if Ngozi asks. Give them their own account that expires January 6. Not yours. | Susan signs it with the orders. | ☐ |
| 16 | 2026-12-18 | 45 min | Walk Ngozi and Marisol through the August restore: where the jobs are, how to start one, what to ignore. Morning check: everything green, F: included. | Ngozi runs one small file restore herself. Print your August notes for the envelope. | ☐ |
| Left for January on purpose |   |   |   |   |   |
|   | •  svc\_backup password and group changes, and BKP01 leaving the domain. If either goes wrong the backups stop, and you would be in Arizona. |   |   |   |   |
|   | •  SQL backup encryption. The certificate has to be in both envelopes first. |   |   |   |   |
|   | •  VH02 replacement and the appliance: not approved in this plan. See the Costs tab for why. |   |   |   |   |

**Sheet: Accounts**

| Who holds the keys |   |   |   |   |
|---|---|---|---|---|
| One stolen admin password today opens the live servers, the NAS, the backup server and any USB disk plugged in. These changes break that chain. |   |   |   |   |
| Account or key | Today | Change to | By | Who |
| svc\_backup | Runs backups. Domain Admin. Password from March 2021. | Out of Domain Admins. Rights on the backup jobs only. Long new password in KeePass. | 2027-01-08 | Gary |
| gyazzie-adm | Daily admin on everything, backups included. MFA on remote access only. | Split in two: one for servers, one local account for BKP01 and NAS01. MFA on both hosts and BKP01. | 2027-01-08 | Gary |
| NAS01 | Domain logins. Local accounts possible, off. | Local accounts on, domain logins off. Backups write with one account that cannot change settings. | 2027-01-08 | Gary |
| BKP01 | In the domain. | Out of the domain. | 2027-01-08 | Gary |
| KeePass file and its master password | File is on FS01, inside the backup it unlocks. Only Gary knows the password. | Copy on disk A. Password in two sealed envelopes: Susan's home, Jacqueline's fire drawer. | 2026-12-17 | Gary |
| Backup file password | Only in KeePass. | Also in both envelopes. | 2026-12-17 | Gary |
| Microsoft 365 global admin | One, synced from our domain, MFA on Gary's phone. | A second, cloud-only, with two security keys (Ngozi, Susan). | 2026-12-17 | Gary |
| Tidewater portal | Signs in with Microsoft 365 by default. | Separate local login with its own hardware key (Ngozi, Gary). No deletion rights on the vault for anyone; the lock enforces it for 90 days. | 2026-12-23 | Ngozi |
| Tidewater on our servers | None yet. | Own account, expires January 6, listed jobs only (TSG-40). | 2026-12-18 | Gary |
| PortMark PIN and licence file | In KeePass. | Also in both envelopes. | 2026-12-17 | Gary |
| svc\_pmmaint | Full rights on SQL01. | Leave for now. Reduce when PortMark next visits. | 2027-03-31 | Gary |
| ACE logins (Dana, Marisol, Sharon) | Own passwords, MFA on own phones. | No change. They work from any browser, which is why we can check filings with the office gone. |   | No one |
| Nine desktops (air desk, scan station) | Not encrypted. | BitLocker. | 2027-01-15 | Gary |
| Laptops | 31 for 36 staff. Encrypted. | If the office is gone: ocean, ISF and air desks get laptops first. Others share. |   | Ngozi |

**Sheet: Commencement Bay**

| Who Commencement Bay could file for |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| They can file only for a client whose power of attorney lets us appoint a sub-agent. Filings are Dec 2025 to Nov 2026. August was the busiest month (21 working days). The flag comes from Dana's register; change it here when a rider is signed. |   |   |   |   |   |   |   |   |   |   |
| In short |   |   |   |   |   |   |   |   |   |   |
|   |   | ISFs | All filings | ISFs per day, August | All per day, August |   |   |   |   |   |
|   | We file | 10230 | 21719 | 48.0952 | 103.333 |   |   |   |   |   |
|   | They could file today | 3340 | 7649 | 16.3333 | 38.1905 |   |   |   |   |   |
|   | Share | 0.3265 | 0.3522 | 0.3396 | 0.3696 |   |   |   |   |   |
|   | With riders from the top four | 7087 | 15120 | 33.4286 | 72.2857 |   |   |   |   |   |
|   | Share | 0.6928 | 0.6962 | 0.695 | 0.6995 |   |   |   |   |   |
|   | Their limit is 45 filings a business day for five business days, weekdays 7 am to 6 pm. ISFs go first. |   |   |   |   |   |   |   |   |   |
| Client code | Client | ISFs | Ocean entries | Air entries | All filings | Share of all | Can appoint sub-agent? | POA | ISFs in Aug | All in Aug |
| ALKI01 | Alki Home Furnishings | 1397 | 1167 | 223 | 2787 | 0.1283 | N | P-1041, 5291 | 130 | 259 |
| CASC01 | Cascade Ridge Apparel | 972 | 811 | 155 | 1938 | 0.0892 | N | P-1031, 5291 | 89 | 177 |
| INTE01 | Interbay Auto Parts | 760 | 633 | 122 | 1515 | 0.0698 | N | P-1022, 5291 | 74 | 148 |
| BALL01 | Ballard Standing Desk Co. | 618 | 516 | 97 | 1231 | 0.0567 | N | P-1105, Client form | 66 | 132 |
| PACI01 | Pacific Crest Tentmakers | 453 | 378 | 70 | 901 | 0.0415 | Y | P-1085, long form | 41 | 81 |
| EVER01 | Evergreen State Appliance Parts | 398 | 332 | 65 | 795 | 0.0366 | Y | P-1089, long form | 38 | 75 |
| HARB01 | Harbor Steps Electronics | 183 | 153 | 411 | 747 | 0.0344 | Y | P-1121, 5291 | 27 | 109 |
| RAIN01 | Rainier Valley Restaurant Supply | 366 | 305 | 58 | 729 | 0.0336 | N | P-1054, long form | 34 | 68 |
| YESL01 | Yesler Tea Traders | 346 | 286 | 54 | 686 | 0.0316 | Y | P-1063, long form | 35 | 70 |
| THRE01 | Three Tree Toy Company | 298 | 249 | 48 | 595 | 0.0274 | N | P-1066, long form | 30 | 60 |
| NORT02 | Northgate Footwear | 284 | 236 | 46 | 566 | 0.0261 | Y | P-1086, long form | 31 | 62 |
| QUEE01 | Queen Anne Cookware | 281 | 233 | 44 | 558 | 0.0257 | Y | P-1101, long form | 29 | 58 |
| MUKI01 | Mukilteo Fastener Supply | 250 | 208 | 40 | 498 | 0.0229 | N | P-1064, 5291 | 26 | 52 |
| KETT01 | Kettle Range Outdoor, Inc. | 223 | 185 | 36 | 444 | 0.0204 | N | P-1051, 5291 | 22 | 43 |
| SAND01 | Sandpoint Cycle Works LLC | 191 | 161 | 33 | 385 | 0.0177 | N | P-1009, 5291 | 18 | 36 |
| TOLO01 | Tolovana Seafoods Co. | 181 | 151 | 28 | 360 | 0.0166 | N | P-1050, 5291 | 17 | 34 |
| FIRS01 | First Hill Surgical Instruments | 46 | 37 | 102 | 185 | 0.0085 | Y | P-1077, 5291 | 5 | 19 |
| BAIN01 | Bainbridge Kitchenware | 38 | 34 | 106 | 178 | 0.0082 | Y | P-1108, 5291 | 3 | 15 |
| ARBO01 | Arboretum Planters | 95 | 79 | 0 | 174 | 0.008 | Y | P-1083, 5291 | 10 | 18 |
| NEWC01 | Newcastle Drone Parts | 43 | 35 | 96 | 174 | 0.008 | Y | P-1116, long form | 5 | 19 |
| EAST01 | Eastlake Robotics | 40 | 33 | 91 | 164 | 0.0076 | Y | P-1111, 5291 | 4 | 16 |
| SNOQ01 | Snoqualmie Ski Bindings | 88 | 73 | 0 | 161 | 0.0074 | Y | P-1118, 5291 | 10 | 18 |
| TILL01 | Tillicum Smoked Fish | 39 | 31 | 89 | 159 | 0.0073 | Y | P-1091, long form | 4 | 17 |
| WENA01 | Wenatchee Fruit Packaging | 80 | 66 | 12 | 158 | 0.0073 | Y | P-1119, 5291 | 7 | 14 |
| GIGH01 | Gig Harbor Boat Covers | 68 | 57 | 12 | 137 | 0.0063 | Y | P-1102, long form | 6 | 12 |
| UNIV01 | University Lab Glass | 31 | 24 | 78 | 133 | 0.0061 | N | P-1080, Client form | 3 | 14 |
| REDM01 | Redmond Connector Supply | 65 | 54 | 12 | 131 | 0.006 | N | P-1106, Client form | 7 | 14 |
| NISQ01 | Nisqually Camp &amp; Trail | 66 | 56 | 8 | 130 | 0.006 | N | P-1061, 5291 | 6 | 12 |
| LAKE01 | Lakebay Marine Hardware | 52 | 44 | 33 | 129 | 0.0059 | N | P-1065, long form | 4 | 11 |
| MAPL01 | Maple Leaf Nursery Goods | 69 | 59 | 0 | 128 | 0.0059 | N | P-1004, long form | 7 | 13 |
| BURI01 | Burien Beauty Supply | 27 | 23 | 76 | 126 | 0.0058 | N | P-1030, 5291 | 3 | 13 |
| LAUR01 | Laurelhurst Linen | 28 | 23 | 73 | 124 | 0.0057 | Y | P-1110, long form | 2 | 11 |
| GREE01 | Green Lake Paddle Co. | 60 | 51 | 12 | 123 | 0.0057 | Y | P-1104, long form | 6 | 12 |
| ENUM01 | Enumclaw Tractor Parts | 60 | 50 | 12 | 122 | 0.0056 | N | P-1040, 5291 | 6 | 12 |
| EDMO01 | Edmonds Aquarium Supply | 59 | 49 | 12 | 120 | 0.0055 | Y | P-1082, long form | 6 | 12 |
| HOQU01 | Hoquiam Plywood | 66 | 53 | 0 | 119 | 0.0055 | N | P-1042, 5291 | 6 | 11 |
| BLUF01 | Bluff Point Housewares | 64 | 53 | 0 | 117 | 0.0054 | N | P-1002, long form | 7 | 13 |
| WHIT01 | White Center Produce | 62 | 54 | 0 | 116 | 0.0053 | Y | P-1117, 5291 | 6 | 11 |
| ROSL01 | Roslyn Stove Works | 63 | 52 | 0 | 115 | 0.0053 | Y | P-1046, 5291 | 6 | 11 |
| DELR01 | Delridge Phone Accessories | 25 | 21 | 69 | 115 | 0.0053 | Y | P-1100, long form | 2 | 10 |
| NORT01 | North Bend Tire Importers | 54 | 45 | 12 | 111 | 0.0051 | N | P-1072, 5291 | 5 | 10 |
| HADL01 | Hadlock Upholstery | 45 | 38 | 26 | 109 | 0.005 | N | P-1001, 5291 | 4 | 11 |
| MAUR01 | Maury Island Sea Salt | 60 | 49 | 0 | 109 | 0.005 | Y | P-1107, 5291 | 6 | 11 |
| HIGH01 | High Point Solar Mounting | 58 | 47 | 0 | 105 | 0.0048 | Y | P-1096, long form | 6 | 11 |
| VIEW01 | View Ridge Hardware | 23 | 20 | 59 | 102 | 0.0047 | Y | P-1094, 5291 | 2 | 10 |
| CHUC01 | Chuckanut Foods | 55 | 46 | 0 | 101 | 0.0047 | Y | P-1008, 5291 | 5 | 9 |
| WALL01 | Wallingford Bath &amp; Kitchen | 55 | 45 | 0 | 100 | 0.0046 | N | P-1071, 5291 | 5 | 9 |
| CROW01 | Crown Hill Cutlery | 46 | 37 | 12 | 95 | 0.0044 | N | P-1112, Client form | 4 | 9 |
| DESM01 | Des Moines Flooring LLC | 38 | 32 | 25 | 95 | 0.0044 | N | P-1044, 5291 | 4 | 11 |

… (47 more rows in the original file)

**Sheet: POAs at risk**

| The 76 powers of attorney the January 2 purge would erase |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| DocVault counts five years from the day a scan was stored, not from the entry date or the day a POA was revoked. The paper was shredded in 2021. Active POAs must be kept; revoked ones for five years after revocation (19 CFR 111.23). |   |   |   |   |   |   |   |   |
| Would be erased | 76 |   |   |   |   |   |   |   |
| still active | 52 |   |   |   |   |   |   |   |
| revoked, still inside five years | 11 |   |   |   |   |   |   |   |
| the rest | 13 |   |   |   |   |   |   |   |
| POA | Client code | Client | Form | Status | Revoked | Stored in DocVault | Keep until | What happens if it goes |
| P-1001 | HADL01 | Hadlock Upholstery | CBP 5291 | Active |   | 2021-06-17 | While active | No proof we may file for them |
| P-1002 | BLUF01 | Bluff Point Housewares | ERCB long form | Active |   | 2021-06-17 | While active | No proof we may file for them |
| P-1003 | TACO01 | Tacoma Narrows Kites | CBP 5291 | Revoked | 2019-01-28 | 2021-06-23 | 2024-01-28 | Past five years. Dana to confirm client inactive |
| P-1004 | MAPL01 | Maple Leaf Nursery Goods | ERCB long form | Active |   | 2021-06-16 | While active | No proof we may file for them |
| P-1005 | TWIS01 | Twisp Saddlery | CBP 5291 | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1006 | SKAG01 | Skagit Orchard Equipment | CBP 5291 | Active |   | 2021-06-17 | While active | No proof we may file for them |
| P-1007 | CARN01 | Carnation Feed &amp; Seed | CBP 5291 | Revoked | 2024-08-26 | 2021-06-17 | 2029-08-26 | Still inside five years |
| P-1008 | CHUC01 | Chuckanut Foods | CBP 5291 | Active |   | 2021-06-25 | While active | No proof we may file for them |
| P-1009 | SAND01 | Sandpoint Cycle Works LLC | CBP 5291 | Active |   | 2021-06-24 | While active | No proof we may file for them |
| P-1010 | SALM01 | Salmon Bay Electric Motor | ERCB long form | Active |   | 2021-06-15 | While active | No proof we may file for them |
| P-1011 | FREM01 | Fremont Bicycle Accessories | CBP 5291 | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1012 | KING01 | Kingston Candle Company | CBP 5291 | Active |   | 2021-06-25 | While active | No proof we may file for them |
| P-1013 | EBEY01 | Ebey Trading Co. | CBP 5291 | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1014 | KACH01 | Kachess Fitness Equipment | CBP 5291 | Active |   | 2021-06-14 | While active | No proof we may file for them |
| P-1015 | MEDI01 | Medina Table Linens | CBP 5291 | Revoked | 2019-07-01 | 2021-06-15 | 2024-07-01 | Past five years. Dana to confirm client inactive |
| P-1016 | SHOR01 | Shoreline Skate | ERCB long form | Revoked | 2021-05-18 | 2021-06-16 | 2026-05-18 | Past five years. Dana to confirm client inactive |
| P-1017 | LESC01 | Leschi Paper Goods | ERCB long form | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1018 | ISSA01 | Issaquah Sporting Goods | CBP 5291 | Active |   | 2021-06-15 | While active | No proof we may file for them |
| P-1019 | DUNG01 | Dungeness Cold Storage | CBP 5291 | Active |   | 2021-06-18 | While active | No proof we may file for them |
| P-1020 | JUAN01 | Juanita Garden Products | ERCB long form | Active |   | 2021-06-22 | While active | No proof we may file for them |
| P-1021 | EVER02 | Everett Gasket | CBP 5291 | Revoked | 2025-10-10 | 2021-06-21 | 2030-10-10 | Still inside five years |
| P-1022 | INTE01 | Interbay Auto Parts | CBP 5291 | Active |   | 2021-06-22 | While active | No proof we may file for them |
| P-1023 | PUYA01 | Puyallup Bulb Growers | CBP 5291 | Revoked | 2020-09-28 | 2021-06-18 | 2025-09-28 | Past five years. Dana to confirm client inactive |
| P-1024 | AURO01 | Aurora Billiards Supply | CBP 5291 | Revoked | 2024-08-05 | 2021-06-14 | 2029-08-05 | Still inside five years |
| P-1025 | HOLM01 | Holman Road Auto Glass | CBP 5291 | Revoked | 2023-06-13 | 2021-06-15 | 2028-06-13 | Still inside five years |
| P-1026 | FAUN01 | Fauntleroy Pet Supply | CBP 5291 | Active |   | 2021-06-23 | While active | No proof we may file for them |
| P-1027 | PIKE01 | Pike Street Novelty | CBP 5291 | Revoked | 2019-11-20 | 2021-06-18 | 2024-11-20 | Past five years. Dana to confirm client inactive |
| P-1028 | PORT01 | Portage Bay Optics | CBP 5291 | Active |   | 2021-06-15 | While active | No proof we may file for them |
| P-1029 | SULT01 | Sultan Chain Saw | CBP 5291 | Revoked | 2019-09-12 | 2021-06-24 | 2024-09-12 | Past five years. Dana to confirm client inactive |
| P-1030 | BURI01 | Burien Beauty Supply | CBP 5291 | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1031 | CASC01 | Cascade Ridge Apparel | CBP 5291 | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1032 | GOLD01 | Gold Bar Mining Supply | CBP 5291 | Revoked | 2024-12-30 | 2021-06-16 | 2029-12-30 | Still inside five years |
| P-1033 | RENT01 | Renton Vacuum &amp; Sewing | ERCB long form | Revoked | 2020-01-27 | 2021-06-21 | 2025-01-27 | Past five years. Dana to confirm client inactive |
| P-1034 | OCOS01 | Ocosta Crab Gear | CBP 5291 | Revoked | 2020-10-26 | 2021-06-17 | 2025-10-26 | Past five years. Dana to confirm client inactive |
| P-1035 | DASH01 | Dash Point Surf Co. | ERCB long form | Revoked | 2023-06-16 | 2021-06-17 | 2028-06-16 | Still inside five years |
| P-1036 | INDE01 | Index Granite Works | ERCB long form | Revoked | 2025-04-15 | 2021-06-21 | 2030-04-15 | Still inside five years |
| P-1037 | BAIN01 | Bainbridge Kitchenware | CBP 5291 | Revoked | 2020-01-06 | 2021-06-23 | 2025-01-06 | Past five years. Dana to confirm client inactive |
| P-1038 | HARB01 | Harbor Steps Electronics | ERCB long form | Revoked | 2021-05-07 | 2021-06-22 | 2026-05-07 | Past five years. Dana to confirm client inactive |
| P-1039 | PORT02 | Port Gamble Trading | ERCB long form | Active |   | 2021-06-17 | While active | No proof we may file for them |
| P-1040 | ENUM01 | Enumclaw Tractor Parts | CBP 5291 | Active |   | 2021-06-15 | While active | No proof we may file for them |
| P-1041 | ALKI01 | Alki Home Furnishings | CBP 5291 | Active |   | 2021-06-17 | While active | No proof we may file for them |
| P-1042 | HOQU01 | Hoquiam Plywood | CBP 5291 | Active |   | 2021-06-16 | While active | No proof we may file for them |
| P-1043 | POUL01 | Poulsbo Marine Electronics | CBP 5291 | Revoked | 2019-12-23 | 2021-06-21 | 2024-12-23 | Past five years. Dana to confirm client inactive |
| P-1044 | DESM01 | Des Moines Flooring LLC | CBP 5291 | Active |   | 2021-06-23 | While active | No proof we may file for them |
| P-1045 | NORM01 | Normandy Park Golf | ERCB long form | Revoked | 2019-12-09 | 2021-06-21 | 2024-12-09 | Past five years. Dana to confirm client inactive |
| P-1046 | ROSL01 | Roslyn Stove Works | CBP 5291 | Active |   | 2021-06-25 | While active | No proof we may file for them |
| P-1047 | LUMM01 | Lummi Island Coffee | ERCB long form | Active |   | 2021-06-18 | While active | No proof we may file for them |
| P-1048 | OLAL01 | Olalla Wine Importers | CBP 5291 | Active |   | 2021-06-17 | While active | No proof we may file for them |
| P-1049 | LICT01 | Licton Springs Spa | CBP 5291 | Revoked | 2022-05-20 | 2021-06-18 | 2027-05-20 | Still inside five years |
| P-1050 | TOLO01 | Tolovana Seafoods Co. | CBP 5291 | Active |   | 2021-06-21 | While active | No proof we may file for them |
| P-1051 | KETT01 | Kettle Range Outdoor, Inc. | CBP 5291 | Active |   | 2021-06-14 | While active | No proof we may file for them |
| P-1052 | PILC01 | Pilchuck Glass Imports | ERCB long form | Active |   | 2021-06-22 | While active | No proof we may file for them |
| P-1053 | QUIL01 | Quilcene Net &amp; Twine | ERCB long form | Active |   | 2021-06-21 | While active | No proof we may file for them |

… (23 more rows in the original file)

**Sheet: Evidence**

| What the logs say |   |   |   |   |   |
|---|---|---|---|---|---|
| Each finding, where it is in the papers, and how sure we are. The nightly detail is underneath. |   |   |   |   |   |
| No. | Finding | Where it is | How sure |   |   |
| 1 | The 2026 scans (DOC01 F:, 730 GB) have no backup. | BKP01 log: F: "skipped, insufficient storage for shadow copy (0x8004231f)" on all 82 nights from Sep 19 to Dec 9, reported as "Success (1 warning)". Last good copy Sep 18; restore points go after 35 days, so it expired about Oct 23. USB disk A last held F: on Sep 1 and was overwritten Nov 1. | High. The monthly USB copy shrank by 664 GB from Sep 1 to Oct 1 (6,095 to 5,431 GB) and has not recovered, which fits F: dropping out. Gary to check the backup browser. |   |   |
| 2 | DocVault will purge 135,863 documents on Jan 2, 2027. | DocVault export: module switched on by the Nov 14 upgrade, rule 1,825 days from the day stored, next\_run 2027-01-02 23:00, no holds, overwrite on, no recycle bin, notice to Gary only. First run. | Certain, from the system's own preview. Includes early 2022 entries whose paperwork came in before 2022. |   |   |
| 3 | The database falls back to last Saturday. | msdb export: all 30 PMBROKER and all 30 DOCVAULT differentials Nov 5 to Dec 9 have as parent the 2 am file on E:\\PMMaint\\Backup, which is overwritten nightly and sits on the same server. Logs are kept 72 hours. From late Tuesday on, the logs no longer reach back to Saturday. | High. With E: gone, a loss on a Friday costs almost a week of keying: 400 to 500 filings. |   |   |
| 4 | Nothing is outside the suite. | Server list: servers, NAS, backup server, UPS in one closet; USB disks on site. Both USB disks sit in the suite. | Certain. |   |   |
| 5 | One password opens everything, backups included. | Accounts tab of the server list: svc\_backup and gyazzie-adm are Domain Admins; BKP01 and the NAS use domain logins. Password from March 2021. | Certain. |   |   |
| 6 | Locked out of our own backups. | Backup password is in KeePass on FS01, inside the backup it encrypts. Master password known to Gary only. Microsoft 365 admin needs Gary's phone. | Certain. |   |   |
| 7 | The August test passed, for what it tested. | Gary's email: Saturday full only, no differential or logs; PortMark opened read-only; no transmission tried; DOC01 and FS01 not restored; scans checked were from 2022 and 2024, which are not on F:. And it was before Sep 19. | Certain. It took 4 h 46 min. |   |   |
| 8 | The nightly index rebuild would sink the standby. | Log backups at 3, 4 and 5 am average 203 GB a day for both databases, against 8 GB for the rest of the day. Tidewater assumed 16 GB a day in all. | High. See Sizing. |   |   |
| 9 | Tidewater's standby cannot file as sold. | PortMark letter items 1 and 2: read-only on other hardware without the standby licence; CBP accepts traffic only from the address on record. | Certain. |   |   |
| 10 | The FS01 failure on Oct 22 was recovered. | BKP01 log: NAS not reachable, retry succeeded the same night. | No action. |   |   |
| Database log and differential per day (GB before compression) |   |   |   |   |   |
|   | Day | Log, whole day | of which 3, 4 and 5 am | Differential, 9 pm | Its parent is |
|   | 2026-11-05 | 211.7 | 201.4 | 211.3 | SQL01 E:, overwritten nightly |
|   | 2026-11-06 | 216.2 | 205.2 | 209.9 | SQL01 E:, overwritten nightly |
|   | 2026-11-07 | 203.2 | 202.5 |   | Saturday full to the NAS |
|   | 2026-11-08 | 206.2 | 204 | 213 | SQL01 E:, overwritten nightly |
|   | 2026-11-09 | 210.5 | 199.4 | 209.7 | SQL01 E:, overwritten nightly |
|   | 2026-11-10 | 214.8 | 204 | 211.3 | SQL01 E:, overwritten nightly |
|   | 2026-11-11 | 211 | 202.6 | 208.7 | SQL01 E:, overwritten nightly |
|   | 2026-11-12 | 216.8 | 205.2 | 216.5 | SQL01 E:, overwritten nightly |
|   | 2026-11-13 | 209.8 | 199.6 | 215.8 | SQL01 E:, overwritten nightly |
|   | 2026-11-14 | 199.6 | 198.9 |   | Saturday full to the NAS |
|   | 2026-11-15 | 207 | 204.9 | 211 | SQL01 E:, overwritten nightly |
|   | 2026-11-16 | 215.2 | 204.3 | 209.3 | SQL01 E:, overwritten nightly |
|   | 2026-11-17 | 214.8 | 203.8 | 215.7 | SQL01 E:, overwritten nightly |
|   | 2026-11-18 | 213.3 | 202 | 207.9 | SQL01 E:, overwritten nightly |
|   | 2026-11-19 | 213.7 | 202.6 | 209.8 | SQL01 E:, overwritten nightly |
|   | 2026-11-20 | 214.3 | 203 | 210.7 | SQL01 E:, overwritten nightly |
|   | 2026-11-21 | 200.9 | 200.3 |   | Saturday full to the NAS |
|   | 2026-11-22 | 203.9 | 201.7 | 209.7 | SQL01 E:, overwritten nightly |
|   | 2026-11-23 | 216.2 | 205 | 210.4 | SQL01 E:, overwritten nightly |
|   | 2026-11-24 | 211.8 | 200.7 | 211.3 | SQL01 E:, overwritten nightly |
|   | 2026-11-25 | 212.1 | 200.6 | 214.9 | SQL01 E:, overwritten nightly |
|   | 2026-11-26 | 206.7 | 205.6 | 214 | SQL01 E:, overwritten nightly |
|   | 2026-11-27 | 204.1 | 199.2 | 214.7 | SQL01 E:, overwritten nightly |
|   | 2026-11-28 | 204.3 | 203.7 |   | Saturday full to the NAS |
|   | 2026-11-29 | 201.4 | 199.2 | 210.3 | SQL01 E:, overwritten nightly |
|   | 2026-11-30 | 211.8 | 201.2 | 209.2 | SQL01 E:, overwritten nightly |
|   | 2026-12-01 | 216.1 | 204.7 | 214.8 | SQL01 E:, overwritten nightly |
|   | 2026-12-02 | 210.6 | 199.6 | 213.2 | SQL01 E:, overwritten nightly |
|   | 2026-12-03 | 217.1 | 206.1 | 211.1 | SQL01 E:, overwritten nightly |
|   | 2026-12-04 | 215.9 | 204.2 | 213.2 | SQL01 E:, overwritten nightly |
|   | 2026-12-05 | 206.3 | 205.6 |   | Saturday full to the NAS |
|   | 2026-12-06 | 206.5 | 204.3 | 212.7 | SQL01 E:, overwritten nightly |
|   | 2026-12-07 | 211.6 | 200.5 | 212.6 | SQL01 E:, overwritten nightly |
|   | 2026-12-08 | 217.3 | 206.1 | 215.9 | SQL01 E:, overwritten nightly |
|   | 2026-12-09 | 214.1 | 202.4 | 215.1 | SQL01 E:, overwritten nightly |

… (1 more sheets in the original file: Assumptions)
