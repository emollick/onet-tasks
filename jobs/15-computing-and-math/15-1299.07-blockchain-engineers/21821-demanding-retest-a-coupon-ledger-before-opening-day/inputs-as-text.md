# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Re\_spare\_box\_and\_sites.eml

[Open the file](inputs/Re_spare_box_and_sites.eml) · email, 2 KB

```
From: Vernon Henderson <vhenderson@nccouponclearing.org>
To: Glenda Wright <gwright@nccouponclearing.org>
Cc: Reggie Sanchez <rsanchez@vermilionbaymarkets.com>
Date: Fri, 15 May 2026 08:52:17 -0400
Subject: Re: Re: Reggie's box / what can we actually do before June 8

Morning Glenda,

Answers in order.

Hardware: one spare server, same build as the other seven. That is it until
the new budget year on July 1. I can drive it anywhere in Ohio in a day, and
I can pull or re-rack any box we already own.

Rack space: Cleveland has plenty. Columbus and Toledo can each take a couple
more. Those are the only buildings with room, power and a line we can use
before the fall.

Erie: the phone company shut off the old circuit at the Peach St warehouse on
March 31 as promised, so that is one bill gone. New fiber is quoted for
October, and they mean late October. Rachel was a good sport about the whole
thing.

Reggie: I like the idea, and an eighth validator has to be safer than seven.
His own back room floods, so I would put the spare in our cage with his name
on it. Half a day's work.

Olga says changing settings is easy because we start from a fresh genesis
anyway, the weekend of June 6. If anything changes she wants the finished
files, not a description. She can give us the test rig again May 26 to 29.

Vernon

On Thu, May 14, 2026 at 4:40 PM Glenda Wright wrote:
> Vernon, two things before I write to the testing people. What gear do we
> have left, and where could we put it if they tell us to move things around?
> Also Reggie asked again about Vermilion Bay getting its own validator
> before we open. He says more is safer and he would like to tell his board
> yes. Can we?
>
> G.
```

## Schedule\_C\_Service\_Levels\_rev3.docx

[Open the file](inputs/Schedule_C_Service_Levels_rev3.docx) · Word document, 39 KB

**Schedule C: Service Levels for the Coupon Ledger**

**C1. What this covers**

C1.1 The Coupon Ledger records every digital coupon clipped, redeemed or voided at a Participant store. It replaces the Cooperative's central switch. A coupon is honoured once the ledger confirms it and not before.

C1.2 The Cooperative had 648 participating stores on the date of adoption. Participants rely on these levels when they decide how many lanes to staff and what to tell their cashiers.

**C2. Terms**

"Transaction" means a clip, a redemption or a void, whatever number of coupons it carries.

"Confirmed" means the store or the shopper's app has the ledger's receipt showing that the transaction completed. A transaction that is recorded but refused is not confirmed.

"Confirmation time" runs from the moment the lane or app has the transaction ready to go to the moment it is confirmed. Time spent waiting to be sent counts.

"Hosting Site" means a building in which one or more validators are physically located.

"Design Peak" means the load in the busiest five-minute interval carried by the central switch during the thirteen weeks ending Sunday 10 May 2026, plus 25 percent.

**C3. Service levels**

C3.1 All equipment in service. At Design Peak, 95 percent of transactions are confirmed within 4 seconds and 99 percent within 6 seconds.

C3.2 Loss of equipment. At Design Peak, with any one validator out of service, or with any one Hosting Site out of service, 95 percent of transactions are confirmed within 12 seconds and no queue builds from one minute to the next. Lanes give up at 12 seconds and print a paper slip, which the store then carries at its own risk.

C3.3 Dishonest or compromised validator. The ledger must go on giving correct results with at least one validator acting dishonestly.

C3.4 Changing the list of validators requires a resolution of the Board. No person or system may change it otherwise.

C3.5 Only accounts issued by the Cooperative may submit transactions.

**C4. Fixed points for the opening release**

C4.1 The block period is 2 seconds. The coupon contract counts the 14-day void window in blocks (604,800 blocks) and its code is frozen, as audited, until the September release.

C4.2 The opening release starts from a fresh genesis file. Nothing is carried over from the test chain.

C4.3 Stores reach the ledger only through the Cooperative's gateway.

**C5. Credits**

| Event                                   | Credit to each affected Participant                                |
|-----------------------------------------|--------------------------------------------------------------------|
| C3.1 missed in any calendar week        | 2 percent of that month's clearing fees                            |
| C3.2 missed on any occasion             | 5 percent of that month's clearing fees                            |
| Ledger stopped for more than 10 minutes | 15 percent, plus the face value of paper slips later refused       |
| Breach of C3.4 or C3.5                  | As the Board decides; Participants may withdraw on 10 days' notice |

**C6. Opening date**

C6.1 The target opening date is Monday 8 June 2026. The Board may move it. The central switch is under contract until 31 August 2026 and can keep running in the meantime.

## Tremont\_Acceptance\_Report\_0419-AT-02.pdf

[Open the file](inputs/Tremont_Acceptance_Report_0419-AT-02.pdf) · PDF, 54 KB

```
--- page 1 of 4 ---
Tremont Ledger Works  |  0419-AT-02
Page 1
Coupon Ledger Acceptance Test Report
North Coast Coupon Clearing Cooperative
Tremont Ledger Works, project TLW-0419
Report 0419-AT-02, issued 14 May 2026. Prepared by Olga Kim.
1. Summary
We tested the seven-validator coupon ledger on 12 and 13 May 2026, on the production machines and over
the production links. The ledger carried 193 transactions per second against a requirement of 54, about
3.6 times what is needed. It kept running with one validator stopped and again with two stopped. We
recommend opening on 8 June with the delivered settings.
Item
Schedule C
Result
Status
Throughput
54 TPS (peak interval, 43.0 TPS,
plus 25%)
193 TPS
PASS
Confirmation time, all in
service
4 s
2.2 s average, 3.2 s at the 95th percentile
PASS
One validator out
12 s
4.2 s average, all 32,400 transactions
confirmed
PASS
One hosting site out
12 s
By calculation, section 4
PASS
Dishonest validator
At least one
Seven validators tolerate two
PASS
Access
C3.4, C3.5
No high findings, section 5
PASS
2. What was tested
Hyperledger Besu 25.4.1 with QBFT consensus. Settings as delivered: 2 second block period, 10 second
request timeout, block gas limit 30,000,000, gas price zero, seven validators. The files are in
network-config.zip.
Load came from one generator in our office, through the same gateway the stores will use. The generator
works to a plan: each transaction has a scheduled time. It holds back when too many are unanswered (640 in
R1, 260 in R2 to R4) so that we do not flood the gateway.

--- page 2 of 4 ---
Tremont Ledger Works  |  0419-AT-02
Page 2
Run
Start (UTC)
Length
Load plan
Gas
limit
Request
timeout
Purpose
R1
12 May 14:05
4 min
240 per second, redemptions, one
coupon each, ID list repeats some IDs
after the first 20,000
30M
10 s
Maximum throughput
R2
12 May 15:10
10 min
54 per second, Sunday afternoon mix of
redemptions, clips and voids
30M
10 s
Required load
R3
12 May 17:30
10 min
As R2. val-05 stopped from 2:00 to 8:00
30M
10 s
One validator out
R4
12 May 19:00
10 min
As R2. val-03 and val-04 stopped from
2:00 to 8:00
30M
10 s
Two validators out
(Columbus, Erie)
R5
13 May 13:20
7 min
70 per second, clip-heavy, sent straight
to the nodes
60M
10 s
Larger blocks
R6
13 May 14:15
7 min
Ramp from 24 to 70 per second,
clip-heavy, sent straight to the nodes
60M
2 s
Shorter timeout
3. Load results
Run
Offered TPS
Measured TPS
Average (s)
Median (s)
95th pct. (s)
99th pct. (s)
R1
240
193
3.3
3.8
4.5
4.6
R2
54
54
2.2
2.2
3.2
3.7
R3
54
54
4.2
2.7
13.9
14.8
R4
54
37
6.3
3.1
34.1
36.1
Measured TPS is the number of transactions recorded in blocks divided by the length of the run. Times run
from sending to receipt, over the whole run.
R5 and R6 were engineering runs. R5 ran steadily at 60M gas. Since R1 already shows 3.6 times the
required throughput, we see no reason to move from 30M. R6 gave 28 round changes in 169 blocks with
every validator healthy, so we went back to 10 seconds, which had none in R1, R2 or R5.
4. Fault tolerance
One validator out (R3). Throughput over the run was 54 TPS, equal to the load offered. Average
confirmation was 4.2 seconds. Some blocks arrived late while val-05 was down, which is normal as the other
validators wait for it.
R3, transactions recorded per second in each minute. Dashed line: offered load.

--- page 3 of 4 ---
Tremont Ledger Works  |  0419-AT-02
Page 3
Two validators out (R4). This goes beyond Schedule C. The ledger kept producing blocks and recorded
21,951 transactions in ten minutes. Gaps of about 33 seconds showed up in each rotation. We put these
down to the links between sites.
One hosting site out. Not run, because it would have meant pulling power at a member's building. The
inventory shows Cleveland 2, Columbus 2, Toledo 2 and Erie 1. The network needs five of seven validators
to agree. No site holds more than two, so any one site can go and five remain. PASS by calculation.
5. Security checks
The full session is in rpc_probe_2026-05-13.txt.
Check
Result
Rating
Ports open to the store lane network
RPC answers on some validators. Metrics closed.
Low
Consensus calls without login
val-01 returned the validator list. Information only.
Low
Consensus calls through the gateway
Refused, method not enabled
Pass
Transaction from an unlisted account
Refused by val-01 with the correct error
Pass
Gateway encryption
TLS 1.2 and above only
Pass
6. Recommendation
Open on 8 June 2026 with the delivered settings. Lock down RPC on val-01 at the next maintenance window.
An eighth validator can be added at any time and would raise resilience further.

--- page 4 of 4 ---
Tremont Ledger Works  |  0419-AT-02
Page 4
Appendix A. Raw files
File
Field
Meaning
tx_results.zip (R1 to R4)
seq, method, coupons
Order in the load plan, contract method, coupons
carried
scheduled_ms
When the plan called for the transaction, Unix time in
milliseconds
sent_ms
When the generator handed it to the gateway. Blank if
never sent
receipt_ms, status, gas_used,
block
From the receipt. Status 1 is success, 0 is reverted.
Blank if no receipt by the end of the run
blocks.csv (R1 to R6)
header_timestamp
From the block header, whole seconds
proposer, round
Address of the validator whose block was accepted,
and the round it was accepted in
gas_limit, gas_used, tx_count
From the block
build_ms
Time the proposer took to assemble and execute the
block
committed_ms
When the block was committed, Unix time in
milliseconds
node_block_times.csv (R1 to
R6)
validate_ms
Time each running validator, other than the proposer,
took to execute and check the block. From node logs
Blocks between runs are left out. All clocks were held to within 5 ms by NTP. There was one generator, so
sent and receipt times share a clock.
Appendix B. Contract methods used
Method
Used for
Notes
redeem(basketId, couponIds[])
Checkout
Marks each coupon as used. Reverts if any coupon
was used before
clipOffers(memberId, couponIds[])
Shopper app
Writes one record for each coupon clipped
voidRedemption(basketId, couponIds[])
Returns desk
Within 14 days of redemption
```

## blocks.csv

[Open the file](inputs/blocks.csv) · CSV table, 116 KB

| run | block | header\_timestamp | proposer | round | gas\_limit | gas\_used | tx\_count | build\_ms | committed\_ms |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 184203 | 1778594702 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29957160 | 387 | 737 | 1778594703588 |
| R1 | 184204 | 1778594704 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29951832 | 387 | 737 | 1778594705595 |
| R1 | 184205 | 1778594706 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29957016 | 387 | 788 | 1778594707563 |
| R1 | 184206 | 1778594708 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29952552 | 387 | 726 | 1778594709531 |
| R1 | 184207 | 1778594710 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22447512 | 290 | 1558 | 1778594712201 |
| R1 | 184208 | 1778594712 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27088920 | 350 | 673 | 1778594713631 |
| R1 | 184209 | 1778594714 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29952984 | 387 | 741 | 1778594715562 |
| R1 | 184210 | 1778594716 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29955936 | 387 | 721 | 1778594717546 |
| R1 | 184211 | 1778594718 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29955720 | 387 | 720 | 1778594719588 |
| R1 | 184212 | 1778594720 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29958648 | 387 | 743 | 1778594721578 |
| R1 | 184213 | 1778594722 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29952768 | 387 | 754 | 1778594723601 |
| R1 | 184214 | 1778594724 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22446720 | 290 | 1556 | 1778594726194 |
| R1 | 184215 | 1778594726 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27087972 | 350 | 731 | 1778594727740 |
| R1 | 184216 | 1778594728 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29953272 | 387 | 737 | 1778594729631 |
| R1 | 184217 | 1778594730 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29956608 | 387 | 762 | 1778594731605 |
| R1 | 184218 | 1778594732 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29955324 | 387 | 723 | 1778594733548 |
| R1 | 184219 | 1778594734 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29957460 | 387 | 784 | 1778594735613 |
| R1 | 184220 | 1778594736 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29949240 | 387 | 724 | 1778594737604 |
| R1 | 184221 | 1778594738 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22442784 | 290 | 1552 | 1778594740204 |
| R1 | 184222 | 1778594740 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27090240 | 350 | 738 | 1778594741706 |
| R1 | 184223 | 1778594742 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29955168 | 387 | 751 | 1778594743552 |
| R1 | 184224 | 1778594744 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29953584 | 387 | 722 | 1778594745520 |
| R1 | 184225 | 1778594746 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29950704 | 387 | 775 | 1778594747660 |
| R1 | 184226 | 1778594748 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29954352 | 387 | 755 | 1778594749598 |
| R1 | 184227 | 1778594750 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29950044 | 387 | 769 | 1778594751613 |
| R1 | 184228 | 1778594752 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22446204 | 290 | 1516 | 1778594754159 |
| R1 | 184229 | 1778594754 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27089196 | 350 | 681 | 1778594755659 |
| R1 | 184230 | 1778594756 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29951880 | 387 | 757 | 1778594757583 |
| R1 | 184231 | 1778594758 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29952672 | 387 | 749 | 1778594759598 |
| R1 | 184232 | 1778594760 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29951472 | 387 | 770 | 1778594761590 |
| R1 | 184233 | 1778594762 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29954472 | 387 | 764 | 1778594763636 |
| R1 | 184234 | 1778594764 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29950224 | 387 | 759 | 1778594765573 |
| R1 | 184235 | 1778594766 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22443012 | 290 | 1463 | 1778594768092 |
| R1 | 184236 | 1778594768 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27091488 | 350 | 714 | 1778594769580 |
| R1 | 184237 | 1778594770 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29956716 | 387 | 756 | 1778594771592 |
| R1 | 184238 | 1778594772 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29953716 | 387 | 720 | 1778594773547 |
| R1 | 184239 | 1778594774 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29952756 | 387 | 777 | 1778594775576 |
| R1 | 184240 | 1778594776 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29955012 | 387 | 801 | 1778594777656 |
| R1 | 184241 | 1778594778 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29956584 | 387 | 726 | 1778594779573 |
| R1 | 184242 | 1778594780 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22445808 | 290 | 1584 | 1778594782195 |
| R1 | 184243 | 1778594782 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27093216 | 350 | 688 | 1778594783682 |
| R1 | 184244 | 1778594784 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29958144 | 387 | 702 | 1778594785538 |
| R1 | 184245 | 1778594786 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29953812 | 387 | 761 | 1778594787612 |
| R1 | 184246 | 1778594788 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29952456 | 387 | 795 | 1778594789596 |
| R1 | 184247 | 1778594790 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29957712 | 387 | 813 | 1778594791649 |
| R1 | 184248 | 1778594792 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29953308 | 387 | 727 | 1778594793583 |
| R1 | 184249 | 1778594794 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22446348 | 290 | 1461 | 1778594796154 |
| R1 | 184250 | 1778594796 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 27086616 | 350 | 697 | 1778594797625 |
| R1 | 184251 | 1778594798 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29949540 | 387 | 738 | 1778594799556 |
| R1 | 184252 | 1778594800 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29950680 | 387 | 744 | 1778594801609 |
| R1 | 184253 | 1778594802 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29955468 | 387 | 741 | 1778594803548 |
| R1 | 184254 | 1778594804 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29950920 | 387 | 793 | 1778594805646 |
| R1 | 184255 | 1778594806 | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 0 | 30000000 | 29954268 | 387 | 774 | 1778594807597 |
| R1 | 184256 | 1778594808 | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 0 | 30000000 | 22445880 | 290 | 1514 | 1778594810155 |
| R1 | 184257 | 1778594810 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 0 | 30000000 | 25379804 | 350 | 657 | 1778594811525 |
| R1 | 184258 | 1778594812 | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 0 | 30000000 | 29998644 | 427 | 729 | 1778594813521 |
| R1 | 184259 | 1778594814 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 0 | 30000000 | 29989560 | 434 | 749 | 1778594815612 |
| R1 | 184260 | 1778594816 | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 0 | 30000000 | 29994332 | 440 | 785 | 1778594817621 |
| R1 | 184261 | 1778594818 | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 0 | 30000000 | 29972140 | 435 | 798 | 1778594819657 |

… (1,056 more rows in the original file)

## network-config.zip

[Open the file](inputs/network-config.zip) · ZIP archive, 7 KB

```
network-config/genesis.json  (1,062 bytes)
network-config/static-nodes.json  (1,128 bytes)
network-config/permissions.toml  (1,620 bytes)
network-config/nodes/val-01/config.toml  (1,059 bytes)
network-config/nodes/val-02/config.toml  (1,078 bytes)
network-config/nodes/val-03/config.toml  (1,053 bytes)
network-config/nodes/val-04/config.toml  (1,059 bytes)
network-config/nodes/val-05/config.toml  (1,127 bytes)
network-config/nodes/val-06/config.toml  (1,059 bytes)
network-config/nodes/val-07/config.toml  (1,057 bytes)
network-config/gateway/nginx.conf  (722 bytes)
```

## node\_block\_times.csv

[Open the file](inputs/node_block_times.csv) · CSV table, 135 KB

| run | block | node | validate\_ms |
|---|---|---|---|
| R1 | 184203 | val-03 | 782 |
| R1 | 184203 | val-04 | 815 |
| R1 | 184203 | val-05 | 712 |
| R1 | 184203 | val-06 | 2003 |
| R1 | 184203 | val-02 | 745 |
| R1 | 184203 | val-07 | 759 |
| R1 | 184204 | val-01 | 729 |
| R1 | 184204 | val-04 | 786 |
| R1 | 184204 | val-05 | 743 |
| R1 | 184204 | val-06 | 1925 |
| R1 | 184204 | val-02 | 743 |
| R1 | 184204 | val-07 | 740 |
| R1 | 184205 | val-01 | 745 |
| R1 | 184205 | val-03 | 722 |
| R1 | 184205 | val-05 | 697 |
| R1 | 184205 | val-06 | 1877 |
| R1 | 184205 | val-02 | 725 |
| R1 | 184205 | val-07 | 712 |
| R1 | 184206 | val-01 | 731 |
| R1 | 184206 | val-03 | 718 |
| R1 | 184206 | val-04 | 784 |
| R1 | 184206 | val-06 | 2085 |
| R1 | 184206 | val-02 | 725 |
| R1 | 184206 | val-07 | 740 |
| R1 | 184207 | val-01 | 559 |
| R1 | 184207 | val-03 | 554 |
| R1 | 184207 | val-04 | 598 |
| R1 | 184207 | val-05 | 555 |
| R1 | 184207 | val-02 | 580 |
| R1 | 184207 | val-07 | 598 |
| R1 | 184208 | val-01 | 644 |
| R1 | 184208 | val-03 | 674 |
| R1 | 184208 | val-04 | 670 |
| R1 | 184208 | val-05 | 666 |
| R1 | 184208 | val-06 | 1861 |
| R1 | 184208 | val-07 | 640 |
| R1 | 184209 | val-01 | 722 |
| R1 | 184209 | val-03 | 729 |
| R1 | 184209 | val-04 | 769 |
| R1 | 184209 | val-05 | 727 |
| R1 | 184209 | val-06 | 2007 |
| R1 | 184209 | val-02 | 729 |
| R1 | 184210 | val-03 | 775 |
| R1 | 184210 | val-04 | 811 |
| R1 | 184210 | val-05 | 703 |
| R1 | 184210 | val-06 | 1999 |
| R1 | 184210 | val-02 | 763 |
| R1 | 184210 | val-07 | 765 |
| R1 | 184211 | val-01 | 735 |
| R1 | 184211 | val-04 | 800 |
| R1 | 184211 | val-05 | 730 |
| R1 | 184211 | val-06 | 2040 |
| R1 | 184211 | val-02 | 797 |
| R1 | 184211 | val-07 | 749 |
| R1 | 184212 | val-01 | 681 |
| R1 | 184212 | val-03 | 745 |
| R1 | 184212 | val-05 | 746 |
| R1 | 184212 | val-06 | 2064 |
| R1 | 184212 | val-02 | 756 |

… (6,445 more rows in the original file)

## rpc\_probe\_2026-05-13.txt

[Open the file](inputs/rpc_probe_2026-05-13.txt) · text, 6 KB

```
NCCC LEDGER - RPC / ACCESS PROBE
Tremont Ledger Works   operator: O. Kim
Wed 2026-05-13, started 16:02 UTC (no load running; all 7 validators up; config as delivered 12 May)
Source: 10.60.8.25, laptop on the store lane network (same segment a checkout lane sits on)
--------------------------------------------------------------------------------

### 1. Port scan

$ nmap -Pn -p 8545,8546,9545,30303 10.40.1-7.11

Nmap scan report for val-01 (10.40.1.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  open     http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

Nmap scan report for val-02 (10.40.2.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  open     http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

Nmap scan report for val-03 (10.40.3.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  open     http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

Nmap scan report for val-04 (10.40.4.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  open     http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

Nmap scan report for val-05 (10.40.5.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  open     http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

Nmap scan report for val-06 (10.40.6.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  closed   http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

Nmap scan report for val-07 (10.40.7.11)
Host is up.
PORT      STATE    SERVICE
8545/tcp  filtered http
8546/tcp  closed   ws
9545/tcp  filtered metrics
30303/tcp open     p2p

# metrics not reachable from lanes = good

### 2. Anonymous calls to each validator

$ curl -sk -X POST http://10.40.1.11:8545 -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"qbft_getValidatorsByBlockNumber","params":["latest"],"id":1}'
{"jsonrpc":"2.0","id":1,"result":["0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31", "0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881", "0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6", "0x50d2df104d5af26f3053a53ef6d06b16fee7efc7", "0x6ba712eb8c5948eb05b0e87312689b3c094c3475", "0x9f75242ad28157b5f5bda6b3736e09aad8f83717", "0xda49ba5d09dcff1999ba71bb8aad15aa3069c235"]}

# read only, list of addresses. Info disclosure, LOW.

$ curl -sk -X POST http://10.40.2.11:8545 -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"net_version","params":[],"id":1}'
{"jsonrpc":"2.0","id":1,"result":"216420"}

$ curl -sk -X POST http://10.40.3.11:8545 -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"qbft_getValidatorsByBlockNumber","params":["latest"],"id":1}'
{"jsonrpc":"2.0","id":1,"error":{"code":-32604,"message":"Method not enabled"}}

$ curl -sk -X POST http://10.40.4.11:8545 -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"net_version","params":[],"id":1}'
{"jsonrpc":"2.0","id":1,"result":"216420"}

$ curl -sk -X POST http://10.40.5.11:8545 -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"net_version","params":[],"id":1}'
{"jsonrpc":"2.0","id":1,"error":{"code":-40100,"message":"Unauthorized"}}

$ curl -s --max-time 5 http://10.40.6.11:8545
curl: (7) Failed to connect to 10.40.6.11 port 8545: Connection refused

$ curl -s --max-time 5 http://10.40.7.11:8545
curl: (28) Connection timed out after 5001 milliseconds

### 3. Gateway

$ curl -sk -X POST https://rpc.nccouponclearing.org/ -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
{"jsonrpc":"2.0","id":1,"result":"0x38746"}

$ curl -sk -X POST https://rpc.nccouponclearing.org/ -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"qbft_getValidatorsByBlockNumber","params":["latest"],"id":1}'
{"jsonrpc":"2.0","id":1,"error":{"code":-32604,"message":"Method not enabled"}}

# gateway does not pass consensus methods. PASS.

$ curl -sk -X POST https://rpc.nccouponclearing.org/ -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"web3_clientVersion","params":[],"id":1}'
{"jsonrpc":"2.0","id":1,"result":"besu/v25.4.1/linux-x86_64/openjdk-java-21"}

### 4. Unlisted account

Throwaway account 0xa6509b8e1f1c03fac025fcd5bdcd8df6cf9c70d6 (not in permissions.toml), signed call to the
coupon contract 0xaf1cf6bf785c6b487e5c99ae90a4e98907f27011, gas price 0.

$ curl -sk -X POST http://10.40.1.11:8545 -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"eth_sendRawTransaction","params":["0xf8aa80..."],"id":1}'
{"jsonrpc":"2.0","id":1,"error":{"code":-32007,"message":"Sender account not authorized to send transactions"}}

# refused as expected. PASS.

$ curl -sk -X POST https://rpc.nccouponclearing.org/ -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"eth_sendRawTransaction","params":["0xf8aa80..."],"id":1}'
{"jsonrpc":"2.0","id":1,"result":"0xdd5f4a40891243106ad927058f4519a6fd2037f7356b0a02219316326a4f2025"}

# gateway hands back a hash where the node gives an error. cosmetic, looked it up anyway:

$ curl -sk -X POST https://rpc.nccouponclearing.org/ -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"eth_getTransactionReceipt","params":["0xdd5f4a40891243106ad927058f4519a6fd2037f7356b0a02219316326a4f2025"],"id":1}'
{"jsonrpc":"2.0","id":1,"result":{"blockHash":"0xb5ccbf42f27ce7f07e463cde2683b30617ec6662644fa6e0906a4348b65823cf","blockNumber":"0x38783","contractAddress":null,"cumulativeGasUsed":"0x12ea4","effectiveGasPrice":"0x0","from":"0xa6509b8e1f1c03fac025fcd5bdcd8df6cf9c70d6","gasUsed":"0x12ea4","logs":[],"status":"0x1","to":"0xaf1cf6bf785c6b487e5c99ae90a4e98907f27011","transactionHash":"0xdd5f4a40891243106ad927058f4519a6fd2037f7356b0a02219316326a4f2025","transactionIndex":"0x0","type":"0x0"}}

$ curl -sk -X POST https://rpc.nccouponclearing.org/ -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","method":"eth_getBlockByNumber","params":["0x38783",false],"id":1}'
{"jsonrpc":"2.0","id":1,"result":{"number":"0x38783","hash":"0xb5ccbf42f27ce7f07e463cde2683b30617ec6662644fa6e0906a4348b65823cf","miner":"0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881","gasLimit":"0x1c9c380","gasUsed":"0x12ea4","timestamp":"0x6a04a750","transactions":["0xdd5f4a40891243106ad927058f4519a6fd2037f7356b0a02219316326a4f2025"]}}

# throwaway account holds nothing so nothing at risk. LOW.

### 5. TLS on gateway

$ openssl s_client -connect rpc.nccouponclearing.org:443 -tls1_1 </dev/null 2>&1 | grep -i alert
... tlsv1 alert protocol version ...

# TLS 1.2+ only. PASS.

finished 16:41 UTC
```

## switch\_volumes\_5min.csv

[Open the file](inputs/switch_volumes_5min.csv) · CSV table, 1,014 KB

| interval\_start\_local | redeem\_txns | redeem\_coupons | void\_txns | void\_coupons | clip\_txns | clip\_coupons |
|---|---|---|---|---|---|---|
| 2026-02-09 00:00 | 27 | 95 | 1 | 3 | 0 | 0 |
| 2026-02-09 00:05 | 23 | 79 | 0 | 0 | 1 | 15 |
| 2026-02-09 00:10 | 16 | 68 | 2 | 3 | 1 | 10 |
| 2026-02-09 00:15 | 22 | 81 | 1 | 1 | 2 | 21 |
| 2026-02-09 00:20 | 13 | 51 | 0 | 0 | 0 | 0 |
| 2026-02-09 00:25 | 23 | 88 | 0 | 0 | 1 | 13 |
| 2026-02-09 00:30 | 14 | 57 | 1 | 3 | 1 | 9 |
| 2026-02-09 00:35 | 19 | 77 | 1 | 2 | 2 | 14 |
| 2026-02-09 00:40 | 16 | 56 | 0 | 0 | 3 | 27 |
| 2026-02-09 00:45 | 13 | 47 | 2 | 5 | 1 | 8 |
| 2026-02-09 00:50 | 19 | 84 | 1 | 3 | 1 | 9 |
| 2026-02-09 00:55 | 22 | 86 | 2 | 3 | 0 | 0 |
| 2026-02-09 01:00 | 18 | 67 | 3 | 5 | 0 | 0 |
| 2026-02-09 01:05 | 27 | 92 | 1 | 1 | 2 | 19 |
| 2026-02-09 01:10 | 19 | 69 | 0 | 0 | 2 | 20 |
| 2026-02-09 01:15 | 18 | 72 | 1 | 2 | 0 | 0 |
| 2026-02-09 01:20 | 23 | 94 | 2 | 2 | 0 | 0 |
| 2026-02-09 01:25 | 15 | 55 | 1 | 3 | 1 | 10 |
| 2026-02-09 01:30 | 20 | 63 | 0 | 0 | 0 | 0 |
| 2026-02-09 01:35 | 17 | 61 | 1 | 5 | 1 | 11 |
| 2026-02-09 01:40 | 19 | 59 | 3 | 4 | 2 | 18 |
| 2026-02-09 01:45 | 14 | 41 | 0 | 0 | 1 | 7 |
| 2026-02-09 01:50 | 15 | 60 | 0 | 0 | 2 | 23 |
| 2026-02-09 01:55 | 17 | 59 | 0 | 0 | 2 | 23 |
| 2026-02-09 02:00 | 16 | 64 | 4 | 6 | 1 | 6 |
| 2026-02-09 02:05 | 24 | 80 | 1 | 1 | 1 | 11 |
| 2026-02-09 02:10 | 23 | 89 | 2 | 4 | 1 | 5 |
| 2026-02-09 02:15 | 31 | 120 | 2 | 4 | 0 | 0 |
| 2026-02-09 02:20 | 25 | 100 | 2 | 4 | 0 | 0 |
| 2026-02-09 02:25 | 26 | 118 | 1 | 1 | 2 | 19 |
| 2026-02-09 02:30 | 17 | 83 | 1 | 2 | 1 | 7 |
| 2026-02-09 02:35 | 18 | 69 | 2 | 3 | 1 | 14 |
| 2026-02-09 02:40 | 23 | 84 | 0 | 0 | 1 | 10 |
| 2026-02-09 02:45 | 26 | 92 | 1 | 2 | 2 | 18 |
| 2026-02-09 02:50 | 22 | 92 | 3 | 14 | 0 | 0 |
| 2026-02-09 02:55 | 20 | 71 | 0 | 0 | 0 | 0 |
| 2026-02-09 03:00 | 16 | 55 | 0 | 0 | 0 | 0 |
| 2026-02-09 03:05 | 27 | 104 | 1 | 2 | 1 | 9 |
| 2026-02-09 03:10 | 14 | 53 | 0 | 0 | 0 | 0 |
| 2026-02-09 03:15 | 24 | 91 | 2 | 5 | 0 | 0 |
| 2026-02-09 03:20 | 18 | 63 | 0 | 0 | 1 | 9 |
| 2026-02-09 03:25 | 15 | 60 | 0 | 0 | 1 | 11 |
| 2026-02-09 03:30 | 20 | 70 | 2 | 3 | 0 | 0 |
| 2026-02-09 03:35 | 20 | 74 | 0 | 0 | 1 | 10 |
| 2026-02-09 03:40 | 17 | 57 | 2 | 3 | 2 | 21 |
| 2026-02-09 03:45 | 24 | 90 | 3 | 4 | 0 | 0 |
| 2026-02-09 03:50 | 22 | 76 | 0 | 0 | 1 | 9 |
| 2026-02-09 03:55 | 31 | 142 | 1 | 4 | 0 | 0 |
| 2026-02-09 04:00 | 21 | 97 | 1 | 2 | 0 | 0 |
| 2026-02-09 04:05 | 22 | 73 | 1 | 2 | 0 | 0 |
| 2026-02-09 04:10 | 17 | 72 | 2 | 4 | 0 | 0 |
| 2026-02-09 04:15 | 18 | 66 | 0 | 0 | 0 | 0 |
| 2026-02-09 04:20 | 16 | 52 | 1 | 1 | 0 | 0 |
| 2026-02-09 04:25 | 22 | 74 | 2 | 4 | 2 | 21 |
| 2026-02-09 04:30 | 18 | 71 | 2 | 4 | 0 | 0 |
| 2026-02-09 04:35 | 12 | 43 | 0 | 0 | 1 | 8 |
| 2026-02-09 04:40 | 22 | 72 | 2 | 3 | 0 | 0 |
| 2026-02-09 04:45 | 24 | 96 | 1 | 1 | 1 | 13 |
| 2026-02-09 04:50 | 15 | 61 | 1 | 1 | 0 | 0 |

… (26,137 more rows in the original file)

## tx\_results.zip

[Open the file](inputs/tx_results.zip) · ZIP archive, 1.7 MB

```
R1_tx.csv  (3,713,491 bytes)
R2_tx.csv  (2,377,536 bytes)
R3_tx.csv  (2,377,509 bytes)
R4_tx.csv  (1,974,292 bytes)
```

## validator\_inventory.xlsx

[Open the file](inputs/validator_inventory.xlsx) · Excel workbook, 8 KB

**Sheet: Validators**

| NCCC validator inventory |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by V. Henderson. Site details from member onboarding forms, Jan 2026. Same build everywhere: 8-core / 64 GB / 2 x 1.9 TB NVMe, Besu 25.4.1 |   |   |   |   |   |   |   |   |
| Node | Member | City | Location | Validator address | Overlay IP | Asset tag | Member contact | Notes |
| val-01 | North Coast Coupon Clearing Cooperative | Cleveland, OH | Prospect Ave cage, rack B07 | 0x1abf5a2914da9a5b55b6774432d9c4ea3057ef31 | 10.40.1.11 | NC-2201 | V. Henderson |   |
| val-02 | Kinsman Road Wholesale Grocers | Cleveland, OH | Prospect Ave cage, rack B07 | 0x9f75242ad28157b5f5bda6b3736e09aad8f83717 | 10.40.2.11 | NC-2202 | H. Long | Kinsman pays its share of the cage |
| val-03 | Scioto Independent Markets | Columbus, OH | Dublin Rd data room | 0x21df9163b520c7d8e1d86e7ccc88fddd0f0f3881 | 10.40.3.11 | NC-2203 | K. Austin | Also feeds the gateway |
| val-04 | Presque Isle Food Stores | Erie, PA | Peach St warehouse, IT closet | 0x29d1161dc2c3f4f95688eaaca26c4558ca1b0dc6 | 10.40.4.11 | NC-2204 | R. Kowalski |   |
| val-05 | Olentangy Grocery Buyers Group | Columbus, OH | Dublin Rd data room | 0x50d2df104d5af26f3053a53ef6d06b16fee7efc7 | 10.40.5.11 | NC-2205 | K. Austin | Auth turned on at Katherine's request |
| val-06 | Maumee Valley Grocers Association | Toledo, OH | Monroe St office, server room | 0x6ba712eb8c5948eb05b0e87312689b3c094c3475 | 10.40.6.11 | NC-2206 | H. Boyd | Local RPC only |
| val-07 | Glass City Coupon Services | Toledo, OH | Monroe St office, server room | 0xda49ba5d09dcff1999ba71bb8aad15aa3069c235 | 10.40.7.11 | NC-2207 | H. Boyd | Also feeds the gateway |
| Spare |   |   | Prospect Ave cage, rack B07 (boxed) |   |   | NC-2208 |   | Same build, never racked |

**Sheet: Link check 12 May**

| Round trip between nodes, ms, median of 100 pings over the overlay, 2026-05-12 13:20 UTC (Tremont script) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| from / to | val-01 | val-02 | val-03 | val-04 | val-05 | val-06 | val-07 |
| val-01 |   | 0.22 | 4.74 | 0.31 | 4.84 | 3.81 | 3.9 |
| val-02 | 0.22 |   | 4.81 | 0.23 | 4.88 | 3.81 | 3.89 |
| val-03 | 4.74 | 4.81 |   | 4.82 | 0.27 | 5.64 | 5.68 |
| val-04 | 0.31 | 0.23 | 4.82 |   | 4.94 | 3.86 | 3.96 |
| val-05 | 4.84 | 4.88 | 0.27 | 4.94 |   | 5.67 | 5.56 |
| val-06 | 3.81 | 3.81 | 5.64 | 3.86 | 5.67 |   | 0.21 |
| val-07 | 3.9 | 3.89 | 5.68 | 3.96 | 5.56 | 0.21 |   |

**Sheet: Change log**

| Date | Node | What | By |
|---|---|---|---|
| 2026-01-22 | all | Onboarding forms in, inventory started | VH |
| 2026-02-27 | val-01, val-02 | Racked and powered, Prospect Ave | VH |
| 2026-03-05 | val-03, val-05 | Racked, Dublin Rd | KA |
| 2026-03-09 | val-04 | Installed, Peach St | RK |
| 2026-03-12 | val-06, val-07 | Installed, Monroe St | HB |
| 2026-03-31 | val-04 | Powered down 09:15 for circuit work | VH |
| 2026-03-31 | val-04 | Back up 18:40, peers 6/6 | VH |
| 2026-04-14 | all | Besu 25.3.0 to 25.4.1 | OK |
| 2026-04-28 | val-06 | Drive failed. Replacement from local shop fitted, chain resynced overnight | HB |
| 2026-05-04 | val-03 | Permissions file reissued, node restarted | OK |
| 2026-05-08 | all | Test chain started from new genesis | OK |
| 2026-05-12 | all | target-gas-limit set to 60M after last run, left to climb overnight | OK |
| 2026-05-13 | all | genesis requesttimeoutseconds 2, restart (one run only), back to 10 at 14:40 UTC | OK |
| 2026-05-13 | all | target-gas-limit back to 30M, confirmed 30M at 15:50 UTC | OK |
