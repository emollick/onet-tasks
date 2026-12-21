# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Open\_Pen\_Database\_Strategy.docx

[Open the file](output/Open_Pen_Database_Strategy.docx) · Word document, 281 KB

From James Hussain, for the Data Steering Committee meeting of January 29, 2026. Numbers are in Open_Pen_Database_Workbook.xlsx.

**We recommend that you approve this plan.** Everything the Floyd Valley (FVP) program must have by July 6 is in place on June 18, with June 25 as the fallback. It runs on the server we own and uses \$15,437.50 of the \$19,000 set aside.

**What we will do.** We will work out each load’s sow farms from the pig movements, by farm and wean date, and judge each certificate on the day the pigs were weaned. The “Open Pen” label in the warehouse today names one farm per group. From April to December 2025, 1,156 of our 1,294 FVP loads (89%) held pigs from more than one sow farm. The label marks 797 of those 1,294 loads as Open Pen. Only 100 would have qualified under Schedule C.

**When**

| **Thursday** | **What goes in**                                                          | **What you get**                                                 |
|--------------|---------------------------------------------------------------------------|------------------------------------------------------------------|
| Feb 26       | Shorter nightly job                                                       | Feed report no longer waits on the sow system                    |
| Apr 30       | Certificates, movements and origin shares                                 | Origin worked out every night, on test for the program           |
| May 21       | Origin statement and trace                                                | Ready for the FVP conformance test, June 1 to 12                 |
| Jun 18       | Morning list, corrected statements, carcass detail and settlement tie-out | **All Must items in place for July 6**                           |
| Jul 16       | Sow system read by changes only                                           | Job done by about 02:00, and 04:15 on Sundays, through June 2027 |
| Aug 20       | Closeouts stay with the grower at placement                               | In time for bonuses on September 8                               |
| Oct 15       | Carcass results by site, group and sow farm                               | Nancy’s Should items                                             |

**What you are approving**

1\. The approach: origin from movements, judged on wean dates. The one-farm label is retired on June 18.

2\. The seven release dates above.

3\. Up to 162.5 hours of outside load development at \$95, **\$15,437.50**, from March 2. We are 151 hours short of the Must work without it. The other \$3,562.50 stays unspent unless Marilyn releases it.

4\. Cheyenne’s 22 and Juan’s 14 hours a week continuing to October 15. The January 13 minutes give no end date.

**What the database cannot fix.** From July to December 2025 we delivered about 630 qualifying head a week to FVP. The plan is 2,900. Production has to keep certified pigs apart from the nursery on, and that includes the pigs weaned since January 5. Certificates must also renew without a gap. Cedar Bend’s runs out on February 9 (renewal inspection booked for January 27), Wall Lake’s on March 16 and Early South’s on April 27. Pigs weaned in a gap disqualify every load they end up in.

#### 1. What the 2025 movements show

These counts cover every FVP market load from April 1 to December 31, 2025, when the movement extract is complete. Void rows are left out and shares follow Schedule C 3.3. A second calculation, written separately, gave the same counts.

| **FVP loads, April to December 2025**                                    | **Loads** | **Share** |
|--------------------------------------------------------------------------|-----------|-----------|
| All loads                                                                | 1,294     | 100%      |
| Pigs from more than one sow farm                                         | **1,156** | 89%       |
| Pigs from three or more sow farms                                        | 827       | 64%       |
| Tail-enders somewhere behind the load                                    | 208       | 16%       |
| Cut from a group that took in more pigs afterward                        | 127       | 10%       |
| Labeled “Open Pen” today                                                 | **797**   | 62%       |
| of these, would have qualified                                           | **100**   | 8%        |
| of these, include a farm that never had a certificate                    | 592       | 46%       |
| of these, certified farms only, but weaned outside the certificate dates | 105       | 8%        |
| Load ticket keyed after the delivery day                                 | 128       | 10%       |

Four things follow.

- **Mixing starts in the nursery.** Of the 139 nursery groups first stocked in 2025, 120 took pigs from more than one sow farm. Watching tail-enders alone would not find it.

- **One farm per group is not usable.** 44% of the head delivered came from a farm other than the one named. No unlabeled load would have qualified, so the label only errs by saying yes.

- **Wean date matters as much as farm.** In 105 loads every farm is certified today, yet some pigs were weaned before the certificate began or while Wall Lake was suspended (June 6 to July 10).

- **The mix depends on the day.** If we used a group’s final mix for all its loads, a farm or a percentage (by 1.0 point or more) would be wrong on 126 loads, and the answer itself would be wrong on 11.

One limit: PIGGROUP was not in the attachments, so we rebuilt the named farm from its rule, the farm that sent the most pigs in the first placement week. We check it against the real column in Release 2. The origin figures do not depend on it.

#### 2. Modeling

(picture: Data flow: sources feed the new history and load tables, which feed the group origin bridge, the eligibility and statement facts, carcass, and closeout.)

Yellow: sources. Blue: new tables. White: tables we have. Site, Group, Date and Packer are shared by all and left out of the picture.

##### Grain of each new table

| **Table**            | **One row is**                                                             | **Release** |
|----------------------|----------------------------------------------------------------------------|-------------|
| FactPigMove          | one version of one GroupTrac movement                                      | 2           |
| BridgeGroupOrigin    | one group, on one date its mix changed, for one sow farm and one wean date | 2           |
| FactOriginStatement  | one statement version, for one sow farm and one wean date                  | 3           |
| FactGroupEligibility | one open finishing or wean-to-finish group on one night                    | 4           |
| FactCarcass          | one carcass in the latest version of its FVP file                          | 4           |
| FactLoadFarmEst      | one FVP load for one sow farm, with estimated head and carcass results     | 7           |
| DimCertificate       | one certificate period for one sow farm, as recorded (history kept)        | 2           |
| DimLoad              | one load ticket                                                            | 3           |
| SiteGrowerHistory    | one site for one period with one grower and contract                       | 6           |

##### How origin is carried

A wean movement gives a group its first rows: sow farm, wean date, head received. When a group receives pigs, every row behind the sender’s mix on that date comes across, weighted by head received. Deaths, culls and earlier sales change nothing, as Schedule C says. The group’s new mix is stored from that date, so a load reads the mix in force on its own delivery date. Movements on the delivery date count. Shares are stored unrounded and rounded to one decimal only on the statement, and they must total 100%. Each row also carries the certificate valid on its wean date, or “none”. A load qualifies when no row behind it says “none”. A farm that rounds to 0.0% is still listed and still counts.

The trace pack prints the same chain: each group, movement, wean date and certificate behind the load. A statement is worked out for every FVP load, not only program loads, because the conformance test may pick loads that do not qualify.

| **Decision and choice**                                                                                                                                   | **Reason**                                                                                              | **Turned down**                                                                                                              |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Origin.** Shares by sow farm and wean date, carried from the movements.                                                                                 | 1,156 of 1,294 loads are mixed, and a suspension can fall between a first and a last wean date.         | One named farm per group: wrong on 697 loads. Farm shares with only first and last wean date: would miss a gap between them. |
| **Mix kept by date.** A new set of rows each time a group receives pigs.                                                                                  | 127 loads left before their group took in more pigs.                                                    | One final mix per group: wrong answer on 11 loads.                                                                           |
| **Certificates.** Every period is kept as a row. A suspension ends one row and a reinstatement starts another.                                            | R-03. A later lapse or renewal leaves earlier wean dates alone.                                         | The IsOpenPen flag on DimSite. It knows only today.                                                                          |
| **Site history.** Grower name and contract number go into SiteGrowerHistory. The closeout stores the grower at placement. DimSite stays one row per site. | 11 sites changed grower in 2025. Grower names leave the table that everyone joins to, which helps R-09. | DimSite as Type 2. It would re-key every fact, including 528.7 million barn readings, and break the one-to-one site map.     |
| **Corrected movements.** Each change or void closes the old version and opens a new one.                                                                  | GroupTrac overwrites its old values, so ours is the only copy of what we knew when we sent a statement. | Overwriting the row. We could not show “on what data” (R-07).                                                                |
| **Statements.** What we sent is frozen, line by line, with the file, the time sent and the load run.                                                      | FVP may audit for years. A rebuilt statement could differ from the one sent.                            | Rebuilding the statement when someone asks.                                                                                  |
| **Release.** The job drafts each statement. Lauren checks and releases it.                                                                                | Three failed statements in a quarter put us on review with FVP.                                         | Sending automatically at the end of the job.                                                                                 |
| **Carcass by sow farm (R-12).** Load results shared out by origin percent, in columns ending in Est.                                                      | FVP cannot tell us which carcass came from which farm.                                                  | Using only single-farm loads. That is 138 of 1,294. We will show them beside the estimate as a check.                        |

##### Type 1 or Type 2, and who signs

| **Attribute**                                      | **Treatment**                                                                                                                                                                 | **Signs**     |
|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Certificate number, from, through, status          | History                                                                                                                                                                       | Lauren        |
| Grower name, contract number                       | History (moves out of DimSite)                                                                                                                                                | Linda         |
| Premises ID                                        | Current value on DimSite. Old IDs are kept in SiteMap, because two sites were renumbered in 2024 and the FVP history will carry the old ones. Statements keep the ID as sent. | Lauren        |
| Site name, county, barns, head spaces; group dates | Type 1                                                                                                                                                                        | Nancy         |
| IsOpenPen, SourceSowFarm                           | Retired from reports June 18                                                                                                                                                  | Nancy, Lauren |

##### What happens when a movement is corrected

1\. The nightly copy of PIGMOVE is compared with the current version of every movement. Any difference, whatever its age, opens a new version. In 2025, 327 of 3,949 movements were changed after the day they were keyed, up to 44 days after the move.

2\. The receiving group and every group it later fed are rebuilt as whole groups.

3\. Every statement already sent on a load from those groups is recalculated and compared with the last version sent.

4\. If a farm, certificate or wean date differs, or a percentage shown moves by 1.0 point or more, the next version is drafted and listed for Lauren that morning. She has two business days to release it. Smaller differences are logged and not sent.

5\. A backdated certificate change follows the same path from step 2.

On the 2025 record this is rare. Seven of 1,294 loads had a movement behind them edited after the statement would have gone out, and not every edit changes a share.

#### 3. Three loads through the design

| **Load**             | **Sow farm**    | **Premises ID** | **Percent** | **First wean** | **Last wean** | **Certificate on the wean dates**                    |
|----------------------|-----------------|-----------------|-------------|----------------|---------------|------------------------------------------------------|
| **LT-25-02457**      | SF02 Cedar Bend | 00M2R9D         | 54.3        | Jun 9          | Jun 12        | OPA-1152                                             |
| Dec 4, 163 head      | SF07 Wall Lake  | 00P6B4R         | 45.7        | Jun 9          | Jun 12        | **None** (suspended)                                 |
| **Does not qualify** |                 |                 | 100.0       |                |               | Group F2532-07                                       |
| **LT-25-02650**      | SF07 Wall Lake  | 00P6B4R         | 38.4        | Jun 2          | Jun 19        | OPA-1158 for Jun 2 and 5; **none** for Jun 16 and 19 |
| Dec 30, 170 head     | SF06 Nemaha     | 00H3F8Q         | 29.6        | Jun 17         | Jun 24        | **None** (never certified)                           |
|                      | SF01 Lake View  | 00K4X7P         | 27.7        | Jun 19         | Jun 23        | **None** (never certified)                           |
|                      | SF02 Cedar Bend | 00M2R9D         | 2.5         | Jun 5          | Jun 5         | OPA-1152                                             |
|                      | SF08 Schaller   | 00K7D5Z         | 1.8         | Jun 6          | Jun 6         | **None** (not yet certified)                         |
| **Does not qualify** |                 |                 | 100.0       |                |               | Group F2534-03                                       |
| **LT-25-02653**      | SF02 Cedar Bend | 00M2R9D         | 51.8        | Jul 17         | Jul 21        | OPA-1152                                             |
| Dec 30, 169 head     | SF07 Wall Lake  | 00P6B4R         | 48.2        | Jul 17         | Jul 21        | OPA-1158-R (reinstated Jul 11)                       |
| **Qualifies**        |                 |                 | 100.0       |                |               | Group F2537-07                                       |

All dates are 2025. **The label we use today would call all three loads Open Pen.** For LT-25-02457 and LT-25-02653 the farms are the same two. The difference is that Wall Lake was suspended in June and reinstated on July 11.

**LT-25-02650, worked.** Group F2534-03 had received 813 head from nursery N2525-02, 386 from N2525-05 and 104 tail-enders from F2530-07, 1,303 in all. Cedar Bend’s 2.5% arrived only with the tail-enders: 744 of 2,406 pigs in their nursery, times 104 of 1,303. Even without the tail-enders the load fails. The workbook sheet “Origin check” has every movement and its MoveID, for Lauren’s hand check. Finishing-site Premises IDs were not in the attachments, so they are missing here. The real statement carries them.

#### 4. Design

##### Keys, matching and file handling

| **Decision and choice**                                                                                                                                                                      | **Reason**                                                                                                                                   | **Turned down**                                                                                         |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| **Load key.** DimLoad gives each ticket one lasting key, built from the GroupTrac market movement.                                                                                           | FactLoadSale is emptied and renumbered every night, so nothing can safely point to it. A carcass file can also arrive before the settlement. | Using LoadSaleKey.                                                                                      |
| **Ticket matching.** Match as received, then strip punctuation and restore the zeros (LT2502457 and LT-25-2457 both become LT-25-02457), then a saved hand-match list on kill date and head. | 97.9% match as received and 99.8% after clean-up. At about 2,060 FVP loads a year, some four need a hand match.                              | Tattoo number: right on only 94.1%. Automatic matching on date and head: a wrong guess would be silent. |
| **No match.** The row loads to key -1 and is listed. A load or group with no origin cannot qualify.                                                                                          | Standard 3. Nothing is dropped and nothing passes by default.                                                                                | Holding the file until it is clean.                                                                     |
| **Resent files.** A higher FileVersion replaces the whole file. A lower or equal one is logged and ignored.                                                                                  | Schedule C 5.2, and a rerun gives the same result.                                                                                           | Merging carcass by carcass, which would leave behind rows FVP had removed.                              |

##### Storage and indexing

Space is not a constraint. All the new data at full retention, with 30% added, takes **3.8 GB**, and 3.1 GB of that is the archive of files sent. The data drive has 136 GB free. Even in December 2034 about 122 GB would be left, or 66 GB if barn readings were never purged.

| **Table**            | **Rows at full retention** | **Ordered by**                    | **Second index**         | **Page compression** |
|----------------------|----------------------------|-----------------------------------|--------------------------|----------------------|
| FactCarcass          | 2,720,000                  | Kill date, FileID, carcass        | Load                     | Yes                  |
| FactGroupEligibility | 409,000                    | Date, group                       | None                     | Yes                  |
| FactOriginStatement  | 105,000                    | Load, version, farm, wean date    | None                     | Yes                  |
| BridgeGroupOrigin    | 35,000                     | Group, from-date, farm, wean date | Wean date and farm       | No                   |
| FactPigMove          | 38,000                     | MoveID, version                   | Receiving group and date | No                   |

| **Decision and choice**                                                                          | **Reason**                                                                                                                | **Turned down**                                                                                                              |
|--------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Plain row storage with page compression** over 100,000 rows. No partitions and no columnstore. | FactCarcass peaks at 2.7 million rows, against the 10 million in our standard. It is read by load and purged once a year. | Columnstore: 0.2 GB instead of 0.5 GB, which is not worth slower single-load reads. Monthly partitions: no purge needs them. |

##### Retention

| **Data**                                     | **Kept for**                                                                                                | **Why**                                                                                                                                                     |
|----------------------------------------------|-------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Statements, sent files, carcass, loads       | 7 years from the end of the calendar year of the load                                                       | Our rule is longer than Schedule C’s 5 years from delivery. A July 6, 2026 load stays until December 31, 2033.                                              |
| Movements, groups, origin rows, certificates | 7 years from the end of the year the group closes, **or as long as the last load that used them, if later** | At least 383 of 1,678 FVP loads in 2025 trace to a group that closed the year before. The standard alone would purge their proof a year early.              |
| Grower history                               | As long as the closeouts that use it                                                                        | Supports settlement.                                                                                                                                        |
| FVP files as received (stg)                  | 13 months from receipt                                                                                      | Standard 6. Covers FVP’s 10-day resend window.                                                                                                              |
| Barn readings (existing)                     | 6 years                                                                                                     | **The first purge is due this month, and the nightly job has no step for it.** Cheyenne drops the oldest month by partition before Release 1, then monthly. |

We will purge each January. Groups, closeouts and loads from 2019 fall due in January 2027. Nothing in the new tables falls due before 2031. **Turned down:** purging each table on its own date, which is simpler but would break the chain behind a load.

##### Access

| **Class**     | **What**                                                                         | **Who**                                       |
|---------------|----------------------------------------------------------------------------------|-----------------------------------------------|
| A, restricted | Carcass price and premium, settlement tie-out, closeout with grower name and pay | Accounting, Grower Accounting, executive team |
| B, internal   | Morning list, carcass results without price, statement log, affected statements  | All salaried staff                            |
| C, shareable  | Origin statement and trace pack: Premises ID, group, dates, head, certificates   | Sent to FVP as CSV and PDF. No login.         |

The class C views have no grower name, pay, contract number or site name, since a site name can give a grower away. For an audit visit we print the trace pack and nobody signs in. Roles hold the access, not people. **Turned down:** a read-only login for FVP, which our standard forbids. **Outside developer:** works on NRPSQL-T only, under a confidentiality agreement, because the FVP history contains prices (Schedule C 7.2).

##### The nightly job through June 2027

The job now finishes at 04:22 on a normal night, and 15 of the 58 normal nights in the history ended after 04:30. The two late mornings were both failed sow pulls. The sow pull and the group daily build are slowing more than twice as fast as their rows grow, so we planned on that worse trend.

(picture: Finish time by month. Without a speed-up the job passes 05:00 in April 2026 and 07:00 by June 2027. The plan finishes near 01:45 from July 2026.)

Normal-night finish at each month end. With growth by row count alone, the top line still reaches 05:51 by June 2027.

| **Finish time**                              | **Today’s job, end Jan 2026** | **End Jul 2026** | **End Jun 2027** |
|----------------------------------------------|-------------------------------|------------------|------------------|
| No speed-up, program work added              | 04:33                         | 05:39            | 07:08            |
| Group daily rewrite only                     | 04:33                         | 03:59            | 04:58            |
| **The plan, normal night**                   | 04:33                         | **01:44**        | **01:46**        |
| The plan, heavy night with two kill days     | 04:50                         | 01:51            | 02:06            |
| The plan, Sunday with the weekly sow compare | 04:33                         | 03:18            | 04:11            |

**The order changes too.** Origin, the morning list and statements run first and are done by about 22:30. Feed, barn readings and closeouts are done by about 00:40, and the sow tables come after them. The carcass step waits for FVP’s 1:00 a.m. posting and starts at 01:15. It looks again every ten minutes until 03:00, then the job moves on and the file loads the next night. Index upkeep ends the night at about 01:45, well before the 05:00 backup. Before Release 5 the latest we expect is 04:17, on a heavy night at the end of June.

| **Decision and choice**                                                                                                   | **Reason**                                                                                       | **Turned down**                                                                                                                                         |
|---------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Rewrite group daily first** (Release 1), as one statement over groups open, recently closed or touched by a correction. | 92 minutes becomes 12 for 35 hours of work. It matched the old result on three test nights.      | Keeping the group-by-group loop.                                                                                                                        |
| **Read the sow system by changes** (Release 5), with a full compare on Sunday night for deletes.                          | Pull and load go from 143 minutes to 14. Without it a normal night passes 04:30 in January 2027. | Doing it before June. Its 70 hours would push the statement past the June 1 test. Until then a failed pull is skipped and the sow tables are a day old. |
| **Leave feed as a full copy.**                                                                                            | The plan has more than two hours to spare on every weeknight.                                    | Feed by changes: 70 hours for about 40 minutes we do not need.                                                                                          |
| **Catch-up run at 08:00 on business days:** movements, origin and statements only, about 10 minutes.                      | 128 of 1,294 load tickets were keyed after the delivery day, too late for that night’s job.      | Relying on the nightly job alone. Those statements would miss 10:00 a.m.                                                                                |

#### 5. Implementation

##### Releases and who does what

| **Release**                                                                                | **Builds**                                                       | **Accepts**              | **Fallback**     |
|--------------------------------------------------------------------------------------------|------------------------------------------------------------------|--------------------------|------------------|
| **1. Feb 26.** Group daily rewrite, new step order, barn purge                             | Cheyenne                                                         | James, Roy               | Mar 5            |
| **2. Apr 30.** Certificate intake and history, movement versions, origin bridge, rule sets | Cheyenne; outside: rule sets                                     | Lauren                   | May 7            |
| **3. May 21.** DimLoad, statement, trace pack, sent log, 08:00 run                         | Cheyenne; Juan: statement and trace; outside: DimLoad            | Lauren                   | May 28           |
| **4. Jun 18.** Morning list, affected statements, carcass, tie-out, label retired          | Cheyenne: list and reissue; outside: carcass; Juan: five reports | Nancy, Roy, Lauren, Jack | Jun 25           |
| **5. Jul 16.** Sow pull and sow events by changes                                          | Cheyenne                                                         | James, Nancy             | Jul 23           |
| **6. Aug 20.** Grower history, closeouts                                                   | Cheyenne; Juan                                                   | Linda                    | Aug 27, Sep 3    |
| **7. Oct 15.** Carcass by group and site, by sow farm                                      | Cheyenne; Juan                                                   | Nancy                    | Later in October |

James designs each release, writes the column detail after the vote, reviews the code and signs the release. No release falls in the ledger upgrade, March 30 to April 10.

##### Hours

| **With 25% for test and release** | **Cheyenne needs / has** | **Juan needs / has** | **Outside needs / has** |
|-----------------------------------|--------------------------|----------------------|-------------------------|
| By Release 1                      | 35.0 / 66                | 0.0 / 42             | 0.0 / 0                 |
| By Release 2                      | 212.5 / 220              | 0.0 / 140            | 25.0 / 96               |
| By Release 3                      | 282.5 / 286              | 80.0 / 182           | 50.0 / 144              |
| By Release 4                      | 362.5 / 374              | 212.5 / 238          | 162.5 / 208             |
| By Release 5                      | 432.5 / 462              | 212.5 / 294          | 162.5 / 240             |
| By Release 6                      | 527.5 / 572              | 225.0 / 364          | 162.5 / 240             |
| By Release 7                      | 635.0 / 748              | 285.0 / 476          | 162.5 / 240             |

“Has” counts only weeks finished before the release week. The Must work needs 525 load-developer hours by Release 4, and Cheyenne has 374. **The tightest point is Release 3, with 3.5 hours to spare.** Its fallback on May 28 adds a week, and it is the last Thursday before the test. No holidays or leave are taken out.

| **Decision and choice**                                                                     | **Reason**                                                                                                                      | **Turned down**                                                                                                                                   |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **Outside help builds the carcass side,** DimLoad and the first two rule sets: 162.5 hours. | FVP’s layout is fixed and its history arrives March 2, so the work stands alone. Origin stays with Cheyenne, who ran the pilot. | No outside help: the last Must item would slip to about August 6, a month after the first load. Outside help on origin: the contract rests on it. |
| **Backfill only what something uses.**                                                      | It keeps 45 hours of old history (2019 to 2024) out of the critical weeks.                                                      | All movements back to 2019. GroupTrac still holds them.                                                                                           |

##### Backfill

| **What**       | **Years**                             | **Release** | **Used for**                                                                                       |
|----------------|---------------------------------------|-------------|----------------------------------------------------------------------------------------------------|
| Movements      | 2025 and 2026                         | 2           | Test loads from April 2026. The oldest pigs behind a 2025 load were weaned 280 days before it.     |
| Certificates   | The whole list                        | 2           | Wean dates from January 2025                                                                       |
| Grower changes | 2025 and 2026, from the contract file | 6           | September bonuses                                                                                  |
| FVP carcass    | 2024, 2025, January to June 2026      | 7           | R-11 and R-12. FVP has offered 2024 and 2025. **We still have to ask for the first half of 2026.** |
| Movements      | 2023 and 2024                         | 7           | Sow farm estimates for loads from January 2024                                                     |

##### Testing

- **Night:** old and new results side by side on NRPSQL-T for ten nights. Head must match exactly. Each load is run twice for the same night and must give the same result.

- **Origin:** Lauren’s three hand-checked loads, then 20 more that she picks. The new tables must also reproduce the section 1 counts: 1,294 loads, 1,156 mixed, 100 qualifying.

- **Corrections:** an edited head count, a void with re-entry, a late tail-ender movement and a backdated suspension. Each must list the right statements and no others.

- **Rehearsal, May 25 to 29:** five statements on loads from the previous 60 days and one timed trace, with Lauren in FVP’s seat.

- **Carcass:** a resent file, a lower version, all three ticket styles, and the July to December 2025 trial load tied to settlement.

- **Access:** a test account in each role. Lauren reads the class C output for anything that names a grower.

##### What gets retired

| **Retired**                                     | **When**                 | **Replaced by**                                                                 |
|-------------------------------------------------|--------------------------|---------------------------------------------------------------------------------|
| usp_BuildGroupDaily (group-by-group loop)       | Feb 26                   | One set-based statement                                                         |
| IsOpenPen, and “Open Pen load” in rpt.vLoadSale | Jun 18                   | Qualifies, yes or no, from origin. **Please do not use the label before then.** |
| SourceSowFarm in reports                        | Jun 18                   | Origin shares                                                                   |
| Lauren’s Excel trace                            | After the test is passed | Trace pack                                                                      |
| Nightly full sow copy                           | Jul 16                   | Changes, with a Sunday compare                                                  |
| Grower read from DimSite in closeouts           | Aug 20                   | Grower at placement                                                             |

Lauren’s certificate workbook stays. It becomes a locked template in a controlled folder. The load refuses overlapping periods, unknown farms and removed rows, and keeps the last good list until the problem is fixed.

##### Risks

| **Risk**                                                                               | **What we do**                                                                                                                    | **Owner**      |

… (the rest is in the original file)

## Open\_Pen\_Database\_Workbook.xlsx

[Open the file](output/Open_Pen_Database_Workbook.xlsx) · Excel workbook, 223 KB

**Sheet: Summary**

| Open Pen database strategy: the numbers |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is a formula. Change the yellow cells on Assumptions and it recalculates. |   |   |   |   |
| Origin, FVP loads April to December 2025 |   |   |   |   |
| Loads | 1294 |   |   | Origin counts |
| With pigs from more than one sow farm | 1156 |   |   | Reason the origin has to be carried by share |
| Labeled "Open Pen" today | 797 |   |   | One farm named at placement, today's certificate flag |
| Would have qualified under Schedule C | 100 |   |   | Every farm certified on every wean date |
| LT-25-02457 | DOES NOT QUALIFY |   |   | Origin check |
| LT-25-02650 | DOES NOT QUALIFY |   |   | Origin check |
| LT-25-02653 | QUALIFIES |   |   | Origin check |
| Storage |   |   |   |   |
| New data at full retention with 30% margin, GB | 3.8259 |   |   | Storage |
| Free today, GB | 136 |   |   |   |
| Free in December 2034 if the barn purge runs, GB | 122.417 |   |   |   |
| Free in December 2034 if it does not, GB | 65.7768 |   |   |   |
| Carcass rows on June 30, 2027 | 1017982 |   |   | Ten million is where the standard starts to consider partitions or columnstore |
| Nightly job, finish time |   |   |   |   |
|   | Jan 2026 | Jul 2026 | Jun 2027 | Remark |
| A. No speed-up, program work added: normal | 04:33 | 05:39 | 07:08 | Breaks the 05:00 limit |
| A. Same, sow pull fails and is rerun | 05:38 | 06:55 | 08:46 |   |
| B. Group daily only: normal | 04:33 | 03:59 | 04:58 | Enough for July 2026, not for June 2027 |
| B. Same, sow pull fails and is rerun | 05:38 | 05:15 | 06:36 |   |
| C. The plan: normal | 04:33 | 01:44 | 01:46 | Inside the 04:30 plan from Release 1 on |
| C. The plan: heavy night, two kill days | 04:50 | 01:51 | 02:06 |   |
| C. The plan: sow pull fails once | 05:38 | 01:44 | 01:52 |   |
| C. The plan: Sunday with the weekly compare | 04:33 | 03:18 | 04:11 |   |
| Developer hours, with 25% for test and release |   |   |   |   |
| Load developer hours needed by Release 4 | 525 |   |   | Capacity |
| Cheyenne has, in weeks finished before Release 4 | 374 |   |   |   |
| Short | 151 |   |   | Why outside help is needed |
| Outside hours in the plan | 162.5 |   |   |   |
| Outside cost | 15437.5 |   |   |   |
| Left of the \$19,000 | 3562.5 |   |   |   |
| Smallest spare at any release, Cheyenne, hours | 3.5 |   |   | At Release 3 |
| Smallest spare at any release, Juan, hours | 25.5 |   |   |   |

**Sheet: Assumptions**

| Assumptions and inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. "Source" says which attachment the number comes from; "Judgment" marks the ones that are ours to argue about. |   |   |   |   |
| 1. Release dates (Thursdays) |   |   |   |   |
| Item | Value | Unit | Source | Remark |
| Release 1: shorter night | 2026-02-26 | date | Judgment, inside the limits in the Jan 13 minutes | Fallback Mar 5 |
| Release 2: certificates, movements, origin | 2026-04-30 | date | Judgment, inside the limits in the Jan 13 minutes | After the ledger freeze (Mar 30 to Apr 10). Fallback May 7 |
| Release 3: origin statement and trace | 2026-05-21 | date | Judgment, inside the limits in the Jan 13 minutes | Eleven days before the conformance test opens on Jun 1. Fallback May 28 |
| Release 4: morning list, reissue, carcass | 2026-06-18 | date | Judgment, inside the limits in the Jan 13 minutes | Fallback Jun 25, the last release before the start |
| Release 5: sow pull by changes | 2026-07-16 | date | Judgment, inside the limits in the Jan 13 minutes | Second week of the program. Fallback Jul 23 |
| Release 6: closeouts stay with the grower | 2026-08-20 | date | Judgment, inside the limits in the Jan 13 minutes | Bonuses run from Sep 8. Fallback Aug 27 or Sep 3 |
| Release 7: carcass by site, group and sow farm | 2026-10-15 | date | Judgment, inside the limits in the Jan 13 minutes | Fall 2026 |
| 2. Volumes |   |   |   |   |
| Item | Value | Unit | Source | Remark |
| Head to Floyd Valley a year from July 2026, program and regular | 340000 | head | Minutes Jan 13, item 1 |   |
| Program head a week at the start | 2900 | head | Minutes Jan 13, item 1 |   |
| Head per FVP load | 165.3 | head | Movement extract, FVP loads Apr to Dec 2025 |   |
| Carcasses FVP will supply for 2024 | 264918 | rows | Source profile, Source tables |   |
| Carcasses FVP will supply for 2025 | 275376 | rows | Source profile, Source tables |   |
| Carcasses January to June 2026 | 137688 | rows | Judgment: half of 2025 | Not yet promised by FVP. The offer covers 2024 and 2025 only. |
| Carcasses July to December 2026 | 170000 | rows | Half the plan year | Head is used for carcasses. It overstates by under 1% (condemned and dead hogs are not in the file). |
| Movements a year | 3949 | rows | Source profile, PIGMOVE rows added 2025 |   |
| Movements edited or voided after the day they were keyed | 0.0828 | share | Movement extract: 327 of 3,949 dated 2025 | Each edit adds one version row. |
| Origin rows a year | 3858 | rows | Calculated from the extract: 475 groups started in 2025 | One row per group, change date, sow farm, wean date. |
| Open finishing and wean-to-finish groups on a night | 140 | groups | Movement extract: 131 to 143 at month starts, Jul to Dec 2025 |   |
| Farm and wean-date lines per load | 5.82 | lines | Movement extract, FVP loads Apr to Dec 2025 |   |
| Sow farms per load | 3.22 | farms | Movement extract, FVP loads Apr to Dec 2025 |   |
| Extra statement versions and redrafts | 0.1 | share | Judgment | Nothing sent to FVP yet, so no history. 7 of 1,294 loads had a movement edited after the statement would have gone. |
| Yearly growth of steps and tables without their own row count | 0.1 | share | Judgment |   |
| 3. Storage |   |   |   |   |
| Item | Value | Unit | Source | Remark |
| Free on the data drive, Jan 12, 2026 | 136 | GB | Source profile, Server |   |
| Growth of the data drive, last 12 months | 7.4 | GB a year | Source profile, Server |   |
| Of which barn readings | 6.3126 | GB a year | Source profile: 88.06M of 528.7M rows, 37.9 GB | Stops once the six-year purge runs. |
| Years kept after the calendar year of the load | 7 | years | IS-DW-004 section 6 | The table then holds eight calendar years at its fullest. |
| Extra year for movements, groups and origin rows | 1 | years | Judgment: movements stay as long as the last load that used them |   |
| Margin on size | 0.3 | share | IS-DW-004 section 5 |   |
| Months a staging copy of an outside file is kept | 13 | months | IS-DW-004 section 6 |   |
| FVP files resent with a higher version | 0.1 | share | Judgment | No history yet. Only staging keeps both versions. |
| Trial load: rows | 141644 | rows | Source profile, Pilot timings |   |
| Trial load: table without compression | 43.5 | MB | Source profile, Pilot timings |   |
| Trial load: table with page compression | 19 | MB | Source profile, Pilot timings |   |
| Trial load: clustered columnstore | 7.8 | MB | Source profile, Pilot timings |   |
| Trial load: one nonclustered index, page compression | 2.8 | MB | Source profile, Pilot timings |   |
| Archived CSV and PDF per statement version | 0.3 | MB | Judgment |   |
| 4. Nightly job |   |   |   |   |
| Item | Value | Unit | Source | Remark |
| Job starts | 22:00 | time | Source profile, Server |   |
| Planned finish 04:30, minutes after start | 390 | min | IS-DW-004 section 4 |   |
| Limit 05:00, minutes after start | 420 | min | IS-DW-004 section 4; R-08 |   |
| Carcass step may not start before 01:15, minutes after start | 195 | min | Schedule C 5.1: files posted by 1:00 a.m. | 15 minutes allowed for a late post. |
| Growth case: 1 = by rows added, 2 = the worse of rows and the 60-night trend | 2 | switch | Judgment: plan on 2 | Two steps are slowing faster than their row counts explain. |
| Idle time between steps, whole night | 1 | min | Job history: 0.9 average |   |
| Group daily rewritten, 60-day window | 12 | min | Pilot timings |   |
| Sow events by LASTMOD, last 7 days | 9 | min | Pilot timings |   |
| Sow events merged | 5 | min | Pilot timings |   |
| Weekly full compare for deletes | 100 | min | Pilot timings | Sunday night, when there is no kill file. |
| Certificate list | 1 | min | Pilot timings |   |
| Origin shares, groups open or touched in 60 days | 3 | min | Pilot timings |   |
| Morning list and statement tables | 2 | min | Pilot timings |   |
| Movement versions and load table | 2 | min | Judgment: not piloted | To be timed on NRPSQL-T before Release 2. |

… (13 more rows in the original file)

**Sheet: Storage**

| Storage for the new tables, sized for full retention |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rows at the fullest point, then 30 percent. Carcass sizes come from the trial load; the other row widths are our estimates. |   |   |   |   |   |   |   |   |
| Table | Rows a year | Years held | Rows at full retention | Rows with margin | Bytes a row | Size, GB | Page compression | Remark |
| FactCarcass, table | 340000 | 8 | 2720000 | 3536000 | 140.655 | 0.4632 | Yes | Peak is December 2034: 2027 to 2034 on file |
| FactCarcass, index on load | 340000 | 8 | 2720000 | 3536000 | 20.7281 | 0.0683 | Yes | One nonclustered index |
| FactPigMove, with versions | 4276 | 9 | 38484 | 50029.2 | 250 | 0.0116 | No | Includes one index |
| BridgeGroupOrigin | 3858 | 9 | 34722 | 45138.6 | 120 | 0.005 | No | Includes one index |
| FactGroupEligibility | 51100 | 8 | 408800 | 531440 | 60 | 0.0297 | Yes |   |
| FactOriginStatement | 13168.1 | 8 | 105344 | 136948 | 150 | 0.0191 | Yes | Calculated for every FVP load, sent for program loads |
| FactLoadFarmEst | 6623.11 | 8 | 52984.9 | 68880.3 | 120 | 0.0077 | No | Release 7 |
| DimLoad | 3264.98 | 8 | 26119.9 | 33955.8 | 150 | 0.0047 | No | All buyers, raised in line with FVP head |
| DimCertificate, SiteGrowerHistory, logs | 500 | 8 | 4000 | 5200 | 200 | 0.001 | No | Upper guess |
| stg copy of carcass files, 13 months | 374000 | 1.0833 | 405167 | 526717 | 322.026 | 0.158 | No | As received, not compressed |
| Archive of CSV and PDF sent | 1003.51 | 8 | 8028.07 | 10436.5 | 314573 | 3.0576 | n/a | Files, not rows |
| All new data |   |   |   |   |   | 3.8259 |   |   |
| Data drive |   |   |   |   |   |   |   |   |
|   | GB |   |   |   |   |   |   |   |
| Free on Jan 12, 2026 | 136 |   |   |   |   |   |   |   |
| New data at full retention, with margin | -3.8259 |   |   |   |   |   |   |   |
| Other growth to December 2034 if the barn purge runs | -9.7568 |   |   |   |   |   |   |   |
| Left in December 2034 | 122.417 |   |   |   |   |   |   |   |
| Extra used if the barn purge is never run | -56.6405 |   |   |   |   |   |   |   |
| Left in December 2034 without the purge | 65.7768 |   |   |   |   |   |   |   |
| Is the carcass table big enough for partitioning or columnstore? |   |   |   |   |   |   |   |   |
|   | Rows or GB |   |   |   |   |   |   |   |
| Rows on June 30, 2027, after backfill | 1017982 |   |   |   |   |   |   |   |
| Rows at the fullest point, no margin | 2720000 |   |   |   |   |   |   |   |
| Standard: below this the answer is neither | 10000000 |   |   |   |   |   |   |   |
| Page compressed table at full retention, with margin, GB | 0.4632 |   |   |   |   |   |   |   |
| Columnstore at the same rows, GB | 0.1902 |   |   |   |   |   |   |   |
| Uncompressed at the same rows, GB | 1.0605 |   |   |   |   |   |   |   |

**Sheet: Night**

| The nightly job, January 2026 to June 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes. Normal night = average. Heavy night adds the gap between the average and the 95th-percentile night. Growth follows the switch on Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What each step takes now and how it grows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Average | Rows today | Rows added a year | Growth by rows, min/day | 60-night trend, min/day | Used, min/day |   |   |   |   |   |   |   |   |   |
| STG\_SITE\_GROUP | 1.9767 | 3738 | 478 | 0.0007 | 0.0009 | 0.0009 |   |   |   |   |   |   |   |   |   |
| STG\_PIGMOVE | 2.985 | 25173 | 3949 | 0.0013 | -0.0003 | 0.0013 |   |   |   |   |   |   |   |   |   |
| STG\_SOWEVENT | 99.5567 | 2547460 | 359525 | 0.0385 | 0.1006 | 0.1006 |   |   |   |   |   |   |   |   |   |
| STG\_FEED | 43.2217 | 441278 | 61390 | 0.0165 | 0.0156 | 0.0165 |   |   |   |   |   |   |   |   |   |
| STG\_BARNCTRL | 43.81 |   |   | 0 | 0.0104 | 0.0104 |   |   |   |   |   |   |   |   |   |
| STG\_SETTLEMENT | 4.96 | 19032 | 2660 | 0.0019 | 0.0003 | 0.0019 |   |   |   |   |   |   |   |   |   |
| DIM\_LOAD | 5.9817 | 3738 | 478 | 0.0021 | -0.0036 | 0.0021 |   |   |   |   |   |   |   |   |   |
| FACT\_SOWEVENT | 43.03 | 2547460 | 359525 | 0.0166 | 0.0235 | 0.0235 |   |   |   |   |   |   |   |   |   |
| FACT\_GROUPDAILY | 91.6183 | 473316 | 67890 | 0.036 | 0.094 | 0.094 |   |   |   |   |   |   |   |   |   |
| FACT\_CLOSEOUT | 22.2033 | 3312 | 475 | 0.0087 | 0.0055 | 0.0087 |   |   |   |   |   |   |   |   |   |
| INDEX\_STATS | 21.0467 |   |   | 0.0058 | -0.006 | 0.0058 |   |   |   |   |   |   |   |   |   |
| All steps, and the middle night of the history | 380.39 | 2025-12-16 12:00 |   | 0.1281 | 0.2409 | 0.2656 |   |   |   |   |   |   |   |   |   |
| Heavy night: 95th percentile less average | 16.835 | Barn readings copy one day at a time, so the step does not grow by rows. Index upkeep has no row count and uses the general growth rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Minutes if nothing is changed, at each month end |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | 2026-01-31 | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
| STG\_SITE\_GROUP | 2.0156 | 2.0396 | 2.0661 | 2.0918 | 2.1183 | 2.144 | 2.1705 | 2.197 | 2.2227 | 2.2492 | 2.2749 | 2.3014 | 2.328 | 2.3519 | 2.3785 |
| STG\_PIGMOVE | 3.0434 | 3.0793 | 3.1191 | 3.1576 | 3.1973 | 3.2358 | 3.2756 | 3.3154 | 3.3538 | 3.3936 | 3.4321 | 3.4719 | 3.5116 | 3.5476 | 3.5873 |
| STG\_SOWEVENT | 104.135 | 106.952 | 110.072 | 113.09 | 116.21 | 119.228 | 122.348 | 125.467 | 128.486 | 131.605 | 134.624 | 137.743 | 140.862 | 143.68 | 146.799 |
| STG\_FEED | 43.9712 | 44.4325 | 44.9432 | 45.4374 | 45.9481 | 46.4423 | 46.953 | 47.4637 | 47.9579 | 48.4686 | 48.9628 | 49.4735 | 49.9842 | 50.4454 | 50.9561 |
| STG\_BARNCTRL | 44.2816 | 44.5718 | 44.893 | 45.204 | 45.5252 | 45.8362 | 46.1574 | 46.4787 | 46.7896 | 47.1109 | 47.4219 | 47.7431 | 48.0644 | 48.3546 | 48.6759 |
| STG\_SETTLEMENT | 5.0464 | 5.0996 | 5.1585 | 5.2155 | 5.2743 | 5.3313 | 5.3902 | 5.4491 | 5.506 | 5.5649 | 5.6219 | 5.6808 | 5.7396 | 5.7928 | 5.8517 |
| DIM\_LOAD | 6.077 | 6.1357 | 6.2007 | 6.2635 | 6.3285 | 6.3914 | 6.4563 | 6.5213 | 6.5842 | 6.6491 | 6.712 | 6.777 | 6.8419 | 6.9006 | 6.9656 |
| FACT\_SOWEVENT | 44.0995 | 44.7577 | 45.4864 | 46.1916 | 46.9203 | 47.6255 | 48.3542 | 49.0829 | 49.7881 | 50.5168 | 51.222 | 51.9507 | 52.6794 | 53.3376 | 54.0663 |
| FACT\_GROUPDAILY | 95.8936 | 98.5246 | 101.437 | 104.256 | 107.169 | 109.988 | 112.901 | 115.814 | 118.632 | 121.545 | 124.364 | 127.277 | 130.19 | 132.821 | 135.734 |
| FACT\_CLOSEOUT | 22.6003 | 22.8446 | 23.115 | 23.3767 | 23.6472 | 23.9089 | 24.1794 | 24.4498 | 24.7116 | 24.982 | 25.2437 | 25.5142 | 25.7846 | 26.0289 | 26.2994 |
| INDEX\_STATS | 21.309 | 21.4705 | 21.6492 | 21.8222 | 22.001 | 22.174 | 22.3527 | 22.5315 | 22.7045 | 22.8832 | 23.0562 | 23.2349 | 23.4137 | 23.5751 | 23.7539 |
| All steps | 392.473 | 399.908 | 408.14 | 416.107 | 424.339 | 432.306 | 440.538 | 448.77 | 456.736 | 464.969 | 472.935 | 481.167 | 489.399 | 496.835 | 505.067 |
| 3. Changed and new steps, from their release |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | 2026-01-31 | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
| Group daily, rewritten (Release 1) | 95.8936 | 12.1545 | 12.2564 | 12.3551 | 12.457 | 12.5556 | 12.6575 | 12.7595 | 12.8581 | 12.96 | 13.0586 | 13.1605 | 13.2625 | 13.3545 | 13.4564 |
| Sow pull by LASTMOD (Release 5) | 104.135 | 106.952 | 110.072 | 113.09 | 116.21 | 119.228 | 9.4932 | 9.5696 | 9.6436 | 9.72 | 9.794 | 9.8704 | 9.9468 | 10.0159 | 10.0923 |
| Sow events merged (Release 5) | 44.0995 | 44.7577 | 45.4864 | 46.1916 | 46.9203 | 47.6255 | 5.274 | 5.3164 | 5.3575 | 5.4 | 5.4411 | 5.4836 | 5.526 | 5.5644 | 5.6068 |
| Certificates, movements, origin, rules (Release 2) | 0 | 0 | 0 | 8.2367 | 8.3047 | 8.3704 | 8.4384 | 8.5063 | 8.5721 | 8.64 | 8.7058 | 8.7737 | 8.8416 | 8.903 | 8.971 |
| Statement tables and morning list (Release 3) | 0 | 0 | 0 | 0 | 2.0762 | 2.0926 | 2.1096 | 2.1266 | 2.143 | 2.16 | 2.1764 | 2.1934 | 2.2104 | 2.2258 | 2.2427 |
| Carcass, one kill day (Release 4) | 0 | 0 | 0 | 0 | 0 | 7.2012 | 7.2012 | 7.2012 | 7.2012 | 7.2012 | 7.2012 | 7.2012 | 7.2012 | 7.2012 | 7.2012 |
| Weekly sow compare, Sunday (Release 5) | 0 | 0 | 0 | 0 | 0 | 0 | 122.892 | 126.026 | 129.058 | 132.191 | 135.223 | 138.356 | 141.489 | 144.319 | 147.453 |
| 4. Finish, minutes after 22:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | 2026-01-31 | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
| A. No speed-up, program work added: normal | 393.473 | 400.908 | 409.14 | 425.344 | 435.72 | 450.97 | 459.287 | 467.604 | 475.653 | 483.97 | 492.019 | 500.336 | 508.653 | 516.165 | 524.482 |
| A. Same, sow pull fails and is rerun | 458.742 | 467.944 | 478.131 | 496.226 | 508.558 | 525.7 | 535.972 | 546.244 | 556.185 | 566.457 | 576.398 | 586.67 | 596.942 | 606.22 | 616.492 |
| B. Group daily only: normal | 393.473 | 314.538 | 319.959 | 333.442 | 341.008 | 353.538 | 359.044 | 364.55 | 369.878 | 375.385 | 380.713 | 386.219 | 391.725 | 396.699 | 402.205 |
| B. Same, sow pull fails and is rerun | 458.742 | 381.574 | 388.95 | 404.325 | 413.846 | 428.267 | 435.728 | 443.19 | 450.41 | 457.872 | 465.092 | 472.553 | 480.015 | 486.754 | 494.215 |
| C. The plan: normal | 393.473 | 314.538 | 319.959 | 333.442 | 341.008 | 353.538 | 224.554 | 224.733 | 224.906 | 225.084 | 225.257 | 225.436 | 225.615 | 225.776 | 225.955 |
| C. The plan: heavy night, two kill days | 410.308 | 331.373 | 336.794 | 350.277 | 357.843 | 377.574 | 231.755 | 231.934 | 232.107 | 232.419 | 234.139 | 235.916 | 237.693 | 239.298 | 241.075 |
| C. The plan: sow pull fails once | 458.742 | 229.863 | 233.392 | 245.043 | 250.715 | 261.413 | 224.554 | 224.733 | 224.906 | 225.084 | 225.257 | 225.436 | 225.615 | 225.776 | 227.131 |
| C. The plan: Sunday with the weekly compare | 393.473 | 314.538 | 319.959 | 333.442 | 341.008 | 346.336 | 318.8 | 323.71 | 328.462 | 333.373 | 338.124 | 343.035 | 347.945 | 352.38 | 357.29 |
| 5. The same as clock times. Amber is past 04:30, red is past 05:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | 2026-01-31 | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
| A. No speed-up, program work added: normal | 04:33 | 04:40 | 04:49 | 05:05 | 05:15 | 05:30 | 05:39 | 05:47 | 05:55 | 06:03 | 06:12 | 06:20 | 06:28 | 06:36 | 06:44 |
| A. Same, sow pull fails and is rerun | 05:38 | 05:47 | 05:58 | 06:16 | 06:28 | 06:45 | 06:55 | 07:06 | 07:16 | 07:26 | 07:36 | 07:46 | 07:56 | 08:06 | 08:16 |
| B. Group daily only: normal | 04:33 | 03:14 | 03:19 | 03:33 | 03:41 | 03:53 | 03:59 | 04:04 | 04:09 | 04:15 | 04:20 | 04:26 | 04:31 | 04:36 | 04:42 |
| B. Same, sow pull fails and is rerun | 05:38 | 04:21 | 04:28 | 04:44 | 04:53 | 05:08 | 05:15 | 05:23 | 05:30 | 05:37 | 05:45 | 05:52 | 06:00 | 06:06 | 06:14 |
| C. The plan: normal | 04:33 | 03:14 | 03:19 | 03:33 | 03:41 | 03:53 | 01:44 | 01:44 | 01:44 | 01:45 | 01:45 | 01:45 | 01:45 | 01:45 | 01:45 |
| C. The plan: heavy night, two kill days | 04:50 | 03:31 | 03:36 | 03:50 | 03:57 | 04:17 | 01:51 | 01:51 | 01:52 | 01:52 | 01:54 | 01:55 | 01:57 | 01:59 | 02:01 |
| C. The plan: sow pull fails once | 05:38 | 01:49 | 01:53 | 02:05 | 02:10 | 02:21 | 01:44 | 01:44 | 01:44 | 01:45 | 01:45 | 01:45 | 01:45 | 01:45 | 01:47 |
| C. The plan: Sunday with the weekly compare | 04:33 | 03:14 | 03:19 | 03:33 | 03:41 | 03:46 | 03:18 | 03:23 | 03:28 | 03:33 | 03:38 | 03:43 | 03:47 | 03:52 | 03:57 |

… (2 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Hours**

| Developer hours by task |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours come from the planning table in IS-DW-004 section 8 (right). CM = Cheyenne Marshall, JF = Juan Fuller, OUT = outside load developer. |   |   |   |   |   |   |   |   |   |   |   |
| Task | Release | Work | Standard line | Units | Who | Hours each | Hours | With test | Requirement | Standard line | Hours |
| 1 | 1 | Group daily rewritten as one set-based statement | Change a full reload to changed rows only | 1 | CM | 28 | 28 | 35 | R-08 | New source into stg | 16 |
| 2 | 2 | Certificate list into stg through a controlled workbook | New source into stg | 1 | CM | 16 | 16 | 20 | R-03 | New dimension or status-history table | 20 |
| 3 | 2 | Certificate history table | New dimension or status-history table | 1 | CM | 20 | 20 | 25 | R-01, R-03 | New fact table | 40 |
| 4 | 2 | Rule set: certificates | Rule set for one source | 1 | OUT | 10 | 10 | 12.5 | R-03 | Bridge or hierarchy table with a recursive load | 48 |
| 5 | 2 | Movement fact, one row per version | New fact table | 1 | CM | 40 | 40 | 50 | R-02, R-07 | Change an existing dimension from Type 1 to Type 2 | 40 |
| 6 | 2 | Rule set: movements | Rule set for one source | 1 | OUT | 10 | 10 | 12.5 | R-02 | Change a full reload to changed rows only | 28 |
| 7 | 2 | Group origin bridge | Bridge or hierarchy table with a recursive load | 1 | CM | 48 | 48 | 60 | R-01 to R-04 | Rule set for one source | 10 |
| 8 | 2 | Backfill movements 2025 and 2026 | Backfill, per source per calendar year | 2 | CM | 6 | 12 | 15 | R-01, R-02 | Backfill, per source per calendar year | 6 |
| 9 | 2 | Backfill certificates | Backfill, per source per calendar year | 1 | CM | 6 | 6 | 7.5 | R-03 | rpt view with its role | 8 |
| 10 | 3 | Load dimension with ticket matching | New dimension or status-history table | 1 | OUT | 20 | 20 | 25 | R-01, R-05 | New report | 24 |
| 11 | 3 | Statement line fact | New fact table | 1 | CM | 40 | 40 | 50 | R-01, R-07 | New outbound statement or file, with log | 32 |
| 12 | 3 | View: origin statement (class C) | rpt view with its role | 1 | CM | 8 | 8 | 10 | R-01, R-09 | Change to an existing report | 10 |
| 13 | 3 | View: trace (class C) | rpt view with its role | 1 | CM | 8 | 8 | 10 | R-02, R-09 | Not on the list: closeout load picks grower at placement | 10 |
| 14 | 3 | Origin statement, CSV and PDF, with log | New outbound statement or file, with log | 1 | JF | 32 | 32 | 40 | R-01, R-07 |   |   |
| 15 | 3 | Trace pack, with log | New outbound statement or file, with log | 1 | JF | 32 | 32 | 40 | R-02 | The last line is our own estimate, taken from "Change to an existing report". The standard has no line for it. |   |
| 16 | 4 | Group eligibility fact | New fact table | 1 | CM | 40 | 40 | 50 | R-04 |   |   |
| 17 | 4 | View: morning list | rpt view with its role | 1 | CM | 8 | 8 | 10 | R-04 |   |   |
| 18 | 4 | View: affected statements | rpt view with its role | 1 | CM | 8 | 8 | 10 | R-07 |   |   |
| 19 | 4 | View: load sales, "Open Pen load" label replaced | rpt view with its role | 1 | CM | 8 | 8 | 10 | R-03 |   |   |
| 20 | 4 | FVP carcass file into stg | New source into stg | 1 | OUT | 16 | 16 | 20 | R-05 |   |   |
| 21 | 4 | Carcass fact | New fact table | 1 | OUT | 40 | 40 | 50 | R-05 |   |   |
| 22 | 4 | Rule set: carcass, with settlement tie-out | Rule set for one source | 1 | OUT | 10 | 10 | 12.5 | R-06 |   |   |
| 23 | 4 | Views: carcass results, carcass price, tie-out | rpt view with its role | 3 | OUT | 8 | 24 | 30 | R-05, R-06, R-09 |   |   |
| 24 | 4 | Report: morning list | New report | 1 | JF | 24 | 24 | 30 | R-04 |   |   |
| 25 | 4 | Report: statements sent and affected | New report | 1 | JF | 24 | 24 | 30 | R-07 |   |   |
| 26 | 4 | Report: carcass results | New report | 1 | JF | 24 | 24 | 30 | R-05 |   |   |
| 27 | 4 | Report: loads that do not tie | New report | 1 | JF | 24 | 24 | 30 | R-06 |   |   |
| 28 | 4 | Load sales report: new label | Change to an existing report | 1 | JF | 10 | 10 | 12.5 | R-03 |   |   |
| 29 | 5 | Sow events pulled by LASTMOD, weekly compare | Change a full reload to changed rows only | 1 | CM | 28 | 28 | 35 | R-08 |   |   |
| 30 | 5 | Sow event fact merged | Change a full reload to changed rows only | 1 | CM | 28 | 28 | 35 | R-08 |   |   |
| 31 | 6 | Grower contract file into stg | New source into stg | 1 | CM | 16 | 16 | 20 | R-13 |   |   |
| 32 | 6 | Site grower history table | New dimension or status-history table | 1 | CM | 20 | 20 | 25 | R-13 |   |   |
| 33 | 6 | Rule set: grower contracts | Rule set for one source | 1 | CM | 10 | 10 | 12.5 | R-13 |   |   |
| 34 | 6 | Closeout load picks grower at placement | Not on the list: closeout load picks grower at placement | 1 | CM | 10 | 10 | 12.5 | R-13 |   |   |
| 35 | 6 | Backfill grower changes 2025 and 2026 | Backfill, per source per calendar year | 2 | CM | 6 | 12 | 15 | R-13 |   |   |
| 36 | 6 | View: closeout | rpt view with its role | 1 | CM | 8 | 8 | 10 | R-13 |   |   |
| 37 | 6 | Closeout report change | Change to an existing report | 1 | JF | 10 | 10 | 12.5 | R-13 |   |   |
| 38 | 7 | Backfill carcass 2024, 2025 and first half 2026 | Backfill, per source per calendar year | 3 | CM | 6 | 18 | 22.5 | R-11, R-12 |   |   |
| 39 | 7 | Backfill movements 2023 and 2024 | Backfill, per source per calendar year | 2 | CM | 6 | 12 | 15 | R-12 |   |   |
| 40 | 7 | Load by sow farm estimate fact | New fact table | 1 | CM | 40 | 40 | 50 | R-12 |   |   |
| 41 | 7 | Views: by site and group, by sow farm | rpt view with its role | 2 | CM | 8 | 16 | 20 | R-11, R-12 |   |   |
| 42 | 7 | Reports: by site and group, by sow farm | New report | 2 | JF | 24 | 48 | 60 | R-11, R-12 |   |   |
|   |   | Total |   |   |   |   | 866 | 1082.5 |   |   |   |

**Sheet: Capacity**

| Hours needed against hours we have |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Only weeks finished before the release week count as available. No holiday or leave is taken out. |   |   |   |   |   |   |   |   |   |   |
| Cumulative position at each release |   |   |   |   |   |   |   |   |   |   |
| Release | Date | CM needed | CM available | CM spare | JF needed | JF available | JF spare | OUT needed | OUT available | OUT spare |
| Release 1: shorter night | 2026-02-26 | 35 | 66 | 31 | 0 | 42 | 42 | 0 | 0 | 0 |
| Release 2: certificates, movements, origin | 2026-04-30 | 212.5 | 220 | 7.5 | 0 | 140 | 140 | 25 | 96 | 71 |
| Release 3: origin statement and trace | 2026-05-21 | 282.5 | 286 | 3.5 | 80 | 182 | 102 | 50 | 144 | 94 |
| Release 4: morning list, reissue, carcass | 2026-06-18 | 362.5 | 374 | 11.5 | 212.5 | 238 | 25.5 | 162.5 | 208 | 45.5 |
| Release 5: sow pull by changes | 2026-07-16 | 432.5 | 462 | 29.5 | 212.5 | 294 | 81.5 | 162.5 | 240 | 77.5 |
| Release 6: closeouts stay with the grower | 2026-08-20 | 527.5 | 572 | 44.5 | 225 | 364 | 139 | 162.5 | 240 | 77.5 |
| Release 7: carcass by site, group and sow farm | 2026-10-15 | 635 | 748 | 113 | 285 | 476 | 191 | 162.5 | 240 | 77.5 |
| Must work for July 6: what one load developer can and cannot do |   |   |   |   |   |   |   |   |   |   |
| Load developer hours, Releases 1 to 4 | 525 |   |   |   |   |   |   |   |   |   |
| Cheyenne, weeks finished before Release 4 | 374 |   |   |   |   |   |   |   |   |   |
| Short without outside help | 151 |   |   |   |   |   |   |   |   |   |
| Outside hours planned | 162.5 |   |   |   |   |   |   |   |   |   |
| Cost | 15437.5 |   |   |   |   |   |   |   |   |   |
| Left of the set-aside | 3562.5 |   |   |   |   |   |   |   |   |   |
| Outside hours the set-aside would buy | 200 |   |   |   |   |   |   |   |   |   |
| Week starting | Friday | CM | JF | OUT | Remark |   |   |   |   |   |
| 2026-02-02 | 2026-02-06 | 22 | 14 | 0 | Money not available before Mar 2 |   |   |   |   |   |
| 2026-02-09 | 2026-02-13 | 22 | 14 | 0 | Money not available before Mar 2 |   |   |   |   |   |
| 2026-02-16 | 2026-02-20 | 22 | 14 | 0 | Money not available before Mar 2 |   |   |   |   |   |
| 2026-02-23 | 2026-02-27 | 22 | 14 | 0 | Money not available before Mar 2 |   |   |   |   |   |
| 2026-03-02 | 2026-03-06 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-03-09 | 2026-03-13 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-03-16 | 2026-03-20 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-03-23 | 2026-03-27 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-03-30 | 2026-04-03 | 0 | 0 | 0 | General ledger upgrade, no warehouse work |   |   |   |   |   |
| 2026-04-06 | 2026-04-10 | 0 | 0 | 0 | General ledger upgrade, no warehouse work |   |   |   |   |   |
| 2026-04-13 | 2026-04-17 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-04-20 | 2026-04-24 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-04-27 | 2026-05-01 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-05-04 | 2026-05-08 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-05-11 | 2026-05-15 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-05-18 | 2026-05-22 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-05-25 | 2026-05-29 | 22 | 14 | 16 | Memorial Day week |   |   |   |   |   |
| 2026-06-01 | 2026-06-05 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-06-08 | 2026-06-12 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-06-15 | 2026-06-19 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-06-22 | 2026-06-26 | 22 | 14 | 16 |   |   |   |   |   |   |
| 2026-06-29 | 2026-07-03 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-07-06 | 2026-07-10 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-07-13 | 2026-07-17 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-07-20 | 2026-07-24 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-07-27 | 2026-07-31 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-08-03 | 2026-08-07 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-08-10 | 2026-08-14 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-08-17 | 2026-08-21 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-08-24 | 2026-08-28 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-08-31 | 2026-09-04 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-09-07 | 2026-09-11 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-09-14 | 2026-09-18 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-09-21 | 2026-09-25 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-09-28 | 2026-10-02 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-10-05 | 2026-10-09 | 22 | 14 | 0 |   |   |   |   |   |   |
| 2026-10-12 | 2026-10-16 | 22 | 14 | 0 |   |   |   |   |   |   |

**Sheet: Origin check**

| Three loads worked through Schedule C section 3.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Head received, from the movement extract. Shares multiply along each path from the wean movement to the load. All live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Certificates, from the list as of Jan 14, 2026 (both dates inclusive) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Certificate | Sow farm | Active from | Active through |   |   |   |   |   |   |   |   |   |   |   |
| OPA-1147 | SF04 | 2025-01-13 | 2026-01-12 |   |   |   |   |   |   |   |   |   |   |   |
| OPA-1152 | SF02 | 2025-02-10 | 2026-02-09 |   |   |   |   |   |   |   |   |   |   |   |
| OPA-1158 | SF07 | 2025-03-17 | 2025-06-05 |   |   |   |   |   |   |   |   |   |   |   |
| OPA-1158-R | SF07 | 2025-07-11 | 2026-03-16 |   |   |   |   |   |   |   |   |   |   |   |
| OPA-1163 | SF05 | 2025-04-28 | 2026-04-27 |   |   |   |   |   |   |   |   |   |   |   |
| OPA-1209 | SF04 | 2026-01-13 | 2027-01-12 |   |   |   |   |   |   |   |   |   |   |   |
| 2. Every movement behind the three loads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MoveID | Date | Type | From site | From group | To group | Head shipped | Head received | Keyed |   |   |   |   |   |   |
| 22733 | 2025-06-02 | WN | SF07 |   | N2523-01 | 525 | 525 | 2025-06-02 |   |   |   |   |   |   |
| 22774 | 2025-06-05 | WN | SF02 |   | N2523-01 | 744 | 744 | 2025-06-05 |   |   |   |   |   |   |
| 22776 | 2025-06-05 | WN | SF07 |   | N2523-01 | 581 | 581 | 2025-06-05 |   |   |   |   |   |   |
| 22786 | 2025-06-06 | WN | SF08 |   | N2523-01 | 557 | 556 | 2025-06-06 |   |   |   |   |   |   |
| 22807 | 2025-06-09 | WN | SF02 |   | N2524-01 | 667 | 666 | 2025-06-09 |   |   |   |   |   |   |
| 22809 | 2025-06-09 | WN | SF07 |   | N2524-01 | 546 | 546 | 2025-06-09 |   |   |   |   |   |   |
| 22847 | 2025-06-12 | WN | SF02 |   | N2524-01 | 662 | 662 | 2025-06-12 |   |   |   |   |   |   |
| 22849 | 2025-06-12 | WN | SF07 |   | N2524-01 | 573 | 573 | 2025-06-12 |   |   |   |   |   |   |
| 22881 | 2025-06-16 | WN | SF07 |   | N2525-02 | 587 | 587 | 2025-06-16 |   |   |   |   |   |   |
| 22898 | 2025-06-17 | WN | SF06 |   | N2525-05 | 515 | 513 | 2025-06-17 |   |   |   |   |   |   |
| 22930 | 2025-06-19 | WN | SF01 |   | N2525-02 | 463 | 463 | 2025-06-19 |   |   |   |   |   |   |
| 22933 | 2025-06-19 | WN | SF07 |   | N2525-02 | 566 | 566 | 2025-06-19 |   |   |   |   |   |   |
| 22962 | 2025-06-23 | WN | SF01 |   | N2525-02 | 459 | 457 | 2025-06-23 |   |   |   |   |   |   |
| 22984 | 2025-06-24 | WN | SF06 |   | N2525-05 | 581 | 581 | 2025-06-24 |   |   |   |   |   |   |
| 23222 | 2025-07-17 | WN | SF02 |   | N2529-03 | 616 | 616 | 2025-07-17 |   |   |   |   |   |   |
| 23224 | 2025-07-17 | WN | SF07 |   | N2529-03 | 600 | 600 | 2025-07-17 |   |   |   |   |   |   |
| 23258 | 2025-07-21 | WN | SF07 |   | N2529-03 | 553 | 553 | 2025-07-21 |   |   |   |   |   |   |
| 23269 | 2025-07-21 | WN | SF02 |   | N2529-03 | 624 | 621 | 2025-07-22 |   |   |   |   |   |   |
| 23309 | 2025-07-25 | NF | N02 | N2523-01 | F2530-07 | 819 | 818 | 2025-07-25 |   |   |   |   |   |   |
| 23432 | 2025-08-06 | NF | N18 | N2524-01 | F2532-07 | 1200 | 1200 | 2025-08-06 |   |   |   |   |   |   |
| 23550 | 2025-08-18 | NF | N11 | N2525-02 | F2534-03 | 813 | 813 | 2025-08-18 |   |   |   |   |   |   |
| 23551 | 2025-08-18 | NF | N20 | N2525-05 | F2534-03 | 387 | 386 | 2025-08-18 |   |   |   |   |   |   |
| 23830 | 2025-09-10 | NF | N16 | N2529-03 | F2537-07 | 1200 | 1200 | 2025-09-10 |   |   |   |   |   |   |
| 24760 | 2025-12-04 | TR | F118 | F2530-07 | F2534-03 | 106 | 104 | 2025-12-08 |   |   |   |   |   |   |
| 3. Each wean movement, followed forward to the load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load | Wean MoveID | Sow farm | Wean date | Head | Into group total | Next MoveID | Head | Into group total | Next MoveID | Head | Into group total | Share of load | Certificate on wean date | Valid |
| LT-25-02457 | 22807 | SF02 | 2025-06-09 | 666 | 2447 | 23432 | 1200 | 1200 |   |   |   | 0.2722 | OPA-1152 | Yes |
| LT-25-02457 | 22809 | SF07 | 2025-06-09 | 546 | 2447 | 23432 | 1200 | 1200 |   |   |   | 0.2231 | none | No |
| LT-25-02457 | 22847 | SF02 | 2025-06-12 | 662 | 2447 | 23432 | 1200 | 1200 |   |   |   | 0.2705 | OPA-1152 | Yes |
| LT-25-02457 | 22849 | SF07 | 2025-06-12 | 573 | 2447 | 23432 | 1200 | 1200 |   |   |   | 0.2342 | none | No |
| LT-25-02650 | 22881 | SF07 | 2025-06-16 | 587 | 2073 | 23550 | 813 | 1303 |   |   |   | 0.1767 | none | No |
| LT-25-02650 | 22930 | SF01 | 2025-06-19 | 463 | 2073 | 23550 | 813 | 1303 |   |   |   | 0.1394 | none | No |
| LT-25-02650 | 22933 | SF07 | 2025-06-19 | 566 | 2073 | 23550 | 813 | 1303 |   |   |   | 0.1704 | none | No |
| LT-25-02650 | 22962 | SF01 | 2025-06-23 | 457 | 2073 | 23550 | 813 | 1303 |   |   |   | 0.1376 | none | No |
| LT-25-02650 | 22898 | SF06 | 2025-06-17 | 513 | 1094 | 23551 | 386 | 1303 |   |   |   | 0.1389 | none | No |
| LT-25-02650 | 22984 | SF06 | 2025-06-24 | 581 | 1094 | 23551 | 386 | 1303 |   |   |   | 0.1573 | none | No |
| LT-25-02650 | 22733 | SF07 | 2025-06-02 | 525 | 2406 | 23309 | 818 | 818 | 24760 | 104 | 1303 | 0.0174 | OPA-1158 | Yes |
| LT-25-02650 | 22774 | SF02 | 2025-06-05 | 744 | 2406 | 23309 | 818 | 818 | 24760 | 104 | 1303 | 0.0247 | OPA-1152 | Yes |
| LT-25-02650 | 22776 | SF07 | 2025-06-05 | 581 | 2406 | 23309 | 818 | 818 | 24760 | 104 | 1303 | 0.0193 | OPA-1158 | Yes |
| LT-25-02650 | 22786 | SF08 | 2025-06-06 | 556 | 2406 | 23309 | 818 | 818 | 24760 | 104 | 1303 | 0.0184 | none | No |
| LT-25-02653 | 23222 | SF02 | 2025-07-17 | 616 | 2390 | 23830 | 1200 | 1200 |   |   |   | 0.2577 | OPA-1152 | Yes |
| LT-25-02653 | 23224 | SF07 | 2025-07-17 | 600 | 2390 | 23830 | 1200 | 1200 |   |   |   | 0.251 | OPA-1158-R | Yes |
| LT-25-02653 | 23258 | SF07 | 2025-07-21 | 553 | 2390 | 23830 | 1200 | 1200 |   |   |   | 0.2314 | OPA-1158-R | Yes |
| LT-25-02653 | 23269 | SF02 | 2025-07-21 | 621 | 2390 | 23830 | 1200 | 1200 |   |   |   | 0.2598 | OPA-1152 | Yes |
| 4. Origin statement figures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load | Delivered | Head | Group | Sow farm | Premises ID | Percent of head | First wean date | Last wean date | Certificates | Share with no certificate | Farm valid on every wean date |   |   |   |
| LT-25-02457 | 2025-12-04 | 163 | F2532-07 | SF02 | 00M2R9D | 0.5427 | 2025-06-09 | 2025-06-12 | OPA-1152 | 0 | Yes |   |   |   |
| LT-25-02457 | 2025-12-04 | 163 | F2532-07 | SF07 | 00P6B4R | 0.4573 | 2025-06-09 | 2025-06-12 | none | 0.4573 | No |   |   |   |

… (11 more rows in the original file)

**Sheet: Origin counts**

| What the 2025 movements show |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counts over the FVP loads sheet, Apr 1 to Dec 31, 2025. |   |   |   |   |   |   |   |   |   |
| Count | Loads | Share |   |   |   |   |   |   |   |
| FVP loads | 1294 | 1 |   |   |   |   |   |   |   |
| Loads with pigs from more than one sow farm | 1156 | 0.8934 |   |   |   |   |   |   |   |
| Loads with pigs from three or more sow farms | 827 | 0.6391 |   |   |   |   |   |   |   |
| Loads with tail-enders somewhere behind them | 208 | 0.1607 |   |   |   |   |   |   |   |
| Loads cut from a group that received more pigs afterward | 127 | 0.0981 |   |   |   |   |   |   |   |
| Loads the warehouse labels "Open Pen" today (farm named at placement, rebuilt) | 797 | 0.6159 |   |   |   |   |   |   |   |
| Loads that would have qualified under Schedule C | 100 | 0.0773 |   |   |   |   |   |   |   |
| Labeled "Open Pen" but would not have qualified | 697 | 0.5386 |   |   |   |   |   |   |   |
| of these, with a farm that never had a certificate | 592 | 0.4575 |   |   |   |   |   |   |   |
| of these, certified farms only but weaned outside the dates | 105 | 0.0811 |   |   |   |   |   |   |   |
| Load ticket keyed after the delivery day | 128 | 0.0989 |   |   |   |   |   |   |   |
| Load ticket keyed after the day the statement was due | 34 | 0.0263 |   |   |   |   |   |   |   |
| Head that did not come from the farm named at placement | 0.4429 |   |   |   |   |   |   |   |   |
| Qualifying head a week, July to December 2025 | 631.978 |   |   |   |   |   |   |   |   |
| Program head a week planned from July 6, 2026 | 2900 |   |   |   |   |   |   |   |   |
| Sow farms in a load |   |   |   |   |   |   |   |   |   |
| Number of sow farms | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |
| Loads | 138 | 329 | 350 | 258 | 92 | 76 | 40 | 11 |   |
| By month |   |   |   |   |   |   |   |   |   |
| Month | 2025-04-01 | 2025-05-01 | 2025-06-01 | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 |
| Loads | 148 | 149 | 136 | 129 | 145 | 154 | 138 | 151 | 144 |
| More than one sow farm | 126 | 130 | 122 | 122 | 130 | 132 | 120 | 137 | 137 |
| Labeled "Open Pen" today | 87 | 97 | 87 | 94 | 76 | 81 | 80 | 96 | 99 |
| Would have qualified | 0 | 0 | 0 | 4 | 6 | 20 | 18 | 33 | 19 |
| The named farm is rebuilt from the movements (most head in the first placement week), because PIGGROUP was not in the attachments. Check it against PIGGROUP.SourceSowFarm in Release 2. |   |   |   |   |   |   |   |   |   |
| Where mixing starts (counted from the extract): 120 of the 139 nursery groups first stocked in 2025 took pigs from more than one sow farm. |   |   |   |   |   |   |   |   |   |

**Sheet: FVP loads**

| Every Floyd Valley load, April to December 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked out from the movement extract, void rows left out. The extract is complete for loads from Apr 1, 2025. Values, not formulas; counts are on Origin counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load ticket | Delivered | Head | Group | Sow farms | Percent of head by farm | First wean | Last wean | Movements behind it | Tail-enders behind it | Farm named at placement (rebuilt) | Named farm, share | "Open Pen" today | Qualifies | Why not | Keyed |
| LT-25-00639 | 2025-04-01 | 170 | W2436-04 | 2 | SF07 56.4, SF01 43.6 | 2024-09-05 | 2024-09-12 | 4 | N | SF07 | 0.5642 | Y | N | A farm that never had a certificate | 2025-04-01 |
| LT-25-00640 | 2025-04-01 | 168 | W2439-06 | 3 | SF01 36.4, SF04 32.5, SF03 31.2 | 2024-09-26 | 2024-10-01 | 5 | N | SF01 | 0.3638 | N | N | A farm that never had a certificate | 2025-04-01 |
| LT-25-00643 | 2025-04-01 | 163 | F2448-03 | 4 | SF07 38.0, SF04 25.9, SF08 21.2, SF03 14.9 | 2024-09-23 | 2024-10-04 | 9 | N | SF07 | 0.3797 | Y | N | A farm that never had a certificate | 2025-04-01 |
| LT-25-00644 | 2025-04-01 | 164 | F2448-09 | 4 | SF06 31.9, SF08 27.7, SF07 27.5, SF01 12.8 | 2024-09-27 | 2024-10-14 | 10 | N | SF06 | 0.3195 | N | N | A farm that never had a certificate | 2025-04-01 |
| LT-25-00648 | 2025-04-02 | 173 | W2441-06 | 2 | SF04 59.0, SF05 41.0 | 2024-10-08 | 2024-10-14 | 4 | N | SF04 | 0.5902 | Y | N | Certified farm, weaned outside its dates | 2025-04-02 |
| LT-25-00649 | 2025-04-02 | 172 | W2441-06 | 2 | SF04 59.0, SF05 41.0 | 2024-10-08 | 2024-10-14 | 4 | N | SF04 | 0.5902 | Y | N | Certified farm, weaned outside its dates | 2025-04-02 |
| LT-25-00650 | 2025-04-02 | 170 | F2446-08 | 3 | SF03 47.2, SF05 44.2, SF07 8.6 | 2024-09-12 | 2024-09-24 | 11 | Y | SF03 | 0.4721 | N | N | A farm that never had a certificate | 2025-04-02 |
| LT-25-00651 | 2025-04-02 | 165 | F2447-03 | 1 | SF04 100.0 | 2024-09-20 | 2024-09-27 | 4 | N | SF04 | 1 | Y | N | Certified farm, weaned outside its dates | 2025-04-02 |
| LT-25-00654 | 2025-04-02 | 163 | F2449-08 | 1 | SF08 100.0 | 2024-10-11 | 2024-10-16 | 3 | N | SF08 | 1 | N | N | A farm that never had a certificate | 2025-04-02 |
| LT-25-00647 | 2025-04-02 | 174 | W2439-07 | 2 | SF02 58.8, SF05 41.2 | 2024-09-26 | 2024-09-30 | 4 | N | SF02 | 0.5877 | Y | N | Certified farm, weaned outside its dates | 2025-04-03 |
| LT-25-00656 | 2025-04-03 | 171 | W2441-08 | 1 | SF02 100.0 | 2024-10-10 | 2024-10-17 | 3 | N | SF02 | 1 | Y | N | Certified farm, weaned outside its dates | 2025-04-03 |
| LT-25-00658 | 2025-04-03 | 170 | F2449-06 | 4 | SF06 62.5, SF01 26.0, SF02 6.7, SF05 4.8 | 2024-10-07 | 2024-10-15 | 10 | N | SF06 | 0.6249 | N | N | A farm that never had a certificate | 2025-04-03 |
| LT-25-00659 | 2025-04-04 | 163 | W2439-06 | 3 | SF01 36.4, SF04 32.5, SF03 31.2 | 2024-09-26 | 2024-10-01 | 5 | N | SF01 | 0.3638 | N | N | A farm that never had a certificate | 2025-04-04 |
| LT-25-00660 | 2025-04-04 | 170 | W2439-06 | 3 | SF01 36.4, SF04 32.5, SF03 31.2 | 2024-09-26 | 2024-10-01 | 5 | N | SF01 | 0.3638 | N | N | A farm that never had a certificate | 2025-04-04 |
| LT-25-00666 | 2025-04-04 | 167 | F2448-04 | 6 | SF04 29.3, SF08 24.0, SF07 22.4, SF03 18.0, SF01 5.2, SF05 1.0 | 2024-09-17 | 2024-10-04 | 15 | Y | SF04 | 0.2928 | Y | N | A farm that never had a certificate | 2025-04-04 |
| LT-25-00667 | 2025-04-04 | 175 | F2448-08 | 3 | SF06 50.4, SF08 29.4, SF01 20.2 | 2024-09-27 | 2024-10-03 | 5 | N | SF06 | 0.5044 | N | N | A farm that never had a certificate | 2025-04-04 |
| LT-25-00655 | 2025-04-03 | 171 | W2441-08 | 1 | SF02 100.0 | 2024-10-10 | 2024-10-17 | 3 | N | SF02 | 1 | Y | N | Certified farm, weaned outside its dates | 2025-04-05 |
| LT-25-00657 | 2025-04-03 | 126 | F2447-01 | 2 | SF02 56.6, SF06 43.4 | 2024-09-19 | 2024-09-24 | 5 | N | SF02 | 0.5663 | Y | N | A farm that never had a certificate | 2025-04-05 |
| LT-25-00673 | 2025-04-05 | 148 | F2447-03 | 1 | SF04 100.0 | 2024-09-20 | 2024-09-27 | 4 | N | SF04 | 1 | Y | N | Certified farm, weaned outside its dates | 2025-04-05 |
| LT-25-00675 | 2025-04-05 | 142 | F2448-02 | 1 | SF07 100.0 | 2024-09-23 | 2024-09-30 | 4 | N | SF07 | 1 | Y | N | Certified farm, weaned outside its dates | 2025-04-05 |
| LT-25-00677 | 2025-04-05 | 166 | F2449-07 | 2 | SF06 78.5, SF01 21.5 | 2024-10-08 | 2024-10-15 | 5 | N | SF06 | 0.7854 | N | N | A farm that never had a certificate | 2025-04-05 |
| LT-25-00679 | 2025-04-05 | 171 | F2451-03 | 3 | SF05 86.2, SF04 10.3, SF08 3.5 | 2024-10-22 | 2024-10-28 | 7 | N | SF05 | 0.8617 | Y | N | A farm that never had a certificate | 2025-04-05 |
| LT-25-00670 | 2025-04-05 | 35 | W2436-04 | 2 | SF07 56.4, SF01 43.6 | 2024-09-05 | 2024-09-12 | 4 | N | SF07 | 0.5642 | Y | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00684 | 2025-04-07 | 165 | W2441-08 | 1 | SF02 100.0 | 2024-10-10 | 2024-10-17 | 3 | N | SF02 | 1 | Y | N | Certified farm, weaned outside its dates | 2025-04-07 |
| LT-25-00686 | 2025-04-07 | 96 | F2446-08 | 3 | SF03 47.2, SF05 44.2, SF07 8.6 | 2024-09-12 | 2024-09-24 | 11 | Y | SF03 | 0.4721 | N | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00687 | 2025-04-07 | 166 | F2448-09 | 4 | SF06 31.9, SF08 27.7, SF07 27.5, SF01 12.8 | 2024-09-27 | 2024-10-14 | 10 | N | SF06 | 0.3195 | N | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00688 | 2025-04-07 | 166 | F2449-02 | 2 | SF07 75.0, SF08 25.0 | 2024-10-07 | 2024-10-14 | 5 | N | SF07 | 0.7503 | Y | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00689 | 2025-04-07 | 163 | F2449-03 | 5 | SF07 38.3, SF01 21.4, SF02 16.1, SF08 12.7, SF05 11.5 | 2024-10-07 | 2024-10-14 | 10 | N | SF07 | 0.3827 | Y | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00690 | 2025-04-07 | 173 | F2449-05 | 3 | SF01 43.7, SF02 32.9, SF05 23.4 | 2024-10-07 | 2024-10-10 | 5 | N | SF01 | 0.437 | N | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00691 | 2025-04-07 | 171 | F2449-06 | 4 | SF06 62.5, SF01 26.0, SF02 6.7, SF05 4.8 | 2024-10-07 | 2024-10-15 | 10 | N | SF06 | 0.6249 | N | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00692 | 2025-04-07 | 169 | F2449-08 | 1 | SF08 100.0 | 2024-10-11 | 2024-10-16 | 3 | N | SF08 | 1 | N | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00694 | 2025-04-07 | 166 | F2451-06 | 3 | SF04 44.6, SF03 40.3, SF08 15.1 | 2024-10-18 | 2024-10-25 | 8 | N | SF04 | 0.4459 | Y | N | A farm that never had a certificate | 2025-04-07 |
| LT-25-00678 | 2025-04-05 | 169 | F2451-02 | 4 | SF02 29.5, SF08 25.7, SF06 22.7, SF05 22.1 | 2024-10-18 | 2024-10-22 | 5 | N | SF02 | 0.2948 | Y | N | A farm that never had a certificate | 2025-04-08 |
| LT-25-00683 | 2025-04-07 | 167 | W2441-06 | 2 | SF04 59.0, SF05 41.0 | 2024-10-08 | 2024-10-14 | 4 | N | SF04 | 0.5902 | Y | N | Certified farm, weaned outside its dates | 2025-04-08 |
| LT-25-00697 | 2025-04-08 | 135 | W2439-06 | 3 | SF01 36.4, SF04 32.5, SF03 31.2 | 2024-09-26 | 2024-10-01 | 5 | N | SF01 | 0.3638 | N | N | A farm that never had a certificate | 2025-04-08 |
| LT-25-00698 | 2025-04-08 | 172 | W2440-05 | 4 | SF02 26.6, SF06 24.9, SF05 24.8, SF08 23.6 | 2024-10-03 | 2024-10-04 | 4 | N | SF02 | 0.2664 | Y | N | A farm that never had a certificate | 2025-04-08 |
| LT-25-00702 | 2025-04-08 | 168 | F2448-04 | 6 | SF04 29.3, SF08 24.0, SF07 22.4, SF03 18.0, SF01 5.2, SF05 1.0 | 2024-09-17 | 2024-10-04 | 15 | Y | SF04 | 0.2928 | Y | N | A farm that never had a certificate | 2025-04-08 |
| LT-25-00703 | 2025-04-08 | 171 | F2448-08 | 3 | SF06 50.4, SF08 29.4, SF01 20.2 | 2024-09-27 | 2024-10-03 | 5 | N | SF06 | 0.5044 | N | N | A farm that never had a certificate | 2025-04-08 |
| LT-25-00705 | 2025-04-08 | 164 | F2451-03 | 3 | SF05 86.2, SF04 10.3, SF08 3.5 | 2024-10-22 | 2024-10-28 | 7 | N | SF05 | 0.8617 | Y | N | A farm that never had a certificate | 2025-04-08 |
| LT-25-00707 | 2025-04-09 | 170 | F2449-07 | 2 | SF06 78.5, SF01 21.5 | 2024-10-08 | 2024-10-15 | 5 | N | SF06 | 0.7854 | N | N | A farm that never had a certificate | 2025-04-09 |
| LT-25-00708 | 2025-04-09 | 167 | F2451-05 | 2 | SF04 74.7, SF08 25.3 | 2024-10-22 | 2024-10-25 | 4 | N | SF04 | 0.7473 | Y | N | A farm that never had a certificate | 2025-04-09 |
| LT-25-00709 | 2025-04-09 | 175 | F2451-10 | 3 | SF06 54.7, SF08 25.7, SF03 19.6 | 2024-10-25 | 2024-10-29 | 5 | N | SF06 | 0.5472 | N | N | A farm that never had a certificate | 2025-04-09 |
| LT-25-00710 | 2025-04-10 | 166 | W2441-06 | 2 | SF04 59.0, SF05 41.0 | 2024-10-08 | 2024-10-14 | 4 | N | SF04 | 0.5902 | Y | N | Certified farm, weaned outside its dates | 2025-04-10 |
| LT-25-00711 | 2025-04-10 | 173 | W2441-06 | 2 | SF04 59.0, SF05 41.0 | 2024-10-08 | 2024-10-14 | 4 | N | SF04 | 0.5902 | Y | N | Certified farm, weaned outside its dates | 2025-04-10 |
| LT-25-00712 | 2025-04-10 | 164 | W2442-01 | 3 | SF04 61.0, SF06 20.6, SF01 18.4 | 2024-10-15 | 2024-10-18 | 4 | N | SF04 | 0.6098 | Y | N | A farm that never had a certificate | 2025-04-10 |
| LT-25-00713 | 2025-04-10 | 166 | F2448-03 | 4 | SF07 38.0, SF04 25.9, SF08 21.2, SF03 14.9 | 2024-09-23 | 2024-10-04 | 9 | N | SF07 | 0.3797 | Y | N | A farm that never had a certificate | 2025-04-10 |
| LT-25-00716 | 2025-04-11 | 174 | W2441-05 | 3 | SF03 50.8, SF05 25.1, SF07 24.1 | 2024-10-08 | 2024-10-17 | 5 | N | SF03 | 0.508 | N | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00718 | 2025-04-11 | 163 | F2448-04 | 6 | SF04 29.3, SF08 24.0, SF07 22.4, SF03 18.0, SF01 5.2, SF05 1.0 | 2024-09-17 | 2024-10-04 | 15 | Y | SF04 | 0.2928 | Y | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00720 | 2025-04-11 | 170 | F2449-03 | 5 | SF07 38.3, SF01 21.4, SF02 16.1, SF08 12.7, SF05 11.5 | 2024-10-07 | 2024-10-14 | 10 | N | SF07 | 0.3827 | Y | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00721 | 2025-04-11 | 125 | F2449-05 | 3 | SF01 43.7, SF02 32.9, SF05 23.4 | 2024-10-07 | 2024-10-10 | 5 | N | SF01 | 0.437 | N | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00722 | 2025-04-11 | 171 | F2449-06 | 4 | SF06 62.5, SF01 26.0, SF02 6.7, SF05 4.8 | 2024-10-07 | 2024-10-15 | 10 | N | SF06 | 0.6249 | N | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00723 | 2025-04-11 | 170 | F2449-08 | 1 | SF08 100.0 | 2024-10-11 | 2024-10-16 | 3 | N | SF08 | 1 | N | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00724 | 2025-04-11 | 172 | F2451-02 | 4 | SF02 29.5, SF08 25.7, SF06 22.7, SF05 22.1 | 2024-10-18 | 2024-10-22 | 5 | N | SF02 | 0.2948 | Y | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00725 | 2025-04-11 | 166 | F2451-06 | 3 | SF04 44.6, SF03 40.3, SF08 15.1 | 2024-10-18 | 2024-10-25 | 8 | N | SF04 | 0.4459 | Y | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00727 | 2025-04-11 | 163 | F2451-11 | 4 | SF02 64.6, SF06 19.4, SF08 9.1, SF03 6.9 | 2024-10-24 | 2024-10-31 | 9 | N | SF06 | 0.1938 | N | N | A farm that never had a certificate | 2025-04-11 |
| LT-25-00695 | 2025-04-07 | 175 | F2451-07 | 3 | SF03 66.2, SF06 23.0, SF08 10.8 | 2024-10-18 | 2024-10-29 | 9 | N | SF03 | 0.6622 | N | N | A farm that never had a certificate | 2025-04-12 |
| LT-25-00728 | 2025-04-12 | 64 | W2439-07 | 2 | SF02 58.8, SF05 41.2 | 2024-09-26 | 2024-09-30 | 4 | N | SF02 | 0.5877 | Y | N | Certified farm, weaned outside its dates | 2025-04-12 |

… (1,237 more rows and more columns in the original file)

**Sheet: Job nights**

| Minutes by step and night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Successful runs only, from Job history. The last two columns add failed attempts back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | STG\_SITE\_GROUP | STG\_PIGMOVE | STG\_SOWEVENT | STG\_FEED | STG\_BARNCTRL | STG\_SETTLEMENT | DIM\_LOAD | FACT\_SOWEVENT | FACT\_GROUPDAILY | FACT\_CLOSEOUT | INDEX\_STATS | All steps | Failed attempt | Finish |
| 2025-11-17 | 1.9 | 3.1 | 105.2 | 49.1 | 42.5 | 5.2 | 6.5 | 43 | 82.8 | 22.1 | 21 | 382.4 | 0 | 04:23 |
| 2025-11-18 | 2 | 3 | 100.1 | 44 | 46.7 | 5 | 5.7 | 44 | 83 | 21 | 21.6 | 376.1 | 0 | 04:17 |
| 2025-11-19 | 2 | 3 | 89.8 | 42 | 43.7 | 4.9 | 6 | 42.4 | 95.7 | 23.7 | 20.4 | 373.6 | 0 | 04:14 |
| 2025-11-20 | 2 | 3 | 100 | 39.6 | 43.8 | 4.8 | 5.6 | 43 | 78.5 | 21.2 | 20.6 | 362.1 | 0 | 04:03 |
| 2025-11-21 | 2 | 2.9 | 92.6 | 41.2 | 44 | 5 | 5.9 | 42.5 | 93.8 | 22.4 | 20.9 | 373.2 | 0 | 04:14 |
| 2025-11-22 | 1.9 | 2.8 | 99.7 | 42.2 | 40.7 | 5 | 6.3 | 41.1 | 94.2 | 21.6 | 21.2 | 376.7 | 0 | 04:17 |
| 2025-11-23 | 1.7 | 3.2 | 97.4 | 44.4 | 43.9 | 5 | 6.3 | 45 | 92.7 | 21.6 | 22.2 | 383.4 | 0 | 04:24 |
| 2025-11-24 | 1.8 | 2.7 | 90.7 | 39.7 | 42.5 | 4.5 | 5.8 | 37.3 | 86 | 21.1 | 19 | 351.1 | 0 | 03:52 |
| 2025-11-25 | 2 | 3.2 | 100 | 41.5 | 42.1 | 5.1 | 6.1 | 44.1 | 87.7 | 22.3 | 21 | 375.1 | 0 | 04:16 |
| 2025-11-26 | 1.9 | 2.9 | 90 | 42.6 | 41.8 | 4.8 | 5.2 | 40.9 | 81 | 20.7 | 20.4 | 352.2 | 0 | 03:53 |
| 2025-11-27 | 2 | 3 | 97.7 | 41.1 | 44.4 | 4.6 | 6 | 40.3 | 94.3 | 21.1 | 21.3 | 375.8 | 0 | 04:16 |
| 2025-11-28 | 2 | 3 | 92.4 | 42.2 | 40.5 | 4.8 | 5.6 | 41.1 | 88.9 | 22.6 | 20.8 | 363.9 | 0 | 04:04 |
| 2025-11-29 | 2 | 3.2 | 101.7 | 45 | 44.7 | 5.2 | 6.8 | 43.4 | 95.6 | 23.1 | 21.5 | 392.2 | 0 | 04:33 |
| 2025-11-30 | 2 | 2.9 | 95.4 | 41 | 45.4 | 4.9 | 6.2 | 41.5 | 92.5 | 22.8 | 21.6 | 376.2 | 0 | 04:17 |
| 2025-12-01 | 1.9 | 3 | 100.3 | 42.8 | 42.2 | 5 | 6.5 | 42.7 | 87.8 | 22.1 | 20.9 | 375.2 | 0 | 04:16 |
| 2025-12-02 | 2 | 3.1 | 97.2 | 44.8 | 43.8 | 5.2 | 6.2 | 47.7 | 91.5 | 22 | 21.3 | 384.8 | 0 | 04:25 |
| 2025-12-03 | 2 | 3 | 98.9 | 47 | 45.4 | 5.3 | 6.4 | 44.4 | 97.3 | 23.3 | 21 | 394 | 0 | 04:35 |
| 2025-12-04 | 2 | 3 | 99.8 | 42.1 | 44.3 | 5.4 | 6.5 | 44.5 | 91.3 | 21.5 | 21.2 | 381.6 | 0 | 04:22 |
| 2025-12-05 | 2 | 3 | 101.4 | 42.4 | 43.1 | 4.7 | 6 | 41 | 92.3 | 22 | 20.3 | 378.2 | 0 | 04:19 |
| 2025-12-06 | 1.9 | 3 | 102.3 | 45.2 | 44.2 | 5.1 | 5.7 | 42.6 | 99 | 22.9 | 20.7 | 392.6 | 0 | 04:33 |
| 2025-12-07 | 2 | 3 | 97 | 39.8 | 42.6 | 4.8 | 6 | 40.8 | 83 | 22.4 | 21.6 | 363 | 0 | 04:04 |
| 2025-12-08 | 1.9 | 3.2 | 98.3 | 43.7 | 44.9 | 5 | 6 | 41.1 | 93.6 | 21.9 | 20.7 | 380.3 | 62.5 | 05:23 |
| 2025-12-09 | 1.9 | 2.8 | 93.9 | 39.8 | 42.7 | 4.7 | 6 | 39.5 | 87.8 | 22 | 20.6 | 361.7 | 0 | 04:02 |
| 2025-12-10 | 2 | 3.1 | 100.3 | 44.9 | 42.1 | 4.9 | 6.2 | 45.6 | 93.8 | 23.5 | 22.3 | 388.7 | 0 | 04:29 |
| 2025-12-11 | 2.3 | 3.1 | 102 | 45.3 | 45.7 | 5 | 6.1 | 45.2 | 94.9 | 23.3 | 23.3 | 396.2 | 0 | 04:37 |
| 2025-12-12 | 1.9 | 3.1 | 106.8 | 43.6 | 45.2 | 5 | 6 | 42.7 | 97.5 | 23 | 21.2 | 396 | 0 | 04:37 |
| 2025-12-13 | 2 | 2.9 | 102.7 | 43.2 | 45.8 | 5.2 | 6.3 | 46.5 | 84.7 | 21.6 | 21.8 | 382.7 | 0 | 04:23 |
| 2025-12-14 | 2.1 | 3.1 | 106.6 | 45.6 | 47.6 | 5.3 | 6.1 | 45.7 | 95.8 | 24.1 | 23.4 | 405.4 | 0 | 04:46 |
| 2025-12-15 | 2 | 2.9 | 94.5 | 43.9 | 46.2 | 5.1 | 6.2 | 42.4 | 85.9 | 22.7 | 22.4 | 374.2 | 0 | 04:15 |
| 2025-12-16 | 1.9 | 3 | 99.8 | 41.7 | 41.2 | 4.7 | 5.7 | 42.3 | 92 | 22.3 | 20.7 | 375.3 | 0 | 04:16 |
| 2025-12-17 | 1.8 | 2.8 | 95.2 | 42.8 | 38.3 | 4.5 | 5.5 | 42.8 | 83.5 | 20 | 20.9 | 358.1 | 0 | 03:59 |
| 2025-12-18 | 2.1 | 2.9 | 98.2 | 43.7 | 46.8 | 5.1 | 5.7 | 44 | 91.5 | 22.8 | 21.7 | 384.5 | 0 | 04:25 |
| 2025-12-19 | 2.1 | 3.1 | 102.8 | 46.2 | 45.5 | 5.1 | 5.9 | 43.6 | 97.2 | 23 | 20.8 | 395.3 | 0 | 04:36 |
| 2025-12-20 | 2.1 | 2.9 | 99.6 | 43.6 | 41.6 | 4.8 | 6 | 41.4 | 96.1 | 21.8 | 21.8 | 381.7 | 0 | 04:22 |
| 2025-12-21 | 1.9 | 2.8 | 103 | 39.9 | 42.8 | 4.9 | 5.5 | 39.7 | 92.8 | 22.2 | 20.8 | 376.3 | 0 | 04:17 |
| 2025-12-22 | 2.1 | 2.9 | 104.3 | 43.2 | 45.8 | 5 | 6.2 | 45 | 94.5 | 22.6 | 22.4 | 394 | 0 | 04:35 |
| 2025-12-23 | 2 | 3.1 | 98.8 | 43.2 | 48.9 | 5.4 | 5.8 | 45.1 | 94.3 | 22.6 | 21.9 | 391.1 | 0 | 04:32 |
| 2025-12-24 | 2 | 2.9 | 91.5 | 42.3 | 42 | 5 | 6.4 | 42.2 | 90.5 | 22.1 | 20.2 | 367.1 | 0 | 04:08 |
| 2025-12-25 | 1.9 | 2.8 | 95.5 | 42.1 | 42.1 | 5 | 6.4 | 43.4 | 91.2 | 20.9 | 20.4 | 371.7 | 0 | 04:12 |
| 2025-12-26 | 1.9 | 2.8 | 91.8 | 42.5 | 41.4 | 4.5 | 5.7 | 40.3 | 85.8 | 20.7 | 20 | 357.4 | 0 | 03:58 |
| 2025-12-27 | 2 | 2.9 | 104.1 | 45.2 | 44 | 4.7 | 5.9 | 42 | 94.2 | 21.6 | 21.5 | 388.1 | 0 | 04:29 |
| 2025-12-28 | 2.1 | 3 | 107.2 | 44.5 | 44.3 | 5 | 6.4 | 44.7 | 96 | 23.5 | 20.5 | 397.2 | 0 | 04:38 |
| 2025-12-29 | 1.9 | 3.1 | 99.2 | 42.3 | 42.5 | 4.8 | 5.8 | 43.2 | 89.8 | 21.1 | 19.7 | 373.4 | 0 | 04:14 |
| 2025-12-30 | 1.9 | 2.9 | 98.7 | 43.8 | 44.2 | 5 | 5.9 | 43.3 | 90.7 | 21.1 | 21.6 | 379.1 | 0 | 04:20 |
| 2025-12-31 | 2 | 2.9 | 105.1 | 42.9 | 43.3 | 4.8 | 6 | 43.2 | 90.6 | 22.1 | 19.9 | 382.8 | 0 | 04:23 |
| 2026-01-01 | 1.9 | 3 | 103.8 | 42.5 | 43.3 | 4.8 | 5.6 | 42.3 | 92.4 | 22.6 | 20.1 | 382.3 | 0 | 04:23 |
| 2026-01-02 | 2 | 2.9 | 96.8 | 41.8 | 44.6 | 4.8 | 5.6 | 45 | 94 | 22.1 | 21.8 | 381.4 | 0 | 04:22 |
| 2026-01-03 | 2 | 2.8 | 91.8 | 42.8 | 43.9 | 4.8 | 5.8 | 39.7 | 85.1 | 21.6 | 19.5 | 359.8 | 62.2 | 05:03 |
| 2026-01-04 | 2 | 3.3 | 97.1 | 45.7 | 45.8 | 5.2 | 5.9 | 45.3 | 90.3 | 22.9 | 21.8 | 385.3 | 0 | 04:26 |
| 2026-01-05 | 2.1 | 2.9 | 95.4 | 44.4 | 43.8 | 5 | 6.2 | 43.8 | 93.6 | 23.1 | 21.3 | 381.6 | 0 | 04:22 |
| 2026-01-06 | 1.8 | 2.9 | 100 | 41 | 41.7 | 5 | 5.5 | 42 | 92.4 | 21.3 | 20.3 | 373.9 | 0 | 04:14 |
| 2026-01-07 | 2.1 | 3.2 | 103 | 44.7 | 47.3 | 4.9 | 6.2 | 43 | 91.9 | 22.1 | 20.4 | 388.8 | 0 | 04:29 |
| 2026-01-08 | 1.9 | 3.1 | 111.2 | 45 | 44 | 5.5 | 6.2 | 46.1 | 98 | 23.3 | 22.2 | 406.5 | 0 | 04:47 |
| 2026-01-09 | 2 | 2.9 | 97.5 | 42.1 | 43.6 | 4.7 | 5.7 | 41.4 | 96.5 | 22 | 19.6 | 378 | 0 | 04:19 |
| 2026-01-10 | 2.1 | 3.1 | 104.6 | 46.3 | 46.6 | 5.2 | 5.9 | 41.2 | 97.9 | 22.5 | 20.4 | 395.8 | 0 | 04:36 |
| 2026-01-11 | 1.9 | 2.9 | 101.2 | 39.8 | 42.2 | 4.6 | 5.5 | 43.6 | 91.7 | 21.4 | 20.2 | 375 | 0 | 04:16 |
| 2026-01-12 | 2.1 | 3 | 105.8 | 45.1 | 45.3 | 5.2 | 5.8 | 47.6 | 93.7 | 22.7 | 21.4 | 397.7 | 0 | 04:38 |

… (3 more rows in the original file)

**Sheet: Job history**

| Nightly job history, 60 nights |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| As supplied in nightly\_job\_history.csv. Nov 17, 2025 to Jan 15, 2026. |   |   |   |   |   |   |   |   |   |
| RunDate | JobName | StepNo | StepName | StartTime | EndTime | DurationMin | RowsRead | RowsWritten | Status |
| 2025-11-17 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-17 22:00 | 2025-11-17 22:01 | 1.9 | 3665 | 3665 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-17 22:02 | 2025-11-17 22:05 | 3.1 | 24557 | 24557 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-17 22:05 | 2025-11-17 23:50 | 105.2 | 2492300 | 2492300 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-17 23:50 | 2025-11-18 00:39 | 49.1 | 431870 | 431870 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-18 00:39 | 2025-11-18 01:22 | 42.5 | 243795 | 243795 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-18 01:22 | 2025-11-18 01:27 | 5.2 | 18640 | 18640 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-18 01:27 | 2025-11-18 01:34 | 6.5 | 2400 | 2400 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-18 01:34 | 2025-11-18 02:17 | 43 | 2492300 | 2492300 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-18 02:17 | 2025-11-18 03:40 | 82.8 | 462900 | 462900 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-18 03:40 | 2025-11-18 04:02 | 22.1 | 3239 | 3239 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-18 04:02 | 2025-11-18 04:23 | 21 | 0 | 0 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-18 22:00 | 2025-11-18 22:01 | 2 | 3666 | 3666 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-18 22:02 | 2025-11-18 22:05 | 3 | 24568 | 24568 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-18 22:05 | 2025-11-18 23:45 | 100.1 | 2493285 | 2493285 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-18 23:45 | 2025-11-19 00:29 | 44 | 432038 | 432038 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-19 00:29 | 2025-11-19 01:16 | 46.7 | 244356 | 244356 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-19 01:16 | 2025-11-19 01:21 | 5 | 18647 | 18647 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-19 01:21 | 2025-11-19 01:26 | 5.7 | 2400 | 2400 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-19 01:27 | 2025-11-19 02:11 | 44 | 2493285 | 2493285 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-19 02:11 | 2025-11-19 03:34 | 83 | 463086 | 463086 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-19 03:34 | 2025-11-19 03:55 | 21 | 3240 | 3240 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-19 03:55 | 2025-11-19 04:16 | 21.6 | 0 | 0 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-19 22:00 | 2025-11-19 22:02 | 2 | 3667 | 3667 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-19 22:02 | 2025-11-19 22:05 | 3 | 24579 | 24579 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-19 22:05 | 2025-11-19 23:35 | 89.8 | 2494270 | 2494270 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-19 23:35 | 2025-11-20 00:17 | 42 | 432206 | 432206 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-20 00:17 | 2025-11-20 01:00 | 43.7 | 241630 | 241630 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-20 01:00 | 2025-11-20 01:05 | 4.9 | 18654 | 18654 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-20 01:05 | 2025-11-20 01:11 | 6 | 2401 | 2401 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-20 01:11 | 2025-11-20 01:54 | 42.4 | 2494270 | 2494270 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-20 01:54 | 2025-11-20 03:30 | 95.7 | 463272 | 463272 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-20 03:30 | 2025-11-20 03:54 | 23.7 | 3241 | 3241 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-20 03:54 | 2025-11-20 04:14 | 20.4 | 0 | 0 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-20 22:00 | 2025-11-20 22:01 | 2 | 3668 | 3668 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-20 22:02 | 2025-11-20 22:04 | 3 | 24590 | 24590 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-20 22:05 | 2025-11-20 23:45 | 100 | 2495255 | 2495255 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-20 23:45 | 2025-11-21 00:24 | 39.6 | 432374 | 432374 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-21 00:24 | 2025-11-21 01:08 | 43.8 | 242564 | 242564 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-21 01:08 | 2025-11-21 01:13 | 4.8 | 18661 | 18661 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-21 01:13 | 2025-11-21 01:19 | 5.6 | 2402 | 2402 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-21 01:19 | 2025-11-21 02:02 | 43 | 2495255 | 2495255 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-21 02:02 | 2025-11-21 03:20 | 78.5 | 463458 | 463458 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-21 03:20 | 2025-11-21 03:42 | 21.2 | 3242 | 3242 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-21 03:42 | 2025-11-21 04:02 | 20.6 | 0 | 0 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-21 22:00 | 2025-11-21 22:02 | 2 | 3670 | 3670 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-21 22:02 | 2025-11-21 22:05 | 2.9 | 24601 | 24601 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-21 22:05 | 2025-11-21 23:37 | 92.6 | 2496240 | 2496240 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-21 23:37 | 2025-11-22 00:19 | 41.2 | 432542 | 432542 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-22 00:19 | 2025-11-22 01:03 | 44 | 238349 | 238349 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-22 01:03 | 2025-11-22 01:08 | 5 | 18668 | 18668 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-22 01:08 | 2025-11-22 01:14 | 5.9 | 2403 | 2403 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-22 01:14 | 2025-11-22 01:56 | 42.5 | 2496240 | 2496240 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-22 01:57 | 2025-11-22 03:30 | 93.8 | 463644 | 463644 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-22 03:30 | 2025-11-22 03:53 | 22.4 | 3244 | 3244 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-22 03:53 | 2025-11-22 04:14 | 20.9 | 0 | 0 | OK |
| 2025-11-22 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-22 22:00 | 2025-11-22 22:01 | 1.9 | 3671 | 3671 | OK |
| 2025-11-22 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-22 22:01 | 2025-11-22 22:04 | 2.8 | 24612 | 24612 | OK |

… (605 more rows in the original file)
