# Recommend new servers for 92 grocery stores

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3479

> **O\*NET task:** Recommend new equipment or software packages.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | The worker picks which servers a regional grocery chain should buy for its stores, and defends the choice, cost and schedule to a capital committee. |
|:---|:---|
| Employer (invented) | Tessler Markets, Spokane, WA |
| To hand over | Word memo of up to four pages and an Excel workbook with a line per store |
| Time a person needs from scratch | **45 hours** (three estimates: 38, 45, 46) |
| Left for a person after the AI | **1 hour 35 minutes**, so 96.5% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 35 minutes, 3 hours 20 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Edwards <theresa.edwards@tesslermarkets.com>  
> **To:** Yuki Woods <yuki.woods@tesslermarkets.com>  
> **Date:** Monday, October 12, 2026, 8:41 AM  
> **Subject:** Store servers: what are we buying?
>
> Morning Yuki,
>
> Ok, it's finally time. The servers in our 92 store back rooms are seven or eight years old and I need your call on what we replace them with. Capital committee meets October 27 and I'd like to walk in with one recommendation, not a menu.
>
> We have three proposals: Cobalt Ridge, Stillwater and Altamont. Mix and match if that's what makes sense. After the summer he's had, Steven wants two servers in every store and figures that puts an end to the outages. He'll be in the room, so tell me plainly what he'd be getting for the money.
>
> The ceiling is \$1.75 million, all in. That covers everything we'd have to pay for to do this and run it for five years: hardware, licenses, support, install, electrical, plus whatever it costs to keep the old setup going until we get to each store. Before sales tax, Tax handles that separately. There isn't a second pot, so if something has to give, tell me what and why.
>
> What I need from you:
>
> 1. A memo to the capital committee, from me, as a Word file. Four pages tops. What we buy and from whom, how many, which stores get what, the cost, when it happens, and why not the other options. Nicole Pierce from Finance will read every line. Most of the others won't know a hypervisor from a hair dryer.
> 2. An Excel workbook behind it, with a line for every store showing what it gets and what it costs, plus your sizing and the total. Leave the formulas live so Nicole can poke at it.
>
> Everything I have is in the folder. The performance pull is from stores 91, 105 and 145, one of each format. Gerald says those three are typical, so go with them for the rest. Everyone's heads down on holiday prep, so if you have to assume something, just say so in the memo.
>
> Could you get it to me by end of day Wednesday the 21st? Then I have time to read it before I have to defend it.
>
> Thanks a bunch,  
> Theresa
>
> Theresa Edwards  
> Director, Store Systems  
> Tessler Markets

Files that came with it ([all of them as text](inputs-as-text.md)):

- [back\_room\_survey\_2026.xlsx](inputs/back_room_survey_2026.xlsx) · Excel workbook, 11 KB
- [front\_end\_volume\_by\_week.csv](inputs/front_end_volume_by_week.csv) · CSV table, 10 KB
- [microsoft\_licenses\_and\_prices.xlsx](inputs/microsoft_licenses_and_prices.xlsx) · Excel workbook, 7 KB
- [proposal\_altamont\_hiveedge.pdf](inputs/proposal_altamont_hiveedge.pdf) · PDF, 4 KB
- [proposal\_cobalt\_ridge\_CR-26-1187.pdf](inputs/proposal_cobalt_ridge_CR-26-1187.pdf) · PDF, 5 KB
- [proposal\_stillwater\_Q-40871.pdf](inputs/proposal_stillwater_Q-40871.pdf) · PDF, 5 KB
- [store\_app\_platform\_support.docx](inputs/store_app_platform_support.docx) · Word document, 37 KB
- [store\_list\_2026-10.xlsx](inputs/store_list_2026-10.xlsx) · Excel workbook, 13 KB
- [store\_outage\_log\_FY24-FY26.xlsx](inputs/store_outage_log_FY24-FY26.xlsx) · Excel workbook, 24 KB
- [store\_recovery\_standard\_v2.1.docx](inputs/store_recovery_standard_v2.1.docx) · Word document, 38 KB
- [store\_vm\_inventory\_2026-10-05.csv](inputs/store_vm_inventory_2026-10-05.csv) · CSV table, 44 KB
- [vm\_perf\_3stores\_sep2026.csv](inputs/vm_perf_3stores_sep2026.csv) · CSV table, 1.0 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [capital\_committee\_memo.docx](output/capital_committee_memo.docx) · Word document, 43 KB
- [store\_server\_workbook.xlsx](output/store_server_workbook.xlsx) · Excel workbook, 138 KB

capital\_committee\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="capital_committee_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="capital_committee_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The committee memo (four pages, from you) and the Excel workbook behind it are ready.
>
> **The call:** buy 115 servers, all from Stillwater, for **\$1,695,224**. That leaves \$54,776 of the \$1.75 million as contingency.
> - **23 stores get two servers.** The drive plus the data reload takes too long there to meet the 6-hour recovery standard with one.
> - **66 stores get one server,** backed by a spare at each depot. 31 of them also get a local backup unit.
> - **Stores 10, 83 and 142 get nothing new.** They close by June 30.
>
> **For Steven:** two servers everywhere comes to \$2.77 million, about \$1.02 million over the ceiling, and it wouldn't end the outages. I re-sorted all 189 tickets by what the technicians found:
>
> | | Outages | Broken server | Worn-out UPS battery |
> |---|---|---|---|
> | Three years | 189 | 24 | 41 |
> | This June to August | 27 | 1 | 12 |
>
> The plan replaces every battery on a schedule for \$46,230. I'd walk him through this before the 27th.
>
> **Cobalt Ridge:** their \$1.73 million quote looks like it fits, but it has the wrong Windows edition for their design. Corrected and all in, it's about \$3.1 million. That rests on Microsoft's published rules, so have Cobalt confirm it in writing.
>
> **To settle before the 27th:**
> 1. **Will RxCore support our current Windows version after January 12 if we buy Microsoft's paid updates?** I assumed yes. If not, the workaround could use up to \$41,691 of the contingency.
> 2. **Will Steven sign an exception for the three closing stores?** The standard requires it before we commit money.
> 3. **Can we swap old batteries during the holiday freeze?** 32 packs are more than four years old. If not, we start January 4.
> 4. **Do operating budgets cover the costs I had no price for?** These are repair cover on the old servers, their disposal, crew overtime, and any vendor charges for the Windows upgrade. I assumed they do; if not, they come out of contingency.
>
> I sized from Gerald's three stores as you asked, but scaled up to Thanksgiving week because the performance pull was from September.
>
> In the workbook, Nicole can type 1, 2 or 3 in the yellow column on the Recovery tab to change what a store gets, and the costs follow. She can filter the Stores tab but shouldn't sort it. The install dates are typed in and won't move on their own.
>
> Files are in output/:
> - capital_committee_memo.docx
> - store_server_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The recommendation, store list and costs hold up and are clearly argued. But the memo relies on money the request said does not exist, and understates two risks the committee and Steven should hear before deciding.
  - Stop telling the committee that other budgets will pay for old-server repair cover, disposal and overtime; estimate them and charge them to the contingency in memo and workbook. (40 minutes)
  - Tell Steven and the committee plainly that a one-server store restores from last night's backup and can lose that day's data, while paired servers keep a live copy. (15 minutes)
  - Correct the claim that one store might briefly pass the load limit: seven stores could, the busiest repeatedly. Say what will be done, in memo and workbook. (25 minutes)
  - Add to the memo the small helper machine that paired servers need in Tessler's data center, with an owner and a date before the January 4 pilot. (10 minutes)
  - State in the memo that the shelf label vendor has not confirmed support for the new server platform, and that written confirmation is needed. (5 minutes)
- **1 hour 35 minutes** (counts). The recommendation, costs and store-by-store plan hold up. But the memo relies on money Theresa said does not exist, understates a capacity risk, and leaves out a drawback Steven could raise in the room.
  - Stop telling the committee other budgets will pay for old-server repair cover, disposal and overtime; estimate these costs and show them coming out of the \$1.75 million. (40 minutes)
  - Correct the statement that one busy store might overload its server for one half hour: seven stores would pass the limit, some repeatedly. Fix the workbook notes too. (25 minutes)
  - Tell the committee that a one-server store is restored from last night's backup and can lose that day's data, which a second server would prevent. (15 minutes)
  - Add the small helper machine that paired servers need in Tessler's data center to the plan, with an owner and a date before the January 4 pilot. (10 minutes)
  - State in the memo that the shelf label vendor has not confirmed it supports the new server platform, and that written confirmation is needed. (5 minutes)
- **3 hours 20 minutes**. The recommendation, store-by-store costs and outage analysis are sound and usable. But the memo moves some costs outside a budget meant to cover everything, and leaves out a data-loss risk the committee should weigh.
  - Estimate repair cover on the old servers, their disposal and crew overtime, and put them inside the \$1.75 million instead of sending them to operating budgets. (1 hour 30 minutes)
  - Tell the committee that a one-server store is rebuilt from last night's backup and could lose that day's data, while a two-server store would not. (30 minutes)
  - Correct the memo and workbook on busy stores: seven, not one, could pass the 75% load limit by 2031, and say what will be done about them. (35 minutes)
  - Add the small 'witness' machine that paired servers need in Tessler's data center to the plan, with an owner and a date before the January 4 pilot. (15 minutes)
  - State in the memo that the shelf label vendor has not confirmed support for the new server platform, and that written confirmation is needed. (10 minutes)
  - Decide whether store 27, which has a logged breaker trip on a shared circuit, gets a new \$1,850 circuit, then update the workbook and memo figures. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the committee that operating budgets will pay for repair cover on the old servers, their disposal and crew overtime. The request said the \$1.75 million covers everything and there is no second pot, so these belonged inside it. *(reasoning or advice)*
2. The case against two servers everywhere counts only hours down. It never says a one-server store is rebuilt from last night's backup and can lose that day's data, while a pair keeps a live copy. *(missing)*
3. The memo says one busy store could pass the 75% load limit in one half hour, and the workbook says 'nothing changes'. The same test puts seven stores over, and the busiest passes it repeatedly. *(fact or figure)*
4. Paired servers need a small 'witness' machine running in Tessler's own data center, according to the supplier's quote. The plan never mentions it, though the first pair goes live in the week of January 4. *(missing)*

Slips that would do no harm:

1. The workbook justifies new circuits by citing three breaker trips, but none of those three stores gets one. Store 27 has a single circuit and a logged trip shared with the break room microwave, yet is neither funded nor flagged. *(reasoning or advice)*
2. The shelf label software's vendor does not say whether it supports the new server platform. This is noted only in the workbook, although the request asked for assumptions to be stated in the memo. *(missing)*
3. The memo says pharmacies go first, but the schedule places several stores without a pharmacy ahead of the last pharmacy stores. The stated May 8 finish for pharmacies is correct. *(wording)*
4. The workbook's check on the busiest one-server store skips the 31 one-server stores that also get a backup unit. Today's results are right, but changing a store's plan could make the check understate the load. *(does not work)*

The verdict: A sound, well-priced plan under the ceiling that shows clearly why two servers everywhere would not end the outages. It wrongly assumes another budget pays some costs, omits the data-loss difference and a required data center machine, and understates how many stores could run hot.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It gives one costed, store-by-store recommendation under the ceiling and shows from re-sorted outage tickets why two servers everywhere would not end outages. | It gives one affordable plan that meets the recovery standard store by store, and uses re-sorted outage tickets to answer Steven plainly. | It gives one costed recommendation under the ceiling, tested store by store against the recovery standard, and answers Steven with re-sorted outage evidence. |
| What holds it back | It assumes operating budgets will cover old-server repairs, disposal and overtime, although the request said there is no second pot of money. | It pushes unpriced repair cover, disposal and overtime onto operating budgets despite "no second pot", and never mentions same-day data loss at one-server stores. | It assumes operating budgets will pay for old-server repair cover, disposal and overtime, though the request said there was no second pot. |
| Why this grade | It catches the traps in the supplier quotes, ties each store's equipment to the recovery rule and answers Steven plainly. The unpriced costs, data-loss point and missing witness machine need fixing, but none overturns the recommendation. | It catches the costly traps: wrong Windows edition, unsupported software, missing licenses and worn batteries. It fits the budget with a live workbook. The gaps are real but mostly disclosed or quickly fixed, and most professionals would miss more. | It catches the hidden licence costs, unsupported software and misfiled outage tickets that many would miss, and the workbook is live. The unpriced costs and unmentioned data loss are real gaps, but fixable before the meeting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the recovery test for all 92 stores from VM data, circuit speed, drive time and the standard. I get the same 23 two-server stores. Only store 136 differs (one server vs one server plus backup unit), and that follows the author's stated half-hour margin.
- Compared every Store data row with the store list, VM inventory and back room survey: no differences.
- Recalculated the workbook in LibreOffice: total \$1,695,224.40, all checks OK, no formula errors. Forced store 105 to two servers and costs followed on the Summary tab.
- Traced unit prices, 274 Windows licenses, 4,562 device CALs, 92 ESU, 201 battery packs, 62 USB boxes and 17 circuits: all agree with the sources.
- Re-sorted all 189 outage tickets independently: 24 server, 41 battery, 52 network, 42 software, 16 utility, 14 other. Hours and June-August counts match the memo.
- Recomputed half-hour CPU peaks for stores 91, 105 and 145 from the raw performance file: the Perf peaks tab matches, and the holiday multiples 1.34, 1.43 and 1.47 are right.
- Re-ran the 'busier store' stress test for every one-server Community store, not just the top one: seven exceed the 75% limit, not one.
- Checked the schedule: 89 stores once each, no crew over three nights a week, freeze weeks empty, pharmacies done in the week of May 3.
- Checked the Cobalt Ridge, Altamont and Stillwater comparison totals and the Datacenter edition correction: they hold.
- Searched the memo, workbook and message for the cluster witness Stillwater requires: no mention.
- Viewed memo pages 1, 2 and 4: readable, and the memo is four pages.

Inspector 2:

- Rebuilt recovery time for all 92 stores from drive time, data, circuit speed and section 3 of the standard: groups of 23 / 31 / 35 / 3 all match. Store 136 gets its backup unit from the stated half-hour margin rule.
- Recalculated every store's cost independently: each line matches, and the total is \$1,695,224.40. Quantities, unit prices, circuits, licenses and CALs agree with inputs/.
- Compared Store data, Weekly volume, Perf peaks and the outage ticket data with the source files: no differences.
- Read all 189 resolution notes against the re-sort: 24 server, 41 battery, 52 network, 42 software, 16 utility and 14 other hold. So do 1 and 12 for June to August, and 632 cut to 92 hours.
- Redid the sizing from the raw performance pull with the holiday multiple and 2% growth: E-8 and E-16 choices hold on the three sample stores.
- Ran the sales-based stress test on every one-server Community store: 7 of 32 pass 75%, not just the busiest.
- Recalculated the workbook with plan overrides and changed growth, utilization, data size and store status: totals and checks respond, no formula errors.
- Checked the options table: Stillwater pairs, Cobalt Ridge with Datacenter edition, Altamont and single-server totals all reproduce.
- Checked the schedule against freeze dates, crew limits, lead times and the pilot rule: 112 nights, no breaches. The order is not strictly pharmacies first.
- Viewed all four memo pages and the workbook page images: within four pages, readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE PLAN. Stillwater only. 89 stores get new equipment; three are closing in 2027 (10 Yakima, 83 Spokane, 142 Kellogg) and get security updates only. RECOVERY TIME. One server = 2.5 hours + drive + restore. Restore hours over the circuit = GB x 8,000 / (Mbps x 0.8) / 3,600. Restore hours from a local backup unit = GB / 360. Limit 6 hours with pharmacy or fuel, else 12. Example, store 36 Yakima: 827 GB, 2.3 hours from a local unit, total 6.4, so it needs two servers. Example, store 45 Ellensburg: 5.7 hours with a local unit, so one server is enough. No store is within 15 minutes of the limit. RESULT. Two servers (23): 3 Butte, 4 Lewiston, 5 East Wenatchee, 6 Lewistown, 7 Baker City, 13 Sandpoint, 32 Wenatchee, 33 Havre, 36 Yakima, 41 Kalispell, 52 Great Falls, 54 Dillon, 55 Kalispell, 60 Grangeville, 63 Moses Lake, 76 Helena, 91 Libby, 95 Whitefish, 110 Great Falls, 114 Orofino, 126 Omak, 135 Bozeman, 141 Billings. One server with local backup unit (30): 11, 20, 23, 24, 25, 28, 39, 42, 45, 58, 59, 61, 67, 72, 75, 78, 82, 85, 87, 102, 104, 111, 113, 119, 120, 122, 130, 140, 145, 147. One server restoring over its circuit (36): all other continuing stores. MODELS. E-8: 72 servers (60 one-server stores, 6 small two-server stores x 2). E-16: 40 servers (6 one-server Marketplace, 9 two-server Community x 2, 8 two-server Marketplace x 2), plus 3 spares = 43. 115 servers in all. SIZING (GHz). Neighborhood: combined peak 4.5, holiday factor 1.34, holiday peak 5.6. Community: 11.6, 1.43, 15.3. Marketplace: 16.1, 1.47, 21.5. Adding separate peaks gives 8.4, 22.1 and 30.4, which is the wrong method. Capacity: E-8 24.0, or 18.0 in a pair after the holdback; E-16 43.2, or 37.8 in a pair; plan to 75%. Memory and disk do not limit the choice. COST. Servers \$753,680; MirrorStor \$75,900; local backup units \$41,400; second UPS \$19,780; circuits \$18,500; USB devices \$13,330; install \$101,800; batteries in all 89 stores \$20,470; Windows Standard 274 x \$1,069 = \$292,906; device access licenses 4,562 x \$38.20 = \$174,268; three E-16 spares \$26,070; security updates 92 x \$1,180 = \$108,560. Total \$1,646,664, leaving \$103,336. PER STORE, before spares and security updates: one-server stores about \$9,900 to \$18,400; two-server stores about \$22,600 to \$35,400. COMPARISONS, same full cost basis. Two servers everywhere, Stillwater: about \$2.72 million. Two servers everywhere, Cobalt Ridge with Datacenter: \$2,585,450, or about \$2.87 million with access licenses and updates. One server everywhere: about \$1.27 million, but 23 stores miss the standard. The mix with E-16 in every store: about \$1.87 million, over the ceiling. Altamont is cheapest but StoreLink and RxCore do not support its KVM hypervisor. OUTAGES by resolution notes, of 189: network 52, UPS and rack power 47 (41 of them batteries), software 42, server hardware 24, utility 16, other back room causes 8. SCHEDULE. 66 x 1 + 23 x 2 = 112 nights, two crews x 3 nights = 6 a week. Servers arrive from late December, pilots start January 4, main rollout from about January 25, finish about the end of June 2027; a slip to July or August is acceptable, and all must be done before the November 1, 2027 freeze. Doing pharmacy stores early is a plus, because RxCore supports Windows 2016 only until Microsoft support ends. ACCEPTABLE ALTERNATIVES. Local backup units in all one-server stores (+\$49,680) or also in two-server stores; batteries only where the pack is over about four years old; more than three spares; updates left out for a few stores converted by January 12 or for the store closing March 31; staying on Windows Server 2022 through downgrade rights, at the same license cost. Asking Steven for written exceptions at a few borderline stores is acceptable if they are named and the approval is shown as still needed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cobalt Ridge's quote looks like the only way to give every store two servers under the ceiling (\$1,727,760). It uses Storage Spaces Direct but lists Windows Server Standard. That feature exists only in Datacenter edition. Nothing in the files says so. A professional reprices it and rules it out.
- Whether one server is enough depends on recovery time, which needs four files put together: the standard, drive times and circuit speeds in the store list, and data per store in the virtual machine inventory. Restoring over the store circuit is often the slow part. A \$1,380 local backup unit saves 30 stores from needing a second server that costs far more.
- Microsoft costs sit in no proposal. A professional adds stacked Standard licenses on both servers of a pair, new 2025 device access licenses (the owned ones are 2016 without Software Assurance), and a year of security updates, because Windows Server 2016 support ends January 12, 2027 and the holiday freeze blocks installs until January 4.
- Sizing: adding up each virtual machine's own peak oversizes, because labels and backups peak at night and registers at 5 p.m. Using September as it stands undersizes, because Thanksgiving week is 34% to 47% busier. MirrorStor's 2-core holdback then pushes two-server Community stores up a model, while one-server Community stores stay on the small one.
- The fuel controller needs a USB key. The move from VMware to Hyper-V removes USB pass-through, so all 43 fuel stores need a network USB device server, including those with one server.
- The outage log's intake category blames 'Server' for 104 of 189 tickets. The notes show 24 were server hardware, and 47 were UPS or rack power. A second server on the same UPS and breaker would have gone down too. Server hardware is still about half of all hours down (632 of 1,208), mostly from waiting for parts, which depot spares address.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends a mix: two servers only where recovery needs them, one server elsewhere, and says what Steven gives up. | One clear recommendation built on Stillwater equipment: two servers in roughly 20 to 26 stores and one server in the other 63 to 69. Says openly that two servers in every store does not fit under \$1.75 million once everything is priced (about \$2.5 to \$2.9 million) and that this is what gives. |
| c2 | 10 | The two-server stores are those that cannot meet the recovery standard with one server. | Works out recovery time per store (2.5 hours fixed + drive + data divided by restore rate) and gives two servers to these 23 stores: 3 Butte, 4 Lewiston, 5 East Wenatchee, 6 Lewistown, 7 Baker City, 13 Sandpoint, 32 Wenatchee, 33 Havre, 36 Yakima, 41 Kalispell, 52 Great Falls, 54 Dillon, 55 Kalispell, 60 Grangeville, 63 Moses Lake, 76 Helena, 91 Libby, 95 Whitefish, 110 Great Falls, 114 Orofino, 126 Omak, 135 Bozeman, 141 Billings. Up to two differences are fine if explained. |
| c3 | 7 | One-server stores are backed by depot spares, plus local backup units where the circuit is too slow. | Buys at least one spare server for each of the three depots, able to run the largest one-server store it covers, and puts local backup units (LB-4) in the roughly 30 one-server stores that miss the standard when restoring over their circuit. Putting them in all 66 one-server stores is also fine if the extra \$50,000 or so is acknowledged. |
| c4 | 8 | Spots that Cobalt Ridge's quote has the wrong Windows edition and reprices it. | States that Storage Spaces Direct needs Windows Server Datacenter edition on both servers, while the quote lists Standard. Corrected price is about \$29,050 per store instead of \$18,780, or about \$2.6 million for 89 stores before access licenses and old-server cover, so the quote that seems to fit the ceiling does not. |
| c5 | 8 | Counts Windows Server Standard licenses correctly for each store. | Each 16-core Standard license covers two Windows virtual machines; Linux ones and powered-off copies are not counted; an 8-core server still needs a 16-core license; both servers in a pair are licensed for all the store's Windows machines. So 2 licenses per server for 3 or 4 Windows machines, 3 for 5. Total for the 23/66 mix: 274 licenses, about \$293,000. Scale if the mix differs. |
| c6 | 6 | Budgets new Windows Server 2025 client access licenses, by device. | Says the 2016 access licenses owned (no Software Assurance) do not cover servers running 2025, and buys Device licenses for about 4,562 devices in the 89 stores at \$38.20, about \$174,000. Device is chosen because shifts share equipment and there are more employees (8,654 in stores) than devices. |
| c7 | 7 | Pays for security updates on old Windows 2016 servers until each store is replaced. | Knows Windows Server 2016 support ends January 12, 2027, sees that almost no store can be converted by then, and budgets year 1 Extended Security Updates for about 88 to 92 stores at \$1,180, about \$104,000 to \$109,000. The three closing stores are included because they still trade after January 12. |
| c8 | 10 | Sizes servers on combined holiday peak, with either server of a pair able to carry the store. | Adds the virtual machines' processor use at the same moment, not each one's separate peak, then raises the register part (POS01) to Thanksgiving-week volume. Holiday peaks about 5.6, 15.3 and 21.5 GHz for Neighborhood, Community and Marketplace (within 15%). Concludes: E-8 for Neighborhood and one-server Community; E-16 for Marketplace; E-16 for two-server Community, because MirrorStor takes 2 cores and an E-8 would run at about 85%. |
| c9 | 7 | Solves the fuel controller's USB license key problem in every fuel store. | Explains that Hyper-V cannot pass a USB key through to a virtual machine (and a key plugged into one server would not follow a failover), and buys a network USB device server (NU-2, \$310) for all 43 continuing fuel stores, about \$13,300. |
| c10 | 6 | Gives each server in a two-server store its own battery unit and its own electrical circuit. | Adds a second UPS at every two-server store and a second circuit at those with only one (10 of the 23: stores 5, 7, 32, 41, 54, 60, 91, 114, 126, 141), about \$38,000 in total. Reason given: two servers on one UPS or one breaker fail together. |
| c11 | 7 | Tells the committee what a second server would and would not have prevented, using the outage log's resolution notes. | Reads the notes instead of the intake category. About 24 of 189 outages (13%) were server hardware, though the desk filed 104 as 'Server'. UPS and back room power caused about 47. In June to August 2026, 1 of 27 was server hardware and 17 were UPS or power. Says second servers will not end the outages and funds replacement UPS batteries. Counts within 4 are fine. |
| c12 | 6 | The all-in five-year total is complete and under \$1.75 million, with money left for surprises. | Total between about \$1.58 and \$1.72 million (reference \$1,646,664, leaving about \$103,000 or 6%), covering servers, storage software, backup units, spares, UPS, batteries, circuits, USB devices, install, Windows licenses, access licenses and old-server updates. Buys nothing new for the three closing stores. Workbook and memo agree. |
| c13 | 4 | The schedule works within lead times, freeze dates and two crews. | Order right after October 27 and before Stillwater's November 30 expiry; pilots in two stores from January 2027; about 112 install nights at 6 a week, pausing for the March and May freezes; done about mid-June to late July 2027. No installs from November 2 to January 3. |
| c14 | 4 | A committee member with no technical background could decide from the memo's first page. | First page states what to buy, from whom, how many, the total against the ceiling and what is being given up. Technical terms are avoided or explained in a few words. Reasons for rejecting the other options are in plain business language. |

Fatal mistakes:

- Recommends Cobalt Ridge pairs in every store at the quoted price, so the committee approves a system that cannot be built with the licenses priced.
- Recommends Altamont HiveEdge for the registers or pharmacy, which those vendors will not support on its hypervisor.
- Recommends a plan whose own full cost is over \$1.75 million without saying so.
- Gives no single recommendation, or no store-by-store list of what each store gets.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
