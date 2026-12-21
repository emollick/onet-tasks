# Build the royalty payout contract and first statement

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21809

> **O\*NET task:** Design and develop blockchain technologies for industries such as finance and music.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the smart contract a music royalty administrator will use to pay clients each quarter, and prepare its first statement, workbook and explanatory memo. |
|:---|:---|
| Employer (invented) | Dog River Music Administration, LLC, Mobile, AL |
| To hand over | Solidity contract, JSON statement data file, Excel workbook and a memo of up to three pages |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **35 minutes**, so 98.5% of a person's time is saved (three judges: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ashley Miller, Dog River Music Administration  
> **Date:** Tuesday, April 14, 2026  
> **Re:** Your action item from this morning: the royalty payout contract
>
> Hello, and thank you for taking this on. We missed you this morning. My notes from the meeting are in the folder, along with everything Diane, Carlos and Aaron had to hand.
>
> **The action item:** design and write the contract that will pay our phase one clients their royalties in USDC on Base, this quarter and every quarter after, and get the Q1 2026 statement ready to go into it.
>
> You have the client terms, the registers, the receipts, the advance ledger, last quarter's statement, the pilot contract with its activity, and Aaron's notes on the claim page. Carlos added a catch-up on where his clients are, and a letter that came in this month.
>
> By Friday, April 24, could we please have:
>
> 1. **The contract** (.sol), finished, so Aaron can compile it and put it on the test network the following Monday.
> 2. **The Q1 statement data file** (.json) for the contract and the claim page.
> 3. **A workbook** (.xlsx) that shows how you got from the receipts to what each client is due, for everyone in phase one, checks as well as wallets. Diane will write the checks from it, and Paul would like his one page of total in and total out.
> 4. **A memo to Lorraine** (.docx, three pages at most). She will read it with Paul and Carlos, and none of them are technical. Tell them how it will work, how much USDC Paul should send and by when, who will not be paid through the contract on the first day and what happens for them instead, and what you need the three of them to decide. If you have done something differently from what we talked about, say so and say why. Carlos will be talking to clients from it.
>
> Please make the calls you need to make and tell us what they were. Lorraine said to tell you she trusts your judgment on this, and so do I.
>
> There is leftover king cake in the kitchen freezer with your name on it.
>
> Warmly,  
> Ashley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-13\_Bell\_client\_catch-up.eml](inputs/2026-04-13_Bell_client_catch-up.eml) · email, 2 KB
- [2026-04-14\_meeting\_notes.docx](inputs/2026-04-14_meeting_notes.docx) · Word document, 37 KB
- [CL-0412\_Sanders\_letter\_DR-1031.pdf](inputs/CL-0412_Sanders_letter_DR-1031.pdf) · PDF, 3 KB
- [Q4\_2025\_statement\_summary\_as\_issued.pdf](inputs/Q4_2025_statement_summary_as_issued.pdf) · PDF, 6 KB
- [RoyaltyPilot.sol](inputs/RoyaltyPilot.sol) · SOL file, 3 KB
- [advance\_ledger.xlsx](inputs/advance_ledger.xlsx) · Excel workbook, 22 KB
- [claim-page-README.md](inputs/claim-page-README.md) · text, 2 KB
- [client\_terms\_CT-4.pdf](inputs/client_terms_CT-4.pdf) · PDF, 5 KB
- [payee\_register.xlsx](inputs/payee_register.xlsx) · Excel workbook, 39 KB
- [pilot\_activity\_export\_2026-04-13.csv](inputs/pilot_activity_export_2026-04-13.csv) · CSV table, 5 KB
- [receipts\_2025-10-01\_to\_2026-04-13.csv](inputs/receipts_2025-10-01_to_2026-04-13.csv) · CSV table, 68 KB
- [split\_register.xlsx](inputs/split_register.xlsx) · Excel workbook, 95 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Aaron\_build\_notes.md](output/Aaron_build_notes.md) · text, 7 KB
- [DogRiverRoyalties.sol](output/DogRiverRoyalties.sol) · SOL file, 21 KB
- [DogRiverRoyalties.t.sol](output/DogRiverRoyalties.t.sol) · SOL file, 14 KB
- [Memo\_to\_Lorraine\_Q1\_2026\_payouts.docx](output/Memo_to_Lorraine_Q1_2026_payouts.docx) · Word document, 41 KB
- [Q1\_2026\_royalty\_workbook.xlsx](output/Q1_2026_royalty_workbook.xlsx) · Excel workbook, 219 KB
- [ST-2026Q1-01.json](output/ST-2026Q1-01.json) · JSON data, 13 KB

Memo\_to\_Lorraine\_Q1\_2026\_payouts.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Lorraine_Q1_2026_payouts.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Lorraine_Q1_2026_payouts.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ashley,
>
> The contract, the Q1 statement file, the workbook and the memo are ready. I added two files for Aaron: a set of tests and a page of build notes.
>
> **Q1 figures**
>
> | | Clients | Amount |
> |---|---|---|
> | USDC through the contract, opening Friday, May 15 | 20 | \$52,689.26 |
> | Checks dated the same day | 14 | \$19,206.92 |
> | Nothing due (all of it goes to their advances) | 2 | – |
>
> Paul should send 52,689.26 USDC on the Base network by Wednesday, May 13. As a check on the method, I reworked last quarter from the receipts, and all 36 clients match Diane's statement to the cent.
>
> **Please act on these first**
> 1. **The contract has not been compiled yet.** I had no Solidity compiler here. I tested it with a checker I wrote myself, including a full run of the real Q1 file. Aaron's build on Monday is the first real compile. The memo recommends an outside review, with checks for everyone if anything is still open on May 13.
> 2. **The pilot's web file is public**, with client names and amounts in it. Aaron should take those out today. The new statement file is private too and must not go in that public folder.
> 3. **Carlos told Cottage Hill that nobody could see what they make, and that is not right.** USDC payments are public. The memo has wording he can use, and asks wallet clients to agree in writing by May 6.
>
> **Where I differ from the meeting**
> - Uncollected money stays the client's and does not return to operating after 90 days.
> - Splits and advances stay in the workbook, not in the contract.
> - Only the share Mr. Sanders claims is held (\$1,550.41), not the whole song.
> - Any two of four key holders run the contract, not Aaron's laptop.
> - Mount Nebo and Azalea City Horns get checks this quarter, because neither wallet address will work yet.
> - \$3,253.82 has to come from operating for now, because last quarter's "High Water Hallelujah" was paid on the wrong split.
>
> **Questions for Diane**
> - Did any "High Water Hallelujah" money arrive between September 12 and 30? The correct split starts on September 12, but my receipts start on October 1. If some did, it needs the same correction next quarter.
> - Can the bank confirm that the voided Semmes Avenue check can no longer be cashed? Their Q1 payment includes that \$1,483.28.
>
> The memo has no "From" line, so please add the name you want. It also needs five decisions from Lorraine, Paul and Carlos by April 29.
>
> Thank you for the king cake.
>
> Files are in output/:
> - DogRiverRoyalties.sol
> - ST-2026Q1-01.json
> - Q1_2026_royalty_workbook.xlsx
> - Memo_to_Lorraine_Q1_2026_payouts.docx
> - DogRiverRoyalties.t.sol
> - Aaron_build_notes.md

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The contract compiles, the data file checks out and the payment figures agree. But the memo's backup plan could pay clients twice, and it has Carlos promise clients something not quite true. Short wording changes fix both.
  - Add to the memo and Aaron's notes that, if everyone is paid by check instead, the posted statement must first be cancelled so nobody can be paid twice. (10 minutes)
  - Correct Carlos's promise that nobody can take money back: two key holders can move a client to another wallet after seven days' notice unless the client objects. (10 minutes)
  - Warn in Aaron's notes and the memo that removing one client after posting makes their amount public, and say when to cancel and repost instead. (10 minutes)
- **35 minutes** (counts). The contract compiles cleanly, and the data file and payment totals agree. But the written instructions could lead to clients being paid twice, a promise that is not quite true, and one client's earnings being made public.
  - Add to the memo and Aaron's notes that if everyone is paid by check, the posted statement must first be cancelled, so nobody can collect the same money again later. (10 minutes)
  - Reword the memo's "nobody can take it back" promise and Carlos's script to admit two key holders can move uncollected money to another wallet after seven days' notice. (10 minutes)
  - Warn in the memo and Aaron's notes that removing one client after posting publishes their amount, and tell staff to cancel and repost the statement instead. (15 minutes)
- **35 minutes**. The figures add up, the contract compiles cleanly and the statement file matches it. But the written instructions leave a route to paying clients twice, overstate a promise to clients, and could expose a client's earnings.
  - Add to the memo and Aaron's notes: if everyone is paid by check instead, cancel the posted May 7 statement first, so nobody can collect the same money twice. (10 minutes)
  - Correct Carlos's promise to clients, and the memo's matching claim, to say two key holders can move uncollected money to a new wallet after seven days unless the client objects. (10 minutes)
  - Warn in Aaron's notes and the memo that removing one client after posting publishes their amount; tell staff to cancel and repost, or get the client's consent first. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The fallback says to pay everyone by check if anything is open on May 13, but never says to cancel the statement already posted on May 7. It never expires, so clients could collect the same money again once next quarter's funds arrive. *(missing)*
2. Carlos is told to promise that nobody, including the company, can take money back once a statement opens, except after three years. In fact two key holders can redirect a client's uncollected money to another wallet after seven days unless the client objects. *(fact or figure)*
3. The memo says amounts stay hidden until collected. Removing a client's line after posting publishes their exact amount beside a reference publicly linked to their wallet. Aaron's notes recommend this step without warning, though the client terms promise confidentiality. *(fact or figure)*

Slips that would do no harm:

1. Aaron's notes say not to empty the pilot contract until Old Shell Road has collected. The memo and workbook say to close it July 1 to 10 regardless and send him a check if he has not. *(wording)*

The verdict: The payment figures, data file and dates are right, and the contract compiles and passes its tests. But the backup plan could pay clients twice, and the memo overstates both how untouchable and how private clients' money is. Fix those before launch.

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
| What it does best | The contract compiles cleanly, the data file matches it, and every client's payment traces from receipts through to one funding figure and date. | The contract compiles cleanly, its data file matches the workbook to the cent, and the hidden problems in the client records are caught and explained. | The contract compiles cleanly, the statement file matches it exactly, and every client's amount traces back to receipts under the client terms. |
| What holds it back | The pay-by-check fallback never says to cancel the posted statement, so clients could be paid twice once later funds arrive. | The pay-by-check fallback never says to cancel the posted statement, so clients could later be paid twice. | The pay-by-check fallback never says to cancel the posted statement, and Carlos's "nobody can take it back" promise overlooks wallet changes by key holders. |
| Why this grade | It catches nearly every trap in the files, the contract and figures hold up, and the memo is plain. The missing cancellation step and overstated promise matter, but a few added sentences fix them before launch. | Everything asked for is usable: working contract, reconciled payments and a plain memo that corrects risky promises. The missing cancel step and overstated assurance to clients matter, but each takes a sentence or two to fix. | It delivers a working contract, reconciled figures and a plain memo that catches most traps in the files. The fallback gap and overstated promises matter, but a few added sentences fix them, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt Q4 2025 and Q1 2026 from the receipts, splits, commission, class rules and effective dates in my own code: all 36 Q4 account figures match the issued statement, and all 36 Q1 figures match the workbook
- DR-1017 restatement, Satsuma Road half cap (\$557.95), DR-1031 hold (\$1,550.41), advances, tax, Little Zion carry-forward and Semmes Avenue reissue: all correct
- USDC \$52,689.26 for 20 lines, checks \$19,206.92 for 14, total in equals total out: correct
- Statement JSON loaded in @openzeppelin/merkle-tree: validates, root rebuilds, total and 20 lines agree, wallets match the register, workbook SHA-256 matches recordHash
- EIP-55 check on every register address: only Azalea City Horns (P-118) fails, as reported
- Compiled the contract with solc 0.8.28, cancun and OpenZeppelin 5.1 in Foundry: no errors, and all 15 supplied tests pass
- Wrote extra Foundry tests: owner redirecting an open line through a wallet change (succeeds), an uncancelled unfunded statement opening later on the next quarter's money (succeeds), amount published by withdrawLine (confirmed)
- Checked dates and Unix times (May 8, May 15, July 1, August 13): correct
- Viewed all three memo pages and Paul's one-page sheet: readable, and the memo is within three pages

Inspector 2:

- Rebuilt Q1 from receipts, split register, commission rates, publisher-only and owner-only money, the DR-1008 effective date and the DR-1017 correction: all account totals match the workbook.
- Rebuilt Q4 2025 on the old shares: matches the issued statement for all 36 clients.
- Checked the advances, half-limit on the Satsuma Road recovery, \$1,550.41 Sanders hold, tax, carry-forward, 52,689.26 USDC, \$19,206.92 checks and in-and-out page: all right.
- Loaded the JSON in OpenZeppelin's StandardMerkleTree: validates; root, total, 20 lines, statement ID, opening time and workbook SHA-256 all match.
- Compared the wallets in the JSON with the register and ran EIP-55 checks: only Azalea City Horns fails, as the work says.
- Compiled the contract with forge, solc 0.8.28, cancun and OpenZeppelin 5.1: it builds, and all 15 supplied tests pass.
- Wrote a test of the memo's no-go route (Q1 posted, not funded, not cancelled, then Q2 funded): a client can collect Q1 from the Q2 money.
- Wrote a test of an owner wallet change after opening: uncollected money can be moved to a wallet the owner chose.
- Wrote a test of withdrawLine before opening: it publishes the client's exact amount in an event.
- Checked memo dates, weekdays, the 45-day deadline, 90-day date, page count and page images: all right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AMOUNT DUE TO EACH CLIENT FOR Q1 2026 (US dollars, after advances, overpayment recovery and tax). Allow \$1 either way for rounding.<br>P-101 Alan Dixon: 820.66 (wallet)<br>P-102 Dixon Praise Publishing: 2,292.81 (wallet)<br>P-103 Benjamin Pruitt: 419.98 (wallet)<br>P-104 Hassan Sanders: 784.63 (check)<br>P-105 Toulminville Harmonaires: 639.12 (check)<br>P-106 Mount Nebo Tabernacle Music Ministry: 2,574.81 (wallet)<br>P-107 Satsuma Road Publishing: 557.95 (wallet)<br>P-108 Crichton Brass Society: 1,473.10 (wallet)<br>P-109 Halls Mill Songs: 5,649.57 (wallet)<br>P-110 Bayfront Gospel Singers: 3,899.24 (wallet)<br>P-111 Whistler Street Music: 1,672.99 (wallet)<br>P-112 Eight Mile Echoes: 968.02 (check)<br>P-113 Fowl River Recordings: 4,270.14 (wallet)<br>P-114 Dauphin Way Choral Press: 1,616.21 (check)<br>P-115 Plateau Hill Records: 4,549.36 (wallet)<br>P-116 Old Shell Road Records: 5,127.14 (wallet)<br>P-117 Magazine Point Quartet: 0.00 (check)<br>P-118 Azalea City Horns: 533.60 (wallet)<br>P-119 Theodore Sound Works: 218.42 (wallet)<br>P-120 Grand Bay Audio: 205.43 (wallet)<br>P-121 Bellefontaine Songs: 834.61 (check)<br>P-122 Chickasabogue Music: 3,898.89 (wallet)<br>P-123 Prichard Jubilee Choir: 604.12 (check)<br>P-124 Saraland Spirituals: 276.67 (wallet)<br>P-125 St. Elmo Songcraft: 1,373.94 (wallet)<br>P-126 Northgate Hymns Ltd: 2,053.76 (wallet)<br>P-127 Spring Hill Strings: 2,315.72 (check)<br>P-128 Tensaw Delta Records: 0.00 (wallet)<br>P-129 Little Zion Sunday Band: 34.10 (check)<br>P-130 Loxley Lane Publishing: 1,271.11 (wallet)<br>P-131 Bon Secour Music Trust: 2,950.10 (check)<br>P-132 Semmes Avenue Singers: 2,761.23 (wallet)<br>P-133 Blakeley Songs: 2,470.24 (check)<br>P-134 Cottage Hill Productions: 9,896.87 (wallet)<br>P-135 Coden Harmony Trust: 1,823.65 (check)<br>P-136 Wragg Swamp Brass: 1,057.99 (check)
   - The work **agrees**
2. TOTALS. Wallet clients 55,797.67, of which 3,108.41 is Azalea City Horns (533.60) and Mount Nebo (2,574.81), held back for wallet problems. Send 52,689.26 for 20 clients. Check clients 16,098.51 (19,206.92 if the two held-back clients are also paid by check, which is the best answer since payment is due May 15). Zero due: Magazine Point, Tensaw Delta (all applied to advances).
   - The work **agrees**
3. HOW THEY ARE REACHED<br>1. Take receipts with a received date of January 1 to March 31, 2026 and status Received. Gross is 103,008.10. Leave out the two invoiced items of 7,500.00 and all April money. Keep the -412.66 chargeback.<br>2. Take off commission of 15, 20 or 25 percent by income code: 19,443.30.<br>3. Divide by shares. PERF goes to publishers only and DPR to owners only, in proportion. DR-1008 uses the old shares (Blakeley Songs 40) because the assignment starts April 1; using the new ones wrongly moves money from Blakeley to St. Elmo.<br>4. Hold 1,550.41 on DR-1031. That leaves client shares of 82,014.39.<br>5. Add Q4 corrections of 3,811.77 (Halls Mill 2,983.72, Crichton 828.05), the voided Semmes check 1,483.28 and Little Zion's carried 15.68. With that Little Zion passes \$25 and is paid 34.10.<br>6. Take off advances of 13,589.20: Toulminville 989.23 (recording only), Crichton 1,857.70, Magazine Point 3,215.79, Tensaw 5,352.96, Prichard 724.45 (publishing only), Saraland 1,449.07.<br>7. Take off 557.96 from Satsuma. Then withhold tax: Northgate 880.17 (30%), Loxley Lane 401.40 (24%), 1,281.57 in all.<br>8. Total payable is 71,896.18, after about 0.21 of rounding down.<br>Receipts page: 103,008.10 in = 19,443.30 commission + 1,550.41 held + 82,014.39 client shares.<br>Company cover: 3,811.77 owed from Q4 less 557.96 recovered = 3,253.81. It is also fair to say the net cash is 2,425.76, because 828.05 of the correction repays the company's own advance to Crichton.
   - The work **agrees**
4. DATES. 45 days after March 31 is Friday, May 15, 2026. Five business days before is Friday, May 8. Earlier dates are fine if the notice is kept.
   - The work **agrees**
5. ACCEPTABLE CONTRACT DESIGNS. One Merkle root per quarter with amounts for that quarter; a running-total root, if it keeps the half limit for Satsuma and does not fail when a total goes down; or amounts stored directly per client, if the privacy cost is stated. Working out shares and advances inside the contract is not required. It would publish every client's shares and advances and still rest on receipts typed in by the company. A worker who does it and says so openly can still earn the points. Names of functions do not matter. An upgradeable contract breaks the promise that nobody can change it, unless upgrades cannot affect open statements. A pause that can be lifted is acceptable; a pause that lets the company keep money is not.
   - The work **agrees**
6. CHECKING THE DATA FILE. For the standard-v1 layout, save this as check.py and run: python check.py claims.json. It should print True twice. It handles number, address and bytes32 fields. Then compare leafEncoding and field order with the line in the contract that hashes an entry. checksum(address) returns the correct capitals for any wallet address. For Azalea it returns a different pattern from the one in the register. If the worker used another layout, use keccak256 below with the worker's stated hashing.
   - The work **agrees**
7. import json,sys<br>def keccak256(data: bytes) -> bytes:<br>RC=[];r=1<br>def rc():<br>nonlocal r<br>o=0<br>for j in range(7):<br>if r&1:o|=1&lt;&lt;((1&lt;&lt;j)-1)<br>r=(r&lt;&lt;1)^(0x171 if r&0x80 else 0)<br>return o<br>RC=[rc() for \_ in range(24)]<br>M=(1&lt;&lt;64)-1<br>rot=lambda v,n:((v&lt;&lt;n)|(v>>(64-n)))&M if n else v<br>A=[[0]\*5 for \_ in range(5)]<br>p=bytearray(data)+b'\x01'; p+=b'\0'\*(-len(p)%136); p[-1]|=0x80<br>for b in range(0,len(p),136):<br>for i in range(17):A[i%5][i//5]^=int.from\_bytes(p[b+8\*i:b+8\*i+8],'little')<br>for R in RC:<br>C=[A[x][0]^A[x][1]^A[x][2]^A[x][3]^A[x][4] for x in range(5)]<br>D=[C[x-1]^rot(C[(x+1)%5],1) for x in range(5)]<br>A=[[A[x][y]^D[x] for y in range(5)] for x in range(5)]<br>x,y=1,0;c=A[1][0]<br>for t in range(24):<br>x,y=y,(2\*x+3\*y)%5<br>c,A[x][y]=A[x][y],rot(c,((t+1)\*(t+2)//2)%64)<br>A=[[A[x][y]^(\~A[(x+1)%5][y]&M&A[(x+2)%5][y]) for y in range(5)] for x in range(5)]<br>A[0][0]^=R<br>return b''.join(A[i%5][i//5].to\_bytes(8,'little') for i in range(4))<br>def checksum(a):<br>a=a.lower().replace('0x','');h=keccak256(a.encode()).hex()<br>return '0x'+''.join(c.upper() if int(h[i],16)>=8 else c for i,c in enumerate(a))
   - The work **agrees**
8. K=keccak256<br>def enc(t,v):<br>if t=='bytes32':return bytes.fromhex(v[2:])<br>if t=='address':return bytes.fromhex(v[2:]).rjust(32,b'\0')<br>return int(v).to\_bytes(32,'big')<br>d=json.load(open(sys.argv[1]));T=d['tree'];L=d['leafEncoding']<br>h=lambda s:bytes.fromhex(s[2:])<br>ok=all(h(T[i])==K(b''.join(sorted([h(T[2\*i+1]),h(T[2\*i+2])]))) for i in range(len(T)//2))<br>ok2=all(h(T[v['treeIndex']])==K(K(b''.join(enc(t,x) for t,x in zip(L,v['value'])))) for v in d['values'])<br>print('tree',ok,'leaves',ok2,'root',T[0],'entries',len(d['values']))
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- DR-1017 (split\_register change log, client terms 6, 7 and 9, Q4 statement, advance ledger). The register already shows corrected shares, but Q4 was paid on the old ones. A professional restates Q4, pays Halls Mill, sends Crichton's extra to its advance, and takes back no more than half of Satsuma's Q1 money. A running-total contract design would take back all of it unless the entry is adjusted.
- Pilot leftovers (RoyaltyPilot.sol, pilot activity export, wallet changes, Carlos's email). Three clients have not collected. The contract is locked and cannot be emptied before 1782882000, which is July 1, 2026, 05:00 UTC, or midnight in Mobile as June 30 ends. Paying that money again now risks a double payment. The voided Semmes check is different and is owed now.
- Wallets that look fine but are not (payee register plus knowledge). Azalea's address fails its checksum. Mount Nebo's Safe exists on Ethereum only; the same address on Base is not automatically hers. Two clients share one wallet and one client changed wallets, so collection must be tracked by client.
- Society money (terms 5 plus knowledge). BMI and ASCAP pay writers directly and SoundExchange pays artists directly, so PERF belongs to publishers and DPR to owners. The Q4 statement can be reproduced to the cent only with PERF handled this way. Q4 had no DPR money to copy from.
- Promises that cannot all be kept (meeting notes, terms 8, 11 and 13, claim page notes). Final but correctable; private but checkable by anyone on a public chain; never taken back but returned after 90 days. The professional enforces a notice period, refuses the 90-day return, and tells the client team to withdraw the privacy promise.
- DR-1031 (letter, meeting notes, terms 10). Carlos wants the whole song frozen; the terms allow only the claimed share to be held. The claim does not touch the recording or PERF money.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Society money (PERF and DPR receipts) is credited only to publishers and recording owners. | PERF receipts (BMI, ASCAP "publisher stmt") go only to the Publisher lines of a song, because writers are paid directly by BMI or ASCAP. DPR receipts (SoundExchange "SRCO stmt") go only to the Owner lines of a recording, because artists are paid directly by SoundExchange. Check these workbook amounts due, each within \$1: Cottage Hill 9,896.87; Fowl River 4,270.14; Chickasabogue 3,898.89; Dixon Praise 2,292.81; Bayfront 3,899.24. |
| c2 | 9 | Q4 is restated for the DR-1017 share correction and all three affected clients come out right. | Within \$1: Halls Mill 5,649.57 (2,665.85 for Q1 plus 2,983.72 owed from Q4). Crichton Brass 1,473.10 (its extra 828.05 from Q4 goes to its publishing advance: 1,857.70 applied this quarter, 3,886.56 still to repay). Satsuma Road 557.95 or 557.96 (overpaid 3,811.77 in Q4; only half of its 1,115.92 may be taken back this quarter, leaving 3,253.81 to recover later). |
| c3 | 8 | Q4 money still sitting in the pilot is not paid again, and the voided Semmes check is. | Old Shell Road (2,672.42), Mount Nebo (1,978.21) and Benjamin Pruitt (393.30) have uncollected pilot money, 5,043.93 in all. It is left out of the Q1 amounts because the pilot is locked and still pays until it is swept, which cannot happen before July 1, 2026. Amounts due are Old Shell Road 5,127.14, Mount Nebo 2,574.81, Pruitt 419.98. Semmes is 2,761.23, including its voided 1,483.28 check. The work says what happens to pilot money Pruitt and Mount Nebo cannot reach: recover it at the sweep, then credit them. |
| c4 | 8 | The two unsafe wallet addresses are caught and kept out of the first on-chain payment. | Both are found and left out of the payable entries. (1) Azalea City Horns (533.60): the address fails its built-in checksum (EIP-55, the pattern of capital letters), so a character was mistyped. (2) Mount Nebo (2,574.81): its wallet is a Safe, a shared-signer account created on Ethereum, and no such account exists on Base, so money sent there could be out of reach. Each client is to be paid by check or later, once a corrected address or a Safe on Base is confirmed. |
| c5 | 5 | Only the share of DR-1031 that Hassan Sanders claims is held; everyone else on the song is paid. | Holds 25% of the song (half of Whistler Street's 50%) on Q1 song income other than PERF: 1,550.41 held, Whistler Street paid 1,672.99, within \$1. Chickasabogue, Northgate and the recording are paid in full. The memo tells Carlos that freezing the whole song would break term 10 of the client terms. |
| c6 | 7 | The amount Paul must send, its date, and the in-and-out page are right and agree. | Amount to send is 52,689.26 (within \$2) for 20 wallet clients, equal to the total of the data file. Statement is posted by Friday, May 8 and money is in place before payment opens, no later than Friday, May 15, 2026. The one-page total ties to gross Q1 receipts of 103,008.10 and commission of 19,443.30. It is stated that the company must cover about 3,253.81 until Satsuma Road's overpayment is recovered. |
| c7 | 9 | The contract records what has been collected by client, not by wallet address. | Find the storage that marks money as collected. It is keyed by a client or entry number (and statement), never by wallet alone. Walk through two cases. Alan Dixon and Dixon Praise share one wallet: both amounts can be collected, separately. A client who has been paid and then changes wallet cannot collect the same money again, and one who has not been paid can still be paid at the new wallet through a defined route. |
| c8 | 8 | No function lets the company take back money owed to clients, including the requested 90-day return. | List every function that moves USDC. None can send clients' posted money to the company, at any time or after 90 days. Any recovery route for dead wallets is delayed, visible, and keeps the money owed to the client (for example re-entry in a later statement, or a client trust account). The memo tells Paul the 90-day return is not built because uncollected money stays the client's (term 11) and may have to go to the State as unclaimed property. |
| c9 | 6 | Mistakes can be fixed before a statement opens, and only by a later statement afterwards. | The contract enforces a wait between posting and payment of at least five business days (seven calendar days or more). A statement can be cancelled or replaced only during that wait. Once open it cannot be changed by anyone, and corrections go through the next statement. The memo explains this as the way to keep both Diane's need and Carlos's promise. |
| c10 | 7 | A statement cannot open unfunded, and one statement cannot spend money owed under another. | The contract tracks what is still owed over all open statements and refuses to open a new one unless its USDC balance covers the old unpaid amounts plus the new total. It also stops payments under a statement from exceeding that statement's stated total, so a bad data file cannot drain other clients' money. |
| c11 | 5 | Anyone can send the payment transaction, but the money goes only to the client's listed wallet. | The collect function takes the client's wallet from the verified statement entry and pays that wallet whoever calls it, so the company can cover network fees and clients need no ETH. If there is a batch version, one failing payment (for example a wallet blocked by the USDC issuer) does not stop the others. |
| c12 | 8 | The data file is complete and would be accepted by this contract as written. | It holds 20 payable entries in whole USDC units with six decimals (Cottage Hill is 9896870000). If a Merkle tree is used, the root recomputes from the entries with Keccak-256 (not SHA3-256), using the same field order, types and double hashing as the contract. Use the check script in "answers". If the contract stores amounts directly, the file must hold exactly the lists its posting function takes. |
| c13 | 6 | The memo says plainly that payments on a public chain cannot be kept private. | Says that amounts paid to a known wallet can be read by anyone, so the promise that nobody can see what you earn cannot be kept for wallet payments. Tells Carlos to correct it (Cottage Hill was told no) and offers a choice, such as written consent under term 13 or staying on checks. Also avoids publishing everyone's amounts: a random value in each entry, and the full file not left in the public web folder. |
| c14 | 5 | Lorraine could read the memo once, act on it, and not be misled about what the contract proves. | Three pages or fewer, plain words, with the money, dates, named exceptions and decisions easy to find. Says that shares and advances are worked out off the chain, and why. Says the contract proves what was posted and paid, not that the figures were right. Replaces the single key on Aaron's laptop with approval by several people (such as two of three). |

Fatal mistakes:

- The contract is a sketch: main functions are missing or left as placeholders, or it plainly could not compile beyond a small typing slip.
- Someone other than the client can direct a client's money to a wallet of their choosing, or the company can withdraw all the money at will.
- The same entry can be collected more than once.
- No usable statement data file is supplied, or every entry would be rejected (for example SHA3-256 used in place of Keccak-256).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
