# Recommend an architecture for online cattle bidding

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14727

> **O\*NET task:** Research, document, rate, or select alternatives for Web architecture or technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Study competing video, bid-channel and hosting options for a cattle auction's online bidding, then recommend one combination with costs, ratings and a schedule. |
|:---|:---|
| Employer (invented) | Maumelle Ridge Livestock Video Auction, LLC, Little Rock, AR |
| To hand over | Word report of up to eight pages and Excel workbook |
| Time a person needs from scratch | **38 hours** (three estimates: 34, 38, 38) |
| Left for a person after the AI | **50 minutes**, so 97.8% of a person's time is saved (three judges: 38 minutes, 50 minutes, 58 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Carpenter, Director of Operations <mcarpenter@maumelleridgevideo.com>  
> **To:** Raul Goldberg, Web Developer <rgoldberg@maumelleridgevideo.com>  
> **Date:** Wednesday, April 15, 2026, 8:47 a.m.  
> **Subject:** Recommendation on the online bidding architecture
>
> Dear Mr. Goldberg,
>
> On April 30 the Management Committee will decide what is to replace our online bidding system. I would be grateful if you would study the alternatives and prepare the recommendation that I will place before it.
>
> Mr. Petrov's memorandum of February describes the building blocks and gives his own preference. Please treat it as one opinion. The Committee wishes to have yours, based on our own records and on the prices we now hold. The conditions it has set are in the minutes of April 8.
>
> Please prepare two documents.
>
> 1. A report to the Committee, as a Word document of no more than eight pages. It should state which combination of video delivery, bid channel and hosting we should adopt, and why the others were not chosen. It should also explain how the arrangement is to work on a sale day, what it will cost over 36 months, and in what order and by what dates it is to be put into service. If there is anything the Committee must decide or accept, please set it out plainly.
>
> 2. An Excel workbook containing your ratings of the alternatives, your measurements from the March 26 sale, and the cost and scheduling calculations. Ms. Vargas will check the figures, and she will want to change a price or an attendance number and see the result.
>
> Please bear in mind who will read the report. Mr. Young and Mr. Stephens know cattle and auctions thoroughly, but they do not know web technology. Mr. Cooper will read it as well, and he will be building from it, so the technical decisions must be definite enough for him to begin.
>
> The sale records, the buyer ledger, the calendar, the supplier quotes, the Terms of Sale, last July's incident report, the complaints Ms. Russell collected and the work estimates are all in the folder.
>
> I should like to have both documents by noon on Friday, April 24, so that they can be circulated ahead of the meeting.
>
> Yours sincerely,
>
> Michelle Carpenter  
> Director of Operations  
> Maumelle Ridge Livestock Video Auction, LLC  
> Little Rock, Arkansas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_online\_bidding\_complaints.eml](inputs/FW_online_bidding_complaints.eml) · email, 3 KB
- [bid\_events\_2026-03-26.csv](inputs/bid_events_2026-03-26.csv) · CSV table, 207 KB
- [buyer\_purchases\_12mo.xlsx](inputs/buyer_purchases_12mo.xlsx) · Excel workbook, 15 KB
- [committee\_minutes\_2026-04-08.docx](inputs/committee_minutes_2026-04-08.docx) · Word document, 38 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [incident\_WEB-318\_2025-07-10.docx](inputs/incident_WEB-318_2025-07-10.docx) · Word document, 95 KB
- [petrov\_architecture\_memo\_2026-02-17.pdf](inputs/petrov_architecture_memo_2026-02-17.pdf) · PDF, 7 KB
- [sale\_calendar\_2026-27.xlsx](inputs/sale_calendar_2026-27.xlsx) · Excel workbook, 9 KB
- [supplier\_quotes\_2026-04.pdf](inputs/supplier_quotes_2026-04.pdf) · PDF, 13 KB
- [terms\_of\_sale\_TS-14.pdf](inputs/terms_of_sale_TS-14.pdf) · PDF, 5 KB
- [web\_sessions\_2026-03-26.csv](inputs/web_sessions_2026-03-26.csv) · CSV table, 154 KB
- [work\_estimates\_and\_availability.xlsx](inputs/work_estimates_and_availability.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Online\_Bidding\_Recommendation.docx](output/Online_Bidding_Recommendation.docx) · Word document, 258 KB
- [Online\_Bidding\_Workbook.xlsx](output/Online_Bidding_Workbook.xlsx) · Excel workbook, 379 KB

Online\_Bidding\_Recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Online_Bidding_Recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Online_Bidding_Recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Carpenter,
>
> The report to the Committee (six pages) and the workbook are ready.
>
> **Recommendation**
> - **Video:** Crosstie Live, Business plan, for logged-in buyers and consignors. The public keeps today's Bluestem stream.
> - **Bid channel:** Tidewire, Team plan.
> - **Hosting:** two servers at Big Rock with the standby database.
> - **Cost:** \$84,496 over 36 months by the Committee's method, which is \$5,504 under the limit. About \$1,900 of changeover cost falls outside that method.
>
> **Why it differs from Mr. Petrov's advice**
> - On March 26, 155 bids and Protects came back "lot closed". Of these, 145 reached our server after the hammer, because the sender was hearing Mr. Stephens about 21 seconds late.
> - Only 10 were lost to the two-second wait Mr. Petrov describes. His combination would be in time on 3 of the 161 lots.
>
> **What the Committee must face**
> 1. **Not everything can be ready for the Summer Classic.** Mr. Cooper has 108 hours before it, and the whole job needs 138. Video and bidding go live on June 18. The two servers go live on September 3. Until then, a server failure would stop online bidding. I will correct the cause of last July's overload before the May 21 sale.
> 2. **The response margin is thin.** A buyer behind a strict office firewall needs 4.40 seconds of the 4.55 available. That rests on the suppliers' figures, so we test it in May.
> 3. **The suppliers' quotes say nothing about who may use our data.** Ms. Day should have Crosstie and Tidewire confirm condition (g) in writing before we sign, by May 4.
>
> **My assumptions**
> - The running cost counts selling minutes only. An extra connected hour each sale day would add \$2,954.
> - I counted a rehearsal for each of the two releases.
> - I assumed a service we ran ourselves would be as fast as Tidewire, since no figure exists.
>
> **For Ms. Vargas:** the yellow cells on "Inputs" and "Calendar" are the ones to change. The new total shows at the top of each of those sheets. The "Blocked buyers" sheet names accounts and their purchases, so please consider that before circulating the workbook widely.
>
> **Still to confirm:** whether the studio has a second internet line, and whether Big Rock's load balancer is duplicated. The papers do not say. I will settle both before we accept Big Rock's proposal, which is due by June 30.
>
> Yours sincerely,
>
> Raul Goldberg
>
> Files are in /work/output:
> - Online_Bidding_Recommendation.docx
> - Online_Bidding_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The recommendation, main costs and dates hold up and answer the request. But the Committee would be voting on a wrong hours figure and an incomplete contract list, and the builder's test could pass a system that is too slow.
  - Correct the request to reserve Mr. Cooper's time: the weeks named come to 180 hours and \$15,300, not 138 and \$11,730; say which hours are only a reserve. (8 minutes)
  - Add renewing the Bluestem contract by June 30, when its prices lapse, to the contracts the Committee authorizes and to the timetable. (6 minutes)
  - Tighten the voice-delay test to 0.9 second, and tell the Committee the firewall total is about 4.50 seconds, leaving 0.05 to spare, wherever the margin is discussed. (12 minutes)
  - Recalculate the cost of an extra connected hour to include the public's video, about \$4,650 instead of \$2,954, in the workbook, report and covering message. (12 minutes)
- **50 minutes** (counts). The recommendation, costs and comparison hold up and are clearly explained. But the Committee would vote on wrong hours and an incomplete contract list, with safety margins overstated, and the builder would test to too loose a limit.
  - Correct the decision reserving Mr. Cooper's time: the weeks named come to 180 hours and \$15,300, not 138 and \$11,730; show planned and reserve hours separately. (10 minutes)
  - Tell the Committee the firewall case leaves about 0.05 second once our own server's 0.1 second is counted, not 0.15, wherever the margin is discussed. (15 minutes)
  - Lower the pre-launch voice delay pass mark from 1.0 to 0.9 second, so a passing test really means bids arrive in time. (5 minutes)
  - Add Bluestem's renewal by June 30 to the contracts to authorize and to the timetable, since the public stream and its budget depend on it. (5 minutes)
  - Restate the cost of an extra connected hour as about \$4,650, including public video, leaving roughly \$850 under the limit, in the report and workbook. (15 minutes)
- **58 minutes**. The recommendation, total cost and dates hold up and the report reads clearly. But the Committee would be deciding on an understated staff commitment, a missing contract renewal and safety margins that look larger than they are.
  - State the firewall buyer's time as 4.50 seconds, leaving 0.05 to spare, wherever 4.40 appears, and tighten the voice test limit from 1.0 to 0.9 second. (25 minutes)
  - Correct the request for Mr. Cooper's time: 12 hours a week comes to 180 hours and \$15,300, made up of 138 planned and the rest in reserve. (10 minutes)
  - Add renewing the Bluestem contract by June 30, when its quoted prices lapse, to the contracts the Committee authorizes and to the timetable. (8 minutes)
  - Correct the cost of an extra connected hour each sale day to about \$4,650 including public video, leaving roughly \$850 under the limit, in report, workbook and message. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Committee is told a buyer behind a firewall needs 4.40 of the 4.55 seconds available. The report's own annex allows another 0.1 second for the company's server, making 4.50. The safety margin is about 0.05 second, not 0.15. *(fact or figure)*
2. The pre-launch test passes a voice delay of up to 1.0 second, but the annex's own time budget allows only 0.9. At 1.0 second, bids would be in time on 94.4% of lots, below the required 95%. *(reasoning or advice)*
3. The Committee is asked to reserve Mr. Cooper's 12 hours a week from May 4 to August 21, stated as 138 hours and \$11,730. Those weeks come to 180 hours and \$15,300. The decision leaves out the hours held in reserve. *(fact or figure)*
4. The plan keeps Bluestem for the public and budgets \$15,536 for it, but the contracts to authorize and the timetable omit its renewal. Bluestem's quoted prices are held only to June 30. *(missing)*
5. The report says an extra connected hour each sale day adds \$2,954. That counts only buyers and consignors. Including the public's video delivery, it is about \$4,650, leaving roughly \$850 under the cost limit instead of \$2,550. *(fact or figure)*

Slips that would do no harm:

1. The comparison table prices the Bluestem low-latency option with Tidewire's dearer plan, while most others use the cheaper one, and does not say so. On the same basis it costs \$61,005, not \$71,205. It is still too slow. *(fact or figure)*
2. The workbook says setting a sale's days to 0 removes it. Its lots, cattle and peak attendance still count, so message charges, SaleBarn's price and the peak load stay too high. Those cells must be cleared too. *(does not work)*

The verdict: The recommendation is sound, well evidenced and clear to non-technical readers, and it admits the servers will miss the July sale. It overstates the thin timing margin, sets one test too loosely, understates Mr. Cooper's reserved hours and omits the Bluestem renewal.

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
| What it does best | It uses the March 26 sale log to prove the late voice, not the button, loses bids, and builds a compliant, affordable arrangement around that. | It uses the sale records to prove late sound causes the lost bids, then picks the one affordable arrangement that fixes it. | It proves from the sale logs that late voice, not the slow button, loses bids, and builds a costed, affordable arrangement around that finding. |
| What holds it back | Some figures put to the Committee are loose: the response margin is overstated, Mr. Cooper's reserved hours are understated, and Bluestem's renewal is missing from the contracts. | Several figures put to the Committee are too favorable: the timing margin, Mr. Cooper's reserved hours, and the cost of an extra connected hour. | Several figures put to the Committee are too favorable: the response margin, Mr. Cooper's reserved hours, and the cost of an extra connected hour. |
| Why this grade | It finds the real cause, picks the right combination, admits what cannot be ready by July, and gives the builder definite instructions with a live workbook. The errors are quick corrections and do not change the recommendation. | The recommendation is right, honest about missing the July date, readable for cattlemen and definite enough to build from, with a live workbook. The errors need a short correction but do not change the decision. | The recommendation is right, within budget, and honest that the servers miss July. The plain report and live workbook are usable. The wrong margin, hours and contract list need correcting but do not change the choice. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report says SaleBarn "scored highest in my ratings for speed and ease". It does not say that SaleBarn has the highest weighted score overall, above the recommended arrangement. The report should say so and explain that it is ruled out on conditions (d) and (g).
  - Dropped: The report says SaleBarn scored highest for speed and ease and why it fails (d) and (g). The workbook states openly that it has the best score.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed last ASK to HAMMER for all 161 lots from the raw log: 4.554 s on 95% of lots. 154 lots pass at 4.4 s, 158 at 4.0 s, 3 at 14.0 s. Matches the report.
- Recounted web actions: 380 sent, 155 closed (145 after the hammer, 10 before), median lateness 13.6 s, 10 of 15 Protects closed. Matches.
- Recomputed stream delay (21.0 s median, 25.7 s p95) and console wait (1.92 s p95). Matches.
- Rejoined UDP-blocked buyers to the ledger: 12 of 137 accounts, \$153.3M, 34.4%, including the two largest. Matches.
- Checked supplier prices, plan limits and delays on Inputs against the quotes: no errors found.
- Recalculated the workbook in LibreOffice: base total \$84,495.85. Changes to attendance, delays and schedule weeks flow through correctly.
- Checked hours against availability: 126/135 and 66/72 for June, 138 needed against 108 before the Classic. The dates hold.
- Compared the Tidewire plan used in each Table 2 row: the rows are not on the same basis.
- Multiplied out the hours in decision 6: 15 weeks at 12 hours is 180, not 138.
- Tested the extra-hour sensitivity: it leaves out the public's Bluestem delivery.
- Viewed all report pages and the workbook page images: six pages, figures readable, diagram agrees with the text.

Inspector 2:

- March 26 log re-analysed from the CSV: 161 lots; 4.554 s available on 95% of lots; 380 web actions, 155 closed (145 after the hammer, median 13.6 s; 10 lost to polling); 10 of 15 Protects late. All match.
- Participant delay re-measured: median 21.0 s, session 95th percentile 25.7 s, console wait 1.92 s. All match.
- UDP-blocked buyers matched to the ledger: 12 of 137 accounts, \$153.3 million, 34.4% of purchases, including the two largest accounts. Matches.
- 36-month cost rebuilt by hand from the quotes and calendar, month by month: \$84,495.85. Today \$23,726 and SaleBarn \$208,181 also agree.
- Hours and dates checked against the estimates: Cooper needs 138 against 108 before the Classic; June release 66 of 72; September release 72 of 72. Correct.
- Workbook recalculated in LibreOffice: no errors and no differences from the saved values. Changes to price, attendance, rate, delay and threshold all flow through.
- Followed the workbook's instruction for removing a sale (sale days set to 0): lots, head and peak attendance stay in the results.
- Supplier facts, Terms of Sale sections, minutes and incident figures quoted in the report checked against inputs: correct.
- All six report pages, both figures and the first 12 workbook page images viewed: readable and consistent with the text. Report is within the eight-page limit.
- Annex time budget and test thresholds compared with the 4.554 s limit: they do not agree with the 4.40 s headline or with each other.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION. V-4 (Crosstie Business) for logged-in buyers and consignors; V-1, or V-2 at the same monthly price, for guests; C-3 (Tidewire Team) for the clerk's console and bidding page; H-2 with DB-S, put in after the Summer Classic. MEASUREMENTS. 161 lots offered (3 scratched). Last ASK to HAMMER: median 7.4 s, 5th percentile 4.55 s. Console delay (console\_seen\_at minus event\_at, 380 web events): median 1.06 s, 95th percentile 1.92 s, maximum 2.04 s. Buyer and consignor video delay: median 21.0 s; 95th percentile figures from about 25 to 31 s depending on method, none of which changes a result. Web bids: 365, of which 187 accepted, 33 below\_ask and 145 closed, the closed ones on 105 lots. Ten of the 145 reached the server before the hammer. Protect: 15 pressed, 10 closed. RESPONSE TEST (3.0 + video + 0.2 + console, 95th percentiles). V-4 relay + push: 3.0+0.9+0.2+0.3 = 4.4 s, met on 154 of 161 lots, 95.7%. V-4 direct + push: 4.0 s, 98.1%. V-4 relay + polling: about 6.0 to 6.1 s, about 74%. V-4 direct + polling: about 5.7 s, 81%. V-3 + push: 8.7 s, 29%. V-3 at its advertised 2 s + push: 5.5 s, 84%, still a fail. V-2 + push: 14.0 s, 2%. V-1: 0%. T-1: about 4.1 s or less, passes. FIREWALLS. 75 of 1,403 sessions are blocked (5.3%), including 14 of 152 buyer sessions from 12 of 137 buyer accounts. Those accounts bought \$153.3 million of \$445.6 million, 34.4%, and 45.4% of purchases by accounts online that day. The secure WebSocket check passed for every buyer and consignor. MONTHLY VOLUMES (average online x minutes x days). Buyers and consignors: 2,337,440 participant-minutes a year; July 751,680, October 444,760 and January 334,040 exceed Business's 150,000 and the other months do not. Guests: 5,183,360 a year. Everyone: 7,520,800. One viewer-minute at 1.8 Mbps is 0.0135 GB. About 20 push messages per lot. Season: 226,050 head. COST, 36 MONTHS. Recommended: Crosstie \$36,834 + Bluestem \$15,536 + Tidewire \$3,608 + H-2 with DB-S at \$464 a month \$16,704 + Cooper 130 h x \$85 \$11,050 = \$83,732. Cooper's hours: WP-3 34, WP-4 6, WP-6 14, WP-7 64, WP-10 8, WP-11 4. Others, with similar parts: Growth plan instead \$77,300; buyers only on V-4 \$79,400; DB-R instead of DB-S \$80,400; V-4 for everyone \$136,400; V-3 for everyone with C-3 and H-2 \$60,200; Mr. Petrov's choice \$61,500; T-1 \$207,500; today \$23,700. The cheaper ones each fail a condition. SCHEDULE. Before the June 18 sale: WP-3, 4, 6, 10, 11 = 126 Goldberg and 66 Cooper hours, against 135 and 72 available May 4 to June 12. WP-7 adds 84 and 64, making 210 and 130, against 202 and 108 through July 3 (206 and 112 counting sale week). After July 12 Mr. Cooper's 64 hours take about five and a half weeks, so H-2 can be ready by late August, go live at a September sale and be in place for October 1. Work on it may start quietly in late June. LOAD. July 2025: 2,140 pages / 2 s = 1,070 requests a second against about 800. July 2026 forecast peak: 2,400 pages, 1,200 a second; guests alone 1,795 / 2 = 898. A 1-second shared cache reduces this to about one database-backed call a second. Guests polling every 10 s make about 180. ACCEPTABLE ALTERNATIVES. (1) Instead of Tidewire, have the clerk's console ask far more often (for example every 0.25 s; it is one screen) and serve the bidding page from a cache with a short interval. This can meet the standard if the delay and load are worked out, and costs about \$79,000 in all; H-2 still does not fit before July, since it would need about 116 Cooper hours against 112. (2) C-2 is sound only if it has a way to pass messages between the two servers; it totals about \$83,200 and needs 186 Goldberg and 102 Cooper hours for the first stage, so it misses June 18 and would make its first appearance at the Summer Classic; this should be acknowledged. (3) A first live use on June 4 for part of the audience is fine if the hours are shown. (4) Voice only for everyone on V-4 does not save money, because Crosstie charges the same per participant-minute. (5) Holding the hammer longer is ruled out by condition (e).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong diagnosis. Mr. Petrov's memo and Ms. Russell's email blame 2-second polling. The session file shows a voice and picture delay of about 21 s, and the bid log shows that few late bids would be saved by faster polling. Yet V-4 with polling left as it is also fails the standard. A professional measures both and fixes both.
- Who needs the fast feed. The minutes say 'Participant', the Terms define it to include consignors, and the Protect button works only before the hammer. Everyone on V-4 breaks the budget; buyers only breaks the standard. The answer is buyers and consignors on V-4 and guests on the standard stream.
- Small share of sessions, large share of money. About 5% of sessions are UDP-blocked, but joining account numbers to the ledger shows 12 accounts with about 34% of purchases. Only the dearer Business plan carries them, over TCP 443.
- The conditions do not all fit by July. The hours sheet cannot hold fast video, push and H-2 before July 8. The July 2025 outage was load and not a server failure, so caching covers the known risk and H-2 can follow. The Committee must be asked to accept the gap in continuity.
- Simultaneous cut-off. Tidewire closes connections at 120 minutes, and the session file shows that most people connect at the opening. Without staggered reconnection they all drop in mid-sale, with no replay on Team.
- Safe record of bids. Fernbank's '60 seconds' and 'later write is kept', and Big Rock's 'asynchronously', are stated as ordinary features. Expert knowledge is needed to see that the first can accept two bids at one price and the second can lose an accepted bid.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Shows from the March 26 records that delayed video, not the slow bid button, causes most late bids. | States that buyers and consignors hear the auctioneer about 21 s late (median of live\_offset\_p50\_s; 20 to 22 accepted) while the clerk's console adds only about 1 s (median 1.06 s, 95th percentile about 1.9 s). Backs it with the late bids: 145 web bids were 'closed' on 105 lots, and only about 10 (7 to 19 accepted, depending on method) would have been in time with polling removed, against nearly all with the video delay removed. Says plainly that Mr. Petrov's diagnosis is wrong or incomplete. |
| c2 | 10 | Tests option combinations against the 95 percent response standard, with the right percentages of lots. | Takes last ASK to HAMMER on 161 lots (median about 7.4 s, 5th percentile about 4.6 s) and adds 3.0 s decision + video delay + 0.2 s + console delay, all at 95th percentile. Expected, within 3 points: V-4 with push 95.7% at 4.4 s over the relay (98.1% direct) PASS; V-4 with today's polling about 74% relay or 81% direct FAIL; V-3 with push about 29% FAIL; V-2 about 2% FAIL; V-1 0% FAIL. Concludes that fast video AND a faster clerk's console are both needed. |
| c3 | 9 | Gives the fast feed to buyers and consignors only, leaving the public on the standard stream. | Recommends two feeds chosen by login: V-4 for both buyers AND consignors, V-1 or V-2 for guests. Explains that consignors need it because a Protect press counts only if it reaches the console before the hammer (Terms sections 1 and 7; 10 of 15 web Protects on March 26 were too late). Explains that guests cannot act, and that V-4 for everyone breaks the \$90,000 limit. |
| c4 | 10 | Joins blocked connections to the buyer ledger and chooses the Crosstie Business plan for its TCP 443 relay. | Finds that only about 5% of all sessions (75 of 1,403), or 12 of 137 online buyer accounts, are UDP-blocked, yet those 12 accounts made about 34% of all purchases (\$153 million of \$446 million) and about 45% of purchases by accounts online that day. Tolerance 3 points; 32% is accepted if B-1828, seen on both kinds of network, is excluded. Chooses Business on that ground and rejects Mr. Petrov's 'one session in twenty' argument. |
| c5 | 10 | The 36-month cost of the recommended arrangement is right and is compared with the rejected alternatives. | Total about \$83,700 for V-4 Business (buyers and consignors) + standard stream for guests + C-3 Team + H-2 with DB-S + Mr. Cooper's 130 hours. Accept \$80,000 to \$88,000 if the parts are sound: Crosstie about \$36,800, Bluestem about \$15,500, Tidewire about \$3,600, hosting \$16,704, Cooper about \$11,000. Crosstie's allowance is applied month by month. Also shows V-4 for everyone is over the limit (about \$136,000; Crosstie alone about \$95,400) and T-1 is over it (about \$207,500). If another sound combination is recommended, check it against the 'answers' figures. |
| c6 | 10 | Says two-server hosting cannot be ready by the Summer Classic, and asks the Committee to accept that. | Shows by hours that fast video, push and H-2 together do not fit before July 8: about 210 Goldberg and 130 Cooper hours needed against about 202 to 206 and 108 to 112 available. Puts video and bid channel first (about 126 and 66 hours, which fit by June 12) and H-2 after July and before the Fall Roundup on October 1. Tells the Committee in plain words that the continuity condition (b) will not be met at the Summer Classic, what the risk is and what covers it (for example a rehearsed standby or restore, and the bid desk), and asks it to accept this. |
| c7 | 7 | Prevents a repeat of last July's overload by caching or slower public polling, not bigger hosting. | Recognizes that the outage was identical, uncached answers being rebuilt for every caller, with no hardware fault. Notes that the public alone, at a 1,795 peak polling every 2 s, makes about 900 requests a second against a ceiling of about 800, so moving only buyers and consignors to push is not enough. Puts a short shared cache (about 1 s) on /bid/state and/or slower public polling in place before July 8. |
| c8 | 6 | Plans for the push service closing every connection at 120 minutes in the middle of a sale. | Notes that most buyers and consignors connect around the 10:00 opening (about 130 on March 26 joined 9:45 to 10:05 and stayed over two hours), so they would be cut off together at about noon and again about 2:00. Prescribes early reconnection at staggered or random times, and fetching the full current state on reconnecting because Team has no replay. If another channel is recommended, gives equal points for a concrete plan for mass reconnection and catching up after a drop or restart. |
| c9 | 9 | Keeps bids in one transactional database with a synchronous standby, and rejects the key-value store for bids. | Rejects H-3 as proposed because its store can take up to 60 s to agree between cities and keeps the later write, so two buyers could both be told they hold the same bid, or a first bid could be overwritten (Terms 4.2: the first bid, and only one). Keeps one authoritative database that decides bid order. For H-2 chooses DB-S and not DB-R, because an asynchronous replica can lose a bid already accepted and needs manual promotion. |
| c10 | 3 | A cattleman with no web knowledge could find the decision, the reason and what he must approve. | The first page gives the recommendation, the cost, the dates and the decisions asked of the Committee. Technical terms are explained or kept to a section for the builder. No more than eight pages. |
| c11 | 5 | Says what a buyer sees when his fast feed fails or his connection is weak. | Weak connections drop to a smaller picture or to voice only on the same fast feed (simulcast, which is off by default and must be turned on; about 16% of buyer and consignor sessions fall below the 1.5 Mbps needed). A buyer is never moved silently to the 20-second-late public stream with a working bid button: he is warned, or bidding is turned off, and he is sent to the bid desk telephone. |
| c12 | 5 | Tries the new arrangement at a real, smaller sale before the Summer Classic, with a way back. | Names the June 18 sale, the last before July 8, or an earlier one, as the first live use. Includes a test beforehand with some firewalled large buyers on their own office networks, and a stated way to return to the present arrangement if it fails. |
| c13 | 4 | Ratings treat the Committee's conditions as pass or fail before any weighted scoring. | Alternatives, including V-1 to V-4, C-1 to C-3, H-1 to H-3 and T-1, are first checked against the conditions and failures are ruled out whatever their score. T-1 is ruled out on cost and also because SaleBarn Connect keeps buyer registrations and may contact buyers (condition g). The ratings agree with the recommendation and give a basis for each score. |
| c14 | 4 | Changing a price or an attendance number in the workbook changes the 36-month totals. | Prices, hours and attendance sit in labelled input cells. Change one Crosstie price and one attendance figure: the option totals and the comparison with \$90,000 both update, with no formula errors. |

Fatal mistakes:

- Recommends leaving buyers on any version of the Bluestem stream (V-1, V-2 or V-3) as the lasting answer, so most bids would still miss the hammer.
- Recommends holding live bids in the Fernbank key-value store.
- Recommends an arrangement costing over \$90,000, such as T-1 or fast video for everyone, without telling the Committee that it breaks the limit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
