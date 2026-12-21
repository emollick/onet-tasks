# Build the Tuesday position and margin watch

[All jobs](../../../README.md) › [Sales](../../README.md) › [Securities, Commodities, and Financial Services Sales Agents](../README.md) › everyday assignment for O\*NET task 23193

> **O\*NET task:** Monitor markets or positions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Mark every client futures and options position to today's settlements, find margin shortfalls under current and new rates, and build the brokers' morning call list. |
|:---|:---|
| Employer (invented) | Vermilion Prairie Futures, LLC (introducing broker), Lafayette, LA |
| To hand over | Excel workbook with three tabs: call list by broker, accounts, positions |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **26 minutes**, so 93.3% of a person's time is saved (three judges: 25 minutes, 26 minutes, 26 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Hussain <khussain@vermilionprairiefutures.com>  
> **To:** Benjamin Carter <bcarter@vermilionprairiefutures.com>  
> **Date:** Tuesday, August 18, 2026, 2:56 PM  
> **Subject:** FW: Monday's STN run and the rate change
>
> Ben,
>
> Well, that was a day. Rice, feeders and gas all moved, and now Stannard's raising margin on all three tomorrow night. I don't want to wait on the overnight run to find out who's in trouble. Can you put the position watch together off today's settles and have it on the brokers' desks before they get in tomorrow?
>
> One Excel workbook, three tabs:
>
> 1. **Calls.** Who Reggie, Theresa and Aaron each need to phone tomorrow, in order, with the phone number, what it's about, how much money and by when. Give each broker his or her own section and make it print clean. They'll carry it around.
> 2. **Accounts.** Everybody, marked to today's settle: where they stand on margin tonight, and where they'd stand Wednesday night on the new rates if prices sit still and nobody sends money.
> 3. **Positions.** Every open position at today's settle, with the open profit or loss, the date they have to be out or it expires, and any watch level that got hit today.
>
> For the calls, go out through Friday, September 4 on dates. Our desk rules are in the folder if you need them.
>
> Thanks, bud.  
> Kathleen
>
> ---------- Forwarded message ----------  
> **From:** Marisol Stephens <mstephens@vermilionprairiefutures.com>  
> **To:** Kathleen Hussain  
> **Date:** Tuesday, August 18, 2026, 2:47 PM  
> **Subject:** Monday's STN run and the rate change
>
> Kathleen, Monday's equity run and open positions are in the folder, plus today's settles and Stannard's notice. Nobody has traded since that run, so the positions are still good. The only money in today was a \$10,000 wire from Anse La Butte. STN confirmed it at 11:20, and it's not in Monday's numbers.
>
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [STN\_equity\_run\_20260817.csv](inputs/STN_equity_run_20260817.csv) · CSV table, 3 KB
- [STN\_margin\_notice\_26-041.pdf](inputs/STN_margin_notice_26-041.pdf) · PDF, 4 KB
- [STN\_open\_positions\_20260817.csv](inputs/STN_open_positions_20260817.csv) · CSV table, 7 KB
- [clients\_and\_watch\_levels.xlsx](inputs/clients_and_watch_levels.xlsx) · Excel workbook, 10 KB
- [contract\_dates\_2026.xlsx](inputs/contract_dates_2026.xlsx) · Excel workbook, 7 KB
- [desk\_rules\_position\_watch.docx](inputs/desk_rules_position_watch.docx) · Word document, 37 KB
- [settlements\_20260818.xlsx](inputs/settlements_20260818.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Position\_Watch\_2026-08-18.xlsx](output/Position_Watch_2026-08-18.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The position watch is ready, with Calls, Accounts and Positions tabs marked to today's settles. Each broker's calls print on one letter page.
>
> Seven accounts are on call tonight for \$66,316.40. On Wednesday night's new rates, with prices still and no money in, that becomes nine accounts and \$107,276.45.
>
> | Account | Broker | Owes now | With new rates | Due at 2:00 PM |
> |---|---|---|---|---|
> | Maurice Feed & Supply | Reggie | \$4,895.79 | same | **Late** since Mon 8/17 |
> | Atakapa Trading | Aaron | \$785.35 | same | **Late** since Tue 8/18 |
> | Anse La Butte | Theresa | \$36,939.88 | \$51,339.88 | Wed 8/19 |
> | Prairie Hayes | Reggie | \$14,717.92 | \$22,717.92 | Wed 8/19 |
> | Vermilion Backgrounders | Aaron | \$5,977.12 | \$11,977.12 | Wed 8/19 |
> | Cote Gelee | Theresa | \$2,281.09 | \$8,281.09 | Wed 8/19 |
> | Jessica Kaplan | Aaron | \$719.25 | \$2,039.25 | Wed 8/19 |
> | Crowley Basin | Reggie | none yet | \$3,611.45 | Thu 8/20 |
> | Carencro | Aaron | none yet | \$1,628.60 | Thu 8/20 |
>
> For the first seven, the amount the new rates add is due Thursday if they meet tonight's call on time.
>
> **Know before the brokers start dialing**
> - **Maurice:** Stannard can liquidate without asking us starting tomorrow. For Atakapa, that starts Thursday.
> - **Anse La Butte:** today's \$10,000 wire met Monday's \$7,819.88 call, so I show tonight's as a new call. If Stannard treats it as the old one, it's already late, so have someone confirm that first thing.
> - **Cote Gelee:** their short Sept gas 3.15 calls are in the money and expire Wed 8/26. If assigned, they're short 10 Sept gas with only Thu 8/27 to get out.
> - **Estherwood:** Monday's call came off on today's settle.
>
> **My judgment calls**
> - The desk rules don't say where to rank accounts that only go on call Wednesday night. I put them after new calls and before dates.
> - Jessica is only \$119.25 under maintenance. Her call is to initial, which puts it over Stannard's \$500 minimum, so I show it as a call.
> - Mermentau's Sept rice shorts have no out-by date because of the delivery letter. They're on Reggie's list only because their watch level hit.
>
> These are our numbers ahead of Stannard's overnight run. Have the brokers check the dollars against it before they call. The dollar columns on Calls update from the other tabs, but the wording doesn't.
>
> The workbook is `output/Position_Watch_2026-08-18.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 26 minutes | 3 | 0 |
| Without it | 29 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The margin figures, phone numbers and call order hold up. But three gas customers would be given exit dates later than the firm's own rules allow, and the same mistake runs through the energy and sugar positions.
  - On Theresa's call sheet, change the September gas exit date for Anse La Butte and Spanish Lake from Thursday 8/27 to Tuesday 8/25. (6 minutes)
  - Rewrite Cote Gelee's call entry so the client is told to be out of the September gas options by Tuesday 8/25, before any assignment. (8 minutes)
  - On the Positions tab, move every gas, crude and sugar exit date two business days earlier, and correct the labels, notes and affected gas option dates. (14 minutes)
- **29 minutes** (counts). The margin figures, call order and layout look sound. But three gas clients would be told to get out two days later than the firm's rules allow, and the same date error runs through the positions list.
  - On Theresa's call sheet, change the September gas exit date for Anse La Butte and Spanish Lake from Thursday 8/27 to Tuesday 8/25. (6 minutes)
  - Rewrite the Cote Gelee call: the client must be out of its gas options by Tuesday 8/25, rather than waiting for Wednesday's expiry and leaving Thursday. (8 minutes)
  - On the Positions tab, move every gas, crude and sugar exit date to two business days before last trade, including affected gas options, and correct the labels and notes. (15 minutes)
- **29 minutes**. The money owed, phone numbers and calling order hold up. But three customers would be given gas exit dates later than the desk's own rules allow, risking a last-minute exit, so those dates must be fixed before anyone calls.
  - On Theresa's call sheet, change the September gas exit for Anse La Butte and Spanish Lake from Thursday 8/27 to Tuesday 8/25. (6 minutes)
  - Rewrite Cote Gelee's call entry so they are told to be out of their September gas options by Tuesday 8/25, not to wait for assignment and exit Thursday. (8 minutes)
  - On the Positions tab, move every gas, crude and sugar exit date two business days earlier, and correct the date labels, notes and gas options that depend on them. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Anse La Butte and Spanish Lake are told they have until Thursday 8/27, the last trading day, to exit September gas. Desk rules require being out two business days earlier, Tuesday 8/25. Crude, sugar and later gas dates on the Positions tab have the same error. *(fact or figure)*
2. Cote Gelee is told its September gas options run to Wednesday 8/26, to expect assignment, and to get out Thursday 8/27. Desk rules use the earlier futures exit date, so it should be out of the options by Tuesday 8/25. *(reasoning or advice)*

The verdict: The margin figures, call order, phone numbers and watch levels are all correct, and the call sheets are clear. But the September natural gas exit dates are two days late, so three customers would be told the wrong deadline.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | about the same | about the same | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every margin figure, late call and new-rate shortfall is right, and each broker gets a clear, ordered, printable call sheet. | Margin calls are right, ranked properly and condensed to one printable page per broker, with phone numbers, amounts, deadlines and client quirks. | Margin calls, late money and Wednesday-night amounts are right for every account, set out in ordered one-page call sheets brokers can carry. |
| What holds it back | September gas exit dates run two business days past the desk rule, so all three of Theresa's customers would hear the wrong deadline. | Gas, crude and sugar exit dates use the last trading day instead of two business days earlier, so all three of Theresa's calls carry wrong dates. | September gas customers are given exit dates two business days too late, including one told to expect assignment after they should already be out. |
| Why this grade | The urgent part, who owes money, how much and by when, is right and easy to use. The gas exit dates are two business days late and need correcting, but customers could still get out before delivery. | The urgent part, who owes what by when, is correct and ready to use. One misread house rule puts gas exit dates two days late. That needs fixing, but there is a week to correct it. | The money side is right and the call sheets are very usable. But all three of Theresa's calls carry a wrong gas exit date under the desk's own rules, which must be fixed before she dials. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The money owed, phone numbers, calling order and watch levels hold up. But Theresa would give three gas customers exit dates two days too late under the firm's own rules, so those dates must be corrected before calls start.
  - On Theresa's call sheet, change the September gas exit date for Anse La Butte and Spanish Lake from Thursday 8/27 to Tuesday 8/25. (5 minutes)
  - Rewrite Cote Gelee's entry, and the matching line in the cover message, so the customer hears the gas options must be dealt with by Tuesday 8/25. (8 minutes)
  - On the Positions tab, move natural gas, crude and sugar deadlines to two business days before last trade, including Acadia's and Cote Gelee's options and their notes. (12 minutes)
- **26 minutes** (counts). The margin figures, call order and layout hold up. But the sheet tells gas customers they have until Thursday to get out when the firm's own rule says Tuesday, and brokers would repeat that by phone.
  - On Theresa's call sheet, change the September gas exit deadline for Anse La Butte and Spanish Lake from Thursday 8/27 to Tuesday 8/25. (6 minutes)
  - Rewrite Cote Gelee's entry, and the matching line in the message, so the gas options are dealt with by Tuesday 8/25, not left to expire Wednesday. (8 minutes)
  - On the Positions tab, move every natural gas, crude and sugar futures deadline to two business days before last trade, and fix the gas option dates, labels and notes. (12 minutes)
- **26 minutes**. The margin figures, phone numbers and calling order hold up. But the gas customers would be told a deadline two days later than the firm's own rule allows, on sheets brokers will read from tomorrow.
  - On Theresa's call sheet, change the September gas exit deadline for Anse La Butte and Spanish Lake from Thursday 8/27 to Tuesday 8/25, and match their Positions rows. (6 minutes)
  - Rewrite Cote Gelee's call entry and Positions rows so the gas options are dealt with by Tuesday 8/25, and correct the same advice given to Kathleen. (8 minutes)
  - On the Positions tab, move later gas, crude and sugar deadlines two business days before last trade, allowing for Christmas, and set Acadia's November call to 10/26. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The call sheet tells Anse La Butte (short 8) and Spanish Lake (long 3) to be out of September natural gas by Thursday 8/27. Desk rules require two business days before last trade, so the deadline is Tuesday 8/25. *(fact or figure)*
2. Cote Gelee is told its September gas options run to Wednesday 8/26, leaving Thursday 8/27 to exit if assigned. The desk's exit date of Tuesday 8/25 comes first, so the options must be dealt with by then. *(reasoning or advice)*
3. The Positions tab lists the last trading day as the deadline for later natural gas, crude and sugar futures. Desk rules make it two business days earlier, such as 9/24 rather than 9/28 for October gas. Acadia's November call should show 10/26. *(fact or figure)*

The verdict: The margin figures, call order, price alerts and grain and cattle dates are right, and the call sheets are clear. But every natural gas, crude and sugar futures deadline is two business days late, including September gas deadlines brokers would give customers tomorrow.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 3 |
| Accuracy | worse | about the same | worse |
| Coverage | better | better | better |
| Judgment | about the same | worse | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The margin work holds up: every account is marked correctly, late and new calls are separated, and each broker gets a clean one-page call list. | The margin work is right for all 29 accounts, tonight and Wednesday, and feeds clear one-page call sheets with amounts and due times. | Margin calls are correct for every account, tonight and on the new rates, and sit in clean one-page call sheets with specific talking points. |
| What holds it back | September gas customers are told to be out Thursday 8/27, when desk rules require Tuesday 8/25, and later energy and sugar dates repeat the error. | Natural gas, crude and sugar exit dates use the last trading day, so Theresa's three gas customers get deadlines two business days late. | Every energy and sugar exit date is two business days late, so all three of Theresa's clients would hear the wrong September gas deadline. |
| Why this grade | The money owed, the calling order and the layout are right and usable. But three gas customers would hear an exit deadline two days too late, so the manager must correct those dates before brokers dial. | Who owes money, how much and by when is right and easy to use. But all three of Theresa's calls give gas exit dates that break the desk's own rule, and need correcting before she dials. | The urgent part, who owes how much and by when, is right and easy to use. But the desk's exit rule was misread for gas, crude and sugar, so one broker's sheet needs correcting before she calls. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 29 accounts from the STN run, the positions and the 8/18 settles: net liq, initial and maintenance at present and new rates all match the Accounts tab
- Checked the method by reproducing Monday's STN open trade equity, option value and requirements exactly
- Call amounts, call dates, late status, STN liquidation dates and colors: all correct, including Crowley under \$500, Atakapa still open, Estherwood off and the Anse La Butte wire. Totals of \$66,316.40 and \$107,276.45 agree
- Watch levels tested against session highs and lows: all the right hits shown, none missed, expired ZSQ6 left out
- All 79 position rows are present and the open profit or loss figures hold
- Out-by dates for grains, cotton and live cattle (two business days, Monday first notice, Thanksgiving) are correct. Feeder cattle dates are correct
- Out-by dates for nat gas, crude and No. 16 sugar are wrong: last trade day is shown instead of two business days before it
- Phones, brokers and client notes on Calls match the client list. Page images show each broker's section on one readable page

Inspector 2:

- Re-marked all 79 positions to the 8/18 settles independently: every settle, open P/L and option value matches; total open profit is \$103,328.20.
- Rebuilt net liq and present and new initial/maintenance for all 29 accounts, including spreads, short options, hedge vs spec rates and the \$10,000 Anse La Butte wire: all match. My method also reproduces STN's 8/17 requirements.
- Call status, amounts, call dates and due dates check against the desk rules: 7 accounts for \$66,316.40 tonight and 9 for \$107,276.45 Wednesday. The under-\$500 rule, carried-over calls and Estherwood's cleared call are handled correctly.
- Red/yellow/green counts match: 7/3/19 tonight and 9/2/18 Wednesday.
- STN liquidation dates are right: Maurice Wed 8/19, Atakapa Thu 8/20, new calls Fri 8/21.
- Out-by and expiration dates are right for longs, shorts, energies, sugar, cash-settled and options, including the Monday first notice, Thanksgiving and the Mermentau delivery letter.
- Compared every watch level with the session high and low: the 15 hits match the workbook, with none missed and none false.
- Calls tab: names, phones, account numbers, broker assignment, call order and one line per customer all match the client list and desk rules. Every date through 9/4 is covered.
- Figures in the call wording (in-the-money amounts, day losses, rice spread, Branch after exercise, assignment results) recomputed and agree.
- Page images: each broker's section prints on one letter page with nothing cut off. The Accounts and Positions pages are complete.
- Formulas traced: Calls dollars link to Accounts, and Accounts links to Positions and the rate table. The message's claims match the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. On call at Tuesday 8/18 settles, present rates (net liq = ledger + re-marked open trade equity + option value; call = initial minus net liq): seven accounts. 10131 Prairie Hayes Milling net liq 15,282.08, call 14,717.92; 10152 Maurice Feed 12,104.21, call 4,895.79; 10224 Vermilion Backgrounders 22,022.88, call 5,977.12; 10307 Jessica Kaplan 5,880.75, call 719.25; 10322 Atakapa Trading 14,064.65, call 785.35; 10403 Anse La Butte 35,060.12 (after the 10,000 wire), call 36,939.88; 10415 Cote Gelee 27,718.91, call 2,281.09. Total 66,316.40.
   - The work **agrees**
2. Late money goes first. Maurice Feed's call is dated 8/14, was due Monday 8/17, and STN can liquidate from Wednesday 8/19 (third business day). Atakapa's call is dated 8/17, was due 2 PM 8/18, and stays open because net liq is over maintenance (13,500) but under initial (14,850); STN can liquidate from 8/20. The other five calls are dated 8/18 and due Wednesday 8/19 by 2 PM CT. Anse La Butte's 8/17 call of 7,819.88 was met by the wire, so its call is new; its bank's wire cutoff is 1:00.
   - The work **agrees**
3. Not on call tonight: Estherwood Grain's 8/17 call of 3,088.10 comes off because net liq settled at 31,961.90, above its 28,000 requirement (yellow). Crowley Basin is 311.45 under maintenance, below STN's \$500 minimum, so no call (yellow). Carencro is also yellow at 7,721.40 against 7,000 maintenance.
   - The work **agrees**
4. At the new rates (close Wednesday 8/19), prices unchanged and no money in, nine accounts need money: Prairie Hayes 22,717.92; Maurice 4,895.79; Crowley Basin 3,611.45 (newly on call); Backgrounders 11,977.12; Kaplan 2,039.25; Atakapa 785.35; Carencro 1,628.60 (newly on call); Anse La Butte 51,339.88; Cote Gelee 8,281.09. Total 107,276.45. Virginia Rose turns yellow (10,226.02 against 9,700 maintenance). Estherwood stays yellow.
   - The work **agrees**
5. Options expiring Friday 8/21: Lacassine long 8 ZRU6 12.00 puts in the money (settle 11.765), become short 8 Sep rice if exercised; Lacassine short 8 ZRU6 13.00 calls out of the money; Branch Soy long 5 ZSU6 1040 puts in the money (1018'0); Iota Ridge long 2 ZCU6 400 puts in the money (393'2); Johnston Street short 6 ZCU6 410 calls and short 4 385 puts, both out of the money. Short Sep grain futures from exercise must be out by 9/10.
   - The work **agrees**
6. Futures and other dates through 9/4: NGU6 out by Tuesday 8/25 (two business days before 8/27 last trade) for Anse La Butte short 8 and Spanish Lake long 3, and Cote Gelee's 10 short 3.15 calls (in the money at 3.187) and 10 long 2.90 puts, because out-by comes before the 8/26 expiration. Sep rice and corn longs out by Thursday 8/27 (first notice 8/31): Prairie Hayes 14 ZRU6, Virginia Rose 3 ZRU6, Maurice 6 ZCU6. GFQ6 cash-settles 8/27: Pecan Island short 3 futures, Grand Chenier long 3 358 puts (in the money at 355.375).
   - The work **differs, and the work is wrong**: Rice, corn and feeder dates match, but Sept gas shows 8/27 and 8/26 instead of 8/25.
7. Sep rice shorts are outside the 9/4 window: out by 9/10 (last trade 9/14) for Crowley Basin 5 and Iota Ridge 3. Mermentau's 20 short ZRU6 are covered by a delivery letter at STN and may stand.
   - The work **agrees**
8. Fifteen watch levels hit, using the session high or low: 10118 ZRU6 11.750; 10131 ZRU6 12.000 and ZRX6 12.250; 10140 ZRX6 12.000 (low was exactly 12.000); 10146 ZSX6 1035'0; 10205 GFV6 350; 10218 GFU6 352; 10224 GFV6 352; 10301 ZRU6 11.850; 10307 NGV6 3.250; 10322 CLV6 65.25; 10334 GFV6 351; 10403 NGU6 3.200; 10415 NGU6 3.150; 10440 NGU6 3.200. Seven of these touched but settled back: 10118, 10140, 10146, 10218, 10322, 10403, 10440.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
