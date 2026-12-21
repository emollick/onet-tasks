# Set the data strategy for a fishing fleet

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16114

> **O\*NET task:** Develop database architectural strategies at the modeling, design and implementation stages to address business or industry requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose how six fishing ships, four plants and head office should share one set of data, and plan the changeover site by site. |
|:---|:---|
| Employer (invented) | Sarichef Pacific Seafoods, Inc., Seattle, WA |
| To hand over | Word strategy paper (eight pages at most) and Excel workbook |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 42) |
| Left for a person after the AI | **2 hours 20 minutes**, so 94.4% of a person's time is saved (three judges: 1 hour 57 minutes, 2 hours 20 minutes, 2 hours 55 minutes) |
| Mistakes that matter | **6**, and 4 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#lotline-data** · Monday 16 March 2026
>
> **Tamika Moretti** 10:04  
> Need you on this one till Wednesday night. Steering meets Thursday and I want one data strategy for LotLine in front of them, not three opinions.
>
> **Tamika Moretti** 10:05  
> The problem: six ships, four plants and Seattle, each with its own copy of the database, and the copies don't agree. We finished B season over on pollock, and February had to be restated. Pick how we run LotLine data from here on and make the case. If the answer is none of Roger's three options, fine, but then say exactly how yours works.
>
> **Roger Powell** 10:09  
> Everything's in the folder. My email (12) says what each export is.
>
> **Tamika Moretti** 10:11  
> Two things back from you:
>
> 1. Strategy paper, Word, eight pages max. Readers are me, Igor, Gregory, Glenda and Tyrone. Cover who owns which data and how records are identified, how data moves and what still holds when a ship has no link, and how we get there site by site. Tell each of them what they get against their requirements. End with the decisions you need on Thursday.
>
> 2. Workbook, Excel, for Roger, Samuel and Jack to work from. Every table in LotLine with what happens to it. The quota and satellite numbers with the working. What goes in the April build. A dated changeover plan for every site with the tech named.
>
> **Igor Marshall** 10:15  
> Whatever it is, my ships don't stop fishing because a server in Seattle can't hear them.
>
> **Tyrone Padilla** 10:16  
> And I need a number I can trust on quota. We're still fishing A season.
>
> **Tamika Moretti** 10:18  
> Design level, not code. Samuel writes the procedures after. No new money this year, SQL Server stays. If something in the requirements can't be done as written, say so and say what they get instead. Send both to me by end of day Wednesday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_business\_requirements\_v3.docx](inputs/01_business_requirements_v3.docx) · Word document, 39 KB
- [02\_lotline\_sites\_and\_tables.xlsx](inputs/02_lotline_sites_and_tables.xlsx) · Excel workbook, 11 KB
- [03\_fleet\_and\_plant\_schedule\_2026.xlsx](inputs/03_fleet_and_plant_schedule_2026.xlsx) · Excel workbook, 11 KB
- [04\_vessel\_link\_log\_2026A.csv](inputs/04_vessel_link_log_2026A.csv) · CSV table, 129 KB
- [05\_haul\_log\_2026A.csv](inputs/05_haul_log_2026A.csv) · CSV table, 131 KB
- [06\_merge\_conflict\_log.csv](inputs/06_merge_conflict_log.csv) · CSV table, 235 KB
- [07\_lot\_register\_extract.csv](inputs/07_lot_register_extract.csv) · CSV table, 494 KB
- [08\_transfer\_lines.csv](inputs/08_transfer_lines.csv) · CSV table, 715 KB
- [09\_quota\_accounts.xlsx](inputs/09_quota_accounts.xlsx) · Excel workbook, 7 KB
- [10\_qa\_hold\_register.xlsx](inputs/10_qa_hold_register.xlsx) · Excel workbook, 14 KB
- [11\_incident\_reviews.pdf](inputs/11_incident_reviews.pdf) · PDF, 7 KB
- [12\_options\_and\_effort.eml](inputs/12_options_and_effort.eml) · email, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LotLine\_data\_strategy.docx](output/LotLine_data_strategy.docx) · Word document, 283 KB
- [LotLine\_data\_workbook.xlsx](output/LotLine_data_workbook.xlsx) · Excel workbook, 206 KB

LotLine\_data\_strategy.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LotLine_data_strategy.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LotLine_data_strategy.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tamika, the strategy paper (six pages) and the workbook are done.
>
> **Call Tyrone and Igor today: A season pollock runs out this week.**
> - LotLine showed 10,536.8 t left at the end of 14 March. The ships' haul logs say 8,929.6 t.
> - The merge dropped 23 haul postings, and they account for the whole difference. The same fault explains all of last autumn's 702 t overrun.
> - At last week's catch rate the quota is gone around midnight Thursday. Set the stop from haul totals, not the LotLine balance.
>
> **The strategy:** none of Roger's three options. Every ship and plant keeps its own full LotLine, and the merge goes. Each row has one owner, and only the owner can write it. Igor's ships keep working however long the link is down. It needs no new licenses, servers or satellite service, and it fills Samuel's 11 developer-weeks exactly, with no slack.
>
> **What can't be done as written:**
> - **Live quota balance on the bridge:** each ship gets her own allowance instead, and it is always right on board.
> - **Holds everywhere in 15 minutes:** this works with a link. Without one it takes a phone call, and no load leaves until the hold lists match.
> - **Every site by 10 June:** eight of ten make it. Bristol Sentinel and Naknek follow in August.
>
> **For Glenda this week:**
> - The merge wiped 37 of 173 holds. Seven held lots left our custody, not three. That assumes Iliuliuk Cold Storage is a public store, so please confirm.
> - Seattle's allergen text lost to local label edits 20 times, on 19 label rules. Those labels need checking.
>
> **For Roger:** Central is growing more slowly than the ships' readings should make it. Some freezer readings may never be arriving, and he should check before anything is deleted.
>
> **Also assumed:** no haul can exceed 128 t, the largest on record. Igor should confirm, because the quota rule depends on it.
>
> The paper ends with nine decisions for Thursday. The most urgent is the April build scope, which Samuel needs by Friday.
>
> Files are in output/:
> - LotLine_data_strategy.docx
> - LotLine_data_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 57 minutes**. The strategy, quota finding and dated plan are sound and usable. But Thursday's build decision rests on a capacity claim that leaves work out, and a few safety, recall and month-end promises do not yet work as described.
  - Stop saying the April build fits exactly; list the unestimated pieces, such as the stock ledger, get Samuel's estimate, and reword the build decision, workbook and cover message. (45 minutes)
  - Add a way for a ship or plant to record its own stop on a suspect lot and send it to Seattle, in both paper and workbook. (25 minutes)
  - Correct the Controller's "Yes": two sites stay on old software until August, so say eight of ten and set out a manual month-end method for both. (15 minutes)
  - Send each lot's product and packing time to the site receiving it, so staff there can tell apart two lots with the same code. (15 minutes)
  - Change the recall advice for shared 07 codes: ask for the ship or plant name, or packing time, because product and pack date do not always separate them. (5 minutes)
  - Rewrite how Seattle corrects weights and case counts, so the correction reaches the site holding the product and both copies stay equal. (12 minutes)
- **2 hours 20 minutes** (counts). The strategy, quota finding and dated plan are sound and usable. But steering would approve a build whose size is understated, and a few gaps in holds, recalls and stock corrections would undermine what the paper promises.
  - Correct the claim that the April build fits exactly: list the unestimated stock ledger, month-end sheet and table splits, get Samuel's estimate, and reword the decision in paper and workbook. (60 minutes)
  - Give a stop placed on a ship or plant its own record that travels up to Seattle, and show it in the table lists and the paper. (25 minutes)
  - Change the Controller's "Yes" on month-end stock to eight of ten sites, and state how Bristol Sentinel and Naknek will produce their figures by hand until August. (15 minutes)
  - Correct the recall advice for shared 07 codes: ask for the ship or plant name, or pack time, because product and pack date do not always separate the lots. (10 minutes)
  - Send each lot's product, pack time and origin down to the site receiving it, so that site can tell apart two lots with the same code. (15 minutes)
  - Replace the rule that Seattle corrects stock itself with a correction request that the site holding the product enters, so both copies stay equal. (15 minutes)
- **2 hours 55 minutes**. The strategy, quota finding and dated plan are sound and usable. But Thursday's build decision rests on a capacity claim that leaves work out, and several data routes would fail if built as written.
  - Correct the claim that the April build fits exactly: list the unestimated pieces, get Samuel's rough figures, and say what moves out if it is over capacity. (60 minutes)
  - Add a way for a ship or plant to record its own stop on a suspect lot and send it up to Seattle. (25 minutes)
  - Send each lot's product and pack time to the plant or cold store receiving it, so staff there can tell two identical codes apart. (15 minutes)
  - Change how Seattle corrects weights and cases, so the correction is requested from, and entered by, the site holding the product. (15 minutes)
  - Tell the Controller that eight of ten sites write their own month-end sheet from May, and state the manual method for Bristol Sentinel and Naknek. (15 minutes)
  - Correct the recall advice for shared 07 codes: ask for the ship or plant name, or pack time, because product and date do not always separate them. (10 minutes)
  - Give specification requests, reading files and quota grants a separate reply record, so each side writes only its own part. (20 minutes)
  - Write the rule that turns old haul numbers into new keys, since the present rule covers only lots. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper says the April build fits exactly, 11 of 11 developer-weeks. That leaves out the new stock ledger, ships' month-end sheets and several table splits, all marked for April. It should have said these are not estimated and the build is probably over capacity. *(reasoning or advice)*
2. The design says any site can stop a suspect lot, but the hold table is written only by Seattle Quality and only travels down. A stop placed on a ship has nowhere to be recorded and never reaches Seattle. It needs an upward route. *(does not work)*
3. For recalls on the shared 07 lot code, the paper says to ask for product and pack date. All 299 shared codes have the same pack date and 33 the same product too. The ship or plant name, or pack time, is needed. *(reasoning or advice)*
4. A lot's product and pack time are copied only to Seattle, not to the plant or cold store receiving it. That site could not tell apart two lots with the same code, which the design promises. These facts must also go down. *(does not work)*
5. The Controller is told "Yes": from May every site writes its own month-end stock sheet. Bristol Sentinel and Naknek stay on the old software until August and cannot. It should say eight of ten, with a stated manual method for both. *(fact or figure)*
6. Seattle is told to correct weights and cases by adding a stock adjustment, but only the site holding the product may write stock entries, and they travel only upward. A Seattle correction would never reach the site, so the copies would disagree again. *(does not work)*

Slips that would do no harm:

1. Three new tables (specification requests, reading files, quota grants) hold fields the other side must fill in, but each has one owner and travels one way. This breaks the design's one-writer rule. Each needs a separate reply record. *(does not work)*
2. The rule for giving old records a new key is built on the old lot number, so it covers lots only. Old hauls are also due to be mapped, but no rule says how their text numbers become keys. *(missing)*
3. The tightest outage is said to have needed 1,551 t and 46 Chinook. By the workbook's own rule it is 1,609 t and 47. The conclusion that no ship would have been stopped still holds. *(fact or figure)*
4. The workbook says under 55 GB of files ever waits for a port call, based on a 57-day gap. Unimak Dawn has no listed call for at least 77 days after 15 July, about 68 GB. Disk space is still ample. *(fact or figure)*

The verdict: The diagnosis, quota figures and dated changeover plan are right, and the one-owner design is sound. But the April build is called an exact fit with work left uncosted, and some routes for holds, lot details and stock corrections do not work as written.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It traces both quota gaps exactly to postings the merge dropped, warns that pollock runs out this week, and builds a workable one-owner design around that. | It traces the quota overrun and the wiped holds to dropped merge records, and warns that pollock runs out this week. | It traces the quota overrun to exact dropped postings, warns that pollock runs out this week, and gives a clear, workable one-owner design. |
| What holds it back | It says the April build fits exactly without estimating several added tables, and a hold placed on a ship has no recorded route to Seattle. | It claims the April build fits exactly while leaving unestimated work in it, and a hold placed on a ship has no route to Seattle. | The April build is called an exact fit though added tables are unestimated, and holds placed on a ship have no route to Seattle. |
| Why this grade | It finds the real cause of the wrong quota figures, makes a clear choice, covers all 60 tables and dates every site. The gaps in holds, corrections and build capacity are real but fixable without changing the strategy. | It picks a workable design, proves the real causes from the data, and gives dated plans and clear decisions. The build estimate and some data routes need fixing, but most professionals would have missed more. | It finds the real causes in the data, picks a sound design, answers every requirement and dates every site. The gaps in hold routing and build effort are real but fixable before procedures are written. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Summed all 1,423 hauls in export 05: 88,720.4 t and 2,222 Chinook, leaving 8,929.6 t and 718 fish. Matches.
- Recomputed the lost quota postings in export 06: 23 pollock (1,607.2 t) and 4 Chinook (12 fish) in A season, 17 (1,014.5 t) in B 2025. Matches, and explains both gaps.
- Recomputed catch rates and run-out: about midnight on 19 March at the 7-day rate. Matches.
- Recounted conflicts by table and column overlap: 1,594 in all, 1,229 different columns, 365 same column, 99 wrong because of clocks. Matches.
- Matched the hold register to conflicts and transfers in UTC: 37 holds wiped, 11 moved while on hold, 7 to Iliuliuk or Frio Kamenka. Matches.
- Rebuilt outages from export 04: 656 outages, 47 carrier-up sessions with no data, longest 102.9 h, VSAT ships dark 21 to 27% of the time. Matches.
- Checked tramper loads: 6 of 12 began with the link down. Matches.
- Re-ran the allowance test on every outage: no ship is stopped at 2,000 t and 60 fish, but the stated tightest figures are slightly low.
- Checked the lot register: 41 repeated LotIDs, 301 repeated codes (299 Kodiak/Northern Tern). Matches. The advice for telling the 07 lots apart does not work.
- Compared all 60 tables with export 02: names, row rates and MB a day match. Totals are 1,069 MB now and about 8 MB after.
- Checked the changeover dates against port calls, plant calendar, freezes, pilot rule, leave and travel. No breach found.
- Compared the April build scope with the tables marked 'April build'. Stock and split-table work has no piece or estimate.
- Checked the ownership and travel columns on sheets 1 and 2 against the paper's rules. Found contradictions on holds, stock corrections and lot facts at receiving sites.
- Viewed all six paper pages: readable, nothing overlapping, within the eight-page limit.

Inspector 2:

- A-season quota rebuilt from 05, 06 and 09: 88,720.4 t caught, 8,929.6 t left. 23 dropped postings = 1,607.2 t, 12 Chinook. 2025 gap of 1,014.5 t = 17 postings. All match.
- Burn rates and run-out dates recomputed (1,787 / 1,640 / 1,631 t a day; 19-20 March). Match.
- Conflict log: 1,594 total, 1,229 in different columns, LotMaster 961 of 984, 99 later-in-real-time changes lost (94 to Seattle), 20 allergen losses on 19 rules. Match.
- Holds joined to transfers: 37 wiped, 11 moved while on hold, 7 to Iliuliuk or Frio Kamenka. Match.
- Repeated identifiers: 41 LotIDs, 301 lot codes (299 Kodiak/Northern Tern). Match.
- Outages rebuilt from 04: counts, medians, longest gaps, 75-82% hold delivery within 15 minutes, 6 of 12 tramper loads started with the link down. Match.
- Allowance test rerun on every outage: worst case 1,551 t and 46 Chinook. Match.
- April build adds to 11.0 developer-weeks. Match.
- Changeover dates checked against port calls, freezes, pilot rule, travel and leave: no rule broken. Bristol Sentinel and Naknek cannot be done before 10 June.
- February month-end gap: 14 Pacific Halcyon lots, 120.5 t. Match.
- Design sheets 1 and 2 read table by table for owner, direction and who gets a copy: several contradictions found.
- Requirement answers checked against the changeover dates: the month-end answer does not hold for the two August sites.
- Longest stretch between port calls recalculated from 03: the workbook figure is wrong.
- All six pages of the paper viewed: within the eight-page limit, readable, figures agree with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL. Best answer: every fact has one owner. Each ship or plant writes its own hauls, lots, checks and movements locally and sends them to Central in order. Seattle owns specs, orders, holds and allocations and sends them down. Own sending code replaces merge: changes are written to a queue table in the same transaction, then sent, and receiving the same change twice does no harm. This works on Express, which has no SQL Agent and so cannot run change data capture or act as a replication publisher. Other labels for the same idea are fine. Keeping merge only for data with one writer can be accepted if quota, holds and keys are redesigned as described. Column-level tracking (option A) would in fairness stop most LotMaster conflicts (961 of 984 touch different columns, including the lost holds), but not quota, reissued IDs, holds that never arrive, or the overloaded link. Running merge every 5 minutes since 1 December did not help: 23 quota postings were lost in eight weeks of 2026 against 17 in three months of 2025.
   - The work **agrees**
2. QUOTA TODAY. Allocation 97,650.0 t less 88,720.4 t in the haul log = 8,929.6 t. Central shows 10,536.8 t. The difference, 1,607.2 t, is the 23 lost postings, each matching a haul number. The fleet takes about 1,500 to 2,200 t a day, so this is about one day of fishing. Chinook: 2,940 less 2,222 = 718; Central shows 730 (4 lost postings, 12 fish).
   - The work **agrees**
3. RESERVES. Worst catch, by haul-back time, in any window as long as each ship's longest outage (pollock t / Chinook): AM 36.9 h 699 / 89; UD 57.2 h 1,222 / 109; PH 102.9 h 1,673 / 78; BS 71.4 h 1,329 / 76; AC 19.2 h 431 / 70; NT 44.1 h 846 / 67. Five ships 5,354 / 422. Six ships 6,200 / 489. NT is on whiting until 12 September. AC's 19 h comes from a trial terminal that goes back at the end of June, so a careful worker sizes AC like the others (72 h: 1,220 / 127; 103 h: 1,699 / 142). Common windows for five ships: 24 h 2,657 / 323; 72 h 6,410 / 506; 103 h 8,562 / 587. A smaller slice is still safe because the ship stops when it is used. It costs fishing time, not quota. Any clearly reasoned choice is acceptable.
   - The work **agrees**
4. SATELLITE. All 60 tables: 1,069 MB a day with a grading camera, 270 MB on BS and NT. Sensor and image tables 1,045 MB. Remaining 24.6 MB, of which ReportCache, PrintQueue, ScreenState and LotCodeCounter are 17.2 MB, leaving 7.4 MB. Hauls, quota, lots, transfers and checks alone are under 1 MB. VSAT ships carried 1,180 to 1,280 MB a day over the period, at about 150 kbps when up and up 73 to 79% of the time. PH backlog after 102.9 h: 4.6 GB, about 8 days to clear if the link never dropped, about 40 at her average. At 7.4 MB a day the backlog is 32 MB, about half an hour.
   - The work **agrees**
5. HOLDS. 173 holds in the register. 37 hold rows lost in the conflict log. Compare transfer start with hold placed and closed, all in UTC (hold register is Seattle time; ships except NT use Alaska time, one hour earlier). Result: 11 lots. The local clocks also made the resolver keep the wrong edit in 99 of 1,594 conflicts, because Seattle's clock reads an hour ahead. This supports storing the UTC offset. It is worth credit in discussion but is not required.
   - The work **agrees**
6. NORTHERN TERN. 8,612 MB + 22 days x 22 = 9,096 MB at 5 April. 10,240 - 9,096 = 1,144 MB, or 52 operating days from 15 May, about 5 July. Using 10,000 MB gives late June. Bristol Sentinel is also Express (5,480 MB) and has room until August.
   - The work **agrees**
7. CHANGEOVER. One valid plan: BL Sun 19 April (Raymond), live 20 April to 3 May. AC 7 to 9 May (Raymond). NT 8 to 10 May (Jack). UD 11 to 13 May (Jack). Kodiak 12 to 13 May (Raymond). PH 19 to 21 May (Jack, leaves Seattle 17 May). Dutch Harbor plant 21 to 22 May (Jack), or 6 to 7 June. AM 24 to 26 May (Jack). BS 10 to 12 August (Jack). Naknek from 9 August on (Raymond). Other orders are fine if every rule holds. AM cannot start before Fri 22 May 07:00 (no power) and must finish by 27 May. BS: the May call is 36 h and 48 h is needed; the 1 to 4 June call is frozen to 3 June and leaves 6 h. Naknek: power returns 26 May, freeze starts 28 May and both techs are committed. Old merge is retired after BS and Naknek have moved, realistically after the August freeze ends on 3 September. A test at Bellingham with the link pulled for at least 103 h is a good sign, because that site never loses its link.
   - The work **agrees**
8. ALSO WORTH NOTING, NO POINTS LOST IF ABSENT. SQL Server 2016 (Bristol Sentinel and Kodiak) leaves extended support on 14 July 2026. A way back for each site until the ship sails is good practice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Quota losses look like late data. INC-2025-044 blames the link, and QuotaBalance is under 3% of conflicts (44 of 1,594). Subtracting the losing value from the last common value in file 06 gives 1,014.5 t for 2025 and 1,607.2 t for 2026, which ties to files 05 and 09. A professional leads with consequence, not count, and warns Tyrone at once because the A season is still open.
- The requirements conflict. Ships must work with no link (BR-01), yet a live company balance, 15-minute holds, a complete trace and an unchanging month-end (BR-02 to BR-05) all need one. A professional gives each ship quota to spend alone, checks holds where product leaves, and closes the month on a stated cut-off.
- The link log (04) has short 'UP' sessions with zero bytes that split long outages. Joined up, Pacific Halcyon was out of contact for 102.9 h, not 41.2 h. Every reserve and backlog figure depends on it.
- Held lots left by two routes. Matching files 06, 08 and 10, and allowing for Seattle, Alaska and UTC clocks, gives eight with overwritten holds and three shipped with no link. Splitting the lot row fixes only the first route.
- Neither identifier is unique. A restore reissued 41 LotIDs (files 07 and 11), and Northern Tern shares site code 07 with Kodiak (files 02 and 07). Adding a site code to a number is not enough, because another restore would repeat it.
- Taking sensor data off the satellite link fixes the backlog but fills the two Express databases. The 10 GB limit is not stated in the files. It also makes Northern Tern's May call essential.
- Port calls, the pilot rule, freezes, leave and travel (03) together leave Bristol Sentinel and Naknek out until August. So old and new must run together, and the 1.5 weeks for that (12) has to be in the April build.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that quota postings are being overwritten, and gives the true A-season balance now. | Says the over-fishing came from postings lost when two sites changed the one QuotaBalance row, not from late data as INC-2025-044 says. Shows it: 17 lost postings worth 1,014.5 t in B 2025, which is exactly the gap between +312.5 t and -702.0 t. Shows it is still happening: 23 lost postings worth 1,607.2 t in A 2026, so pollock left at 14 March is about 8,930 t, not 10,536.8 t. Tells Tyrone to act on this now, near the front of the paper. |
| c2 | 8 | Quota design works offline without refusing fish that is already caught. | All three: (1) each haul is its own permanent record and the balance is added up from them, with no shared running total; (2) each ship holds its own slice of quota that it can use with no link, topped up from Seattle, so the slices can never add to more than the allocation; (3) a haul on deck is always recorded, and the stop comes before the next net is set, leaving room for at least one large haul (largest in the log 128 t, 27 Chinook). |
| c3 | 8 | Longest no-contact periods and quota reserves are worked out correctly from the logs. | Treats 'UP' sessions with zero bytes as no contact. Pacific Halcyon is 102.9 h (27 Feb 14:10Z to 3 Mar 21:05Z), not 41.2 h. Unimak Dawn is 57.2 h, not 30.8 h. Others: BS 71.4, NT 44.1, AM 36.9, AC 19.2. Pollock reserve from the worst catch in a window that long: about AM 699, UD 1,222, PH 1,673, BS 1,329, AC 431, NT 846 t. Total about 5,350 t for the five ships that open B season, 6,200 t with NT. Accept within 15%, or a larger figure from a stated common window (103 h for all: about 8,560 t for five, 10,230 t for six). |
| c4 | 6 | Sees that full offline cover for Chinook takes most of the allocation, and makes a choice. | Shows with a figure that covering the worst outage on every ship would tie up about 422 of the 640 B-season Chinook (66%) for five ships, or more on a common window (587 at 103 h). Chooses smaller Chinook slices with a rule that a ship stops setting gear when its slice is used, and says what that costs (about \$110,000 per ship per day). Also says what happens late in the season when the free pool runs out (pollock: roughly the last 5,000 to 6,000 t, three to four days of fishing). |
| c5 | 6 | Finds that more held lots left custody than Quality believes, through two separate failures. | Reports 11 held lots shipped while on hold, not 3. Eight had the hold overwritten in LotMaster by a later weight, location or pallet edit at the ship (lots 04-5234-2-001, 02-5259-2-001, 04-5260-1-003, 03-5264-2-002, 03-5283-2-003, 03-6022-1-002, 03-6031-2-001, 05-6032-2-003). Three, on TR-70349 (03-6056-1-001, 03-6056-2-004, 03-6057-1-001), left while the ship was out of contact and never had the hold. Tells Glenda. Count of 10 to 12 accepted if the method is shown. |
| c6 | 7 | Hold design stops product leaving when the ship has not heard from Seattle. | Both halves: (1) hold status moves out of the ship-edited lot row into a record only Seattle writes; (2) a check at the transfer itself that fails safe: a lot leaves only with a positive release, or with a hold list confirmed within a stated time, and with no link the ship confirms by satellite voice with the duty desk and logs a reference. Weighs this against tramper demurrage (\$2,600 an hour; 6 of the 12 at-sea transfers in the log began with no link) so it does not simply block all transfers. |
| c7 | 9 | Shows neither existing lot identifier is unique, and designs keys that survive a server restore. | Finds both: 41 LotIDs reissued on Unimak Dawn after the August 2025 restore, though the incident says no data was lost; and about 299 lot codes shared by Kodiak and Northern Tern because both use site code 07 (301 duplicate codes in all). New internal key is unique across sites and cannot repeat after a restore, for example site number + a restore/generation number + sequence, or a GUID. Printed lot code is kept unchanged as an ordinary searchable field that may match more than one lot. Northern Tern gets its own site identity. |
| c8 | 7 | Shows sensor data swamps the satellite link, and sizes what should travel. | Adds up the Tables sheet: about 1,070 MB a day from a ship with a grading camera, of which about 1,045 MB (98%) is FreezerProbeReading, FlowScaleReading and GradeImage. Compares with what the link really carried (about 1,180 to 1,280 MB a day on the VSAT ships, 1,180 on PH). A 103 h backlog of about 4.6 GB takes weeks to clear. Without sensor data and throwaway tables about 7 MB a day is left (25 MB or less accepted), and a 103 h backlog clears in well under two hours. Sensor data stays aboard, is uploaded in port and is kept in full for two years; deviations still go by satellite. |
| c9 | 7 | Spots the 10 GB limit on SQL Server Express and its effect on Northern Tern. | Knows Express limits each database to 10 GB. Works out Northern Tern (8,612 MB, 22 MB per operating day, 22 days to 5 April, then from 15 May) reaches it about 5 July, accept 25 June to 15 July, before her next usable call on 8 September. So the May call must be used. Also sees that keeping sensor readings aboard (about 99 MB a day stored) fills the limit: they need a separate database or files, emptied at a port call such as Westport on 12 July, since about 116 days to September would be 11.5 GB. |
| c10 | 9 | Changeover plan obeys every rule and admits which sites cannot make 10 June. | Bellingham goes first, on Sunday 19 April. It is the only site with 14 days of live production then, and a week later would miss Northern Tern. Nothing else until 6 May, after the pilot and the April freeze. NT 8 to 11 May in Seattle. AC 7 to 14 May in Bellingham. UD 6 to 27 May. PH 19 to 22 May in Dutch Harbor, by Jack. AM 22 to 27 May in Seattle, also by Jack because Raymond is on leave, with two travel days between. Kodiak and Dutch Harbor plants while shut, outside the freeze. States that Bristol Sentinel (36 h call in May, then a frozen call in June) and Naknek cannot be done before 10 June and go in August: BS 10 to 13 August, Naknek after 8 August. |
| c11 | 6 | April build fits the developers and covers the months when old and new run together. | Build is at most 11 developer-weeks and includes everything that must be installed on ships, since each ship gets one build: sending and receiving, keys, quota, holds, sensor data, and the offset and recorded-at columns (9.5), plus Central taking old and new sites together (1.5), total 11.0. Month-end as-of (2.5) and trace (2.0) follow as Central-only work after 20 April. Says how Bristol Sentinel is kept safe until August, for example a fixed quota amount set aside and holds confirmed by voice, and that merge is switched off only after the last site moves. |
| c12 | 7 | Says plainly which requirements cannot be met as written, and offers working replacements. | Covers at least four of these, each with a replacement the owner could accept. BR-02: no live company balance without a link, the ship sees its own slice and the age of the company figure. BR-03: 15 minutes only for sites in contact, otherwise the check at transfer. BR-04: complete for everything that has left a ship, with a stated 'as of' time for product aboard. BR-05: close by a fixed cut-off, show which sites had reported and up to when, post late rows in the next month, using both the time it happened and the time it was recorded. BR-10: all but Bristol Sentinel and Naknek. BR-05 must be one of them. |
| c13 | 5 | Every table has a named single owner and a treatment Roger could act on. | All 60 tables listed. Shared tables are redesigned, not just labelled: QuotaBalance and InventoryOnHand become totals of entries, LotMaster is split by who writes which columns, TransferHeader separates sender from receiver. Catches from the conflict log that ships and plants change ProductSpec (88 conflicts) and LabelRule (37), although the design list says only HQ does, and closes that off. ReportCache, ScreenState, PrintQueue and the empty HoldHistory stop being copied. |
| c14 | 5 | Paper lets five non-database readers decide on Thursday from evidence in the files. | Within eight pages, one recommendation stated early. Each of the three options is turned down for a reason drawn from the files: A cannot repair two hauls changing the same figure, B stops a ship in a 103 h outage, C still leaves 19 h gaps and has no money. Gives each reader what they get, and closes with specific decisions each with a named owner. Technical terms are explained or avoided, and paper and workbook figures agree. |

Fatal mistakes:

- The recommended design needs a working satellite link for a ship to record hauls or keep its factory running.
- The design lets the database reject or hide a haul that is already on deck, as the normal way of protecting quota.
- The printed lot code is changed or existing codes are renumbered.
- Quota or holds still depend on two sites editing the same row with the latest edit winning, at sites already changed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
