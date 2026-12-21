# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LotLine\_data\_strategy.docx

[Open the file](output/LotLine_data_strategy.docx) · Word document, 283 KB

For steering, Thursday 19 March 2026. Tamika Moretti, Igor Marshall, Gregory Mason, Glenda Salazar, Tyrone Padilla.

[TABLE]

#### 1. What I recommend

None of the three options as written. Keep a full LotLine database on every ship and in every plant, stop the merge, and give every row one owner. Only the owner writes it. A site sends its own rows to Seattle. Seattle sends its rows to the sites, read only. Quota and stock stop being running totals that anyone can overwrite. They become lists of entries that are added up.

A ship then works for as long as the link is down, and nothing she records can be overwritten when it returns. It needs no new licenses, servers or satellite service. It fits the April build exactly: 11 developer-weeks out of 11.

Three things you asked for cannot be done as written:

- **A live company quota balance on the bridge at all times (BR-02).** A ship with no link cannot know what the others caught. Each ship gets her own allowance, set aside in advance, and that is always right.

- **Every hold in force everywhere in 15 minutes (BR-03).** That works with a link. Without one it takes a phone call. No load leaves until the ship's hold list matches Seattle's.

- **Every site changed before 10 June (BR-10).** Eight of ten will be. Bristol Sentinel and Naknek follow in August.

#### 2. What has been going wrong

When two sites change the same row, the merge keeps the one with the later clock time and throws the other away whole. That happened 1,594 times from 1 August to 15 March. The incident reviews mostly blamed late data or people. The exports say otherwise.

| **What happened**                        | **What the review said**                           | **What the data shows**                                                                                                                                                                                                                                                                                                                                                                                                                   |
|------------------------------------------|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pollock over by 702 t,** B season 2025 | Hauls reached Central late                         | The merge dropped 17 haul postings worth 1,014.5 t. That is the whole gap, from 312.5 t left to 702.0 t over. Merging every 5 minutes has not stopped it: 27 more postings were lost this winter.                                                                                                                                                                                                                                         |
| **Held lots on the tramper,** 2 March    | The ship had no link. The only three ever to leave | The merge wiped 37 of 173 holds since August, because the site changed the same lot's location, weight or count. Eleven of those lots were transferred while on hold. The three on the tramper left before the hold had even reached the ship. Seven left our custody: three on Frio Kamenka and four to Iliuliuk Cold Storage, which I take to be a public store. Two of those four were later rejected, so Glenda should find them now. |
| **Recall took 31 hours,** November       | Staff need practice                                | Unimak Dawn was restored from an old backup in August and gave 41 LotIDs out twice. The recall started on one of them. The August review said no data was lost. The ship had lost 41 lots.                                                                                                                                                                                                                                                |
| **February restated,** 5 March           | The ship had no link                               | True. 14 lots, 120.5 t. LotLine also has no way to show stock as of a past midnight, and no record of which clock a time came from.                                                                                                                                                                                                                                                                                                       |
| **Hauls written on paper,** 1 March      | The limit on board was old                         | True, but the worse fault is that LotLine refused to record fish already in the tanks.                                                                                                                                                                                                                                                                                                                                                    |

Two more finds. Northern Tern and Kodiak both print site code 07, so 299 lot codes since January stand for two lots each. And 20 allergen text revisions made in Seattle lost to a local label edit. **Glenda should have those 19 label rules checked this week.** They are listed in the workbook.

#### 3. How it works

(picture: Diagram: each site sends its own rows up to Central, Seattle sends its rows down read only, key numbers go by phone when there is no link, readings go by line or drive)

Figure 1. How data moves

##### Who owns what

| **Data**                                             | **Owner, the only one who writes it**                      | **What others get**                                                      |
|------------------------------------------------------|------------------------------------------------------------|--------------------------------------------------------------------------|
| Hauls, species, gear                                 | The ship that made the haul                                | Copy at Central                                                          |
| Lot production facts, inputs, pallets, cases, checks | The ship or plant that packed the lot                      | Copy at Central                                                          |
| Stock                                                | The site that has the product. One entry per move          | Central adds up the same entries                                         |
| Transfers                                            | Sender owns the load. Receiver owns the receipt            | Each sees the other's half                                               |
| Holds and releases                                   | Quality. Any site can stop a lot, only Quality releases it | Copy at the site holding the lot                                         |
| Quota, limits and allowances                         | Quota and Compliance                                       | Each ship sees her own allowance, plus the company balance with its time |
| Market, customer and sales grade on a lot            | Sales, in Seattle                                          | Copy at the site holding the lot                                         |
| Specifications, labels, critical limits              | Quality, in Seattle                                        | Read only. Sites ask for changes, they do not make them                  |

LotMaster causes most conflicts because the ship and Seattle both write on it. They almost never write the same thing: 961 of its 984 conflicts were different columns of one row. Splitting it ends them. The workbook gives all 60 tables an owner.

##### How lots and hauls are identified

Neither LotID nor the lot code is safe, so each lot and haul gets a new internal key: site number, block number, sequence. Northern Tern and Kodiak get different site numbers. Any restore from backup opens a new block, so a number can never come round again. Nobody outside LotLine sees the key. **The code on the case does not change.** Old lots get keys too, by a fixed rule that gives one key to each of the 7,354 lots in the extract. When a scanned code fits two lots, LotLine shows both with ship, product and pack time, and a hold covers both until someone picks.

##### How data moves

Each row goes into a sending queue at the moment it is saved. The other end confirms each batch. A break in the link loses nothing and repeats nothing. Holds, hauls and quota go first, then lots and stock, then everything else.

Today a camera ship makes 1,069 MB of LotLine traffic a day, and the link carries about 1,200. Three quarters of it is grading camera images. Hauls, lots, holds and stock are 2.5 MB, waiting in the same line. At that rate Pacific Halcyon needs about 41 days to catch up after her 103-hour outage. With images and freezer readings kept as files on the ship and handed over at port calls, traffic falls to about 8 MB a day and she catches up in under an hour. Holds and hauls take seconds.

##### What still holds when a ship has no link

| **Works in full**                                                                                                                                                           | **Works with a satellite phone call**                                                                                          | **Waits for the link**                                                                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| Recording hauls, lots, checks, packing, stock, loads. Printing labels. Fishing against her allowance. Holds she already has. Her own month-end sheet. Tracing her own lots. | A new hold. Release of a tramper load. More quota allowance. Month-end stock for Finance. Trace answers for lots still aboard. | The company quota balance (shows the time it was last true). New specifications. Task lists. The full record ashore. |

Short drops are common, but the long ones matter. VSAT ships had no data passing for 21% to 27% of the winter. Five of the six ships had an outage longer than 24 hours, and Pacific Halcyon's lasted 103.

##### Quota

Each haul is one entry at Central, posted once. The balance is the allocation less the entries, so it can be checked line by line. For the B season I propose an allowance of **2,000 t and 60 Chinook per ship**, topped up whenever she has a link. Caught, plus unused allowances, plus a reserve, never passes the allocation. The bridge is told to stop **before setting gear** if there is no room for one more largest haul (128 t, 27 Chinook). A haul on deck is always recorded.

I ran this against every outage of the winter, starting each with a full allowance. No ship would have been stopped. The tightest needed 1,551 t and 46 Chinook. What it cannot do is undo a fish on deck: one freak Chinook haul could still take us over. And 640 Chinook is tight. The A season took one fish per 40 t of pollock, while the B allocation allows one per 186 t.

##### Holds and loads

A hold stops being a field on the lot and becomes its own record, which only Quality can close. Nothing done to the lot can wipe it. Each site confirms when the hold is in force. Every ship also carries a numbered hold list, and a load needs a release number that Seattle gives only when the two lists match. If they do not, the desk reads out the missing holds, the ship's quality lead keys them in, and then the release is given. The lists are checked again before the mate's receipt is signed, because a load can take 18 hours. Six of this winter's 12 tramper loads began with the link down.

##### Month-end

Every entry carries the time it happened in universal time, the clock it came from, and the time it was recorded. Stock at midnight Seattle time is then a sum up to that moment. Each site also writes its own sheet at that moment, 23:00 on most ships. Pacific Halcyon's link came back an hour after the noon deadline on 3 March, so a phoned figure is needed even with the new system. Once Gregory closes, the figure is locked. Anything later is a dated entry in the next month.

#### 4. Why not A, B or C

| **Option**                    | **What it gets right**                                                         | **Why not**                                                                                                                                                                                                                          |
|-------------------------------|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A.** Tune the merge (Roger) | Column tracking would clear 1,229 of 1,594 conflicts, lost holds among them    | The other 365 include every quota posting and every stock figure. Added resolvers could rescue those, but ships would still have no safe quota limit offline, lot numbers would still repeat, and images would still block the line. |
| **B.** One database (Samuel)  | One copy, no conflicts. Most drops are short: the median is an hour and a half | The small store covers short drops. The five outages past 24 hours add up to 13 ship-days, about \$1.4 million at \$110,000 a day if the ships had to stop. At 9 of 11 developer-weeks it leaves two for quota, holds and the rest.  |
| **C.** Better link (Igor)     | Aleutian Crest was out 8% of the time, not 21% to 27%                          | It is money we do not have. She still had a 19-hour gap. A faster link carries the same overwriting faster. Once images are off it, VSAT is enough, and the trial terminal can go back in June.                                      |

#### 5. What each of you gets

| **No.**                                     | **You asked for**                                                        | **You get**                                                                                                                                                                                                                        | **Met?**    |
|---------------------------------------------|--------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **Igor Marshall, Fleet Operations**         |                                                                          |                                                                                                                                                                                                                                    |             |
| BR-01                                       | Ships and plants record everything with no link, for as long as it lasts | Yes, with no time limit. Two things need a phone call: a tramper release, and more quota once a ship has used her own                                                                                                              | **Yes**     |
| BR-08                                       | Nobody touches a ship at sea                                             | All work alongside, power on, tech aboard, one new build per ship                                                                                                                                                                  | **Yes**     |
| BR-12                                       | Tramper loads start within 4 hours                                       | With a link the release is on screen. Without one the ship phones the duty desk. If hold lists match it is one number to read back. If neither link nor phone works, the load waits, at \$2,600 an hour                            | **Yes**     |
| BR-14                                       | Crew and maintenance lists ashore the same day                           | Same day when there is a link                                                                                                                                                                                                      | **Yes**     |
| **Tyrone Padilla, Quota and Compliance**    |                                                                          |                                                                                                                                                                                                                                    |             |
| BR-02                                       | Never over. Live company balance on the bridge. Over-limit hauls refused | A balance you can trust ashore. An allowance that is always right on board. A stop before the set, not after the haul. Hauls are never refused, because refused hauls go on paper. One freak Chinook haul could still take us over | **Changed** |
| **Glenda Salazar, Quality and Food Safety** |                                                                          |                                                                                                                                                                                                                                    |             |
| BR-03                                       | Holds in force in 15 minutes. No held lot leaves                         | Within 15 minutes when the site has a link, which for VSAT ships is 75% to 82% of the time. If a site has not confirmed in 10 minutes, the duty desk phones. No release number, no load, checked again before signing              | **Changed** |
| BR-04                                       | Full trace in 4 hours, including product aboard                          | From 20 May. Lots aboard a ship with no link are read out by phone from her own screen. Sites not yet changed are covered by their last merge                                                                                      | **Yes**     |
| BR-06                                       | Specs and labels set in Seattle only                                     | Read only at each site once it changes over                                                                                                                                                                                        | **Yes**     |
| BR-07                                       | Every freezer reading for two years                                      | Every reading, in files, kept on board until Seattle confirms the count. Roger must check that today's readings all arrive: Central grows more slowly than it should                                                               | **Yes**     |
| BR-11                                       | Lot code never changes                                                   | It does not. Northern Tern and Kodiak go on sharing 07, so a recall on an 07 code needs the product and pack date too                                                                                                              | **Yes**     |
| **Gregory Mason, Controller**               |                                                                          |                                                                                                                                                                                                                                    |             |
| BR-05                                       | Stock at midnight Seattle time, by noon on day two, never changed        | From the May close. Each site writes its own sheet at midnight Seattle time. A ship with no link phones hers in. Anything later posts to the next month. For March and April, ships phone in under the old system                  | **Yes**     |
| BR-13                                       | No changes in a close freeze                                             | None planned, on any site or on Central                                                                                                                                                                                            | **Yes**     |
| **Tamika Moretti, Information Systems**     |                                                                          |                                                                                                                                                                                                                                    |             |
| BR-09                                       | SQL Server stays, no new money                                           | Yes. A few portable drives, from normal supplies                                                                                                                                                                                   | **Yes**     |
| BR-10                                       | All sites by 10 June                                                     | Eight of ten by 26 May. Bristol Sentinel 12 August, Naknek 13 August                                                                                                                                                               | **Late**    |

#### 6. Getting there

**The build.** Scope is fixed on Friday. Everything that has to be installed on a ship goes in, because there is only one build before the B season: sending and receiving, new keys, quota, holds, files for readings, and proper times. So does the code that lets Central hear old and new sites together. Month-end stock and trace run only in Seattle, so they can follow. If it runs late, the Central halves of the readings and quota pieces can move past 13 April. Nothing that goes on a ship can.

| **In the April build**                               | **Developer-weeks** | **After it, Seattle only**                | **Developer-weeks** |
|------------------------------------------------------|---------------------|-------------------------------------------|---------------------|
| Our own sending and receiving, in place of the merge | 3.5                 | Month-end stock as of a date, live 18 May | 2.5                 |
| New internal keys, old lots and hauls mapped         | 1.5                 | Trace across all sites, live 20 May       | 2.0                 |
| Quota rework                                         | 1.5                 |                                           |                     |
| Hold and release rework                              | 1.5                 |                                           |                     |
| Central taking old and new sites together            | 1.5                 |                                           |                     |
| Readings and images off the satellite link           | 1.0                 |                                           |                     |
| Proper times on every event                          | 0.5                 |                                           |                     |
| **Total. Samuel has 11.0**                           | **11.0**            | **Total**                                 | **4.5**             |

(picture: Chart of changeover dates by site: Bellingham 19 April, Kodiak 6 May, Northern Tern 8 May, Dutch Harbor 10 May, Aleutian Crest 11 May, Unimak Dawn 13 May, Pacific Halcyon 19 May, Arctic Meridian 24 May, Bristol Sentinel 10 August, Naknek 12 August)

Figure 2. Changeover dates. Ships take 48 hours alongside, plants 24.

**The pilot** is Bellingham. It is the only site that can give 10 production days after the build is ready. It never loses its link, so we will pull the cable for 48 hours and replay Pacific Halcyon's March outage on a bench. Northern Tern is the first ship, because she fishes whiting and has no LotLine quota to lose.

**Bristol Sentinel** has no 48 hours alongside before the season. Her May call is 36 hours, and 66 of her 72 hours in June are inside the freeze. Until August she fishes pollock on the old software with the same allowance, kept on a card and confirmed from Seattle each day. Central counts her hauls directly, so none can be lost. Her holds and releases go by phone.

**Naknek** could be done only on 26 or 27 May. Raymond is on leave and Jack cannot reach it after Arctic Meridian. Arctic Meridian comes first because she fishes pollock. Naknek holds no quota, and stays on the merge for the salmon season.

**The main risk** is 16 to 31 May, when Jack is the only tech. Pacific Halcyon, Aleutian Crest, Unimak Dawn and Arctic Meridian have no other 48-hour call before October. A ship that misses her date works like Bristol Sentinel. Northern Tern's date matters for another reason: her database reaches the 10 GB limit of its free edition about 5 July, at sea.

##### By hand, from this week

- Quota from haul totals every morning, with a phone call to any ship out of contact.

- Quality's hold register checked against LotLine every morning, and lost holds put back.

- A call to the duty desk before every tramper load and again before signing.

- At month-end, any ship with no link phones in her stock before noon on the second business day.

- Before a ship or plant server is switched off for more than a few days, a count that everything on it has reached Central. The merge drops any site that is silent for 14 days. Northern Tern, Arctic Meridian and Aleutian Crest all go dark for longer this spring.

#### 7. Decisions needed on Thursday

| **No.** | **Decision**                                                                                   | **Who**        | **My recommendation**                                                                                    |
|---------|------------------------------------------------------------------------------------------------|----------------|----------------------------------------------------------------------------------------------------------|
| 1       | Adopt one owner per row and drop options A, B and C                                            | Tamika         | Yes                                                                                                      |
| 2       | Fix the April build at the 11 developer-weeks above                                            | Tamika, Igor   | Yes. Samuel needs it by Friday 20 March                                                                  |
| 3       | Ships fish to their own allowance, and LotLine never refuses a haul                            | Tyrone, Igor   | Yes. Start at 2,000 t and 60 Chinook, with 500 t and 40 fish in reserve. Tyrone can change these any day |
| 4       | Who may issue allowance by phone at night                                                      | Tyrone, Glenda | The Quality duty desk, up to a limit Tyrone sets each day. It is the only desk staffed round the clock   |
| 5       | No matching hold list, no load, even if demurrage runs                                         | Glenda, Igor   | Yes. Start by phone now, before the new build                                                            |
| 6       | Bristol Sentinel in August, or hold her at Dutch Harbor to the end of 5 June                   | Igor           | August. Holding her 42 hours would meet BR-10, at up to \$192,500 if she would have been fishing         |
| 7       | Naknek after the salmon season                                                                 | Tamika         | Yes, 12 August. Plant keeps the server powered until 27 August                                           |
| 8       | A phoned-in month-end figure is good enough to close on, and late entries go to the next month | Gregory        | Yes. Start with the March close                                                                          |
| 9       | How long to keep grading images. No rule exists                                                | Glenda         | 90 days on the ship. Images of held lots go to Seattle for two years                                     |

The workbook has the table list, the quota and satellite working, the April build, the dated plan, and what to do by hand until each site changes.

## LotLine\_data\_workbook.xlsx

[Open the file](output/LotLine_data_workbook.xlsx) · Excel workbook, 206 KB

**Sheet: Read me**

| LotLine data plan: working file |   |   |   |
|---|---|---|---|
| For Roger Powell, Samuel Jensen and Jack Diaz. 18 March 2026. Goes with the strategy paper. |   |   |   |
| Sheet | What it holds | Mainly for | Data behind it |
| 1 Tables | All 60 LotLine tables: who owns each, what happens to it, how it travels | Samuel, Roger | 02 |
| 2 New tables | 20 tables to add, with main columns and rule. Number format for new keys | Samuel | 02, 06, 07 |
| 3 Quota | True quota balance at the end of 14 March. How 2025 went over. Days of fishing left | Roger, Tyrone | 05, 06, 09 |
| 4 Allowances | Allowance per ship for B season, tested against this winter's outages. Rules, and how Bristol Sentinel works until August | Samuel, Tyrone | 04, 05, 09 |
| 5 Satellite | What the link carries, what LotLine asks of it now and after, how long a ship takes to catch up | Roger | 02, 04 |
| 6 April build | What goes in, what waits, what slips first, and the tests each piece must pass | Samuel | 12 |
| 7 Changeover plan | Dates, windows, tech and fallback for every site. All 26 port calls tested | Jack, Igor | 03 |
| 8 Tech calendar | Where Jack Diaz and Raymond Cook are each day | Jack | 03 |
| 9 Steps and interim | Changeover steps by hour. What to do by hand until each site is changed | Jack, Roger | 03, 11 |
| 10 Repeated lot numbers | 41 LotIDs and 301 lot codes that stand for two lots each | Samuel, Glenda | 07 |
| 11 Conflicts | Merge conflicts by table and cause. 37 lost holds. 11 held lots transferred. 20 lost allergen revisions | Roger, Glenda | 06, 08, 10 |
| 12 Open checks | Things in the exports that do not add up, or that I had to assume | Roger | all |
| D1 Lost postings, D2 Hauls, D3 Outages | Data the formulas read |   | 04, 05, 06 |
| How to read it |   |   |   |
| Cream cells are inputs you can change. Blue cells are the results to quote. Other numbers are formulas or come straight from the exports. |   |   |   |
| Times in the LotLine exports are server clock with no offset. I read Alaska sites as Alaska time, and Northern Tern, Bellingham and Seattle as Pacific, and converted to UTC. |   |   |   |
| An outage here means no LotLine data passed. 47 times the modem showed carrier for two to six minutes and nothing passed. Those minutes count as outage, so some outages are longer than the modem log shows. |   |   |   |
| Sizes on the link use the bytes per row Roger measured on merge traffic. Our own sending should use less, so the "after" figures are on the safe side. |   |   |   |
| Design level. Samuel writes the procedures. |   |   |   |

**Sheet: 1 Tables**

| Every LotLine table and what happens to it |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One owner for each row. Only the owner's site writes it. Everyone else has a read-only copy or none. |   |   |   |   |   |   |   |   |   |   |   |   |
| Schema | Table | Class | Owner after changeover | Travels | What happens | When | Who gets a copy | Queue | Rows a day, one ship fishing | MB a day on the link now | Sent over ship link after? (1 = yes) | MB a day after |
| fish | Haul | Site-owned | Ship that made the haul | Up | Kept. New internal key, UTC time, offset and recorded-at. A haul is always accepted, never refused. Feeds the quota ledger at Central. | April build | Central | 1 | 4.6 | 0.0097 | 1 | 0.0097 |
| fish | HaulSpecies | Site-owned | Ship that made the haul | Up | Kept. Carries the new haul key. | April build | Central | 2 | 41 | 0.0172 | 1 | 0.0172 |
| fish | HaulSampleLength | Site-owned | Ship that made the haul | Up | Kept. Carries the new haul key. | April build | Central | 3 | 900 | 0.162 | 1 | 0.162 |
| fish | QuotaBalance | Replaced by entries | Nobody. Central calculates it | None | Stops being a row anyone updates. Replaced by QuotaLedger (one entry per haul) and QuotaGrant (each ship's allowance). Old row stays for Bristol Sentinel's screens only, and is ignored by Central, until August. | April build | None | - | 4.6 | 0.0028 | 0 | 0 |
| fish | QuotaAccount | Seattle-owned | Quota and Compliance | Down | Kept. Allocations and co-op transfers are entered in Seattle only and post to QuotaLedger. | April build | Ships, read only | 1 | 0.1 | 0.0001 | 1 | 0.0001 |
| fish | PlanningLimit | Seattle-owned | Quota and Compliance | Down | Kept as advice. The bridge is warned at the limit. The limit no longer blocks a haul from being recorded (INC-2026-006). | April build | Ships, read only | 1 | 0.5 | 0.0002 | 1 | 0.0002 |
| fish | GearSet | Site-owned | Ship that made the haul | Up | Kept. Carries the new haul key. | April build | Central | 3 | 4.6 | 0.0041 | 1 | 0.0041 |
| fish | GearItem | Seattle-owned | Fleet Operations, ashore | Down | Kept. | April build | Ships, read only | 3 | 0.2 | 0.0001 | 1 | 0.0001 |
| fish | FishTicketExport | Site-owned | Site that landed or produced the fish | Up | Kept. Sent up only. No longer copied to other sites. | April build | Central | 2 | 6 | 0.0228 | 1 | 0.0228 |
| lot | LotMaster | Split by owner | Packing site: code, product, pack time, cases, net kg, pallets, grade as packed. Seattle: market, customer, sales grade. Quality: hold | Up / down | Split. The site keeps LotMaster with production facts only. Market, customer and sales grade move to LotCommercial. Hold status and reason move to HoldEvent. Location moves to InventoryMovement. Lot code printed on the case is untouched. | April build | Central. Seattle's part goes down to the site holding the lot | 2 | 58 | 0.0841 | 1 | 0.0841 |
| lot | LotInput | Site-owned | Site that used the input | Up | Kept. Both ends refer to lots and hauls by the new key, so two lots with one code stay apart. | April build | Central | 2 | 96 | 0.0307 | 1 | 0.0307 |
| lot | LotNote | Site-owned | Whoever wrote the note | Up / down | Kept, add only. A note is never edited. A second note corrects it. | April build | Central, and the site holding the lot | 3 | 5 | 0.0045 | 1 | 0.0045 |
| lot | PalletTag | Site-owned | Site that packed the pallet | Up | Kept. Carries the new lot key. | April build | Central | 3 | 410 | 0.1066 | 1 | 0.1066 |
| lot | CaseScan | Site-owned | Site that packed the case | Up | Kept. Carries the new lot key. | April build | Central | 3 | 7900 | 1.659 | 1 | 1.659 |
| lot | InventoryOnHand | Replaced by entries | Nobody. Each site calculates its own | None | Stops being a running count sent between sites. Replaced by InventoryMovement: one entry per lot packed, moved, used, shipped or adjusted. Each site and Central add up the same entries. | April build | None | - | 140 | 0.0672 | 0 | 0 |
| lot | InventoryCount | Site-owned | Site that counted | Up | Kept. A difference posts an adjustment entry to InventoryMovement with the count number on it. | April build | Central | 2 | 3 | 0.0011 | 1 | 0.0011 |
| lot | StowPlan | Site-owned | Ship | Up | Kept. | April build | Central | 3 | 6 | 0.0072 | 1 | 0.0072 |
| lot | LotCodeCounter | Local only | Each site for itself | None | No longer sent anywhere. After any restore it is set from the last case printed on each line before LotLine opens (INC-2025-031). | April build | None | - | 60 | 0.0132 | 0 | 0 |
| ship | TransferHeader | Split by owner | Sender: load, times, seals. Receiver: receipt | Up / down | Split. Sender keeps TransferHeader. Receipt status and received cases move to TransferReceipt, written by the receiver, or by Seattle when the receiver is not on LotLine. | April build | Central and the receiving site | 1 | 0.4 | 0.0008 | 1 | 0.0008 |
| ship | TransferLine | Site-owned | Sending site | Up | Kept. Carries the new lot key. A load cannot close without a TransferRelease number. | April build | Central and the receiving site | 2 | 26 | 0.0109 | 1 | 0.0109 |
| ship | ReeferUnit | Seattle-owned | Seattle logistics | Down | Kept. Stops going to ships. | April build | Plants, read only | 3 | 0.2 | 0.0001 | 0 | 0 |
| ship | HealthCertificate | Seattle-owned | Quality | Down | Kept. Stops going to ships. Certificates that list one of the 301 repeated codes get the lot key added at Central (see 10 Repeated lot numbers). | April build | Plants, read only | 3 | 1.1 | 0.0057 | 0 | 0 |
| ship | Carrier | Seattle-owned | Seattle logistics | Down | Kept. | April build | All sites, read only | 3 | 0 | 0 | 1 | 0 |
| sales | CustomerOrder | Seattle-owned | Sales | Down | Kept. Stops going to ships and to plants not filling the order. | April build | Plant filling the order, read only | 2 | 2 | 0.003 | 0 | 0 |
| sales | CustomerOrderLine | Seattle-owned | Sales | Down | Kept. Stops going to ships. Lot allocation uses the new lot key. | April build | Plant filling the order, read only | 2 | 14 | 0.0087 | 0 | 0 |
| sales | Customer | Seattle-owned | Sales | Down | Kept. Stops going to ships. | April build | Plants, read only | 3 | 0.1 | 0.0001 | 0 | 0 |
| sales | CustomerContact | Central only | Sales | None | Kept at Central. Personal contact data leaves every site. | April build | None | - | 0.1 | 0.0001 | 0 | 0 |
| sales | PriceList | Central only | Sales | None | Kept at Central. No site uses it. | April build | None | - | 3 | 0.0008 | 0 | 0 |
| sales | SalesForecast | Central only | Sales | None | Kept at Central. No site uses it. | April build | None | - | 9 | 0.0027 | 0 | 0 |
| spec | Product | Seattle-owned | Quality | Down | Kept. | April build | All sites, read only | 3 | 0 | 0 | 1 | 0 |
| spec | ProductSpec | Seattle-owned | Quality | Down | Kept, with a revision number and a start time. Sites cannot edit. A site asks for a change through SpecChangeRequest. Each lot records the revision it was packed to. | April build | All sites, read only | 1 | 0.6 | 0.0014 | 1 | 0.0014 |
| spec | LabelRule | Seattle-owned | Quality | Down | Kept, with a revision number and a start time. Sites cannot edit. 20 Seattle allergen revisions were lost to local edits and need checking now (see 11 Conflicts). | April build | All sites, read only | 1 | 0.3 | 0.0009 | 1 | 0.0009 |
| spec | PackBom | Seattle-owned | Quality | Down | Kept. | April build | All sites, read only | 3 | 0.1 | 0.0001 | 1 | 0.0001 |
| spec | MarketCode | Seattle-owned | Quality | Down | Kept. | April build | All sites, read only | 3 | 0 | 0 | 1 | 0 |
| spec | GradeCode | Seattle-owned | Quality | Down | Kept. | April build | All sites, read only | 3 | 0 | 0 | 1 | 0 |
| spec | SpeciesCode | Seattle-owned | Quality | Down | Kept. | April build | All sites, read only | 3 | 0 | 0 | 1 | 0 |
| qa | CcpLimit | Seattle-owned | Quality | Down | Kept, with a revision number and a start time. | April build | All sites, read only | 1 | 0 | 0 | 1 | 0 |
| qa | CcpCheck | Site-owned | Site that did the check | Up | Kept. Two years at Central at least. | April build | Central | 2 | 260 | 0.0988 | 1 | 0.0988 |
| qa | CcpDeviation | Site-owned | Site where it happened | Up | Kept. | April build | Central | 1 | 0.7 | 0.0018 | 1 | 0.0018 |
| qa | FreezerProbeReading | Files, off the link | Site that took the reading | Carried ashore | Leaves the database and the satellite link. Written to hourly files on the site's own disk, every reading. Plants send files by line. Ships hand over a drive at each port call. Deleted at the site only after Central confirms the row count. FreezerHourly goes over the link so Seattle can watch the … | April build | Central | Files | 1451520 | 171.279 | 0 | 0 |
| qa | FlowScaleReading | Files, off the link | Site that took the reading | Carried ashore | Same as FreezerProbeReading. | April build | Central | Files | 620000 | 74.4 | 0 | 0 |
| qa | GradeImage | Files, off the link | Ship | Carried ashore | Same files. How long to keep images is not set anywhere. Default 90 days on the ship (Glenda to decide). | April build | Central, only images tied to a hold or complaint | Files | 2700 | 799.2 | 0 | 0 |
| qa | LabSample | Site-owned | Site that took the sample | Up | Kept. Carries the new lot key. | April build | Central | 2 | 11 | 0.0057 | 1 | 0.0057 |
| qa | LabResult | Seattle-owned | Quality | Down | Kept. | April build | Site that took the sample, read only | 2 | 30 | 0.0138 | 1 | 0.0138 |
| qa | HoldHistory | Retired | None | None | Dropped from the new build. Empty since 2021. HoldEvent does this job. | April build | None | - | 0 | 0 | 0 | 0 |
| qa | SanitationLog | Site-owned | Site | Up | Kept. | April build | Central | 3 | 48 | 0.0202 | 1 | 0.0202 |
| maint | Equipment | Seattle-owned | Maintenance, ashore | Down | Kept. | April build | Each site its own, read only | 3 | 0.2 | 0.0002 | 1 | 0.0002 |
| maint | WorkOrder | Split by owner | Seattle: request and priority. Site: progress and close | Up / down | Split. Work asked for by Seattle moves to WorkRequest. The site keeps WorkOrder with progress. Jobs raised on board belong to the site. | April build | Central and the site concerned | 3 | 7 | 0.0098 | 1 | 0.0098 |
| maint | MeterReading | Site-owned | Site | Up | Kept. | April build | Central | 3 | 96 | 0.0154 | 1 | 0.0154 |
| maint | SparePartStock | Replaced by entries | Nobody. Each site calculates its own | None | Same fault as InventoryOnHand, same cure. Replaced by SpareMovement. | April build | None | - | 8 | 0.0026 | 0 | 0 |
| crew | CrewMember | Seattle-owned | Crew office | Down | Kept. Payroll fields stay at Central. | April build | Only people assigned to the site, name and role only | 3 | 0.4 | 0.0004 | 1 | 0.0004 |
| crew | CrewAssignment | Seattle-owned | Crew office | Down | Kept. | April build | Each site its own, read only | 3 | 3 | 0.001 | 1 | 0.001 |
| crew | CrewTask | Split by owner | Seattle: who and when due. Site: status | Up / down | Split. Assignment and due time move to TaskAssignment. Site keeps status. All 141 conflicts were one side changing each. | April build | Central and the site concerned | 3 | 130 | 0.0546 | 1 | 0.0546 |
| crew | ShiftHours | Site-owned | Site | Up | Kept. | April build | Central | 3 | 262 | 0.0629 | 1 | 0.0629 |
| sys | Site | Seattle-owned | Information Systems | Down | Kept. Gains a site number that is never shared (Kodiak 7, Northern Tern 10). Printed site code 07 stays as it is for both. | April build | All sites, read only | 3 | 0 | 0 | 1 | 0 |
| sys | AppUser | Seattle-owned | Information Systems | Down | Kept. Logins must work with no link, so each site holds its own list. | April build | Each site its own users | 3 | 0.5 | 0.0002 | 1 | 0.0002 |
| sys | AuditTrail | Site-owned | Site where the screen was saved | Up | Kept, add only. Goes last, when nothing else is waiting. | April build | Central | 4 | 5200 | 4.888 | 1 | 4.888 |

… (24 more rows in the original file)

**Sheet: 2 New tables**

| Tables to add |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every event table also gets: OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy. |   |   |   |   |   |   |   |   |   |
| Table | Holds | Written by | Main columns | Travels | Queue | Rows a day, one ship (estimate) | Bytes a row (estimate) | MB a day | Rule |
| sys.SiteBlock | Number blocks each site may use for new keys | Information Systems | SiteNumber, Block, StartedUtc, Reason (install, restore) | Both | 1 | 0 | 0 | 0 | A restore always opens a new block before LotLine opens. Blocks are never reused. |
| sys.SendQueue | Every row waiting to go, in order | Each site | SiteNumber, Block, SendNo, Queue, TableName, RowKey, Payload, QueuedUtc, ConfirmedUtc | Both | - | 0 | 0 | 0 | Filled in the same transaction as the business row. Cleared only when the other end confirms. |
| sys.ReceiveLog | Highest SendNo taken in from each sender, and any gap | Receiver | FromSite, Block, Queue, LastSendNo, ReceivedUtc | Both | 1 | 1440 | 200 | 0.288 | A row already received is skipped. A gap is asked for again. Estimate: one confirmation a minute. |
| fish.QuotaLedger | Every tonne and fish, once | Quota and Compliance, at Central | Account, EntryType (allocation, co-op transfer, haul, correction), HaulKey, Tonnes, Chinook, OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy | None | - | 0 | 0 | 0 | Add only. One haul entry per haul key, so a repeat does nothing. Balance is the sum. |
| fish.QuotaGrant | Allowance given to one ship | Quota and Compliance | GrantNo, Account, SiteNumber, Amount, IssuedUtc, VoiceReadBack, AppliedUtc | Down | 1 | 5 | 300 | 0.0015 | Central never lets caught + unused allowances + reserve pass the allocation. |
| fish.QuotaReturn | Allowance a ship gives back | Ship | ReturnNo, GrantNo, Amount, OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy | Up | 1 | 0.1 | 300 | 0 | Counts only once the ship has confirmed it. Central cannot take back what a ship may already be fishing. |
| lot.LotCommercial | Market, customer and sales grade for a lot | Sales, in Seattle | LotKey, MarketCode, CustomerAlloc, SalesGrade, RevisedUtc | Down | 2 | 58 | 620 | 0.036 | Goes to the site holding the lot. |
| lot.InventoryMovement | One entry per change in stock | Site that has the product | MovementKey, LotKey, Kind, FromPlace, ToPlace, Kg, Cases, SourceDoc, OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy | Up | 2 | 140 | 480 | 0.0672 | Add only. On hand at any moment is the sum up to that moment. |
| lot.MonthEndSheet | The site's own stock at midnight Seattle time, by product | Each site | SiteNumber, MonthEnd, ProductCode, Kg, Cases, LastSendNo | Up | 1 | 0.5 | 300 | 0.0001 | Written by the site itself at 23:00 ship's time (midnight on Northern Tern), link or no link. Can be read over the phone. |
| lot.MonthEndClose | What Finance closed on | Controller, at Central | MonthEnd, SiteNumber, ProductCode, Kg, Cases, Source (data, voice), ClosedUtc | None | - | 0 | 0 | 0 | Never updated. Anything arriving later posts to the open month. |
| qa.HoldEvent | Hold placed, released, rejected, reworked | Quality | HoldNo, EventNo, LotKey, Event, Reason, PlacedBy, OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy | Down | 1 | 0.3 | 600 | 0.0002 | Any site may stop a lot. Only Seattle Quality may release one. |
| qa.HoldReceipt | Proof a site has a hold in force | Each site | HoldNo, EventNo, SiteNumber, AppliedUtc, ByVoice | Up | 1 | 0.3 | 200 | 0.0001 | No receipt in 10 minutes puts the site on the duty desk's call list. |
| ship.TransferRelease | Permission for a load to leave | Quality | ReleaseNo, TransferKey, HoldListNo, ByVoice, GivenUtc, ExpiresUtc | Both | 1 | 0.2 | 300 | 0.0001 | Given only if the ship's hold list number matches Seattle's. Good for 4 hours. Checked again before the receipt is signed. |
| ship.TransferReceipt | What the receiver took in | Receiver, or Seattle if not on LotLine | TransferKey, ReceivedCases, Status, OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy | Both | 2 | 0.4 | 500 | 0.0002 | Separate from the sender's row, so neither overwrites the other. |
| spec.SpecChangeRequest | A site asking for a different target or label | Asking site | RequestNo, Product or LabelRule, Proposed, Reason, Answer | Up | 3 | 0.2 | 900 | 0.0002 | Takes the place of local edits. |
| qa.ReadingFile | List of reading and image files | Each site | FileNo, Kind, FromUtc, ToUtc, RowCount, Checksum, ArrivedCentralUtc | Up | 3 | 72 | 300 | 0.0216 | Site deletes a file only after ArrivedCentralUtc comes back. |
| qa.FreezerHourly | Lowest, highest and average per probe per hour | Each site | ProbeNo, HourUtc, MinC, MaxC, AvgC, Readings | Up | 3 | 2016 | 118 | 0.2379 | For watching only. It does not stand in for the full readings. |
| crew.TaskAssignment | Who a task is for and when due | Seattle | TaskKey, AssignedTo, DueUtc | Down | 3 | 65 | 420 | 0.0273 | The other half of CrewTask. |
| maint.WorkRequest | Maintenance asked for by Seattle | Seattle | RequestKey, EquipmentKey, Priority, DueUtc | Down | 3 | 2 | 700 | 0.0014 | The other half of WorkOrder. |
| maint.SpareMovement | One entry per spare used or received | Site | SpareKey, Qty, Kind, OccurredUtc, OffsetMinutes, RecordedUtc, EnteredBy | Up | 3 | 8 | 320 | 0.0026 | On hand is the sum. |
| Total |   |   |   |   |   |   |   | 0.6843 |   |
| How new lot and haul keys are built |   |   |   |   |   |   |   |   |   |
| Part | Digits | Example | Rule |   |   |   |   |   |   |
| Site number | 1 to 2 | 02 | From sys.Site. Never shared. Kodiak 7, Northern Tern 10, although both print 07 on the case. |   |   |   |   |   |   |
| Block | 3 | 010 | 000 = rows that existed before changeover. 001 = the 41 Unimak Dawn lots that only Central has. 010 and up = new rows. Every restore opens the next block. The block in use is also written on a card on the server and on the second machine that now holds the backup copy, so it survives the server. |   |   |   |   |   |   |
| Sequence | 9 | 000000001 | Counts up inside the block. Gaps do no harm and show up missing rows. |   |   |   |   |   |   |
| Whole key | bigint | 02 010 000000001 | One whole number, stored as bigint. Internal only. Not printed on a case, a certificate or an invoice. |   |   |   |   |   |   |
| Old rows get their key by rule, not by lookup: site number + block 000 + old LotID. Ship and Central work it out separately and get the same answer. Checked on all 7,354 lots in export 07: no two share LotID and lot code together, so every lot gets one key. |   |   |   |   |   |   |   |   |   |
| Child rows that carry only the old LotID need care in one place: the 41 LotIDs on sheet 10. Use pack date to choose. Lots packed up to 12:31 on 19 August are the first holder, from 19:30 on 19 August the second. |   |   |   |   |   |   |   |   |   |
| When a scanned code matches two lots, LotLine shows both, with ship or plant, product and pack time, and asks. Until somebody answers, a hold goes on both. |   |   |   |   |   |   |   |   |   |
| A GUID would also be unique. I chose a number because it can be read over a voice handset, it shows gaps, and it keeps new rows at the end of the index. |   |   |   |   |   |   |   |   |   |

**Sheet: 3 Quota**

| What is really left |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The number in LotLine is too high. Add up the hauls and take them from the allocation. |   |   |   |   |   |   |
| A season 2026, hauls on deck by midnight ship's time, 14 March |   |   |   |   |   |   |
|   | Pollock, t | Chinook, fish | How |   |   |   |
| Company allocation | 97650 | 2940 | Export 09 |   |   |   |
| All hauls in the six ships' databases | 88720.4 | 2222 | D2 Hauls |   |   |   |
| True balance | 8929.6 | 718 | Allocation minus hauls |   |   |   |
| Balance shown by Central | 10536.8 | 730 | Export 09, read 08:00 UTC 15 March |   |   |   |
| Central shows too much by | 1607.2 | 12 |   |   |   |   |
| Postings the merge dropped | 1607.2 | 12 | D1 Lost postings |   |   |   |
| Number of dropped postings | 23 | 4 |   |   |   |   |
| Left unexplained | 0 | 0 | Should be zero |   |   |   |
| How long it lasts at recent catch rates |   |   |   |   |   |   |
| Average over the last | Pollock t a day | Days of pollock left | Pollock gone about (ship's time) | Chinook a day | Days of Chinook left | Days left if you believed Central |
| 7 | 1787.2 | 4.9964 | 2026-03-19 23:54 | 50.2857 | 14.2784 | 5.8957 |
| 14 | 1640.17 | 5.4443 | 2026-03-20 10:39 | 48.4286 | 14.826 | 6.4242 |
| 28 | 1631.17 | 5.4743 | 2026-03-20 11:23 | 39.9286 | 17.9821 | 6.4597 |
| All six ships were still fishing on 14 March. At these rates the pollock runs out on 19 or 20 March. Any haul since 14 March, and any posting dropped since, has to be added before this is used. |   |   |   |   |   |   |
| By ship, 20 January to 14 March |   |   |   |   |   |   |
| Ship | Hauls | Pollock, t | Chinook | Biggest haul, t | Most Chinook in a haul | Postings dropped, pollock t |
| Arctic Meridian | 243 | 15400.2 | 454 | 128 | 21 | 244 |
| Unimak Dawn | 237 | 14665.1 | 370 | 128 | 27 | 292.1 |
| Pacific Halcyon | 243 | 15145.3 | 342 | 128 | 13 | 470.6 |
| Bristol Sentinel | 238 | 14527.6 | 312 | 128 | 13 | 337.8 |
| Aleutian Crest | 238 | 14779.2 | 436 | 128 | 21 | 43.8 |
| Northern Tern | 224 | 14203 | 308 | 128 | 15 | 218.9 |
| All | 1423 | 88720.4 | 2222 | 128 | 27 | 1607.2 |
| 22 hauls weigh exactly 128.0 t, which looks like the most the gear or tanks will take. Igor to confirm, because the allowance rule leans on it. |   |   |   |   |   |   |
| B season 2025: where the 702 tonnes went |   |   |   |   |   |   |
|   | Tonnes | How |   |   |   |   |
| Shown by Central at the close | 312.5 | Export 09 |   |   |   |   |
| Actual, from landed and reported catch | -702 | Export 09 |   |   |   |   |
| Gap | 1014.5 |   |   |   |   |   |
| Postings the merge dropped, 2 August to 23 October | 1014.5 | 17 postings, D1 Lost postings |   |   |   |   |
| Left unexplained | 0 | Should be zero |   |   |   |   |
| INC-2025-044 put this down to late data. Late hauls did arrive and did post. The loss came when two sites changed the one QuotaBalance row in the same merge cycle: the resolver kept one and dropped the other. Running merge every 5 minutes since 1 December has not stopped it: 23 pollock and 4 … |   |   |   |   |   |   |
| Until the new build: how to get the number by hand |   |   |   |   |   |   |
| 1. At Central, add up fish.Haul for the season and take it from fish.QuotaAccount. Do not read QuotaBalance.Remaining. |   |   |   |   |   |   |
| 2. For any ship that is out of contact, phone the bridge for hauls since her last one at Central. Add them. |   |   |   |   |   |   |
| 3. Keep back 128 t for every ship still setting gear. |   |   |   |   |   |   |
| 4. Repeat every morning, and every few hours near the end. |   |   |   |   |   |   |

**Sheet: 4 Allowances**

| Allowance per ship, B season 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each ship fishes against tonnage Seattle has already set aside for her. Change the cream cells to try other values. |   |   |   |   |   |   |
| Setting the size |   |   |   |   |   |   |
|   | Pollock, t | Chinook, fish | How |   |   |   |
| Company allocation, B season | 119350 | 640 | Export 09 |   |   |   |
| Kept back by Seattle for corrections and surprises | 500 | 40 | Tyrone sets |   |   |   |
| Largest haul on record | 128 | 27 | A season 2026 |   |   |   |
| Best catch by one ship in any 103 hours | 1831.6 | 142 | 103 hours is the longest outage (Pacific Halcyon, 27 Feb to 3 Mar) |   |   |   |
| Needed to cover that with one more haul | 1959.6 | 169 |   |   |   |   |
| Allowance per ship | 2000 | 60 | Pollock rounds that up. Chinook cannot: see note |   |   |   |
| Ships on pollock from 10 June | 5 | 5 | Export 09. Northern Tern joins 12 September |   |   |   |
| Set aside for the five ships | 10000 | 300 |   |   |   |   |
| Share of the allocation | 0.0838 | 0.4688 |   |   |   |   |
| Left in Seattle to top up from | 108850 | 300 | Always zero or more |   |   |   |
| Chinook: covering the worst 103 hours for five ships would take more fish than the whole allocation. 60 a ship covers every outage this winter (tested below) and a phone call to Seattle tops it up. Chinook is the tighter of the two limits: this A season took one fish per 40 t of pollock, and the B … |   |   |   |   |   |   |
| Test against this winter: worst outages, with the allowance full when the link went |   |   |   |   |   |   |
| Ship and outage start (UTC) | Hours | Hauls | Pollock caught, t | Chinook caught | Enough pollock? | Enough Chinook? |
| Pacific Halcyon, 27 Feb 14:10 | 102.926 | 24 | 1481.2 | 19 | Yes | Yes |
| Bristol Sentinel, 10 Feb 09:40 | 71.4 | 16 | 930.4 | 0 | Yes | Yes |
| Unimak Dawn, 31 Jan 03:10 | 57.1969 | 13 | 750.6 | 4 | Yes | Yes |
| Northern Tern, 20 Feb 02:30 | 44.1 | 10 | 616.6 | 0 | Yes | Yes |
| Arctic Meridian, 10 Mar 05:20 | 36.9 | 7 | 329.2 | 20 | Yes | Yes |
| Aleutian Crest, 6 Feb 11:05 | 19.2 | 4 | 329.5 | 2 | Yes | Yes |
| Arctic Meridian, 27 Jan 18:29 | 12.5 | 2 | 166.5 | 3 | Yes | Yes |
| Arctic Meridian, 4 Feb 21:47 | 12.5 | 2 | 173.6 | 0 | Yes | Yes |
| Unimak Dawn, 9 Feb 01:29 | 3.625 | 1 | 67 | 22 | Yes | Yes |
| Aleutian Crest, 3 Mar 02:56 | 1.9594 | 1 | 53.2 | 15 | Yes | Yes |
| Pacific Halcyon, 24 Feb 01:09 | 12.5 | 4 | 333.7 | 11 | Yes | Yes |
| Bristol Sentinel, 26 Feb 06:28 | 9.5028 | 2 | 136.5 | 10 | Yes | Yes |
| "Enough" means that before her last set in the outage the ship still had room for the largest haul on record. All 656 outages were run this way. None would have stopped a ship at 2,000 t and 60 fish. The tightest needed 1,551 t and 46 fish. |   |   |   |   |   |   |
| The rules |   |   |   |   |   |   |
| 1. Caught + unused allowances + reserve never passes the allocation. Central checks this before it issues a grant. |   |   |   |   |   |   |
| 2. A ship works against her own allowance. It is always right on board, link or no link. The company balance shows beside it with the time it was last true. |   |   |   |   |   |   |
| 3. Before a set, the bridge screen checks there is room for one more largest haul (128 t, 27 Chinook). No room: the screen says stop, and gives the number to phone. |   |   |   |   |   |   |
| 4. A haul on deck is always recorded, whatever the balance. LotLine never refuses fish that is already caught. |   |   |   |   |   |   |
| 5. With a link, Central tops each ship back up as her hauls arrive. Without one, the bridge phones the duty desk, the desk issues a numbered grant, and the bridge keys in the number after reading it back. |   |   |   |   |   |   |
| 6. Central can take allowance back only after the ship confirms it. A ship it cannot hear keeps what she has. |   |   |   |   |   |   |
| 7. Near the end, allowance = (balance - reserve) / ships still fishing, if that is less than the standard. Ships without room for a haul hand theirs back so one ship with a link finishes the season. |   |   |   |   |   |   |
| 8. Each haul posts once, by haul key. Sending it twice changes nothing. A corrected weight is a new entry. |   |   |   |   |   |   |
| What can still go wrong |   |   |   |   |   |   |
| Pollock: if no haul can pass 128 t, the allocation cannot be passed while the rules are kept. Chinook: nothing physical caps a haul. One haul of more than the 27 kept for it plus the 40 in reserve would still take us over. No database can undo a fish on deck. |   |   |   |   |   |   |
| Bristol Sentinel, 10 June until her August changeover |   |   |   |   |   |   |
| Her software still posts to the old QuotaBalance row. Central ignores that row and charges her hauls (which arrive by merge) to her allowance in the new ledger. No posting can be lost. |   |   |   |   |   |   |
| Her allowance is the same 2,000 t and 60 fish. Seattle tells the bridge what is left once a day, by message or by phone. The mate keeps a tally on a printed card and follows the same stop rule. |   |   |   |   |   |   |
| Her PlanningLimit is set high enough that the old pre-check never refuses a haul. The card does the limiting. |   |   |   |   |   |   |
| Samuel: prove both on the bench before 27 May, with the old build and a disconnected link. |   |   |   |   |   |   |

**Sheet: 5 Satellite**

| What the satellite link carries |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Export 04, 18 January to 15 March. Speeds are what LotLine's own traffic got. |   |   |   |   |   |   |
| 1. The link |   |   |   |   |   |   |
|   | Arctic Meridian | Unimak Dawn | Pacific Halcyon | Bristol Sentinel | Aleutian Crest | Northern Tern |
| Terminal | VSAT Ku | VSAT Ku | VSAT Ku | VSAT Ku | LEO, on loan to June | VSAT Ku |
| Hours logged | 1351.5 | 1351.8 | 1351.8 | 1351.4 | 1351.7 | 1351.7 |
| Hours with modem carrier | 1029.8 | 1062.6 | 987 | 1005.1 | 1247.4 | 1073.8 |
| Hours with no data passing | 322.176 | 289.627 | 365.315 | 346.652 | 104.306 | 278.196 |
| Share of time with no data | 0.2384 | 0.2143 | 0.2702 | 0.2565 | 0.0772 | 0.2058 |
| Number of outages | 115 | 110 | 110 | 125 | 82 | 114 |
| Median outage, hours | 1.73 | 1.32 | 1.87 | 1.62 | 0.9 | 1.58 |
| Longest outage, hours | 36.9 | 57.2 | 102.9 | 71.4 | 19.2 | 44.1 |
| Outages over 4 hours | 27 | 22 | 23 | 21 | 1 | 21 |
| LotLine MB sent in the period | 68326.5 | 68267.7 | 66488.6 | 69599.6 | 905755 | 72004.9 |
| MB a day the link carried, outages included | 1213.35 | 1212.03 | 1180.45 | 1236.04 | 16082.1 | 1278.48 |
| kbps while up | 147.443 | 142.769 | 149.698 | 153.881 | 1613.59 | 149.014 |
| Slowest session that passed data, kbps | 83.9 | 87 | 97.9 | 89.5 | 853.6 | 85.3 |
| The ships always had data waiting, so row 15 is close to the most the link can carry. The median outage is short, as Samuel says, but five outages ran past 24 hours and five of the six ships had one. |   |   |   |   |   |   |
| 2. What LotLine asks of it, MB a day, ship with a grading camera |   |   |   |   |   |   |
|   | Now | After | Share now |   |   |   |
| Grading camera images | 799.2 | 0 | 0.7473 |   |   |   |
| Freezer probe readings | 171.279 | 0 | 0.1602 |   |   |   |
| Flow scale readings | 74.4 | 0 | 0.0696 |   |   |   |
| Screen, print and report caches | 17.204 | 0 | 0.0161 |   |   |   |
| Audit trail | 4.888 | 4.888 | 0.0046 |   |   |   |
| The business: hauls, lots, stock, checks, transfers and the rest | 2.515 | 2.4082 | 0.0024 |   |   |   |
| New tables (sheet 2) | 0 | 0.6843 |   |   |   |   |
| Total | 1069.49 | 7.9805 | 1 |   |   |   |
| Today holds, hauls and lots stand in line with camera stills. Three quarters of the traffic is images. |   |   |   |   |   |   |
| 3. Catching up after the longest outage (Pacific Halcyon, 103 hours) |   |   |   |   |   |   |
|   | Now | After, all queues | After, queues 1 to 3 |   |   |   |
| Outage, hours | 102.9 | 102.9 | 102.9 |   |   |   |
| New data a day, MB | 1069.49 | 7.9805 | 3.0925 |   |   |   |
| Waiting when the link returns, MB | 4585.42 | 34.2163 | 13.259 |   |   |   |
| Link speed used, kbps | 149.698 | 97.9 | 97.9 |   |   |   |
| What the link carries in a day, MB | 1180.45 | 1057.32 | 1057.32 |   |   |   |
| Time to clear | 41.3253 | 46.9547 | 18.1108 |   |   |   |
| Now: the link carries only a little more than the ship produces, so a backlog clears at that small difference. "Now" uses the long-run average with ordinary outages. "After" uses the slowest session she had, so it is the slow case. Queue 1 (holds, quota, hauls) goes first and takes seconds. |   |   |   |   |   |   |
| 4. Files on the ship |   |   |   |   |   |   |
|   | MB a day | MB for 60 days | MB for 2 years |   |   |   |
| Freezer and scale readings | 99.0099 | 5940.6 | 72277.2 |   |   |   |
| Grading camera images | 785.7 | 47142 |   |   |   |   |
| Both | 884.71 | 53082.6 |   |   |   |   |
| Every ship has more than 400 GB free. The longest stretch between calls on the schedule is 57 days (Northern Tern, 13 July to 8 September), so under 55 GB waits for a port call. Sizes are as stored in LotLine today; files will be smaller. |   |   |   |   |   |   |
| 5. SQL Server Express: 10 GB limit |   |   |   |   |   |   |
|   | Used MB, 14 March | Growth MB a fishing day | Fishing days left | Full about |   |   |
| Northern Tern | 8612 | 22 | 74 | 2026-07-05 |   |   |
| Bristol Sentinel | 5480 | 24 | 198.333 | After her August changeover |   |   |
| Northern Tern: 22 fishing days from 15 March to 5 April and the other 52 from 15 May bring her to 5 July, at sea, a week before her next call. Her 8 May changeover takes about 2 GB of readings out of the database and must not slip. If it does, clear ReportCache and ScreenState on 10 May and shorten … |   |   |   |   |   |   |
| Express has no SQL Server Agent. Sending, receiving, file writing and roll-off must run from Windows Task Scheduler on Bristol Sentinel and Northern Tern. The same method everywhere is simplest. Nothing in the build may need more than SQL Server 2016 SP3. |   |   |   |   |   |   |

**Sheet: 6 April build**

| What goes in the April build |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Scope fixed Friday 20 March. Built Monday 23 March to Friday 10 April. Ready to install at the end of Monday 13 April. |   |   |   |   |   |   |   |   |
| Piece | Site weeks | Central weeks | In April build? (1 = yes) | Site counted | Central counted | Developer-weeks in build | Why | It passes when |
| Our own sending and receiving, in place of merge | 2 | 1.5 | 1 | 2 | 1.5 | 3.5 | Everything else rides on it. Has to be on the site. | A bench ship replays Pacific Halcyon 27 Feb to 3 Mar, 103 hours dark. Every row arrives once. Pulling the cable mid-send loses and repeats nothing. |
| New internal keys for lots and hauls, old rows mapped | 1 | 0.5 | 1 | 1 | 0.5 | 1.5 | LotID and lot code both repeat. Trace, holds and stock need one key per lot. | 7,354 lots give 7,354 keys. 41 + 41 Unimak Dawn lots come out separate. A restore from an old backup opens a new block and prints no used code. |
| Quota rework | 1 | 0.5 | 1 | 1 | 0.5 | 1.5 | B season opens 10 June. 2,621.7 t of postings lost in two seasons. | Two ships post at the same second: both count. A haul with no allowance is still recorded. The sum of grants never passes the allocation. |
| Hold and release rework | 1 | 0.5 | 1 | 1 | 0.5 | 1.5 | 37 of 173 holds were wiped by the merge. | A hold survives a location change on the same lot. No release number, no load. A voice hold works with the link out. |
| Sensor data and images off the satellite link | 0.5 | 0.5 | 1 | 0.5 | 0.5 | 1 | Frees the link, and keeps Northern Tern under 10 GB. | One day of files has the same row count as the table. Nothing is deleted before Central confirms. |
| Offset and recorded-at columns on every event table | 0.5 | 0 | 1 | 0.5 | 0 | 0.5 | Month-end and quota cut-offs need real times. Site code, so now or next winter. | Northern Tern at 23:59 and Dutch Harbor at 22:59 land in the same minute UTC. |
| Central taking old merge sites and new sites together | 0 | 1.5 | 1 | 0 | 1.5 | 1.5 | Sites change over from April to August. Central has to hear both. | Bellingham new, nine sites old, for 14 days, with counts matching each morning. |
| Month-end inventory as of a date | 0 | 2.5 | 0 | 0 | 0 | 0 | Central only. Does not need to go to a ship. Released Monday 18 May, first used for the May close. | February re-run gives the restated figure, Pacific Halcyon 120.5 t higher than first reported. |
| Trace across all sites | 0 | 2 | 0 | 0 | 0 | 0 | Central only. Released Wednesday 20 May. | LotID 2121676 gives two lots, two histories. |
| Continuous merge plus a resolver per table (option A) | 0.5 | 2 | 0 | 0 | 0 | 0 | Not built. See the paper. |   |
| Screens over the link with a local store (option B) | 6 | 3 | 0 | 0 | 0 | 0 | Not built. See the paper. |   |
| Total |   |   |   | 6 | 5 | 11 |   |   |
| Available (12 less 1 for testing) |   |   |   |   |   | 11 |   |   |
| Left over |   |   |   |   |   | 0 |   |   |
| It fits with nothing over. If the build runs late |   |   |   |   |   |   |   |   |
| First to move: the Central half of the sensor piece (0.5). Files can wait on the sites' disks until Central is ready to load them. |   |   |   |   |   |   |   |   |
| Second: the Central half of the quota piece (0.5). It is not needed at Bellingham. It must be live by Wednesday 27 May, before the May close freeze. |   |   |   |   |   |   |   |   |
| Both are Central work, so they can be released on any day outside a freeze. That gives one developer-week of room. |   |   |   |   |   |   |   |   |
| Site pieces cannot move. There is one build per ship before the B season, so anything left out stays out until at least the winter. |   |   |   |   |   |   |   |   |
| Nothing new is added after Friday 20 March. |   |   |   |   |   |   |   |   |
| After 13 April, Central work |   |   |   |   |   |   |   |   |
| Work | Weeks |   | Built |   | Released |   | Note |   |
| Month-end inventory as of a date | 2.5 |   | 20 Apr to 15 May |   | 2026-05-18 |   | First live use: May close, figure due noon Tuesday 2 June |   |
| Trace across all sites | 2 |   | 20 Apr to 15 May |   | 2026-05-20 |   | Second recall exercise Wednesday 17 June |   |
| Total | 4.5 |   |   |   |   |   | Four developers are free from 20 April, less pilot and changeover support. Coding carries on in a freeze, releases do not. |   |

**Sheet: 7 Changeover plan**

| Dated changeover plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local time at the site. Ship: 36 hours of work and 12 of watching. Plant: 24 hours, lines stopped. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Site | Window opens | Window closes | Start | Finish | Hours needed | Window hours | Hours spare | Clear of freezes? | Tech | Tech travel | Before it starts | If it goes wrong |
| 1 | Bellingham | 2026-04-19 | 2026-04-20 | 2026-04-19 | 2026-04-20 | 24 | 24 | 0 | Yes | Jack Diaz | Drive Sat 18 Apr. Raymond Cook watches | Central side of the build goes live the same morning. Bench tests on sheet 6 passed. | Put the old copy back by 20:00 Sunday. Try again Sunday 26 April. The 14 days then end on 10 May and nothing else can start before 11 May. Northern Tern would miss her window. |
| 2 | Kodiak | 2026-05-06 | 2026-05-28 | 2026-05-06 12:00 | 2026-05-07 12:00 | 24 | 528 | 492 | Yes | Raymond Cook | Out Tue 5 May | Pilot passed at the Tuesday 5 May review. Plant shut since 25 April. | Any day to 27 May. Raymond is on leave from 16 May, so retry by 15 May. |
| 3 | Northern Tern | 2026-05-08 08:00 | 2026-05-11 10:00 | 2026-05-08 10:00 | 2026-05-10 10:00 | 48 | 74 | 24 | Yes | Jack Diaz | None, Pier 91 | Everything on board confirmed at Central before she leaves Pier 91 on 10 April. Her server is off 28 days, longer than the 14-day merge limit. | Latest start 10:00 Saturday 9 May. First ship. Fishes whiting, so no LotLine quota at risk. Next 48-hour call is 8 September. |
| 4 | Dutch Harbor | 2026-05-06 | 2026-05-28 | 2026-05-10 08:00 | 2026-05-11 08:00 | 24 | 528 | 400 | Yes | Raymond Cook | From Kodiak, Fri 8 and Sat 9 May | Plant shut since 19 April. | Raymond again 4 to 7 June, before the plant opens on 8 June. |
| 5 | Aleutian Crest | 2026-05-07 07:00 | 2026-05-14 16:00 | 2026-05-11 12:00 | 2026-05-13 12:00 | 48 | 177 | 28 | Yes | Jack Diaz | Drive Mon 11 May | Everything confirmed at Central before 20 April. Server off 17 days. Shore power on since 7 May. | Latest start 16:00 Tuesday 12 May. No later call is long enough before October. |
| 6 | Unimak Dawn | 2026-05-06 | 2026-05-28 | 2026-05-13 12:00 | 2026-05-15 12:00 | 48 | 528 | 300 | Yes | Raymond Cook | Home from Dutch Harbor Mon 11 to Wed 13 May | Shore power throughout. | Jack can take her Thu 14 to Sat 16 May and then fly. Window stays open to 27 May. |
| 7 | Pacific Halcyon | 2026-05-19 06:00 | 2026-05-22 06:00 | 2026-05-19 08:00 | 2026-05-21 08:00 | 48 | 72 | 22 | Yes | Jack Diaz | Out Sun 17 and Mon 18 May | Shore power booked. Offload plan agreed with the plant so LotLine can be down. | Latest start 06:00 Wednesday 20 May. No later call is long enough. |
| 8 | Arctic Meridian | 2026-05-22 07:00 | 2026-05-28 | 2026-05-24 08:00 | 2026-05-26 08:00 | 48 | 137 | 40 | Yes | Jack Diaz | Back Thu 21 to Sat 23 May | Everything confirmed at Central before she goes dark on 19 April. Servers back aboard and powered from 07:00 Friday 22 May. | Latest start midnight at the end of Monday 25 May. She then goes the way of Bristol Sentinel. No later call is long enough. |
| 9 | Bristol Sentinel | 2026-08-10 06:00 | 2026-08-13 06:00 | 2026-08-10 08:00 | 2026-08-12 08:00 | 48 | 72 | 22 | Yes | Jack Diaz | Out Sat 8 and Sun 9 Aug | Shore power booked. Interim rules on sheet 9 in use since 10 June. SQL Server 2016 goes out of support in July: move her to the free 2019 Express at the same time if bench tests pass. | Latest start 06:00 Tuesday 11 August. |
| 10 | Naknek | 2026-08-09 | 2026-08-28 | 2026-08-12 08:00 | 2026-08-13 08:00 | 24 | 456 | 352 | Yes | Raymond Cook | Out Mon 10 and Tue 11 Aug | Plant to leave the server on until 27 August. Old merge link re-set from Seattle on Tue 26 or Wed 27 May, because the server has been off far longer than 14 days. | Any day to 27 August. |
| Eight of ten sites are done by 26 May. Bristol Sentinel and Naknek are done in August, after the B season opens. A window that closes at a freeze closes at midnight before its first day. No ship except Bristol Sentinel and Northern Tern has another call of 48 hours before October, so the May dates … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Close freezes |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Close | First day | Last day |   |   |   |   |   |   |   |   |   |   |
|   | April close | 2026-04-29 | 2026-05-05 |   |   |   |   |   |   |   |   |   |   |
|   | May close | 2026-05-28 | 2026-06-03 |   |   |   |   |   |   |   |   |   |   |
|   | June close | 2026-06-29 | 2026-07-06 |   |   |   |   |   |   |   |   |   |   |
|   | July close | 2026-07-30 | 2026-08-05 |   |   |   |   |   |   |   |   |   |   |
|   | August close | 2026-08-28 | 2026-09-03 |   |   |   |   |   |   |   |   |   |   |
|   | September close | 2026-09-29 | 2026-10-05 |   |   |   |   |   |   |   |   |   |   |
| Central and other dates |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | What | When |   | Who |   |   |   |   |   |   |   |   |   |
|   | Scope fixed | 2026-03-20 |   | Samuel Jensen |   |   |   |   |   |   |   |   |   |
|   | Build starts | 2026-03-23 |   | Samuel Jensen |   |   |   |   |   |   |   |   |   |
|   | Build ready, end of day | 2026-04-13 |   | Samuel Jensen |   |   |   |   |   |   |   |   |   |
|   | Central takes old and new sites together | 2026-04-19 |   | Roger Powell |   |   |   |   |   |   |   |   |   |
|   | Link to Bellingham pulled for 48 hours, as a test | 2026-04-22 |   | Roger Powell |   |   |   |   |   |   |   |   |   |
|   | Pilot complete: 14 days, 12 of them production | 2026-05-03 |   | Jack Diaz |   |   |   |   |   |   |   |   |   |
|   | Review: pass or stop | 2026-05-05 |   | Tamika Moretti, Samuel Jensen, Jack Diaz |   |   |   |   |   |   |   |   |   |
|   | Month-end inventory live at Central | 2026-05-18 |   | Samuel Jensen |   |   |   |   |   |   |   |   |   |
|   | Trace live at Central | 2026-05-20 |   | Samuel Jensen |   |   |   |   |   |   |   |   |   |
|   | Naknek merge link re-set from Seattle | 2026-05-26 |   | Roger Powell |   |   |   |   |   |   |   |   |   |
|   | First allowances sent to ships | 2026-06-05 |   | Tyrone Padilla |   |   |   |   |   |   |   |   |   |
|   | B season opens | 2026-06-10 |   |   |   |   |   |   |   |   |   |   |   |
|   | Second recall exercise | 2026-06-17 |   | Glenda Salazar |   |   |   |   |   |   |   |   |   |
|   | Merge switched off at Central | 2026-08-20 |   | Roger Powell |   |   |   |   |   |   |   |   |   |
| Every port call tested |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Usable time starts when the ship is alongside with power, the pilot has passed (6 May), and no freeze is on. It ends when she sails or a freeze starts. A ship needs 48 hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Call | Ship | Alongside | Sails | Usable from | Usable to | Usable hours |   |   | Long enough? | Port |   | Limit |   |
| 1 | Arctic Meridian | 2026-04-12 10:00 | 2026-04-13 20:00 | None | None | 0 |   |   | No | Dutch Harbor |   | Pilot not passed before 6 May |   |
| 2 | Arctic Meridian | 2026-04-19 09:00 | 2026-06-02 12:00 | 2026-05-22 07:00 | 2026-05-28 | 137 |   |   | Yes | Seattle, Lake Union yard |   | Ship dark until 22 May, then freeze from 28 May |   |
| 3 | Arctic Meridian | 2026-06-08 06:00 | 2026-06-09 16:00 | 2026-06-08 06:00 | 2026-06-09 16:00 | 34 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 4 | Arctic Meridian | 2026-07-11 06:00 | 2026-07-12 14:00 | 2026-07-11 06:00 | 2026-07-12 14:00 | 32 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 5 | Arctic Meridian | 2026-08-06 06:00 | 2026-08-07 16:00 | 2026-08-06 06:00 | 2026-08-07 16:00 | 34 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 6 | Unimak Dawn | 2026-04-09 07:00 | 2026-04-10 14:00 | None | None | 0 |   |   | No | Dutch Harbor |   | Pilot not passed before 6 May |   |
| 7 | Unimak Dawn | 2026-04-16 08:00 | 2026-05-29 12:00 | 2026-05-06 | 2026-05-28 | 528 |   |   | Yes | Seattle, Pier 91 |   | Pilot not passed before 6 May |   |
| 8 | Unimak Dawn | 2026-06-08 18:00 | 2026-06-09 20:00 | 2026-06-08 18:00 | 2026-06-09 20:00 | 26 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 9 | Unimak Dawn | 2026-07-14 06:00 | 2026-07-15 14:00 | 2026-07-14 06:00 | 2026-07-15 14:00 | 32 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 10 | Pacific Halcyon | 2026-04-13 06:00 | 2026-04-15 12:00 | None | None | 0 |   |   | No | Dutch Harbor |   | Pilot not passed before 6 May |   |
| 11 | Pacific Halcyon | 2026-05-19 06:00 | 2026-05-22 06:00 | 2026-05-19 06:00 | 2026-05-22 06:00 | 72 |   |   | Yes | Dutch Harbor |   | Length of the call |   |
| 12 | Pacific Halcyon | 2026-06-08 20:00 | 2026-06-10 06:00 | 2026-06-08 20:00 | 2026-06-10 06:00 | 34 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 13 | Pacific Halcyon | 2026-07-17 06:00 | 2026-07-18 12:00 | 2026-07-17 06:00 | 2026-07-18 12:00 | 30 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 14 | Bristol Sentinel | 2026-04-17 06:00 | 2026-04-18 12:00 | None | None | 0 |   |   | No | Dutch Harbor |   | Pilot not passed before 6 May |   |
| 15 | Bristol Sentinel | 2026-05-20 18:00 | 2026-05-22 06:00 | 2026-05-20 18:00 | 2026-05-22 06:00 | 36 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 16 | Bristol Sentinel | 2026-06-01 06:00 | 2026-06-04 06:00 | 2026-06-04 | 2026-06-04 06:00 | 6 |   |   | No | Dutch Harbor |   | Freeze until 3 June |   |
| 17 | Bristol Sentinel | 2026-07-09 06:00 | 2026-07-10 12:00 | 2026-07-09 06:00 | 2026-07-10 12:00 | 30 |   |   | No | Dutch Harbor |   | Length of the call |   |
| 18 | Bristol Sentinel | 2026-08-10 06:00 | 2026-08-13 06:00 | 2026-08-10 06:00 | 2026-08-13 06:00 | 72 |   |   | Yes | Dutch Harbor |   | Length of the call |   |
| 19 | Aleutian Crest | 2026-04-11 12:00 | 2026-04-12 20:00 | None | None | 0 |   |   | No | Dutch Harbor |   | Pilot not passed before 6 May |   |

… (14 more rows in the original file)

**Sheet: 8 Tech calendar**

| Where each tech is |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Travel is not a change, so it can fall inside a freeze. Work cannot. |   |   |   |   |   |   |
| Tech | From | To | Days | Where | Doing | Overlap? |
| Jack Diaz | 2026-04-14 | 2026-04-17 | 4 | Seattle | Bench rehearsal: ship changeover, 103-hour outage, restore from old backup |   |
| Jack Diaz | 2026-04-18 | 2026-04-20 | 3 | Bellingham | Pilot changeover Sunday 19 April, first production day Monday | No |
| Jack Diaz | 2026-04-21 | 2026-05-05 | 15 | Seattle | Pilot watch. Review 5 May | No |
| Jack Diaz | 2026-05-07 | 2026-05-07 | 1 | Seattle | Kit check for Northern Tern | No |
| Jack Diaz | 2026-05-08 | 2026-05-10 | 3 | Pier 91 | Northern Tern | No |
| Jack Diaz | 2026-05-11 | 2026-05-13 | 3 | Bellingham | Aleutian Crest | No |
| Jack Diaz | 2026-05-14 | 2026-05-16 | 3 | Seattle | Rest. Standby for Unimak Dawn | No |
| Jack Diaz | 2026-05-17 | 2026-05-18 | 2 | Travel | Seattle to Dutch Harbor | No |
| Jack Diaz | 2026-05-19 | 2026-05-21 | 3 | Dutch Harbor | Pacific Halcyon, done 08:00 Thursday | No |
| Jack Diaz | 2026-05-22 | 2026-05-23 | 2 | Travel | Dutch Harbor to Seattle | No |
| Jack Diaz | 2026-05-24 | 2026-05-26 | 3 | Lake Union yard | Arctic Meridian | No |
| Jack Diaz | 2026-05-27 | 2026-05-27 | 1 | Lake Union yard | Spare day, last before the freeze | No |
| Jack Diaz | 2026-08-08 | 2026-08-09 | 2 | Travel | Seattle to Dutch Harbor | No |
| Jack Diaz | 2026-08-10 | 2026-08-12 | 3 | Dutch Harbor | Bristol Sentinel | No |
| Jack Diaz | 2026-08-13 | 2026-08-14 | 2 | Travel | Dutch Harbor to Seattle | No |
| Raymond Cook | 2026-04-14 | 2026-04-17 | 4 | Seattle | Bench rehearsal: plant changeover, file hand-over |   |
| Raymond Cook | 2026-04-18 | 2026-04-20 | 3 | Bellingham | Watches the pilot changeover | No |
| Raymond Cook | 2026-05-05 | 2026-05-05 | 1 | Travel | Seattle to Kodiak, leaving after the review call | No |
| Raymond Cook | 2026-05-06 | 2026-05-07 | 2 | Kodiak | Kodiak plant | No |
| Raymond Cook | 2026-05-08 | 2026-05-09 | 2 | Travel | Kodiak to Dutch Harbor by Anchorage | No |
| Raymond Cook | 2026-05-10 | 2026-05-11 | 2 | Dutch Harbor | Dutch Harbor plant, done 08:00 Monday | No |
| Raymond Cook | 2026-05-12 | 2026-05-12 | 1 | Travel | Second day of travel to Seattle, home by midday Wednesday | No |
| Raymond Cook | 2026-05-13 | 2026-05-15 | 3 | Pier 91 | Unimak Dawn, done 12:00 Friday | No |
| Raymond Cook | 2026-05-16 | 2026-05-31 | 16 | Leave | Booked | No |
| Raymond Cook | 2026-06-04 | 2026-06-07 | 4 | Reserve | Dutch Harbor plant if it slipped. Travel 2 and 3 June | No |
| Raymond Cook | 2026-08-10 | 2026-08-11 | 2 | Travel | Seattle to Naknek | No |
| Raymond Cook | 2026-08-12 | 2026-08-13 | 2 | Naknek | Naknek plant | No |
| Raymond Cook | 2026-08-14 | 2026-08-15 | 2 | Travel | Naknek to Seattle | No |
| One tech per changeover. Between 16 and 31 May everything rests on Jack: Pacific Halcyon, then Arctic Meridian. If weather holds him in Dutch Harbor past Sunday 24 May he can still start Arctic Meridian up to midnight at the end of Monday 25 May. If he is ill, both ships go to Bristol Sentinel's … |   |   |   |   |   |   |

**Sheet: 9 Steps and interim**

| Changeover steps, and what to do by hand until then |   |   |   |
|---|---|---|---|
| Outline for Jack and Roger. Samuel's procedures fill it in. |   |   |   |
| Ship changeover |   |   |   |
| Hour | Step | Who | Stop if |
| Days before | Check every hold, haul, lot and transfer on board is at Central by row count. Do this before any ship goes dark (Northern Tern 10 April, Arctic Meridian and Aleutian Crest mid April). | Roger, remote | Counts differ. Do not let the server go off until they match. |
| 0 | Crew stops using LotLine. Last rows sent. Counts matched with Central again. | Tech, Roger | Central is missing rows the ship has. |
| 0 to 4 | Full backup to a drive that stays with the tech, and a copy on the second machine. Test that it restores. | Tech | Backup does not restore. |
| 4 to 12 | Take the site out of merge. Install the build. Add new tables and columns. Give old rows their keys by rule. | Tech, developers | Key count differs from lot count. |
| 12 to 20 | Move readings and images out to files. Check counts. Set the 10 GB watch on Express ships. | Tech | File counts differ from the table. |
| 20 to 28 | Open with a fresh block number. Match key counts, stock by product and open holds with Central. Load specs, labels, limits, users. | Tech, Roger | Any difference in holds. Any stock difference nobody can explain. |
| 28 to 36 | Try it: a haul, a lot, a hold, a transfer, a quota grant, with the link in and out. Pull power once. | Tech, crew | Any of them fails. |
| 36 | Go or go back. Going back means restoring the backup and rejoining merge, which takes up to 12 hours. | Tech, Samuel |   |
| 36 to 48 | Watch with the crew using it. Leave the block card and the phone card on the server door. | Tech |   |
| A plant takes the same steps in 24 hours: no bridge screens and no sailing date, so watching is done from Seattle by line. |   |   |   |
| If a server is restored from backup |   |   |   |
| 1. Raise the block number before LotLine opens. The restore script asks for it and will not go on without it. Read it from the card, the second machine, or Seattle by phone. |   |   |   |
| 2. Read the last case printed on each line and set the lot counter past it. |   |   |   |
| 3. When the link is up, Central sends back every row of this site's that the backup did not have. |   |   |   |
| 4. Compare counts with Central, then type in from the case labels and the deck book whatever neither has. |   |   |   |
| By hand, starting now |   |   |   |
| When | What | Who | Why |
| Today, 18 March | Use the haul total for A season quota, not QuotaBalance. Phone any ship that is out of contact. Agree the stop with Igor. | Tyrone Padilla, Roger Powell | Central showed 1,607.2 t too much on 14 March. At recent rates the pollock runs out on 19 or 20 March. |
| This week | Check the 19 label rules on sheet 11 against what each site prints. Correct any allergen text. | Glenda Salazar, Roger Powell | 20 Seattle allergen revisions lost to local edits. |
| This week | Find the four held lots sent to Iliuliuk Cold Storage. Two were later rejected. | Glenda Salazar | Sheet 11. They left on ordinary offloads, not through a lost link. |
| Every morning until changeover | Compare the hold register with HoldStatus at every site Central can see. Put back any that vanished. | Quality duty desk, Roger Powell | The merge wipes about one hold in five. |
| Every tramper load, old build | Ship's quality lead phones the duty desk before the first pallet moves and again before signing. Desk reads the open holds for that ship. | Ship's quality lead, duty desk | Three held lots went to Frio Kamenka on 2 March. |
| 31 March close onward | A ship with no link at midnight Seattle time writes down her stock by product and phones it in before noon on the second business day. | Igor Marshall, Gregory Mason | February was restated for want of 14 lots. |
| Any restore, old build | Do not open LotLine until the LotID counter is set past Central's highest for that ship, and each line's counter past the last printed case. | Jack Diaz | 41 LotIDs were used twice after 19 August. |
| 10 April | Northern Tern: all rows at Central before she leaves Pier 91. | Roger Powell | 28 days off. Merge drops a site after 14. |
| Before 19 and 20 April | Same check for Arctic Meridian and Aleutian Crest. | Roger Powell | 33 and 17 days off. |
| 10 June to August | Bristol Sentinel: quota card and daily message (sheet 4). Holds phoned and keyed on board. Central puts its hold back on her copy every time the merge clears it. Releases by phone. Month-end stock by phone if no link. | Tyrone Padilla, duty desk | She is on the old build. |
| 1 June to August | Naknek: stays on merge. Holds checked each morning. No changes during the lock. | Roger Powell | Her own lock, 1 June to 8 August. |

**Sheet: 10 Repeated lot numbers**

| Two lots, one number |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Neither LotID nor lot code can be used to identify a lot. Export 07, August to 14 March, 7,354 lots. |   |   |   |   |   |   |   |   |   |   |
| Check | Count |   |   |   |   |   |   |   |   |   |
| Lots in the extract | 7354 |   |   |   |   |   |   |   |   |   |
| LotIDs used for two lots | 41 |   |   |   |   |   |   |   |   |   |
| Lot codes used for two lots | 301 |   |   |   |   |   |   |   |   |   |
| of those, Kodiak and Northern Tern | 299 |   |   |   |   |   |   |   |   |   |
| of those, Unimak Dawn twice | 2 |   |   |   |   |   |   |   |   |   |
| of those, same product too | 34 |   |   |   |   |   |   |   |   |   |
| Product only Central knows, kg | 314380 |   |   |   |   |   |   |   |   |   |
| LotID: Unimak Dawn was restored on 19 August from a backup of 16 August. Her counter went back and gave 41 numbers a second time. Central kept the first 41 lots, the ship made the next 41. INC-2025-031 says no data was lost. The ship lost 41 lots (314,380 kg), and the recall exercise began on one … |   |   |   |   |   |   |   |   |   |   |
| Lot code: Northern Tern came with site code 07, which is Kodiak's. Both print 07. They will go on colliding on any day both pack, because the printed code may not change (BR-11). The new key keeps them apart inside LotLine. A customer who quotes an 07 code must also give product and pack date or … |   |   |   |   |   |   |   |   |   |   |
| A. The 41 LotIDs |   |   |   |   |   |   |   |   |   |   |
| LotID | Held in | Site | Lot code | Product | Packed, site clock | Held in | Lot code | Product | Packed, site clock | New key block |
| 2121676 | Central only | UD | 02-5228-2-001 | PBO-IQF | 2025-08-16 02:00 | Ship | 02-5231-2-001 | HNG-L | 2025-08-19 19:30 | 001 / 000 |
| 2121677 | Central only | UD | 02-5228-1-002 | PBO-IQF | 2025-08-16 04:45 | Ship | 02-5231-2-002 | SUR-FA | 2025-08-19 22:14 | 001 / 000 |
| 2121678 | Central only | UD | 02-5228-1-003 | SUR-FA | 2025-08-16 07:26 | Ship | 02-5232-1-001 | PBO-15 | 2025-08-20 00:14 | 001 / 000 |
| 2121679 | Central only | UD | 02-5228-1-004 | PBO-15 | 2025-08-16 08:55 | Ship | 02-5232-1-002 | PBO-15 | 2025-08-20 02:26 | 001 / 000 |
| 2121680 | Central only | UD | 02-5228-2-002 | PBO-15 | 2025-08-16 10:44 | Ship | 02-5232-2-001 | PBO-15 | 2025-08-20 04:49 | 001 / 000 |
| 2121681 | Central only | UD | 02-5228-1-005 | SUR-FA | 2025-08-16 12:41 | Ship | 02-5232-1-003 | SUR-A | 2025-08-20 07:07 | 001 / 000 |
| 2121682 | Central only | UD | 02-5228-1-006 | SUR-A | 2025-08-16 15:33 | Ship | 02-5232-2-002 | PBO-15 | 2025-08-20 08:36 | 001 / 000 |
| 2121683 | Central only | UD | 02-5228-2-003 | SUR-FA | 2025-08-16 16:53 | Ship | 02-5232-1-004 | PBO-15 | 2025-08-20 11:08 | 001 / 000 |
| 2121684 | Central only | UD | 02-5228-2-004 | HNG-L | 2025-08-16 19:00 | Ship | 02-5232-2-003 | FLT-DS | 2025-08-20 13:44 | 001 / 000 |
| 2121685 | Central only | UD | 02-5228-1-007 | SUR-A | 2025-08-16 20:19 | Ship | 02-5232-2-004 | MIN-7.5 | 2025-08-20 15:54 | 001 / 000 |
| 2121686 | Central only | UD | 02-5228-2-005 | SUR-FA | 2025-08-16 22:00 | Ship | 02-5232-1-005 | MIN-7.5 | 2025-08-20 18:28 | 001 / 000 |
| 2121687 | Central only | UD | 02-5229-2-001 | PBO-IQF | 2025-08-17 00:52 | Ship | 02-5232-1-006 | SUR-A | 2025-08-20 20:41 | 001 / 000 |
| 2121688 | Central only | UD | 02-5229-1-001 | PBO-IQF | 2025-08-17 02:37 | Ship | 02-5232-1-007 | SUR-FA | 2025-08-20 23:13 | 001 / 000 |
| 2121689 | Central only | UD | 02-5229-2-002 | SUR-A | 2025-08-17 04:29 | Ship | 02-5233-2-001 | SUR-FA | 2025-08-21 01:32 | 001 / 000 |
| 2121690 | Central only | UD | 02-5229-1-002 | PBO-15 | 2025-08-17 05:56 | Ship | 02-5233-2-002 | MIN-7.5 | 2025-08-21 03:47 | 001 / 000 |
| 2121691 | Central only | UD | 02-5229-1-003 | SUR-FA | 2025-08-17 08:36 | Ship | 02-5233-1-001 | PBO-15 | 2025-08-21 06:14 | 001 / 000 |
| 2121692 | Central only | UD | 02-5229-1-004 | SUR-A | 2025-08-17 10:16 | Ship | 02-5233-2-003 | MIN-7.5 | 2025-08-21 09:16 | 001 / 000 |
| 2121693 | Central only | UD | 02-5229-1-005 | SUR-A | 2025-08-17 12:06 | Ship | 02-5233-1-002 | PBO-15 | 2025-08-21 11:40 | 001 / 000 |
| 2121694 | Central only | UD | 02-5229-1-006 | SUR-FA | 2025-08-17 13:29 | Ship | 02-5233-1-003 | SUR-FA | 2025-08-21 14:43 | 001 / 000 |
| 2121695 | Central only | UD | 02-5229-1-007 | HNG-L | 2025-08-17 15:43 | Ship | 02-5233-1-004 | FLT-DS | 2025-08-21 16:29 | 001 / 000 |
| 2121696 | Central only | UD | 02-5229-1-008 | SUR-FA | 2025-08-17 17:14 | Ship | 02-5233-2-004 | SUR-FA | 2025-08-21 18:03 | 001 / 000 |
| 2121697 | Central only | UD | 02-5229-1-009 | FLT-DS | 2025-08-17 19:42 | Ship | 02-5233-1-005 | SUR-FA | 2025-08-21 19:47 | 001 / 000 |
| 2121698 | Central only | UD | 02-5229-1-010 | MIN-7.5 | 2025-08-17 21:42 | Ship | 02-5233-1-006 | SUR-FA | 2025-08-21 21:15 | 001 / 000 |
| 2121699 | Central only | UD | 02-5229-1-011 | PBO-15 | 2025-08-17 23:02 | Ship | 02-5234-1-001 | SUR-FA | 2025-08-22 00:16 | 001 / 000 |
| 2121700 | Central only | UD | 02-5230-2-001 | PBO-IQF | 2025-08-18 01:17 | Ship | 02-5234-2-001 | SUR-A | 2025-08-22 01:55 | 001 / 000 |
| 2121701 | Central only | UD | 02-5230-1-001 | SUR-FA | 2025-08-18 04:08 | Ship | 02-5234-2-002 | HNG-L | 2025-08-22 04:12 | 001 / 000 |
| 2121702 | Central only | UD | 02-5230-2-002 | PBO-IQF | 2025-08-18 05:33 | Ship | 02-5234-2-003 | SUR-FA | 2025-08-22 05:57 | 001 / 000 |
| 2121703 | Central only | UD | 02-5230-2-003 | HNG-L | 2025-08-18 07:26 | Ship | 02-5234-1-002 | FLT-DS | 2025-08-22 08:17 | 001 / 000 |
| 2121704 | Central only | UD | 02-5230-2-004 | MIN-7.5 | 2025-08-18 09:19 | Ship | 02-5234-1-003 | PBO-IQF | 2025-08-22 10:46 | 001 / 000 |
| 2121705 | Central only | UD | 02-5230-1-002 | SUR-FA | 2025-08-18 10:57 | Ship | 02-5234-2-004 | SUR-FA | 2025-08-22 13:39 | 001 / 000 |
| 2121706 | Central only | UD | 02-5230-2-005 | SUR-A | 2025-08-18 12:43 | Ship | 02-5234-1-004 | ROE-1 | 2025-08-22 15:05 | 001 / 000 |
| 2121707 | Central only | UD | 02-5230-2-006 | PBO-15 | 2025-08-18 14:36 | Ship | 02-5234-1-005 | PBO-15 | 2025-08-22 16:57 | 001 / 000 |
| 2121708 | Central only | UD | 02-5230-2-007 | PBO-15 | 2025-08-18 16:09 | Ship | 02-5234-1-006 | FLT-DS | 2025-08-22 19:07 | 001 / 000 |
| 2121709 | Central only | UD | 02-5230-2-008 | PBO-15 | 2025-08-18 18:59 | Ship | 02-5234-1-007 | PBO-IQF | 2025-08-22 21:05 | 001 / 000 |
| 2121710 | Central only | UD | 02-5230-2-009 | PBO-15 | 2025-08-18 21:52 | Ship | 02-5234-2-005 | SUR-FA | 2025-08-22 23:21 | 001 / 000 |
| 2121711 | Central only | UD | 02-5231-1-001 | SUR-FA | 2025-08-19 00:32 | Ship | 02-5235-2-001 | SUR-A | 2025-08-23 01:04 | 001 / 000 |
| 2121712 | Central only | UD | 02-5231-2-001 | PBO-IQF | 2025-08-19 02:28 | Ship | 02-5235-2-002 | SUR-FA | 2025-08-23 02:54 | 001 / 000 |
| 2121713 | Central only | UD | 02-5231-2-002 | SUR-FA | 2025-08-19 05:16 | Ship | 02-5235-2-003 | FLT-DS | 2025-08-23 05:16 | 001 / 000 |
| 2121714 | Central only | UD | 02-5231-2-003 | FLT-DS | 2025-08-19 07:58 | Ship | 02-5235-1-001 | SUR-A | 2025-08-23 06:45 | 001 / 000 |
| 2121715 | Central only | UD | 02-5231-2-004 | SUR-FA | 2025-08-19 10:28 | Ship | 02-5235-1-002 | SUR-FA | 2025-08-23 08:50 | 001 / 000 |
| 2121716 | Central only | UD | 02-5231-1-002 | SUR-FA | 2025-08-19 12:31 | Ship | 02-5235-1-003 | PBO-15 | 2025-08-23 11:51 | 001 / 000 |
| B. The 301 lot codes |   |   |   |   |   |   |   |   |   |   |
| Lot code | LotID | Site | Product | Cases | Packed, site clock | Site | Product | LotID | Packed, site clock | Same product? |
| 02-5231-2-001 | 2121712 | UD | PBO-IQF | 297 | 2025-08-19 02:28 | UD | HNG-L | 2121676 | 2025-08-19 19:30 | No |
| 02-5231-2-002 | 2121713 | UD | SUR-FA | 1003 | 2025-08-19 05:16 | UD | SUR-FA | 2121677 | 2025-08-19 22:14 | Yes |
| 07-6022-1-001 | 7141290 | KO | MIN-7.5 | 225 | 2026-01-22 09:03 | NT | SUR-A | 10108164 | 2026-01-22 23:00 | No |

… (298 more rows in the original file)

**Sheet: 11 Conflicts**

| What the merge has been throwing away |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Export 06, 1 August to 15 March. The resolver keeps the row with the later clock time and drops the other whole. |   |   |   |   |   |   |   |   |   |
| Table | Conflicts | Share | Different columns changed | Same column changed | Seattle's change lost | Later change lost because clocks differ | What cures it |   |   |
| LotMaster | 984 | 0.6173 | 961 | 23 | 515 | 78 | Split by owner |   |   |
| InventoryOnHand | 236 | 0.1481 | 0 | 236 | 72 | 16 | Entries, not a running count |   |   |
| CrewTask | 141 | 0.0885 | 141 | 0 | 80 | 4 | Split by owner |   |   |
| ProductSpec | 88 | 0.0552 | 63 | 25 | 43 | 1 | Seattle writes, sites read |   |   |
| TransferHeader | 64 | 0.0402 | 64 | 0 | 1 | 0 | Split by owner |   |   |
| QuotaBalance | 44 | 0.0276 | 0 | 44 | 0 | 0 | One ledger entry per haul |   |   |
| LabelRule | 37 | 0.0232 | 0 | 37 | 20 | 0 | Seattle writes, sites read |   |   |
| All | 1594 | 1 | 1229 | 365 | 731 | 99 |   |   |   |
| Option A. Column-level tracking would clear the "different columns" conflicts, including the lost holds. It would not touch the 365 where both sides changed the same column: every quota posting and every stock figure is there. LotMaster is 62% of the count, but the 44 quota conflicts (3%) cost the … |   |   |   |   |   |   |   |   |   |
| Clocks. Seattle, Bellingham and Northern Tern run one hour ahead of the others. "Later clock time" picked the wrong row 99 times, 94 of them in Seattle's favour. |   |   |   |   |   |   |   |   |   |
| Holds wiped by the merge: 37 of 173 |   |   |   |   |   |   |   |   |   |
| Hold | Lot code | Site | Product | Placed, Seattle | Wiped by a change to | Wiped, logged UTC | Outcome | Left on a transfer while on hold? | Out of our custody? |
| QH-2310 | 01-5235-2-005 | AM | PBO-15 | 2025-08-24 16:42 | Location | 2025-08-25 12:21 | Released |   |   |
| QH-2311 | 04-5234-2-001 | BS | PBO-15 | 2025-08-24 20:12 | Location | 2025-08-26 01:53 | Released | TR-70230, 2025-08-26 | YES, Iliuliuk Cold Storage berth 3 |
| QH-2313 | 07-5242-1-001 | KO | MIN-7.5 | 2025-08-30 18:50 | PalletCount | 2025-08-31 14:31 | Reject/rework |   |   |
| QH-2322 | 01-5245-1-002 | AM | PBO-15 | 2025-09-06 11:15 | Location | 2025-09-07 22:56 | Released |   |   |
| QH-2323 | 03-5247-1-001 | PH | FLT-DS | 2025-09-06 14:17 | PalletCount | 2025-09-08 03:54 | Released |   |   |
| QH-2331 | 06-5254-1-002 | DH | COD-HG | 2025-09-13 09:46 | Location | 2025-09-14 09:31 | Released |   |   |
| QH-2332 | 02-5259-2-001 | UD | SUR-FA | 2025-09-17 11:51 | PalletCount | 2025-09-18 12:34 | Released | TR-70260, 2025-09-27 | No, DH cold store |
| QH-2333 | 07-5259-1-002 | KO | PBO-15 | 2025-09-18 01:39 | NetKg,Cases | 2025-09-19 00:14 | Released |   |   |
| QH-2334 | 03-5259-2-002 | PH | FLT-DS | 2025-09-18 19:34 | NetKg,Cases | 2025-09-19 18:37 | Released |   |   |
| QH-2335 | 04-5260-1-003 | BS | FLT-DS | 2025-09-20 10:28 | Location | 2025-09-21 15:30 | Reject/rework | TR-70264, 2025-09-27 | YES, Iliuliuk Cold Storage berth 3 |
| QH-2336 | 02-5260-2-002 | UD | SUR-A | 2025-09-21 04:13 | NetKg,Cases | 2025-09-22 10:26 | Reject/rework |   |   |
| QH-2338 | 03-5264-2-002 | PH | PBO-15 | 2025-09-22 07:49 | PalletCount | 2025-09-23 04:03 | Released | TR-70261, 2025-09-27 | YES, Iliuliuk Cold Storage berth 3 |
| QH-2351 | 03-5279-2-001 | PH | SUR-FA | 2025-10-08 00:52 | PalletCount | 2025-10-08 13:53 | Released |   |   |
| QH-2349 | 03-5279-1-001 | PH | SUR-A | 2025-10-07 17:04 | PalletCount | 2025-10-08 15:33 | Reject/rework |   |   |
| QH-2354 | 06-5283-1-001 | DH | MIN-7.5 | 2025-10-11 08:39 | NetKg,Cases | 2025-10-12 14:40 | Released |   |   |
| QH-2356 | 03-5283-2-003 | PH | PBO-15 | 2025-10-11 15:29 | Location | 2025-10-13 04:15 | Released | TR-70278, 2025-10-13 | No, DH cold store |
| QH-2358 | 05-5284-2-004 | AC | FLT-DS | 2025-10-12 13:13 | Location | 2025-10-14 03:17 | Released |   |   |
| QH-2368 | 06-5292-2-001 | DH | MIN-7.5 | 2025-10-22 10:34 | Location | 2025-10-23 10:10 | Released |   |   |
| QH-2370 | 04-5290-2-004 | BS | FLT-DS | 2025-10-23 23:36 | Location | 2025-10-24 12:52 | Released |   |   |
| QH-2373 | 01-5298-2-004 | AM | HNG-L | 2025-10-26 13:49 | PalletCount | 2025-10-28 10:42 | Released |   |   |
| QH-2376 | 01-5300-2-003 | AM | MIN-7.5 | 2025-10-28 21:07 | PalletCount | 2025-10-30 20:25 | Reject/rework |   |   |
| QH-2379 | 03-6022-1-002 | PH | HNG-L | 2026-01-23 15:08 | Location | 2026-01-24 09:55 | Released | TR-70311, 2026-02-02 | No, DH cold store |
| QH-2387 | 04-6024-1-004 | BS | PBO-15 | 2026-01-27 02:15 | Location | 2026-01-28 03:44 | Reject/rework |   |   |
| QH-2385 | 02-6022-2-001 | UD | PBO-IQF | 2026-01-26 11:18 | NetKg,Cases | 2026-01-28 05:40 | Released |   |   |
| QH-2388 | 06-6024-3-003 | DH | MIN-7.5 | 2026-01-27 15:05 | Location | 2026-01-28 12:54 | Reject/rework |   |   |
| QH-2389 | 01-6023-1-004 | AM | PBO-15 | 2026-01-27 18:38 | Location | 2026-01-28 14:24 | Released |   |   |
| QH-2386 | 02-6023-1-003 | UD | PBO-15 | 2026-01-26 22:57 | Location | 2026-01-28 17:07 | Released |   |   |
| QH-2393 | 07-6030-2-004 | KO | COD-HG | 2026-01-30 16:40 | Location | 2026-01-31 23:23 | Released |   |   |
| QH-2399 | 03-6031-2-001 | PH | PBO-15 | 2026-02-01 08:50 | PalletCount | 2026-02-02 08:28 | Released | TR-70311, 2026-02-02 | No, DH cold store |
| QH-2400 | 05-6032-2-003 | AC | MIN-7.5 | 2026-02-02 15:25 | PalletCount | 2026-02-03 13:55 | Reject/rework | TR-70313, 2026-02-03 | YES, Iliuliuk Cold Storage berth 3 |
| QH-2406 | 06-6038-1-002 | DH | PBO-15 | 2026-02-08 20:26 | PalletCount | 2026-02-10 02:30 | Released |   |   |
| QH-2415 | 03-6042-1-004 | PH | HNG-L | 2026-02-13 01:10 | Location | 2026-02-14 18:52 | Released |   |   |
| QH-2434 | 07-6055-1-002 | KO | FLT-DS | 2026-02-25 17:31 | Location | 2026-02-26 08:09 | Released |   |   |
| QH-2438 | 03-6056-1-001 | PH | FLT-DS | 2026-02-28 12:15 | PalletCount | 2026-03-03 21:25 | Released | TR-70349, 2026-03-02 | YES, M/V Frio Kamenka |
| QH-2439 | 03-6056-2-004 | PH | ROE-1 | 2026-02-28 15:15 | Location | 2026-03-03 21:35 | Reject/rework | TR-70349, 2026-03-02 | YES, M/V Frio Kamenka |
| QH-2440 | 03-6057-1-001 | PH | SUR-FA | 2026-02-28 18:15 | Location | 2026-03-03 21:45 | Released | TR-70349, 2026-03-02 | YES, M/V Frio Kamenka |
| QH-2449 | 01-6065-2-003 | AM | ROE-1 | 2026-03-08 04:57 | Location | 2026-03-09 12:54 | Released |   |   |
| Transferred while on hold |   |   |   |   |   |   |   | 11 | 7 |
| All 11 held lots that moved are on this list. Seven left our custody if Iliuliuk Cold Storage is a public store, as I have assumed. INC-2026-009 counts three. The other four went on normal offloads, one to seven days after the hold was placed. For the three on Frio Kamenka the hold had not reached … |   |   |   |   |   |   |   |   |   |
| Seattle allergen revisions lost to a local label edit: 20, on 19 rules |   |   |   |   |   |   |   |   |   |
| Label rule | Conflict | Logged UTC | Local edit kept from | Seattle revision, time |   |   |   |   |   |
| LR-101 | MC313230 | 2026-02-06 05:54 | Northern Tern | 2026-02-05 21:42 |   |   |   |   |   |
| LR-107 | MC310557 | 2025-08-22 08:55 | Pacific Halcyon | 2025-08-19 03:17 |   |   |   |   |   |
| LR-112 | MC310998 | 2025-09-08 23:31 | Aleutian Crest | 2025-09-05 21:32 |   |   |   |   |   |
| LR-113 | MC311214 | 2025-09-16 05:04 | Unimak Dawn | 2025-09-15 17:58 |   |   |   |   |   |

… (29 more rows in the original file)

… (4 more sheets in the original file: 12 Open checks, D1 Lost postings, D2 Hauls, D3 Outages)
