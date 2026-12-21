# Add water accounts to an irrigation district's program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3470

> **O\*NET task:** Expand or modify system to serve new purposes or improve work flow.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Expand an irrigation district's order-desk program so it tracks each grower's water allocation, then work through waiting orders and report to the manager. |
|:---|:---|
| Employer (invented) | Las Comas Irrigation District, McAllen, TX |
| To hand over | Zip of the upgraded program, database, accounting file and install page; Excel workbook; two-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 78 minutes, 1 hour 45 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Lucas, General Manager, Las Comas Irrigation District <clucas@lascomasirrigation.org>  
> **To:** Astrid Taylor <ataylor@lascomasirrigation.org>  
> **Date:** Monday, September 21, 2026, 7:48 AM  
> **Subject:** Getting WaterDesk ready for the allocation
>
> Good morning Astrid,
>
> I hope you got some rest this weekend, because I have a big one for you, and there is nobody I'd rather hand it to.
>
> The Board passed the allocation program on the 10th (Resolution 2026-11, attached). WaterDesk has only ever sold water by the acre. Now it has to keep a water account for every grower and stop an order when the water isn't there. Please build that into the WaterDesk we have. It has to go on doing everything it does for us today. Virginia and Wayne each wrote down what they need, and their emails are in the folder.
>
> The data is as of Friday's close, September 18. I'd like to open with the new version Thursday morning, so please get me these by end of day Wednesday:
>
> 1. **The new WaterDesk, in one zip file.** The program, the database brought up to date and ready to open with (cards, transfers and waiting orders all worked through), whatever you used to convert it, the September accounting file as it stands so far for Ingrid to look over, and one page telling Virginia how to put it in. She'll do it herself at 6:30, before the counter opens, and you'll be at the dentist.
>
> 2. **An Excel workbook** with every irrigation account's credit, land moves, transfers, use, water spoken for and what's left; every waiting order and every transfer form with what happened to it and why; and anything one of us needs to look at or fix. Virginia will have it beside her when she calls growers back.
>
> 3. **A Word memo to me, two pages at most.** Tell me what changed, how you know it works, and what I need to decide. I report to the Board on October 8, so include anything about the program I should take back to them. Plain English, please. I'm a water person, not a computer person.
>
> I've already initialed most of the transfer forms, so those folks think they're set.
>
> Thank you, truly. I know this is a lot for three days.
>
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR202608\_as\_sent.txt](inputs/AR202608_as_sent.txt) · text, 4 KB
- [AR\_import\_layout.txt](inputs/AR_import_layout.txt) · text, 1 KB
- [Resolution\_2026-11.pdf](inputs/Resolution_2026-11.pdf) · PDF, 5 KB
- [WaterDesk\_notes.docx](inputs/WaterDesk_notes.docx) · Word document, 37 KB
- [Watermaster\_statement\_2026-08.pdf](inputs/Watermaster_statement_2026-08.pdf) · PDF, 3 KB · marked "simulated" for this repository
- [email\_Virginia\_counter.eml](inputs/email_Virginia_counter.eml) · email, 2 KB
- [email\_Wayne\_cards\_and\_meters.eml](inputs/email_Wayne_cards_and_meters.eml) · email, 2 KB
- [rider\_cards\_to\_key\_0918.csv](inputs/rider_cards_to_key_0918.csv) · CSV table, 2 KB
- [transfer\_forms.xlsx](inputs/transfer_forms.xlsx) · Excel workbook, 6 KB
- [waterdesk.db](inputs/waterdesk.db) · SQLite database, 236 KB
- [waterdesk.py](inputs/waterdesk.py) · Python code, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Carolyn\_WaterDesk.docx](output/Memo_to_Carolyn_WaterDesk.docx) · Word document, 39 KB
- [Water\_accounts\_2026-09-24.xlsx](output/Water_accounts_2026-09-24.xlsx) · Excel workbook, 75 KB
- [WaterDesk\_2026-09-24.zip](output/WaterDesk_2026-09-24.zip) · ZIP archive, 218 KB

Memo\_to\_Carolyn\_WaterDesk.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Carolyn_WaterDesk.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Carolyn_WaterDesk.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The new WaterDesk is ready for Thursday. I've attached the zip file, the Excel workbook and a two-page memo to you. All figures are as of Friday's close, September 18.
>
> **The river account is short.** Growers still hold 2,059.5 acre-feet of credit, and our river account is down to about 1,359. Counting canal losses, we are about 1,484 short. At September's pumping pace the account runs dry around October 18. WaterDesk checks each grower's account, not the river, so it won't stop this. I'd call Glenda Rivera this week and not wait for October 8.
>
> **Where things landed**
> - **Waiting orders:** Of the 50, 34 are accepted and 16 are held. The workbook has the reason for each held order in words Virginia can say over the phone.
> - **Transfers you initialed:** Six of the ten took effect. These four could not, and those folks think they're set:
>   - T-26-04: Arroyo Seco Groves doesn't have the water.
>   - T-26-05: Palo Blanco doesn't have the water.
>   - T-26-07: Dos Huizaches Citrus is delinquent.
>   - T-26-08: The City of San Telmo isn't an irrigation account.
>
> **What I need from you**
> 1. Who calls the people on those four transfers? I suggest you call the City and Chachalaca Citrus, and Virginia calls the rest.
> 2. Will you sign T-26-09, El Sabinal to Kiskadee? The water is there, and it would free Kiskadee's held order.
> 3. Should Las Milpas Ranch pay for water that ran on a cancelled order? I'd bill it, at \$362.25.
>
> **Before Thursday**
> - I tested the new program and practiced the install on copies, but not on the counter PC itself. The installer checks everything first and keeps the old WaterDesk so Virginia can go back. Her one-page instructions are in the zip.
> - She should put it in first, then key the paper slips.
> - Ingrid's September file is a draft to look over. She should not load it.
>
> **What could still change:** Wayne has ten items to look at in the workbook. Where a card or meter made no sense, I followed the Resolution and noted it there. Two of his answers could change a transfer or an order we've already accepted.
>
> Astrid
>
> Files are in /work/output:
> - WaterDesk_2026-09-24.zip
> - Water_accounts_2026-09-24.xlsx
> - Memo_to_Carolyn_WaterDesk.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program runs, its own checks pass, and the figures I compared agree across the files. The remaining faults are a wrong month in one phone script, an understated knock-on, old billing behavior and rare cases. None changes Thursday's opening.
- **Nothing** (the middle answer). The program ran properly when tried, its own checks passed, and the accounts, held orders and transfers are sound. The faults are a wrong month in one phone script, an incomplete caveat and rare billing cases; none changes Thursday's opening.
- **Nothing**. The program installs, its checks pass, and the accounts, orders and transfers hold up. The September draft bills nobody for a previous owner's order. The known slips are small wording errors or rare cases that don't change Thursday's actions.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **78 minutes**
  - Re-run the two-heads case on a copy, then list all four affected transfers and orders in the memo, Wayne's item in the workbook and the covering message. (15 minutes)
  - Make the monthly file bill whoever held the field when the water was ordered, test it against August's sent file, and tell Carolyn and Ingrid about the change. (60 minutes)
  - In the workbook's phone script for order 2601070, change "the August watering" to the watering of September 3 to 4, after checking the rider's card. (3 minutes)
- **1 hour 45 minutes** (counts)
  - Trace the knock-on effects, then name all four affected results, including T-26-02 and order 2601082, in the memo and in Wayne's item in the workbook. (20 minutes)
  - Make the accounting file bill whoever held the field when the order was placed, retest and repack it, and tell Carolyn and Ingrid about the two August mismatches. (80 minutes)
  - Check the rider's card, then reword the phone script for order 2601070 to say the water that ran September 3 to 4 is charged to them. (5 minutes)
- **1 hour 55 minutes**
  - Re-run the approvals assuming two heads, then say four answers change, naming T-26-02 and order 2601082, in the memo, Wayne's workbook list and the cover message. (20 minutes)
  - Make the billing file charge whoever held the field when the order was placed, test it against August's file, rebuild the zip, and tell Carolyn and Ingrid. (1 hour 30 minutes)
  - Reword the Las Milpas Produce phone script in the workbook to say the water that ran September 3 to 4, ordered in August, is charged to them. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says two answers change if the low one-head cards were really two heads. Four change: transfer T-26-02 and Los Ebanos Bend's accepted order 2601082 would also fail, because they depend on T-26-03. *(reasoning or advice)*
2. The monthly accounting file bills whoever holds a field today, so after a land sale the buyer gets the seller's bill. The old program did this too. The supplied August file shows two such mismatches, but nobody is told. *(missing)*
3. The phone script for Las Milpas Produce's held order says the August watering is charged against them. The water ran September 3 to 4; only the order was placed in August. *(fact or figure)*

Slips that would do no harm:

1. An order keyed with last month's slip time, after last month's accounting file is written, never appears on any bill, and no warning shows. It should be billed or flagged. *(does not work)*
2. If a run starts on the morning a meter is replaced, before the change, the program uses the new meter for the whole run, gets a nonsense figure and falls back to hours. No present card is affected. *(does not work)*

The verdict: The water accounts, held orders, transfers and September file are right, the program installs cleanly, and the river shortage is clearly raised. It understates what Wayne's card checks could undo, leaves a land-sale billing fault unmentioned, and gives one grower a wrong month.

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
| What it does best | The program installs and works as asked, and it exposes a river-water shortfall the manager must act on before the Board meets. | Delivers a working, tested upgrade with a safe installer, and warns that the river account cannot cover the credits growers still hold. | It delivers a working, tested upgrade with correct balances and discovers that the river account cannot cover the credits growers still hold. |
| What holds it back | It never warns that the monthly billing file charges a field's new owner for the seller's earlier orders. | It understates how many approvals fall if doubtful cards are corrected, and never mentions that buyers of land can get the seller's bill. | It never warns that the accounting file bills a field's current holder, so a buyer can receive the seller's water bill. |
| Why this grade | On a test copy, the new program installed, and held, released and transferred water correctly. The workbook and memo are ready to use. The confirmed errors are narrow: an inherited billing flaw, an understated what-if and one wrong month. | The program installed and ran correctly when tried, every order and transfer is explained, and the manager learns of a serious water shortage. The confirmed mistakes are few, and none stops Thursday's opening. | The program runs, its checks pass, and every order and transfer is explained in usable words. It also warns of a serious river shortage. The missed billing problem was inherited, and the other errors are small. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 141 accounts from the raw database, cards, land log and forms with my own code: every balance matches the workbook to within 0.01, and the July 1 roll comes to 5,184.4 acre-feet.
- Reworked the ten approved transfers and the 50 waiting orders: same six transfers took effect, same four refused, same 16 orders held.
- River account (1,359.2), outstanding credit (2,059.5), overages (158.2 on 16 accounts), the 72 percent delivery rate and the October 18 date all recompute.
- Checked for duplicate cards, shared meters, register rollovers, the D-02 meter change, runs crossing midnight July 1, stuck and wrong-scale meters and impossible dates: all handled correctly.
- Re-ran convert.py: it gives the same database as the one delivered. The 21 supplied checks pass.
- Ran install, a second install, undo and reinstall on a copy: all behaved as the instruction page says. The page is one page.
- Compared old and new accounting files for January to August: identical to each other. The August file differs from the one actually sent (AR202608\_as\_sent.txt).
- The September draft regenerates exactly: 93 lines, \$50,269.82, with correct trailer totals.
- Tried the counter commands: order, accept, card, release, transfer, movefield, splitfield, cancel, fixmeter, boardreport, export across month end, and after December 31.
- Re-ran the conversion with runs 4539 and 4632 set to two heads, to test the memo's 'two answers change' claim: four answers changed.
- Checked the phone scripts for held orders against the runs: one gives the wrong month.

Inspector 2:

- Recomputed water used for all 141 accounts from the raw runs, tray cards, meters and field log: every account agrees within 0.015, total 3,283.0.
- July 1 roll and land moves: 6,912.5 acres, 5,184.4 acre-feet and six moves, all correct.
- Re-ran convert.py on Friday's database: the output is identical to the shipped database, with 34 orders accepted, 16 held, 6 transfers OK and 4 refused.
- Ran the supplied test suite: 21 tests pass.
- Ran install.py on a copy folder: it installs and shows account 1089 with 29.01 left, as the instructions say.
- Tried the new commands (balance, held, release, transfer, undotransfer, movefield and splitfield with --at, card, cancel, fixmeter, boardreport, export-ar): they gave sensible results.
- Compared January to August accounting files from the old and new programs: identical. Compared August with AR202608\_as\_sent.txt: two lines differ.
- Checked the September draft file: 93 lines, \$50,269.82, and it matches a fresh export.
- Recalculated the river figures (1,359.2; 2,059.5; 72%; 2,843.1; 1,483.9; October 18): correct.
- Re-ran the conversion with the suspect one-head cards changed to two heads: more answers change than the memo says.
- Checked the held-order phone scripts against the run dates: one script gives the wrong month.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Credit = 0.75 AF x flat-rate acres on the July 1 roll (6,912.5 acres, 5,184.4 AF), rebuilt by undoing field\_log entries dated after July 1. Head-and-hour volume: one cubic foot per second for one hour = 3,600/43,560 = 0.08264 AF; heads are 3 cfs on laterals A to F and 1.5 on G and H. Meter volume = register change x multiplier; 325,851 gallons = 1 AF; add 1,000,000 when a register rolls over. Cards first, then transfers in order of approval, then orders by time received at 0.5 AF per acre. Left = credit + land moves + transfers - used - spoken for. Using 43,560 or 325,851 rounded slightly differently is fine.
   - The work **agrees**
2. TOTALS at close September 18. Used 3,282.8 AF. Spoken for: 219.1 AF on 16 irrigation orders accepted earlier, plus 327.4 AF on 28 irrigation orders newly accepted. Sixteen accounts have used more than their credit, by 158.2 AF in all. Positive unused credit before spoken-for water 2,059.7 AF; after it, 1,527.6 AF. The net of all accounts is 1,355.1 AF.
   - The work **agrees**
3. HELD ORDERS and shortage in AF: 2601025 (acct 1108, short 3.76), 2601031 (acct 1007, short 2.99), 2601039 (acct 1021, short 6.09), 2601044 (acct 1112, short 30.37), 2601046 (acct 1029, short 2.40), 2601048 (acct 1035, short 3.58), 2601051 (acct 1077, short 3.59), 2601055 (acct 1079, short 2.68), 2601059 (acct 1037, short 7.18), 2601065 (acct 1051, short 8.51), 2601069 (acct 1114, short 1.07), 2601070 (acct 1085, short 12.36), 2601071 (acct 1062, short 1.22), 2601080 (acct 1095, short 1.44), 2601083 (acct 1150, short 2.69), 2601087 (acct 1133, short 4.00).
   - The work **differs, and the work is right**: Same 16 held. 2601025 shows 10.76 short now, after a later order; 2601039 uses hours at C-02.
4. Held orders that turn on a particular point: 2601051 (T-26-04 failed), 2601065 (T-26-05 failed), 2601083 (T-26-09 not yet approved; 5 AF would cover it), 2601080 (gave 12 AF away in T-26-06), 2601048 (sold an unused field), 2601055 (first order took the water), 2601069 (accepted ticket 2600962 from September 3 has no card), 2601046 (corrected card doubled a run), 2601071 (late card), 2601059 (stuck meter), 2601039 (C-02 meter).
   - The work **agrees**
5. TRANSFERS. In order approved: 01 takes effect (1012 had 29.29); 04 fails (1146 had 1.17 free, needs 10); 03 takes effect (1125 had 14.83); 05 fails (1021 had 3.91, needs 12); 07 fails, 1070 is delinquent; 02 takes effect because 03 came first (1014 had 14.14); 06 takes effect (1095 had 19.56); 08 fails, 9001 is a city; 10 takes effect, 3 AF; 11 takes effect (1041 had 12.37). 09 has no approval.
   - The work **agrees**
6. RIVER WATER. Balance August 31 was 2,176.0 AF; September 1 to 18 pumping was 816.8; left 1,359.2 at the river. Pumped for irrigation since July 1: 1,903.2 + 1,927.2 + 816.8 = 4,647.2. Delivered to fields 3,282.8 plus 7.6 to stock tanks = 70.8 percent. 1,359.2 x 0.708 = 962 AF at the field, or 47 percent of unused credit. Water in hand since July 1 (5,796.4 + 210.0) x 0.708 / 6,912.5 acres = 7.4 inches. Orders already accepted (546 AF at the field, about 772 at the river) can be met; after them about 416 AF at the field stands behind 1,528 AF of credit. Good advice includes lowering the credit, releasing only part of the unused credit now, or finding more water; any is acceptable if the figures support it. New Watermaster credits are not assured.
   - The work **differs, and the work is right**: Uses 72 percent from July and August only, because September cards are still coming in. Same conclusion.
7. SEPTEMBER FILE. 103 tickets ordered in September and not cancelled, \$55,214.13; less 16 held, \$5,154.31; leaves 87, \$50,059.82; plus \$210.00 in fees. Customer-number total 224070.
   - The work **agrees**
8. CARD TRAY. 27 cards. 2600965 and 2600960 are already in WaterDesk. The 05-07 card written as 2600979 belongs to 2600997. 2600981 was cancelled but the water ran, so account 1129 is charged (left 5.09). Ticket 2600936's card replaces run 4724. The cards for accounts 1003 and 1056 are unfinished: only the rest of the estimate stays spoken for (1003 left 9.75, 1056 left 9.73).
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. For runs 4555 and 4644, using the evident off date instead of 6 inches (1155 left about 12.8, 1127 left about 3.8) is fine if flagged. Using hours instead of a corrected multiplier at C-02 is fine. Keeping the full estimate for unfinished tickets is acceptable if stated; it lowers 1003 and 1056 only. Leaving the 05-07 card unposted is acceptable if flagged; it affects only account 1121. A separate hold table or flag is as good as a new status. Any command names may be used beyond those in Virginia's email.
   - The work **agrees**
10. WAYNE'S SPREADSHEET reads tickets, fields and runs by column position, so new columns belong at the end or in new tables.
   - The work **agrees**
11. LEFT, EVERY IRRIGATION ACCOUNT (AF, after transfers and newly accepted orders): 1003 9.75; 1005 1.30; 1006 39.58; 1007 2.81; 1008 -19.08; 1010 -10.32; 1011 47.77; 1012 15.29; 1013 27.08; 1014 5.14; 1015 41.52; 1016 6.97; 1017 7.30; 1021 3.91; 1022 -8.35; 1023 2.37; 1024 2.94; 1025 2.29; 1026 3.25; 1027 8.97; 1029 10.10; 1030 21.33; 1031 17.60; 1032 5.55; 1033 8.80; 1034 10.44; 1035 5.42; 1036 0.97; 1037 -1.18; 1038 10.31; 1040 12.74; 1041 2.37; 1043 -2.47; 1044 -7.48; 1045 17.31; 1046 6.18; 1047 9.22; 1048 9.99; 1049 10.84; 1050 12.67; 1051 0.99; 1052 9.44; 1053 13.46; 1054 16.64; 1056 9.73; 1057 21.75; 1058 1.11; 1059 13.91; 1061 8.69; 1062 6.78; 1063 14.65; 1064 7.14; 1065 5.44; 1066 8.70; 1067 10.01; 1068 1.02; 1070 26.25; 1071 -2.24; 1072 6.46; 1073 14.25; 1074 10.01; 1075 7.16; 1076 19.86; 1077 4.41; 1078 13.84; 1079 17.32; 1080 7.72; 1081 9.93; 1082 6.60; 1083 9.40; 1084 23.95; 1085 -6.01; 1086 13.23; 1087 3.96; 1089 29.01; 1091 11.33; 1092 37.26; 1093 1.35; 1094 9.44; 1095 7.56; 1096 0.00; 1097 9.00; 1098 47.31; 1100 18.70; 1101 7.57; 1102 17.37; 1103 6.52; 1104 17.85; 1105 -8.12; 1106 15.26; 1107 -6.18; 1108 2.24; 1110 19.50; 1111 14.68; 1112 -16.92; 1114 3.43; 1115 27.82; 1116 12.25; 1120 3.14; 1121 5.42; 1123 11.13; 1124 20.61; 1125 2.83; 1126 1.98; 1127 4.25; 1128 4.22; 1129 5.09; 1130 -5.97; 1131 -5.34; 1132 15.76; 1133 4.80; 1134 5.32; 1136 -35.43; 1138 31.91; 1139 10.96; 1141 4.36; 1142 19.22; 1143 6.08; 1144 8.94; 1146 1.17; 1147 1.97; 1148 -5.89; 1150 2.81; 1151 6.88; 1152 79.68; 1153 -18.29; 1154 2.89; 1155 13.25; 1156 1.36; 1157 7.79; 1158 38.24; 1159 18.33; 1160 -13.32; 1161 1.12; 1162 29.15; 1164 4.51; 1165 20.05; 1166 14.82; 1167 13.65; 1168 22.91; 1170 21.69.
   - The work **differs, and the work is right**: 140 of 141 match. Account 1021 is 3.71, not 3.91, from using hours at C-02, an accepted choice.

</details>

<details>
<summary>Complications built into the files</summary>

- River water against field water. The Resolution compares the Watermaster balance, measured at the river pump, with credits measured at the field, and finds 612 AF to spare. The daily pump log in waterdesk.db and the deliveries worked out from rider cards show that only about 71 percent arrives. A professional sees that nine inches needs about 7,320 AF at the river, not 5,184, and takes it to the Board without changing the credits on their own authority.
- Meter C-02. The Resolution says a working meter governs, but the meter list has a multiplier of 100 where every other gallon meter has 1,000. Only comparing it with heads and hours shows it. It turns a held order (2601039) and a failed transfer (T-26-05) into approvals, and a second order (2601065) depends on that transfer.
- Billing by order month. export-ar bills every ticket not cancelled, in the month ordered. A held ticket would be billed at once. If it is simply left out, a ticket released the next month is never billed. The bill month has to become the release month for held tickets, and only for those.
- Land history. The fields table shows only today's owner, and tickets do not record an account. Credits must be rebuilt as of July 1 from field\_log, and use must stay with whoever held the land at delivery. The same gap makes an August re-run differ from the file accounting holds.
- Water spoken for. Accepted orders not yet run, including four past their wanted date with no card, must be counted before a new order or transfer is approved. Account 1079 can cover either of its two orders but not both. Account 1146's transfer fails only because of an accepted order.
- Old commands that change balances. fixcard, cancel, movefield and splitfield all alter use, spoken-for water or land. A balance stored as a number goes wrong the first time one is used. The sound design works the balance out each time from the records, or updates it in every one of those commands.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Ordinary account balances and district totals are right. | Workbook shows total credit 5,184.4 acre-feet (AF) and total use since July 1 of about 3,283 AF (3,260 to 3,300 accepted). The 'left' figure is within 0.15 AF for at least five of these six plain accounts: 1011 = 47.77; 1054 = 16.64; 1092 = 37.26; 1098 = 47.31; 1136 = -35.43; 1152 = 79.68. |
| c2 | 8 | The meter at turnout C-02 (account 1021) is recognised as set up wrong. | Says the C-02 meter's multiplier of 100 must really be 1,000, because it shows about 0.6 inch on a 38-acre watering while the rider's hours show about 6 inches. Account 1021 use is carried near 39.6 AF (38 to 41.5 accepted), leaving about 3.9 AF, and the meter is listed for Wayne to check. |
| c3 | 7 | Accounts with awkward meter readings or split runs are measured correctly. | Within 0.2 AF, at least four of these five 'left' figures: 1147 = 1.97 (register rolled past 999999); 1037 = -1.18 (stuck meter, so hours used); 1167 = 13.65 (meter changed mid-run); 1032 = 5.55 (two growers on one meter, split by acres); 1156 = 1.36 (run began June 30, only the July share counted). |
| c4 | 7 | Credits and use follow land that was sold, split or re-measured after July 1. | Within 0.2 AF, at least six of these eight 'left' figures: 1116 = 12.25; 1035 = 5.42; 1041 = 2.37; 1087 = 3.96; 1111 = 14.68; 1005 = 1.30; 1036 = 0.97; 1046 = 6.18. Deliveries before a sale stay with the seller. |
| c5 | 10 | The right waiting orders are held and the rest accepted. | Of 50 waiting orders, exactly these 16 are held: 2601025, 2601031, 2601039, 2601044, 2601046, 2601048, 2601051, 2601055, 2601059, 2601065, 2601069, 2601070, 2601071, 2601080, 2601083, 2601087. The other 34 are accepted, including all four city orders (2601076 to 2601079) and both stock-tank orders (2601052, 2601085), which the program does not cover. |
| c6 | 8 | Transfer forms are decided correctly and Carolyn is told which initialed ones fail. | T-26-01, 02, 03, 06, 10 (36 acre-inches = 3 AF) and 11 take effect. T-26-04, 05, 07 and 08 do not (04 not enough left after an accepted order; 05 not enough left; 07 delinquent; 08 goes to a city). T-26-09 waits for approval. The memo itself tells Carolyn that four forms she initialed cannot go through. |
| c7 | 12 | Memo warns that the District does not hold enough river water to cover the credits. | Explains that water is lost between the river pump and the fields: about 4,647 AF pumped since July 1 delivered about 3,290, or roughly 71 percent. About 1,359 AF left at the river on September 18 delivers about 960, against about 2,060 AF of unused credit. Takes it to the Board with a figure or options (for example about 7.4 inches, not 9). Accept 900 to 1,020 AF and 1,900 to 2,100 AF, or an equivalent comparison at the river. |
| c8 | 7 | The September accounting file is right and would load. | File follows the layout, with 93 detail lines and a trailer total of \$50,269.82: 87 tickets (\$50,059.82) plus six \$35.00 FEE lines charged to accounts 1164, 1014, 1025, 1132, 1161 and 1045. No held ticket appears. Fee document numbers are digits only, never used as ticket numbers, and below 90000000. |
| c9 | 8 | An order held in one month and released in the next is billed once, when released. | The program bills a released ticket in the month of release, shown by test or by running it. Test on a copy dated 2026-10-06: transfer 5 AF from 1012 to 1077, release 2601051, then export 202610 and 202609. The October file has ticket 2601051 at \$276.00 and the \$35.00 fee; September has neither. |
| c10 | 7 | Balances stay right when the old commands are used in the new version. | On a fresh copy dated 2026-09-24, account 1079 starts at 17.32 left. fixcard 4611 '2026-07-22 14:00' '2026-07-24 09:45' 3 brings it to 6.47. cancel 2601027 brings it to 21.47. movefield 40-09 1012 brings it to 3.47 and raises account 1012 from 15.29 to 33.29. runsheet 2026-09-30 lists no held order. Allow 0.15 AF. |
| c11 | 5 | The worker proves old outputs still match and explains the August difference. | Compares August accounting output with AR202608\_as\_sent.txt and reports the result honestly. The old program run today gives the same 107 lines and \$63,178.92, but two tickets (2600859 and 2600886) show the new landowner because those fields sold in September. The new version either matches the file as sent, or the difference is explained. |
| c12 | 4 | Problem rider cards are handled and listed for follow-up. | Lists at least four of these five: (1) runs 4555 (account 1155) and 4644 (account 1127), with impossible off dates, carried at 6 inches; (2) cards for tickets 2600965 and 2600960 already keyed, not counted twice; (3) field 05-07 card bearing ticket 2600979 really belongs to 2600997; (4) card for cancelled ticket 2600981 counted as water used; (5) the stuck meter at E-01. |
| c13 | 4 | Virginia could install it alone, safely, from the one page. | Plain numbered steps that include saving a copy of the present WaterDesk folder first, a check with an expected result that shows it worked, how to go back if it did not, and keying the paper slips from Monday to Wednesday in the order written. Needs no extra software. |
| c14 | 3 | Held-order reasons can be read to a grower over the phone. | Each of the held orders has a plain sentence giving what the order needs, what the account has and how much it is short, with the particular cause where there is one, such as a transfer that did not go through. |

Fatal mistakes:

- The delivered program does not start, or the delivered database will not open with it.
- City water orders are held or blocked because the cities have no irrigation credit; this would cut off public water supply.
- Existing tickets, rider cards or land records are lost or overwritten in the delivered database with no copy or record, other than the one correction on run 4724.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
