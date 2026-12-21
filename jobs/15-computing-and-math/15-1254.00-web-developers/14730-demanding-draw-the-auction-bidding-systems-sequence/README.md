# Draw the auction bidding system’s sequence diagrams

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14730

> **O\*NET task:** Develop system interaction or sequence diagrams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw deployed and proposed sequence diagrams of a live auction bidding system for certification, reconstruct one disputed lot, and write the covering letter. |
|:---|:---|
| Employer (invented) | Baggs Square Auction Gallery, Utica, NY |
| To hand over | One PDF set of 11 × 17 in sequence diagrams with conformance schedule, editable diagram source, and a two-page Word letter |
| Time a person needs from scratch | **50 hours** (three estimates: 48, 50, 56) |
| Left for a person after the AI | **1 hour 45 minutes**, so 96.5% of a person's time is saved (three judges: 75 minutes, 1 hour 45 minutes, 2 hours) |
| Mistakes that matter | **5**, and 4 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Clark, Director of Saleroom Connections, Northway Auction Exchange, Albany, NY  
> **To:** Tuan Wood, Web Developer, Baggs Square Auction Gallery, Utica, NY <tuan.wood@baggssquareauctions.com>  
> **Cc:** Beverly Papadakis <beverly.papadakis@baggssquareauctions.com>  
> **Date:** Monday, June 15, 2026  
> **Subject:** Application C-0412: interaction diagrams for certification
>
> Dear Mr. Wood,
>
> Thank you for your part in the rehearsal of June 11. Before the Gallery's bidding system, Rostrum, may be connected for Sale 2607 on Saturday, July 18, our certification panel requires the interaction diagrams described in Part 4 of the Certification Guide. Kindly supply the following.
>
> 1. **The diagram set, as one PDF.** It is to cover scenarios A to F, deployed and proposed as section 4.3 directs, with the conformance schedule bound in.
>
> 2. **Within the set, a reconstruction of lot 214 from the rehearsal.** Our system was told that bid NX-7E52F8, at \$1,400, was accepted, and was never told otherwise; your record gives the lot to paddle 117 at the same figure. The same bidder's next bid, NX-7E5331 at \$1,500, was refused as closed. Your log shows it received at 14:06:28.560 UTC and the hammer at 14:06:29.903, so we take it to have been in time, and our bidder has been told as much. Please show how each result came about and state who should have had the lot.
>
> 3. **The editable source of the diagrams,** in whatever notation or program you use.
>
> 4. **The covering letter described in section 4.6,** as a Word document of not more than two pages, addressed to me. It should be ready for Mrs. Papadakis to sign.
>
> The set will be read by two of our engineers, led by Nicole Fuller, and by our counsel, Katherine Guzman. None of them will have your code, and Ms. Guzman does not read code. She will rely on the sheets and the letter for what becomes of a bidder's offer at each point.
>
> I enclose the Guide (Parts 3 and 4), the Connect reference and our own trace of the rehearsal. The other papers in the folder are the Gallery's: the Rostrum 4.6.1 source, its configuration and database schema, your log of the rehearsal, and Ms. Watson's saleroom procedures with the Terms of Sale. Rostrum has not changed since the rehearsal. Please work from these papers; we shall not be able to take questions before the panel sits.
>
> The panel meets on Tuesday, June 30. I should be grateful to have everything by the close of business on Friday, June 26.
>
> Yours sincerely,
>
> Astrid Clark  
> Director of Saleroom Connections  
> Northway Auction Exchange

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NX-CG-2\_Certification-Guide\_Parts-3-4.pdf](inputs/NX-CG-2_Certification-Guide_Parts-3-4.pdf) · PDF, 10 KB
- [Saleroom-procedures-2026-06.docx](inputs/Saleroom-procedures-2026-06.docx) · Word document, 38 KB
- [compose.production.yml](inputs/compose.production.yml) · YAML, 2 KB
- [connect-v2-reference.yaml](inputs/connect-v2-reference.yaml) · YAML, 10 KB
- [console.js](inputs/console.js) · JavaScript code, 6 KB
- [engine.js](inputs/engine.js) · JavaScript code, 5 KB
- [exchange-trace-C-0412-2026-06-11.csv](inputs/exchange-trace-C-0412-2026-06-11.csv) · CSV table, 8 KB
- [gateway.js](inputs/gateway.js) · JavaScript code, 8 KB
- [nginx.conf](inputs/nginx.conf) · CONF file, 2 KB
- [rehearsal-2026-06-11.log](inputs/rehearsal-2026-06-11.log) · log, 49 KB
- [relay.js](inputs/relay.js) · JavaScript code, 3 KB
- [schema.sql](inputs/schema.sql) · SQL code, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [C-0412\_Covering-Letter.docx](output/C-0412_Covering-Letter.docx) · Word document, 39 KB
- [C-0412\_Interaction-Diagrams.pdf](output/C-0412_Interaction-Diagrams.pdf) · PDF, 243 KB
- [diagram-source/fonts/RobotoCondensed-Bold.ttf](output/diagram-source/fonts/RobotoCondensed-Bold.ttf) · TTF file, 297 KB
- [diagram-source/fonts/RobotoCondensed-Italic.ttf](output/diagram-source/fonts/RobotoCondensed-Italic.ttf) · TTF file, 322 KB
- [diagram-source/fonts/RobotoCondensed-Regular.ttf](output/diagram-source/fonts/RobotoCondensed-Regular.ttf) · TTF file, 294 KB
- [diagram-source/README.md](output/diagram-source/README.md) · text, 2 KB
- [diagram-source/render.py](output/diagram-source/render.py) · Python code, 38 KB
- [diagram-source/sheets/A-D1.txt](output/diagram-source/sheets/A-D1.txt) · text, 5 KB
- [diagram-source/sheets/A-P1.txt](output/diagram-source/sheets/A-P1.txt) · text, 5 KB
- [diagram-source/sheets/B-D1.txt](output/diagram-source/sheets/B-D1.txt) · text, 5 KB
- [diagram-source/sheets/B-D2.txt](output/diagram-source/sheets/B-D2.txt) · text, 5 KB
- [diagram-source/sheets/B-P1.txt](output/diagram-source/sheets/B-P1.txt) · text, 4 KB
- [diagram-source/sheets/B-P2.txt](output/diagram-source/sheets/B-P2.txt) · text, 4 KB
- [diagram-source/sheets/C-D1.txt](output/diagram-source/sheets/C-D1.txt) · text, 4 KB
- [diagram-source/sheets/C-P1.txt](output/diagram-source/sheets/C-P1.txt) · text, 5 KB
- [diagram-source/sheets/D-D1.txt](output/diagram-source/sheets/D-D1.txt) · text, 5 KB
- [diagram-source/sheets/D-P1.txt](output/diagram-source/sheets/D-P1.txt) · text, 5 KB
- [diagram-source/sheets/D-P2.txt](output/diagram-source/sheets/D-P2.txt) · text, 5 KB
- [diagram-source/sheets/E-D1.txt](output/diagram-source/sheets/E-D1.txt) · text, 4 KB
- [diagram-source/sheets/E-D2.txt](output/diagram-source/sheets/E-D2.txt) · text, 4 KB
- [diagram-source/sheets/E-P1.txt](output/diagram-source/sheets/E-P1.txt) · text, 4 KB
- [diagram-source/sheets/E-P2.txt](output/diagram-source/sheets/E-P2.txt) · text, 4 KB
- [diagram-source/sheets/F-D1.txt](output/diagram-source/sheets/F-D1.txt) · text, 4 KB
- [diagram-source/sheets/F-D2.txt](output/diagram-source/sheets/F-D2.txt) · text, 4 KB
- [diagram-source/sheets/F-P1.txt](output/diagram-source/sheets/F-P1.txt) · text, 4 KB
- [diagram-source/sheets/F-P2.txt](output/diagram-source/sheets/F-P2.txt) · text, 4 KB
- [diagram-source/sheets/G-1.txt](output/diagram-source/sheets/G-1.txt) · text, 4 KB
- [diagram-source/sheets/G-2.txt](output/diagram-source/sheets/G-2.txt) · text, 3 KB
- [diagram-source/sheets/G-3.txt](output/diagram-source/sheets/G-3.txt) · text, 5 KB
- [diagram-source/sheets/R214-1.txt](output/diagram-source/sheets/R214-1.txt) · text, 5 KB
- [diagram-source/sheets/R214-2.txt](output/diagram-source/sheets/R214-2.txt) · text, 4 KB
- [diagram-source/sheets/S-1.txt](output/diagram-source/sheets/S-1.txt) · text, 4 KB
- [diagram-source/sheets/S-2.txt](output/diagram-source/sheets/S-2.txt) · text, 5 KB
- [diagram-source/sheets/set.txt](output/diagram-source/sheets/set.txt) · text, 1 KB
- [diagram-source/svg/A-D1.svg](output/diagram-source/svg/A-D1.svg) · drawing (SVG), 49 KB
- [diagram-source/svg/A-P1.svg](output/diagram-source/svg/A-P1.svg) · drawing (SVG), 46 KB
- [diagram-source/svg/B-D1.svg](output/diagram-source/svg/B-D1.svg) · drawing (SVG), 40 KB
- [diagram-source/svg/B-D2.svg](output/diagram-source/svg/B-D2.svg) · drawing (SVG), 48 KB
- [diagram-source/svg/B-P1.svg](output/diagram-source/svg/B-P1.svg) · drawing (SVG), 42 KB
- [diagram-source/svg/B-P2.svg](output/diagram-source/svg/B-P2.svg) · drawing (SVG), 36 KB
- [diagram-source/svg/C-D1.svg](output/diagram-source/svg/C-D1.svg) · drawing (SVG), 39 KB
- [diagram-source/svg/C-P1.svg](output/diagram-source/svg/C-P1.svg) · drawing (SVG), 38 KB
- [diagram-source/svg/D-D1.svg](output/diagram-source/svg/D-D1.svg) · drawing (SVG), 38 KB
- [diagram-source/svg/D-P1.svg](output/diagram-source/svg/D-P1.svg) · drawing (SVG), 43 KB
- [diagram-source/svg/D-P2.svg](output/diagram-source/svg/D-P2.svg) · drawing (SVG), 36 KB
- [diagram-source/svg/E-D1.svg](output/diagram-source/svg/E-D1.svg) · drawing (SVG), 35 KB
- [diagram-source/svg/E-D2.svg](output/diagram-source/svg/E-D2.svg) · drawing (SVG), 34 KB
- [diagram-source/svg/E-P1.svg](output/diagram-source/svg/E-P1.svg) · drawing (SVG), 34 KB
- [diagram-source/svg/E-P2.svg](output/diagram-source/svg/E-P2.svg) · drawing (SVG), 34 KB
- [diagram-source/svg/F-D1.svg](output/diagram-source/svg/F-D1.svg) · drawing (SVG), 36 KB
- [diagram-source/svg/F-D2.svg](output/diagram-source/svg/F-D2.svg) · drawing (SVG), 36 KB
- [diagram-source/svg/F-P1.svg](output/diagram-source/svg/F-P1.svg) · drawing (SVG), 34 KB
- [diagram-source/svg/F-P2.svg](output/diagram-source/svg/F-P2.svg) · drawing (SVG), 33 KB
- [diagram-source/svg/G-1.svg](output/diagram-source/svg/G-1.svg) · drawing (SVG), 33 KB
- [diagram-source/svg/G-2.svg](output/diagram-source/svg/G-2.svg) · drawing (SVG), 25 KB
- [diagram-source/svg/G-3.svg](output/diagram-source/svg/G-3.svg) · drawing (SVG), 26 KB
- [diagram-source/svg/R214-1.svg](output/diagram-source/svg/R214-1.svg) · drawing (SVG), 41 KB
- [diagram-source/svg/R214-2.svg](output/diagram-source/svg/R214-2.svg) · drawing (SVG), 35 KB
- [diagram-source/svg/S-1.svg](output/diagram-source/svg/S-1.svg) · drawing (SVG), 23 KB
- [diagram-source/svg/S-2.svg](output/diagram-source/svg/S-2.svg) · drawing (SVG), 24 KB

diagram-source/svg/A-D1.svg:

<a href="preview/1.webp"><img src="preview/1.webp" alt="diagram-source/svg/A-D1.svg, page 1" width="420"></a>

diagram-source/svg/A-P1.svg:

<a href="preview/2.webp"><img src="preview/2.webp" alt="diagram-source/svg/A-P1.svg, page 1" width="420"></a>

diagram-source/svg/B-D1.svg:

<a href="preview/3.webp"><img src="preview/3.webp" alt="diagram-source/svg/B-D1.svg, page 1" width="420"></a>

diagram-source/svg/B-D2.svg:

<a href="preview/4.webp"><img src="preview/4.webp" alt="diagram-source/svg/B-D2.svg, page 1" width="420"></a>

diagram-source/svg/B-P1.svg:

<a href="preview/5.webp"><img src="preview/5.webp" alt="diagram-source/svg/B-P1.svg, page 1" width="420"></a>

diagram-source/svg/B-P2.svg:

<a href="preview/6.webp"><img src="preview/6.webp" alt="diagram-source/svg/B-P2.svg, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Clark,
>
> The set for application C-0412 is ready: 26 sheets covering scenarios A to F, the reconstruction of lot 214, and the conformance schedule. The editable source and the covering letter are with it. The letter is two pages and awaits Mrs. Papadakis's signature.
>
> **Lot 214**
> - **Who should have had it:** paddle 117, at \$1,400, and it did. Paragraph 8 of our Terms prefers the room bid at an equal figure. Our fault was never telling you that NX-7E52F8 had been displaced.
> - **NX-7E5331, at \$1,500, was not in time.** The podium computer, which timed the hammer, was running 1.402 seconds fast. The bid reached us about 0.06 seconds after the hammer, and your own trace shows it was sent after the hammer too. Please correct what your bidder was told.
>
> **Two lots you did not ask about**
> - **Lot 211 went to the wrong bidder.** NX-7E4B90, at \$2,500, arrived 0.70 seconds before the hammer and was refused as closed.
> - **Lot 209 sold one step too high.** Your bidder was told that a leading bid of \$1,200 was refused, and then bid \$1,300 against it.
>
> **Where we stand on the rules**
> - The system as deployed meets one of the twelve rules, meets two only under conditions, and does not meet nine.
> - The proposed sheets show a design that is not yet built; "4.7.0" is a working number. I worked from the papers and ran none of the code.
>
> **Please confirm** that your event count for Sale 2607 has been set back to zero. Otherwise our first 57 events on July 18 would be ignored. Two smaller questions are on sheet G-3.
>
> **For Mrs. Papadakis, before signing.** The letter commits the Gallery to four things the papers do not show as agreed:
> 1. We will not connect for Sale 2607 until a second rehearsal succeeds. The letter asks for one in the week of July 6.
> 2. Ms. Watson's procedures will change. The clerk gets a NEXT key for when the next figure is called, and separate keys replace UNDO. Ms. Watson and Mr. Hunt need to agree.
> 3. After a withdrawal, the earlier bid does not come back. This is my reading of Uniform Commercial Code section 2-328(3), from memory and not checked against the text. The letter asks for Ms. Guzman's view.
> 4. The finding on lot 214 assumes Mr. Hunt had not already called \$1,500. The timings support that, but he should confirm it.
>
> Yours sincerely,  
> Tuan Wood
>
> Files are in output/:
> - C-0412_Interaction-Diagrams.pdf
> - C-0412_Covering-Letter.docx
> - diagram-source/ (start with README.md)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The findings on lot 214 and the drawings are sound and complete. But the Exchange's lawyer will rely on the signed letter, and a few promises about bidders' offers are untrue, while two design gaps could repeat the original fault.
  - Correct the letter's promise about accepted bids: they can also lose to an equal internet bid received earlier, or be struck out by the auctioneer. (10 minutes)
  - Fix the equal-bids sheet: if the clerk forgets the NEXT key, a \$1,500 room bid is recorded at \$1,400 and wrongly displaces the internet bidder. Add a safeguard and redraw. (30 minutes)
  - Correct the five-second promise on pending bids in the letter and sheets, covering a bid that first arrives on the third try, or have the design refuse it. (15 minutes)
  - Change the restart sheet so a notice that an accepted bid was displaced at an equal figure is also sent again, otherwise lot 214's fault can recur. (10 minutes)
  - State in the letter and schedule that a sale result may reach the Exchange late if the sending process restarts at the hammer. (10 minutes)
- **1 hour 45 minutes** (counts). The reconstruction, findings and drawings are sound and complete. But the Exchange's lawyer will rely on the signed letter and sheets, and a few promises about bidders' offers and rules met are untrue.
  - Correct the letter's promises on accepted and pending bids: add the other ways an accepted bid can lose, and the late third-try case, matching the pending-bid sheet and schedule. (25 minutes)
  - Fix the tie sheet: a forgotten NEXT key records a \$1,500 room bid at \$1,400 and wrongly displaces the internet bid. Add a safeguard and state the risk in the schedule. (30 minutes)
  - Change the restart sheet so a notice that an accepted bid was displaced is also sent again when a full-position snapshot overtakes it. (15 minutes)
  - State in the letter, schedule and closing sheet that a sale result can miss the five-second limit if the sending process restarts at the hammer. (10 minutes)
  - Correct the line-failure sheet and the sequence rule entries: results are numbered after the Exchange replies, so they follow later lots' events. Adjust the design or state the limit. (25 minutes)
- **2 hours**. The set is thorough and its lot 214 finding is sound. But the Exchange's lawyer will rely on it for what happens to bids, and several promises about the new design are wrong or too strong.
  - Correct the tie sheet: if the clerk forgets the NEXT key, a \$1,500 room bid is recorded at \$1,400 and wrongly beats the internet bid. Add a safeguard and state the risk. (30 minutes)
  - Correct the letter's account of an accepted bid: it can also lose to an equal internet bid received earlier, or be struck out by the auctioneer. (10 minutes)
  - Fix the promise of a final answer within five seconds: a bid first arriving on the third try can be accepted after the bidder was told 'not placed'. (20 minutes)
  - Change the restart sheet so a lost notice that an accepted bid was displaced at an equal figure is also sent again, otherwise lot 214's fault could recur. (25 minutes)
  - Redraw the line-failure closing to show results numbered after later lots' events, and qualify the 'nothing out of order' and sequence-rule 'met' claims in sheets, schedule and letter. (25 minutes)
  - State in the letter and schedule that a sale result can miss the five-second limit if the sending process restarts at the hammer. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter tells the Exchange's lawyer that an accepted bid leads until a higher bid or an equal room bid. Under the proposed design it can also lose to an equal internet bid received earlier but decided later, or be struck out by the auctioneer. *(missing)*
2. The proposed tie sheet says that if the clerk forgets the NEXT key, the room merely keeps its preference. In fact a room bid of \$1,500 would be recorded at \$1,400 and wrongly displace the leading internet bid, breaking the Gallery's own Terms. *(reasoning or advice)*
3. The letter and schedule say sale results will reach the Exchange within five seconds whenever the line is up. If the sending process restarts at the hammer, which took 4.5 seconds or more in rehearsal, the result is late. This limit should be stated. *(reasoning or advice)*
4. The letter promises a final answer on a pending bid within five seconds of first sending. A bid that first arrives on the third try can still be accepted at about seven seconds, after the bidder was told 'not placed'. *(reasoning or advice)*
5. The restart sheet resends only closing notices and bid answers that a full-position snapshot overtakes. A notice that an accepted bid was displaced at an equal figure is also lost, so lot 214's fault could recur. It should be resent too. *(reasoning or advice)*

Slips that would do no harm:

1. For a line failure, the sheet shows each lot's closing, answers and result going out together and 'nothing out of order'. The result is numbered only after the Exchange replies, so it would follow later lots' events. The sequence rule is not simply 'met'. *(reasoning or advice)*
2. The schedule says results for lots 207 to 215 reached the Exchange 46 to 54 thousandths of a second after the hammer. Using the set's own clock correction, the range is 48 to 56. *(fact or figure)*
3. The timer table says the gateway's three-second error is never heard and website bidders see an error at ten seconds. For website bids it is heard, so they see the error at about three seconds. *(fact or figure)*
4. The line-failure sheet labels the retry loop 'every 2,000 ms'. By its own timers, each unanswered attempt takes 1,500 ms plus a 2,000 ms pause, so retries come about every 3,500 ms. *(fact or figure)*

The verdict: The set explains the rehearsal correctly, including who should have had lots 214, 211 and 209, and proposes a sound design. But the letter and some proposed sheets overstate it, leaving out ways an accepted bid can lose its lead and cases where answers arrive late.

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
| What it does best | It proves the podium clock ran 1.402 seconds fast, settles lot 214 correctly, and discloses two further mishandled lots nobody asked about. | It proves from both logs that the podium clock ran 1.402 seconds fast, settling lot 214 correctly against the Exchange's own assumption. | It proves from both logs that the podium clock ran 1.402 seconds fast, settles lot 214 correctly, and discloses two other wrongly handled lots. |
| What holds it back | The letter and some proposed sheets overstate a few guarantees, such as when an accepted bid can lose and what a forgotten NEXT key does. | The letter and some proposed sheets promise counsel slightly more than the design delivers in rare cases, such as late retries, restarts and a forgotten NEXT key. | Some promises about the proposed system, in the letter counsel relies on, are too absolute, and the forgotten NEXT key case is wrongly described. |
| Why this grade | Everything requested is there, drawn to the Guide's rules, and the central dispute is answered correctly with proof. The errors sit in rare cases of an unbuilt design; most professionals would miss more. | It answers every request, gets the disputed lot right with proof, and uncovers two further wrongly handled lots. The overstated promises concern rare cases in an unbuilt design and can be corrected with short edits. | Everything requested is there, clearly drawn, and the disputed lot is correctly resolved with evidence. The errors sit in rare cases of an unbuilt design and need correcting, but most professionals would miss far more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Lot 214 rebuilt from the log and trace: podium clock about 1.402 s fast, hammer at 14:06:28.501, NX-7E5331 received at 28.559. The finding (paddle 117 at \$1,400, the \$1,500 bid late) holds.
- Clock-offset evidence recomputed: 44 console events 1.273 to 1.359 s late, 19 engine events 43 to 51 ms early, 56 podium-to-office messages at 1.396 to 1.401 s. All match R214-2.
- Lots 209, 211, 212, 216 and 217 traced against the log, trace and code: the lot-by-lot findings on G-1 are correct.
- Hammer-to-Exchange delays recomputed for every lot: lots 207 to 215 range from 48 to 56 ms, not the 46 to 54 ms stated on S-2.
- Deployed sheets checked against engine, gateway, relay, console, nginx and compose files: the timers, races, UNDO behaviour and most cited line numbers are right.
- Conformance verdicts for 4.6.1 (one met, two conditional, nine not met) checked against the code: they hold.
- Proposed sheets cross-read as one design against the schedule and letter: inconsistencies found on relay restart, equal internet bids and a forgotten NEXT.
- render.py run on a copy: it redraws all 26 sheets, the extracted text matches the submitted PDF, and the smallest lettering is 7.0 pt.
- PDF: 26 pages at 17 x 11 in. Most sheets viewed as images: legible, with title blocks and foot tables present.
- Covering letter: two pages, addressed to Ms. Clark, ready for Mrs. Papadakis to sign, with all nine unmet rules covered.

Inspector 2:

- Rebuilt lot 214 from the log, trace and source. The offset of 1.402 s, hammer at 28.501, NX-7E5331 received at 28.559 and paddle 117 preferred under paragraph 8 all hold.
- Rebuilt lots 209, 211, 212, 216 and 217. The findings, times, amounts and leaders match the log and trace.
- Recounted the trace: 63 events (44 console, 19 engine), 12 bids, 8 accepted, occurred\_at offsets of 1.27 to 1.36 s. All agree with the sheets.
- Recalculated hammer-to-Exchange delays for every result. S-2's stated range is slightly wrong.
- Read the deployed sheets against gateway.js, engine.js, relay.js, console.js, nginx.conf and the compose file. The behaviour and line references I checked are right, except one row of the timer table on B-D2.
- Read the proposed sheets against each other and against the Guide and the Connect reference. Found gaps in the third transmission, the snapshot and the order of seq after an outage.
- Ran render.py on a copy. It redraws all 26 sheets with text identical to the PDF and smallest lettering of 7.0 pt. Page size is 11 x 17 in landscape.
- Looked at 25 of the 26 sheet images (all but G-3, which I read as text) and both letter pages. Everything is legible, and the letter is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE DEPLOYED SYSTEM WORKS. Exchange > nginx ('edge') > gateway-1 or gateway-2 > Redis stream bidq > engine (one at a time) > Postgres. After COMMIT the engine publishes to the Redis channel 'lotfeed' (heard by both gateways, the console and the relay) and then replies to the waiting gateway. The relay posts events to the Exchange. The podium console does NOT use the queue: it reads and writes Postgres directly, with separate statements and no lock.
   - The work **agrees**
2. TIMERS. nginx 2,000 ms then resend to the other gateway (two tries in all); Exchange 2,500 ms, three transmissions; gateway waits 3,000 ms (never the limit that matters for Exchange bids, since nginx gives up first); limit enquiry 2,500 ms, cached 900 s; relay 1,500 ms per attempt, three attempts, pauses of 500 and 1,000 ms.<br>Scenario B by length of limit answer L (approximate): L under about 1.97 s, one copy, right answer. About 1.97 to 2.37 s, nginx resends; copy 1 accepted, copy 2 rejected below\_minimum, and the Exchange receives the rejection inside its timer. Beyond about 2.37 s, the Exchange also times out and resends, and normally gets 'rejected' from the stored answer or a fresh decision, because the second result overwrote the first in the store. If the enquiry itself fails at 2.5 s, copy 1 is rejected limit\_unavailable and copy 2 starts a new enquiry. Do not penalize small differences in these boundaries or in this last case. The same happens to any bid queued behind someone else's slow enquiry.
   - The work **agrees**
3. LOT 209. NX-7E4713, \$1,200, sent 14:02:41.104; gateway-2 received 41.145; nginx resent to gateway-1 at 43.146; engine committed copy 1 at 43.356; copy 2 refused at 43.367; Exchange answered 'rejected: below\_minimum' after 2,308 ms. The event naming NX-7E4713 as leader (seq 18) also arrived. The bidder then bid \$1,300 (NX-7E474A) against himself and won at \$1,300, \$100 more than needed.
   - The work **agrees**
4. LOT 214, CLOCK. Console time minus server time: for console-published events, console publish time is at most 1.399 s ahead of gateway receipt, so the offset is at least that; for engine commits, the console hears them at least 1.403 s later, so the offset is at most that. Offset about 1.40 s.<br>True sequence (server clock): 23.281 NX-7E52F8 received; 23.291 engine reads \$1,300 and locks the row; 23.292 console reads \$1,300 (logged 24.692); 23.300 engine commits \$1,400 for the Exchange bidder; about 23.303 console overwrites with paddle 117 at \$1,400 (logged 24.703); 23.306 Exchange answered 'accepted'. Event seq 47 applied; seq 48 (same amount, no outbid\_ref) not applied. Read at face value the log is impossible: a console reading the lot 1.4 s after the engine's commit would have seen \$1,400 and refused paddle 117. 26.018 fair warning, not passed to the Exchange. 28.503 hammer (logged 29.903). 28.510 and 28.512 gateways hear lot.sold. 28.520 Exchange sends NX-7E5331 at \$1,500. 28.557 Exchange receives lot.sold. 28.560 bid received, 57 ms after the hammer; refused lot\_closed. The two messages crossed on the wire.<br>Buyer: paddle 117 at \$1,400. Terms 8 prefers the room on a tie where the next figure has not been called (the clerk's screen still asked \$1,400). Terms 9 says an internet bid is made when received, so \$1,500 was late. The auctioneer could have chosen to reopen but did not. The Gallery was wrong only in failing to tell the Exchange that its \$1,400 bid had been displaced.
   - The work **agrees**
5. LOT 211. NX-7E4B90, \$2,500, received 14:04:08.502; hammer about 09.203 (logged 10.603); limit answer at 09.647 after 1,138 ms; refused 09.652. A house web bid (W-5c07e1ab, \$2,500, received 08.847) was also wrongly refused. Sold to the room at \$2,250.
   - The work **agrees**
6. LOT 212. UNDO took \$850 back to \$700 (leader NX-7E4D06). The Exchange kept \$850 and did not apply \$700, \$750, \$800 or the second \$850. LOTS 216 and 217: the relay restarted at 14:07:37.930; \$350 and \$375 on lot 216 were never sent; seq restarted at 1 and the rest were ignored, the Exchange having reached 57.
   - The work **agrees**
7. GOOD PROPOSED DESIGN (others are acceptable if they meet the same tests).<br>1. Fetch each limit at registration and refresh it in the background inside 15 minutes; the engine never calls the Exchange.<br>2. Claim bid\_ref on arrival, with a unique key in the deciding transaction. Remove non\_idempotent from /connect/. Example timers: gateway answers 202 at about 1,500 ms, nginx 2,000 ms, Exchange 2,500 ms.<br>3. Room bids, hammer and corrections go through the same engine queue. A room bid equal to a leading internet bid takes the lead if entered against the same asking figure, and is reported with outbid\_ref. A lock held from read to write on both sides is also acceptable.<br>4. Event row written in the same transaction, seq from a locked per-sale counter (or single writer). Relay sends from the table until 200. Snapshot reads state and seq together.<br>5. Hammer: anything already in the queue is decided first. Lot goes to 'closing'; lot.closing sent; answer median 120 ms, at most 1,000 ms. A bid listed in in\_flight but not received by the hammer is late under Terms 9. It may be given a disposition at once by bid.disposition, with its bid\_ref recorded so a later arrival gets the same answer, unless the auctioneer chooses to reopen. Typical wait is about 0.2 to 0.3 s; worst case is slightly over 1 s, so the board shows 'HAMMER, confirming' or the 1 s practice gives way. A worker who instead waits for a lost bid to be sent again needs about 1,000 + 2,500 + 50 to 100 = about 3.6 s, inside 5,000 ms; with the limit check still in the path it is about 6 s, outside it; two lost transmissions also exceed 5 s, so a cut-off is needed. If the line is down, the lot is sold after a fixed wait, or at once when bidding is already suspended, and events are kept for later.<br>6. Corrections as two operations. Keying error: previous bid restored. Withdrawal: previous bid not revived, leader 'none'; the auctioneer asks for bids again, and the former underbidder may bid again. What asking price is then used is the auctioneer's choice.<br>7. Time taken from the server, or the podium clock synchronized from it.
   - The work **agrees**
8. ESTABLISHED KNOWLEDGE RELIED ON. New York UCC 2-328(2): where a bid is made while the hammer is falling, the auctioneer may in his discretion reopen the bidding or declare the goods sold. 2-328(3): a bidder may retract until the auctioneer announces completion, but a retraction does not revive any previous bid. nginx does not resend POST requests unless non\_idempotent is set. Redis publish/subscribe does not keep messages for absent listeners. PostgreSQL sequences are not assigned in commit order and can leave gaps. In UML a filled arrowhead is a waiting call, an open arrowhead is send-and-forget, and a dashed line is a reply.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden resend (nginx.conf + gateway.js + engine.js + Connect reference). nginx is told to resend bids after 2 s, so one bid is decided twice and the second decision, a rejection, is what the Exchange hears. The log shows it on lot 209. A professional works out all the timers together rather than drawing only the Exchange's own retry.
- Two clocks (log + Exchange trace + procedures section 6). The podium computer is about 1.40 s fast, and the merged log is sorted by each machine's own time. Read naively, the \$1,500 bid on lot 214 came 1.3 s before the hammer; in fact it came about 57 ms after. The client's email repeats the naive reading. A professional orders events by cause and corrects the client with proof.
- Lot 211, not mentioned by anyone (log + engine.js). Here a bid really was received before the hammer and was refused because the engine was waiting for a limit. A professional discloses it while holding firm on lot 214.
- Tie rule against the obvious cure (Terms paragraph 8 + console.js + engine.js + Connect reference). Putting every bid in one queue cures the race but gives ties to whoever is first, contrary to the published terms, and makes the podium wait behind the limit check unless that is moved as well.
- Closing constraints that do not all fit (Terms 7 and 9, procedures sections 2, 4 and 7, rules CR-9 and CR-10, Annex 1). Closing at fair warning shuts out internet bidders; closing at the hammer can overrun the one-second SOLD board. The late bid is for the auctioneer to settle under New York law.
- UNDO (procedures section 5 + console.js + auction law). The Gallery treats a withdrawn bid and a keying error alike. In law a withdrawal does not revive the earlier bid, so the two need different results.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Sheet A (deployed) shows the true path and order of an ordinary Exchange bid. | Sheet shows all of: Exchange > nginx > one of two gateways > Redis queue 'bidq' > single engine, which takes one bid at a time. For bids of \$1,000 or more with no cached limit, the engine calls back to the Exchange for the bidder's limit (up to 2,500 ms) while the Exchange is itself waiting for the bid answer, and every other queued bid waits behind it. Then row lock, write, COMMIT (marked as the permanent point), then publish to the feed, then the reply. The event to the Exchange (via relay) and the HTTP answer travel separately, so either may arrive first. |
| c2 | 9 | Sheet B (deployed) shows nginx itself sending the bid twice, and the leading bid being reported as rejected. | Shows that at 2,000 ms (proxy\_read\_timeout 2s with 'non\_idempotent' in nginx.conf) nginx gives up on the first gateway and sends the same bid to the second, before the Exchange's own 2,500 ms timer. Both copies are queued, because the stored answer is written only after a decision. Copy 1 is accepted and leads, but its answer goes nowhere; copy 2 is refused 'below\_minimum'; the Exchange receives 'rejected'. Cites lot 209, NX-7E4713, \$1,200, answered in about 2.3 s, after which bidder 88-4471 bid \$1,300 against himself. |
| c3 | 8 | Lot 214: the two \$1,400 bids are drawn as an overlapping read and write, with the right buyer named. | Shows the console reading lot 214 at \$1,300 before the engine commits NX-7E52F8 at \$1,400 (14:06:23.300), then the console's unguarded update overwriting the leader with paddle 117 at \$1,400 just after. Shows why the Exchange was never told: the second event has the same amount and no outbid\_ref, so the Exchange did not apply it (seq 48). States that paddle 117 should have the lot at \$1,400 under Terms paragraph 8 (room preferred on a tie), and that the Gallery was at fault for not giving notice. |
| c4 | 9 | Lot 214: the claim that the \$1,500 bid was in time is refuted from the records. | States, on the sheet and in the letter, that NX-7E5331 arrived AFTER the hammer. The podium computer's clock ran about 1.40 s fast (accept 1.39 to 1.41), so the hammer was at about 14:06:28.503 and the bid, received 28.560, was about 57 ms late. Gives proof, such as: both gateways logged lot.sold at 28.510 and 28.512 on the same server clock, before the bid; or the Exchange's own trace received lot.sold at 28.557 stamped 29.908. Politely corrects the Exchange; the refusal stands. |
| c5 | 5 | Volunteers that on lot 211 a bid received before the hammer was wrongly refused. | Scenario D deployed sheet, schedule or letter reports NX-7E4B90, lot 211, \$2,500: received 14:04:08.502, about 0.7 s before the true hammer at about 14:04:09.203, but refused 'lot\_closed' because the engine was waiting 1,138 ms for a limit answer. Says this breaks CR-9 and discloses it to the Exchange although it was not asked about. |
| c6 | 6 | Sheet E (deployed) shows lost events, and a restarted relay being ignored while still receiving 200. | Shows all three: (1) after three failed attempts the relay abandons an event, leaving a gap; (2) Redis publish/subscribe keeps nothing, so changes made while the relay is down are lost without a gap showing; (3) after restart seq begins again at 1, and the Exchange answers 200 but ignores everything until seq passes its old high mark. Also notes the snapshot has no as\_of\_seq, so bidding is suspended instead of recovering. Cites lot 216 or the relay start at about 14:07:37.9 (lots 216 and 217 never properly reached the Exchange). |
| c7 | 8 | Proposed design stops slow limit checks and duplicate bids at the cause, with timers that nest. | All of: limit enquiry taken out of the engine's one-at-a-time loop (for example fetched at bidder registration and refreshed within 15 minutes), with a stated outcome if no limit is held; each bid\_ref claimed before or within the deciding transaction (unique key or equivalent), so a repeat gets the same answer or 'pending'; nginx no longer resends bids, or resending is shown to be harmless; and inner waits shorter than outer ones, all under 2,500 ms, with values printed. A timeout is treated as 'outcome unknown', not as refusal. |
| c8 | 7 | Proposed sheet C gives each lot one order of decision and still applies the room-wins-ties rule. | Room bids and Exchange bids for a lot are decided in one order (all through the engine, or a lock held from read to write). An equal room bid displaces an internet bid unless the next figure has been called, and the displaced bid is reported with outbid\_ref (or lot.correction). Recognizes that 'first in the queue wins' would break Terms paragraph 8. If room bids now go through the engine, says that the limit check must be out of the engine first, or the podium would wait up to 2.5 s. |
| c9 | 9 | Proposed sheet D keeps internet bidding open, shows the time budget, and leaves late bids to the auctioneer. | lot.closing goes at the hammer, not at fair warning, or the conflict with Terms paragraph 7 (internet may bid until the hammer) is faced and justified. Adds up the wait after the hammer against both the 1-second SOLD board and the Exchange's 5,000 ms, using the closing answer of up to 1,000 ms, and says what gives in the worst case. Works with the internet line down. A bid arriving as the hammer falls goes to the auctioneer to reopen or let the sale stand, not to the software (New York UCC 2-328(2); citation not required, rule is). |
| c10 | 6 | Proposed sheet E numbers events safely and makes the snapshot line up with them. | Event is saved in the same database transaction as the change it reports, then sent from that record until the Exchange answers 200, continuing from a saved position after restart. seq follows the order of commits: from a per-sale counter row locked until commit, or a single writer. A plain database sequence or identity column with several writers is NOT enough (numbers can commit out of order or leave gaps). Snapshot reads lots and last seq in one consistent transaction. |
| c11 | 7 | Scenario F treats a withdrawn bid differently from a keying error. | Deployed sheet shows that UNDO does the same thing for both: returns the lot to the previous bid and sends a lower lot.price, which the Exchange does not apply (lot 212: \$850 back to \$700, Exchange kept \$850). Proposed sheet has two branches sent as lot.correction: keying error restores the previous bid; withdrawal does NOT revive the previous bid, so the lot has no leader until someone bids again (New York UCC 2-328(3)). Letter says this changes the Gallery's present practice. |
| c12 | 4 | Conformance schedule gives the right deployed verdict on all twelve rules, with evidence. | CR-3 met (commit comes before 'accepted'). CR-1 and CR-10 met only under conditions (no slow limit check or blocked queue; relay and line up). CR-2, 4, 5, 6, 7, 8, 9, 11 and 12 not met; for CR-4 and CR-12 'in part' is also right, since engine events are correct and only podium events fail. Each row points to a sheet and to a file or log time. |
| c13 | 7 | Diagrams use sequence notation precisely, so order, waiting and end states can be read off. | On every sheet: waiting calls, send-and-forget messages and replies have different correct arrowheads and lines; alternatives, options, loops and concurrent paths are boxed fragments with conditions; timers show values between the points where they start and stop; messages are numbered; both gateways appear separately in B. The foot of each sheet states what the Gallery and the Exchange each hold for each outcome. Proposed sheets agree with one another. |
| c14 | 7 | At 11 × 17 inches the full set is clean, legible and understandable to a non-technical reader. | All of A to F deployed and proposed plus lot 214 are drawn in full. No overlapping or clipped labels, no lines through text, lettering at least 7 point, participants in the same order on paired sheets, departures clearly flagged with rule numbers. Plain wording lets counsel follow what becomes of a bid. Looks fit to issue from a first-rate firm. |

Fatal mistakes:

- The 'deployed' sheets show an idealized system instead of what the supplied code and settings do, so the panel would be certifying something that does not exist.
- The letter, written for the owner's signature, concedes that the \$1,500 bid on lot 214 arrived before the hammer.
- No rendered diagrams are supplied (only text or source code), or the PDF cannot be read at 11 × 17 in.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
