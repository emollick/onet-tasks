# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## P-2519\_Gate3\_Steering\_Paper.docx

[Open the file](output/P-2519_Gate3_Steering_Paper.docx) · Word document, 39 KB

**To:** Gabriel Barnes (chair), Amber Lee, Paul Willis **From:** Malia Abebe, project manager  
**For decision:** Steering committee, Thursday, March 26, 2026 **Project:** P-2519

#### Decisions wanted

I recommend all three.

1.  **Approve Gate 3**, so the project moves into data conversion and testing with the responses set out below.

2.  **Approve \$19,840 for two temporary data clerks**, April 6 to May 29. Any single response over \$15,000 needs your approval, and this is the only one. The order has to be placed by March 30.

3.  **Add \$20,850 to project contingency**, or recommend it to the Board if that is where the authority sits. We would want it in place by June 18, when the last trial conversion tells us whether August holds.

#### Where the project stands

There are 13 open risks, five of them rated High. Each of the five has a response that brings it below High, so you are not being asked to accept a High risk.

August go-live is still not safe. If conversion, the cutover weekend or payment certification goes wrong, we miss the August window (July 31 to August 3) and wait five weeks for September 4. That costs **\$97,600**: \$52,000 to hold Northlake’s team, \$21,000 of billing backfill and \$24,600 to extend support on the old system. With every response in place, the chance of that is still about four in ten. With none, and counting the loss of our only extract specialist, it is almost nine in ten. (This uses the procedure’s standard value for each probability and treats the risks as independent.)

#### Does contingency cover it?

**No. We are \$20,850 short.** The balance pays for every response today, but not for the full reserve as well.

| **Contingency**                                                         | **Amount**   |
|-------------------------------------------------------------------------|--------------|
| Uncommitted balance, March 13                                           | \$145,500    |
| Cost of the responses                                                   | \$71,140     |
| Reserve for what could still happen (chance times cost, all open risks) | \$95,210     |
| Needed: responses plus reserve                                          | \$166,350    |
| **Shortfall**                                                           | **\$20,850** |

Cutting responses would widen the gap, because each one we pay for lowers the reserve by more than it costs. With no responses the shortfall would be \$135,180. If you do not add the money, the responses can still go ahead and \$74,360 is left. One missed August would use all of that and need \$23,240 more.

Three of the risks lead to the same missed August, so the reserve is slightly overstated. District procedure accepts this, and taking the overlap out would not close the gap. In the other direction, if the conversion test fails, repeating it before September would cost \$18,500, which is not in the \$97,600.

#### Two points you may be asked about

**Moving the new rates to October 1** would remove the billing risk but give up about \$92,000 of revenue, against \$23,200 of exposure. We do not recommend it.

**Real customer data is in a test system now**, including Social Security numbers. A breach would cost about \$185,000. Sven Guzman will have a masking tool (\$7,500) in and the real copy purged by April 17, before the next load on May 4.

#### The five High risks and what we are doing

[TABLE]

#### What will stay Medium

Six risks stay Medium after the responses. None will be High.

| **Risk**                            | **After** | **We will know when**                                                                             | **Then we**                                                                                  |
|-------------------------------------|-----------|---------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| R-14 Wrong bills                    | Medium 10 | The two-system run shows an unexplained difference, or a daily pre-print check finds a wrong bill | Stop print, hold the cycle, correct, rebill                                                  |
| R-08 Call surge                     | Medium 9  | Average wait is over eight minutes two days running                                               | Call in the standby agents, on within three working days, at \$2,350 a week from the reserve |
| R-02 Conversion                     | Medium 8  | More than 76 accounts are out of balance on June 18                                               | Take the September window                                                                    |
| R-12 Payment certification          | Medium 8  | Halyard, the payment processor, reports a failed item, or no certificate by June 29               | Resubmit that week; take September                                                           |
| R-09 User testers not released      | Medium 8  | Fewer than eight named testers on June 5, or short two days running                               | Catch up on Saturdays, about \$16,000. Temps would cost more than they save                  |
| R-05 Meter interface build overruns | Medium 6  | On April 24 the build is forecast to end after May 8                                              | Go live on a standard file import (\$6,400, to be ordered March 27)                          |

The full register, with all 13 risks, the options we turned down and the workings, is in the workbook that goes with this paper.

## P-2519\_Risk\_Register\_v2\_Gate3.xlsx

[Open the file](output/P-2519_Risk_Register_v2_Gate3.xlsx) · Excel workbook, 56 KB

**Sheet: Register**

| P-2519 Northlake CIS Replacement: risk register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Version 2, prepared for Gate 3 (March 26, 2026), dated March 19, 2026. Format and method: PM-07 revision 4. Replaces version 1 of November 14, 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open risks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| THE RISK |   |   |   | BEFORE RESPONSE |   |   |   |   |   |   | THE RESPONSE |   |   |   |   |
| ID | Category | Risk statement | Owner | P | I | Impact set by | Score | Rating | Cost if it happens | Exposure | Strategy | Actions | Person | Due date | Response cost |
| R-02 | Data | Because 1,106 of the 1,498 accounts out of balance at Mock 1 are wrong in the legacy system itself, conversion may still be below 99.8% at Mock 3 on June 18, which would miss the August go-live window. | Ebony Cook | 4 | 4 | Cost + Schedule | 16 | High | 97600 | 58560 | Mitigate | March 27 (Malia Abebe): Order two data clerks from Fenwick, once the committee has approved the cost.<br>May 29: Clerks correct the 1,106 legacy accounts from Ebony’s lists, April 6 to May 29. | Ebony Cook | 2026-05-29 | 19840 |
| R-03 | People | Because Ebony Cook is the only person who can run or change the extract jobs, an absence of more than two weeks before Mock 3 may stop conversion work, which would miss the August go-live window. | Sven Guzman | 2 | 4 | Cost + Schedule | 8 | Medium | 97600 | 19520 | Mitigate | March 27: Book the Brightwell data specialist for 60 hours, and reserve up to 100 more through June 18.<br>May 15: Specialist shadows Ebony from April 20 through Mock 2, writes the jobs up and runs one extract unaided. | Sven Guzman | 2026-05-15 | 8700 |
| R-05 | Interfaces | Because the Tallis meter interface specification is five weeks late and the build has not started, the build may overrun, which would cost about 240 more developer hours and push integration testing past its float. | Sven Guzman | 3 | 3 | Cost + Schedule | 9 | Medium | 31200 | 12480 | Mitigate | March 27: Order the flat-file import from Northlake.<br>May 1: Import set up and tried with meter reads, with Paul Willis. | Sven Guzman | 2026-05-01 | 6400 |
| R-06 | People | Because staff are trained July 13 to 22 and first use the system on August 3, what they learned may fade before go-live, which would mean extra floor support in the first weeks. | Amber Lee | 2 | 2 | Cost | 4 | Low | 12000 | 2400 | Accept | July 22: Accept. Check each group at the end of training and give staff practice tasks until cutover (no cost). | Amber Lee | 2026-07-22 | 0 |
| R-08 | Customer | Because autopay cannot be carried over and account numbers change, 11,900 customers have to sign up again and calls may pass what 22 staff can take for about six weeks, which would mean long waits, overtime and credits. | Amber Lee | 4 | 4 | Customers | 16 | High | 38000 | 22800 | Mitigate | May 8: Send bill insert copy to Parthenon for the June bills.<br>June 12: Sign the standby retainer with Ridgetop. | Amber Lee | 2026-06-12 | 6240 |
| R-09 | People | Because UAT runs in the busiest call season, customer service may not be able to release the eight testers it promised, which would lose four or five days of UAT and need Saturday overtime. | Amber Lee | 4 | 2 | Cost + Schedule | 8 | Medium | 16000 | 9600 | Accept | June 5: Accept. Publish a rota with eight named testers and a substitute for each (no cost). | Amber Lee | 2026-06-05 | 0 |
| R-10 | Security | Because Mock 1 was loaded with real names, Social Security numbers and bank details for all 38,400 accounts and Mock 2 will be too, customer data may be exposed from a test environment, which would require notification of every customer. | Sven Guzman | 2 | 5 | Cost + Customers | 10 | Medium | 185000 | 37000 | Mitigate | March 27: Order the masking tool. Cut access to the Mock 1 copy to the people who need it.<br>April 17: Masking tool installed and tested; Mock 1 copy purged from every environment and confirmed in writing by Northlake. | Sven Guzman | 2026-04-17 | 7500 |
| R-11 | Cutover | Because the cutover plan takes 58 of the 62 hours in the window, one bad step may force a rollback to legacy on Sunday night, which would miss the August go-live window. | Sven Guzman | 3 | 4 | Cost + Schedule | 12 | High | 97600 | 39040 | Mitigate | April 10: Order the early history load from Northlake.<br>June 18: Try the early load in Mock 3 and time the remaining weekend steps.<br>July 10: Write the Sunday 6 pm rollback decision point, and who decides, into the cutover plan (no cost).<br>July 30: Load the closed history. | Sven Guzman | 2026-07-30 | 5600 |
| R-12 | Interfaces | Because Halyard must certify the new payment gateway and its queue is six weeks, one failed item may put us back in the queue past go/no-go on July 23, which would miss the August go-live window. (Includes cards not working on day one.) | Sven Guzman | 3 | 4 | Cost + Schedule | 12 | High | 97600 | 39040 | Mitigate | April 3: Book Halyard’s pre-certification review.<br>May 18: Clear the findings and submit for certification on May 18 instead of June 8. | Sven Guzman | 2026-05-18 | 4800 |
| R-13 | Interfaces | Because Parthenon Mail has to accept a new print file, it may reject the file late, which would send two billing cycles (3,840 accounts) out late and need rush print and postage. | Bonnie Moreno | 2 | 3 | Customers | 6 | Medium | 14000 | 2800 | Mitigate | May 22: Send Parthenon a test file made from Mock 2 (no cost). | Bonnie Moreno | 2026-05-22 | 0 |
| R-14 | Billing | Because the first bills from the new system are also the first at the August 1 rates, bills may go out wrong and not be caught for about eleven billing days, as in 2019, which would mean rebilling about 21,120 accounts. | Bonnie Moreno | 3 | 5 | Customers | 15 | High | 58000 | 23200 | Mitigate | July 8: Run two full cycles through old and new systems during UAT; explain every difference. | Bonnie Moreno | 2026-07-08 | 9600 |
| R-15 | Supplier | Because Northlake’s lead consultant is wanted on another job from May and we have not named key personnel, he may be reassigned before go-live, which would cost about 200 hours of handover and up to a week. | Malia Abebe | 2 | 3 | Cost | 6 | Medium | 34000 | 6800 | Transfer | March 27: Send Northlake written notice naming the lead consultant, and up to two others, as key personnel (SOW 6.2; no cost). | Malia Abebe | 2026-03-27 | 0 |
| R-16 | Legacy | Because legacy maintenance ends August 31, a missed August with no extension notice given may leave an unsupported system that then fails, which would stop billing for about a week and a half. | Sven Guzman | 2 | 5 | Customers | 10 | Medium | 37200 | 7440 | Avoid | June 1: Give Brightwell written notice of the extension.<br>August 14: If live in August, withdraw in writing and pay the 10% fee. | Sven Guzman | 2026-06-01 | 2460 |
|   |   | Total, open risks |   |   |   |   |   |   |   | 280680 |   |   |   |   | 71140 |
| P is probability, I is impact, both 1 to 5. The due date is the day the response is fully in place; each action has its own date. Blue figures are typed; black are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closed risks, kept under PM-07 section 2 (not in the totals) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Category | Risk as written in November | Owner | P | I |   | Score | Status | Closed on | Reason |   |   |   |   |   |
| R-01 | Commercial | Northlake contract negotiation may run past year end and delay the start. | M. Abebe | 3 | 3 |   | 9 | Closed | 2026-03-11 | Contract NL-SF-2025-11 was signed December 18, 2025. The risk can no longer happen. |   |   |   |   |   |
| R-04 | Funding | Board may not approve the full budget in December. | R. Dubois | 2 | 5 |   | 10 | Closed | 2026-03-11 | The Board approved the full budget on December 11, 2025. |   |   |   |   |   |
| R-07 | Technical | Server hardware may be on back order. | S. Guzman | 3 | 3 |   | 9 | Closed | 2026-03-11 | There is no server to buy. Northlake hosts every environment (SOW clause 5.1, signed December 18, 2025). |   |   |   |   |   |
| Closed at the March 11, 2026 workshop. Scores are those of November 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Grids**

| Probability and impact grids |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Live from the Register sheet. Each risk sits in the cell for its probability and impact. |   |   |   |   |   |   |   |   |   |   |   |
| Before response |   |   |   |   |   | After response |   |   |   |   |   |
| Probability | Impact 1 | Impact 2 | Impact 3 | Impact 4 | Impact 5 | Probability | Impact 1 | Impact 2 | Impact 3 | Impact 4 | Impact 5 |
| 5 |   |   |   |   |   | 5 |   |   |   |   |   |
| 4 |   | R-09 |   | R-02 R-08 |   | 4 |   | R-09 |   |   |   |
| 3 |   |   | R-05 | R-11 R-12 | R-14 | 3 |   | R-05 | R-08 |   |   |
| 2 |   | R-06 | R-13 R-15 | R-03 | R-10 R-16 | 2 |   | R-03 R-06 |   | R-02 R-12 | R-14 |
| 1 |   |   |   |   |   | 1 | R-16 | R-15 | R-13 | R-11 | R-10 |
| Rating | Before | After |   |   |   |   |   |   |   |   |   |
| High | 5 | 0 |   |   |   |   |   |   |   |   |   |
| Medium | 7 | 6 |   |   |   |   |   |   |   |   |   |
| Low | 1 | 7 |   |   |   |   |   |   |   |   |   |
| Open risks | 13 | 13 |   |   |   |   |   |   |   |   |   |
| High is a score of 12 to 25, Medium 6 to 11, Low 1 to 5. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Contingency**

| Contingency calculation (PM-07 section 7) |   |   |   |   |   |
|---|---|---|---|---|---|
| Balance from the finance ledger extract of March 13, 2026. Response costs and reserve come from the Register. |   |   |   |   |   |
| The balance does not cover the responses plus the reserve. Shortfall: \$20,850. |   |   |   |   |   |
| The calculation |   |   |   |   |   |
| Line | Amount |   |   |   |   |
| Contingency approved December 11, 2025 | 168400 |   |   |   |   |
| Less change orders 1 to 3 | -22900 |   |   |   |   |
| Uncommitted balance, March 13, 2026 | 145500 |   |   |   |   |
| Response costs | 71140 |   |   |   |   |
| Risk reserve (exposure after response) | 95210 |   |   |   |   |
| Contingency needed | 166350 |   |   |   |   |
| Shortfall (needed less balance) | 20850 |   |   |   |   |
| What that means |   |   |   |   |   |
| Reading | Amount | Comment |   |   |   |
| Balance left once the responses are paid for | 74360 | Every response can be paid from the balance today |   |   |   |
| One missed August | 97600 | Agreed price at the workshop |   |   |   |
| Balance left, less one missed August | -23240 | With no top-up, one missed window empties the fund and needs this much more |   |   |   |
| Need if we did nothing in advance | 280680 | Reserve for all 13 risks with no responses |   |   |   |
| Shortfall if we did nothing in advance | 135180 | Dropping responses makes the gap bigger: each one bought saves more than it costs |   |   |   |
| Net benefit of the chosen responses | 114330 | Fall in exposure less response costs |   |   |   |
| By risk |   |   |   |   |   |
| Risk | Exposure before | Response cost | Exposure after | Net benefit | Committee approval needed (over \$15,000, section 6.6)? |
| R-02 data conversion | 58560 | 19840 | 19520 | 19200 | Yes |
| R-03 one person on the extracts | 19520 | 8700 | 2900 | 7920 | No |
| R-05 Tallis interface | 12480 | 6400 | 4400 | 1680 | No |
| R-06 training fades | 2400 | 0 | 2400 | 0 | No |
| R-08 autopay call surge | 22800 | 6240 | 10440 | 6120 | No |
| R-09 UAT testers | 9600 | 0 | 9600 | 0 | No |
| R-10 customer data in test | 37000 | 7500 | 9250 | 20250 | No |
| R-11 cutover weekend | 39040 | 5600 | 4880 | 28560 | No |
| R-12 payment certification | 39040 | 4800 | 19520 | 14720 | No |
| R-13 bill print file | 2800 | 0 | 700 | 2100 | No |
| R-14 wrong bills at new rates | 23200 | 9600 | 11600 | 2000 | No |
| R-15 Northlake lead consultant | 6800 | 0 | 0 | 6800 | No |
| R-16 legacy unsupported | 7440 | 2460 | 0 | 4980 | No |
| Total | 280680 | 71140 | 95210 | 114330 |   |
| Overlap (noted under PM-07 section 7; not used in the figure above) |   |   |   |   |   |
| R-02, R-11 and R-12 all lead to the same missed August, so adding them overstates the reserve somewhat. The District accepts this. The lines below show the size of it, treating the three as independent. |   |   |   |   |   |
| Reserve held for a missed August, as added up | 43920 |   |   |   |   |
| Chance of missing August after the responses | 0.392 |   |   |   |   |
| Chance of missing August with no responses (R-03 included) | 0.8848 |   |   |   |   |
| Reserve if the window can only be missed once | 38259.2 |   |   |   |   |
| Overstatement | 5660.8 |   |   |   |   |
| Shortfall if the overlap were taken out | 15189.2 | Still short. The overlap does not explain the gap |   |   |   |

**Sheet: Options**

| Response options and net benefit test (PM-07 section 6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net benefit is the fall in exposure less the cost of the response. The chosen option must have the highest net benefit among those that fit the float. Accept always scores \$0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Risk | Option | What it is | Strategy | Response cost | P before | Cost before | Exposure before | P after | Cost after | Exposure after | Fall in exposure | Net benefit | Fits the float? | Float basis | Chosen |
| R-02 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 4 | 97600 | 58560 | 4 | 97600 | 58560 | 0 | 0 | Yes | No action | No |
| R-02 | A | Two data clerks for eight weeks, correcting the legacy accounts | Mitigate | 19840 | 4 | 97600 | 58560 | 2 | 97600 | 19520 | 39040 | 19200 | Yes | April 6 to May 29, ahead of Mock 3 on June 8 | Yes |
| R-02 | B | Fourth mock conversion after Mock 3 | Mitigate | 18500 | 4 | 97600 | 58560 | 3 | 97600 | 39040 | 19520 | 1020 | No | Ends July 6. UAT slips ten days against six days of float | No |
| R-02 | C | Clerks and a fourth mock | Mitigate | 38340 | 4 | 97600 | 58560 | 2 | 97600 | 19520 | 39040 | 700 | No | Same break in float as option B | No |
| R-03 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 2 | 97600 | 19520 | 2 | 97600 | 19520 | 0 | 0 | Yes | No action | No |
| R-03 | A | Brightwell specialist shadows Ebony for 60 hours and writes the jobs up | Mitigate | 8700 | 2 | 97600 | 19520 | 2 | 14500 | 2900 | 16620 | 7920 | Yes | If used, loses a week against six days of float | Yes |
| R-05 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 3 | 31200 | 12480 | 3 | 31200 | 12480 | 0 | 0 | Yes | No action | No |
| R-05 | A | Northlake sets up the standard flat-file import as a fallback | Mitigate | 6400 | 3 | 31200 | 12480 | 3 | 11000 | 4400 | 8080 | 1680 | Yes | Ready by April 24 if ordered March 27; integration test starts May 18 | Yes |
| R-05 | B | Northlake takes the whole interface at a fixed price | Transfer | 14000 | 3 | 31200 | 12480 | 3 | 0 | 0 | 12480 | -1520 | No | Just as late, so integration testing still slips past its float | No |
| R-05 | C | Flat-file import and fixed price together | Transfer | 20400 | 3 | 31200 | 12480 | 3 | 0 | 0 | 12480 | -7920 | Yes | Flat file keeps the slip inside float | No |
| R-06 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 2 | 12000 | 2400 | 2 | 12000 | 2400 | 0 | 0 | Yes | No action | Yes |
| R-06 | A | Refresher training lab, week of July 27 | Mitigate | 2800 | 2 | 12000 | 2400 | 1 | 12000 | 600 | 1800 | -1000 | Yes | Fits before cutover on July 31 | No |
| R-08 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 4 | 38000 | 22800 | 4 | 38000 | 22800 | 0 | 0 | Yes | No action | No |
| R-08 | A | Bill insert to every account in June | Mitigate | 3840 | 4 | 38000 | 22800 | 3 | 38000 | 15200 | 7600 | 3760 | Yes | Copy due May 15 | No |
| R-08 | B | Overflow call center, firm booking | Mitigate | 17200 | 4 | 38000 | 22800 | 4 | 12000 | 7200 | 15600 | -1600 | Yes | No schedule limit | No |
| R-08 | C | Overflow call center, on standby | Mitigate | 2400 | 4 | 38000 | 22800 | 4 | 26100 | 15660 | 7140 | 4740 | Yes | Sign by June 30; agents on in three working days | No |
| R-08 | D | Bill insert and standby | Mitigate | 6240 | 4 | 38000 | 22800 | 3 | 26100 | 10440 | 12360 | 6120 | Yes | As A and C | Yes |
| R-08 | E | Bill insert and firm booking | Mitigate | 21040 | 4 | 38000 | 22800 | 3 | 12000 | 4800 | 18000 | -3040 | Yes | As A and B | No |
| R-09 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 4 | 16000 | 9600 | 4 | 16000 | 9600 | 0 | 0 | Yes | No action | Yes |
| R-09 | A | Four temps on the phones for three weeks | Mitigate | 11520 | 4 | 16000 | 9600 | 2 | 16000 | 3200 | 6400 | -5120 | Yes | Four days of induction before June 22 | No |
| R-10 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 2 | 185000 | 37000 | 2 | 185000 | 37000 | 0 | 0 | Yes | No action | No |
| R-10 | A | Northlake masking tool before Mock 2, and purge the Mock 1 copy | Mitigate | 7500 | 2 | 185000 | 37000 | 1 | 185000 | 9250 | 27750 | 20250 | Yes | Two weeks from order; Mock 2 loads May 4 | Yes |
| R-11 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 3 | 97600 | 39040 | 3 | 97600 | 39040 | 0 | 0 | Yes | No action | No |
| R-11 | A | Load closed history the week before, with a Sunday 6 pm decision point | Mitigate | 5600 | 3 | 97600 | 39040 | 1 | 97600 | 4880 | 34160 | 28560 | Yes | Tried in Mock 3, June 8 to 18 | Yes |
| R-12 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 3 | 97600 | 39040 | 3 | 97600 | 39040 | 0 | 0 | Yes | No action | No |
| R-12 | A | Halyard pre-certification review, submit May 18 | Mitigate | 4800 | 3 | 97600 | 39040 | 2 | 97600 | 19520 | 19520 | 14720 | Yes | Build ends May 15, submit May 18 | Yes |
| R-13 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 2 | 14000 | 2800 | 2 | 14000 | 2800 | 0 | 0 | Yes | No action | No |
| R-13 | A | Send a test file out of Mock 2 | Mitigate | 0 | 2 | 14000 | 2800 | 1 | 14000 | 700 | 2100 | 2100 | Yes | By May 22; build ends June 12 | Yes |
| R-14 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 3 | 58000 | 23200 | 3 | 58000 | 23200 | 0 | 0 | Yes | No action | No |
| R-14 | A | Parallel bill run for two full cycles during UAT | Mitigate | 9600 | 3 | 58000 | 23200 | 2 | 58000 | 11600 | 11600 | 2000 | Yes | Fits inside UAT | Yes |
| R-14 | B | Move the new rates to October 1 | Avoid | 92000 | 3 | 58000 | 23200 | 1 | 0 | 0 | 23200 | -68800 | Yes | Needs a Board decision | No |
| R-15 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 2 | 34000 | 6800 | 2 | 34000 | 6800 | 0 | 0 | Yes | No action | No |
| R-15 | A | Name key personnel under SOW 6.2 | Transfer | 0 | 2 | 34000 | 6800 | 1 | 0 | 0 | 6800 | 6800 | Yes | Notice can go now | Yes |
| R-16 | 0 | Accept: do nothing in advance, hold reserve | Accept | 0 | 2 | 37200 | 7440 | 2 | 37200 | 7440 | 0 | 0 | Yes | No action | No |
| R-16 | A | Give Brightwell extension notice, withdraw if not needed | Avoid | 2460 | 2 | 37200 | 7440 | 1 | 0 | 0 | 7440 | 4980 | Yes | Notice by July 2, withdraw by August 21 | Yes |
|   |   | Green rows are the chosen options. The Register reads its response cost and after-response figures from the row marked Yes. If you change a choice, also revise the wording in Register and the after-response columns in Impact. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Actions**

| Actions and schedule check |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every response action, with the last date on which it still works against baseline schedule v3, the SOW or the quote. |   |   |   |   |   |   |   |   |
| Risk | Action | Person | Due date | Last date that works | Why that date | Working days in hand | Check | Puts the response in place |
| R-02 | Order two data clerks from Fenwick, once the committee has approved the cost | Malia Abebe | 2026-03-27 | 2026-03-30 | Five working days to start; clerks needed April 6 | 1 | OK |   |
| R-02 | Clerks correct the 1,106 legacy accounts from Ebony’s lists, April 6 to May 29 | Ebony Cook | 2026-05-29 | 2026-06-05 | Round 2 fixes end; Mock 3 loads June 8 | 5 | OK | Yes |
| R-03 | Book the Brightwell data specialist for 60 hours, and reserve up to 100 more through June 18 | Sven Guzman | 2026-03-27 | 2026-04-13 | 15 working days to book; she should see Mock 2 run from May 4 | 11 | OK |   |
| R-03 | Specialist shadows Ebony from April 20 through Mock 2, writes the jobs up and runs one extract unaided | Sven Guzman | 2026-05-15 | 2026-06-05 | Cover has to be in place before Mock 3 on June 8 | 14 | OK | Yes |
| R-05 | Order the flat-file import from Northlake | Sven Guzman | 2026-03-27 | 2026-04-20 | Four weeks from order; integration test starts May 18 | 16 | OK |   |
| R-05 | Import set up and tried with meter reads, with Paul Willis | Sven Guzman | 2026-05-01 | 2026-05-15 | Last working day before integration test | 10 | OK | Yes |
| R-06 | Accept. Check each group at the end of training and give staff practice tasks until cutover (no cost) | Amber Lee | 2026-07-22 | 2026-07-24 | Last working day before the week the refresher lab could run | 2 | OK | Yes |
| R-08 | Send bill insert copy to Parthenon for the June bills | Amber Lee | 2026-05-08 | 2026-05-15 | Quote Q-18: copy due May 15 | 5 | OK |   |
| R-08 | Sign the standby retainer with Ridgetop | Amber Lee | 2026-06-12 | 2026-06-30 | Quote Q-20: sign by June 30 | 11 | OK | Yes |
| R-09 | Accept. Publish a rota with eight named testers and a substitute for each (no cost) | Amber Lee | 2026-06-05 | 2026-06-18 | Last working day before UAT starts June 22 | 9 | OK | Yes |
| R-10 | Order the masking tool. Cut access to the Mock 1 copy to the people who need it | Sven Guzman | 2026-03-27 | 2026-04-20 | Two weeks from order; Mock 2 loads May 4 | 16 | OK |   |
| R-10 | Masking tool installed and tested; Mock 1 copy purged from every environment and confirmed in writing by Northlake | Sven Guzman | 2026-04-17 | 2026-05-01 | Last working day before Mock 2 loads | 10 | OK | Yes |
| R-11 | Order the early history load from Northlake | Sven Guzman | 2026-04-10 | 2026-06-05 | Has to be tried in Mock 3, which starts June 8 | 39 | OK |   |
| R-11 | Try the early load in Mock 3 and time the remaining weekend steps | Sven Guzman | 2026-06-18 | 2026-06-18 | Mock 3 ends | 0 | OK |   |
| R-11 | Write the Sunday 6 pm rollback decision point, and who decides, into the cutover plan (no cost) | Sven Guzman | 2026-07-10 | 2026-07-10 | Last working day before cutover rehearsal July 13 | 0 | OK |   |
| R-11 | Load the closed history | Sven Guzman | 2026-07-30 | 2026-07-30 | Last working day before cutover | 0 | OK | Yes |
| R-12 | Book Halyard’s pre-certification review | Sven Guzman | 2026-04-03 | 2026-04-10 | Quote Q-16: book by April 10 | 5 | OK |   |
| R-12 | Clear the findings and submit for certification on May 18 instead of June 8 | Sven Guzman | 2026-05-18 | 2026-05-18 | Early slot. Gateway build ends May 15, so there is no slack | 0 | OK | Yes |
| R-13 | Send Parthenon a test file made from Mock 2 (no cost) | Bonnie Moreno | 2026-05-22 | 2026-06-12 | Bill print build ends | 14 | OK | Yes |
| R-14 | Run two full cycles through old and new systems during UAT; explain every difference | Bonnie Moreno | 2026-07-08 | 2026-07-10 | UAT ends July 10 | 2 | OK | Yes |
| R-15 | Send Northlake written notice naming the lead consultant, and up to two others, as key personnel (SOW 6.2; no cost) | Malia Abebe | 2026-03-27 | 2026-04-30 | He is wanted elsewhere from May | 24 | OK | Yes |
| R-16 | Give Brightwell written notice of the extension | Sven Guzman | 2026-06-01 | 2026-07-02 | Brightwell letter: no later notice accepted | 22 | OK | Yes |
| R-16 | If live in August, withdraw in writing and pay the 10% fee | Sven Guzman | 2026-08-14 | 2026-08-21 | Brightwell letter: after this the full block is payable | 5 | OK |   |
| Float tests used in the Options sheet |   |   |   |   |   |   |   |   |
| Risk | Test |   | Result | Float (days) | Reading |   | Check |   |
| R-02 | Finish of a fourth mock: 10 working days after Mock 3 ends June 18 |   | 2026-07-06 |   | UAT was due to start June 22 |   |   |   |
| R-02 | Working days UAT would slip |   | 10 | 6 | The fourth mock cannot be done inside float |   | Breaks |   |
| R-03 | Working days lost if the specialist steps in |   | 5 | 6 | A week fits, with one day left |   | Fits |   |
| R-09 | Working days of UAT lost if testers are not released |   | 5 | 6 | Fits, with Saturdays to catch up |   | Fits |   |
| R-12 | Halyard’s answer if we submit May 18 (28 working days, as in the baseline) |   | 2026-06-29 |   | Go/no-go is July 23. Baseline answer is July 20 |   |   |   |
| R-12 | Answer to a resubmission on June 30 |   | 2026-08-11 |   | Six weeks in the queue: misses August, makes September |   |   |   |

**Sheet: Impact**

| Impact workings (PM-07 section 4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Impact is the highest of three measures. Cost levels are looked up; schedule levels are judged from the notes and the baseline; customer levels come from the account count or the special conditions at level 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | BEFORE RESPONSE |   |   |   |   |   |   |   |   |   | AFTER RESPONSE |   |   |   |   |
| ID | Cost if it happens | Cost level | Schedule effect | Schedule level | Accounts affected | Breach, or billing stopped over 5 days? | Customers and data basis | Customers level | Impact | Set by | Cost if it happens | Cost level | Schedule effect | Schedule level | Accounts affected |
| R-02 | 97600 | 4 | August window missed | 4 | 0 | No | None. Accounts out of balance do not go live | 1 | 4 | Cost + Schedule | 97600 | 4 | August window missed | 4 | 0 |
| R-03 | 97600 | 4 | August window missed | 4 | 0 | No | None. The old system keeps billing | 1 | 4 | Cost + Schedule | 14500 | 2 | Conversion loses a week, inside six days of float | 2 | 0 |
| R-05 | 31200 | 3 | Integration testing slips past its float; August holds | 3 | 0 | No | None. Reads are pulled by hand, so bills stay right | 1 | 3 | Cost + Schedule | 11000 | 2 | Slip stays inside float | 2 | 0 |
| R-06 | 12000 | 2 | No milestone moves | 1 | 0 | No | Slower service; no number given at the workshop | 1 | 2 | Cost | 12000 | 2 | No milestone moves | 1 | 0 |
| R-08 | 38000 | 3 | No milestone moves | 1 | 11900 | No | Autopay customers who must sign up again | 4 | 4 | Customers | 26100 | 2 | No milestone moves | 1 | 3999 |
| R-09 | 16000 | 2 | UAT loses four or five days, inside six days of float | 2 | 0 | No | None | 1 | 2 | Cost + Schedule | 16000 | 2 | UAT loses four or five days, inside six days of float | 2 | 0 |
| R-10 | 185000 | 5 | No milestone moves | 1 | 38400 | Yes | Breach that requires notification of every customer | 5 | 5 | Cost + Customers | 185000 | 5 | No milestone moves | 1 | 38400 |
| R-11 | 97600 | 4 | August window missed | 4 | 0 | No | None. The old system keeps billing | 1 | 4 | Cost + Schedule | 97600 | 4 | August window missed | 4 | 0 |
| R-12 | 97600 | 4 | August window missed | 4 | 0 | No | None. The old system keeps billing: no certificate, no go-live | 1 | 4 | Cost + Schedule | 97600 | 4 | August window missed | 4 | 0 |
| R-13 | 14000 | 2 | No project milestone moves; mailing is late | 1 | 3840 | No | Two billing cycles | 3 | 3 | Customers | 14000 | 2 | No project milestone moves; mailing is late | 1 | 3840 |
| R-14 | 58000 | 3 | No milestone moves | 1 | 21120 | No | Eleven billing days before it is caught, as in 2019 | 5 | 5 | Customers | 58000 | 3 | No milestone moves | 1 | 21120 |
| R-15 | 34000 | 3 | About a week, inside float | 2 | 0 | No | None | 1 | 3 | Cost | 0 | 1 | About a week, inside float | 2 | 0 |
| R-16 | 37200 | 3 | No further milestone moves | 1 | 14400 | Yes | Billing stopped a week and a half (7.5 working days) | 5 | 5 | Customers | 0 | 1 | Avoided | 1 | 0 |

… (more columns in the original file)

**Sheet: Costs**

| Cost build-up |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each price is quantity times rate. Rates link to the Inputs sheet. |   |   |   |   |   |   |
| Missing the August window: one price whatever the cause (agreed at the workshop) |   |   |   |   |   |   |
| Risk | Item | Quantity | Unit | Rate (\$) | Amount (\$) | Basis |
| All | Northlake project team hold, August to September window | 5 | weeks | 10400 | 52000 | SOW 8.3. Payable for any reason other than Northlake’s default |
| All | Backfill for two billing clerks | 5 | weeks | 4200 | 21000 | Finance 2026 rates |
| All | Legacy maintenance extension | 1 | block | 24600 | 24600 | Brightwell letter. Sold only as a full three-month block |
|   | Cost of missing August |   |   |   | 97600 |   |
| Cost if the risk happens, before any response |   |   |   |   |   |   |
| Risk | Item | Quantity | Unit | Rate (\$) | Amount (\$) | Basis |
| R-02 | August window missed | 1 | event | 97600 | 97600 | Price of a missed August, above |
| R-03 | August window missed | 1 | event | 97600 | 97600 | Price of a missed August, above |
| R-11 | August window missed | 1 | event | 97600 | 97600 | Price of a missed August, above |
| R-12 | August window missed | 1 | event | 97600 | 97600 | Price of a missed August, above |
| R-05 | Contract interface developer, overrun | 240 | hours | 130 | 31200 | Workshop notes: about 240 hours more |
| R-06 | Extra floor support | 1 | event | 12000 | 12000 | Workshop notes |
| R-08 | Overtime and credits | 1 | event | 38000 | 38000 | Workshop notes |
| R-09 | Saturday overtime to recover UAT | 1 | event | 16000 | 16000 | Workshop notes |
| R-10 | Notification and credit monitoring | 1 | event | 185000 | 185000 | Insurance broker figure, from Gabriel Barnes |
| R-13 | Rush print and postage | 1 | event | 14000 | 14000 | Workshop notes |
| R-14 | Rebilling, credits and postage | 1 | event | 58000 | 58000 | Workshop notes, B. Moreno |
| R-15 | Northlake time to bring a replacement up to speed | 200 | hours | 170 | 34000 | Workshop notes; SOW 8.4 |
| R-16 | Brightwell support with no maintenance in force | 120 | hours | 310 | 37200 | Workshop notes; Brightwell letter. The missed window itself is priced in the risks that cause it |
| Cost if the risk happens, where the response changes it |   |   |   |   |   |   |
| Risk | Item | Quantity | Unit | Rate (\$) | Amount (\$) | Basis |
| R-03 | Brightwell data specialist runs the jobs | 100 | hours | 145 | 14500 | Workshop notes. Replaces the missed window |
| R-05 | Finish the proper interface later | 1 | event | 11000 | 11000 | Workshop notes |
| R-08 | Own overtime and credits with overflow in place | 1 | event | 12000 | 12000 | Workshop notes |
| R-08 | Standby agents, when called | 6 | weeks | 2350 | 14100 | Workshop notes: about six weeks, on top of the \$12,000 |
| Cost of the response options |   |   |   |   |   |   |
| Risk | Item | Quantity | Unit | Rate (\$) | Amount (\$) | Basis |
| R-02 | Two data clerks, eight weeks, 40 hours | 640 | hours | 31 | 19840 | April 6 to May 29 |
| R-02 | Fourth mock conversion | 1 | each | 18500 | 18500 | SOW 4.3 |
| R-03 | Data specialist shadows Ebony and writes the jobs up | 60 | hours | 145 | 8700 | Workshop notes |
| R-05 | Standard flat-file meter import | 1 | fixed | 6400 | 6400 | Northlake quote |
| R-05 | Northlake takes the whole interface | 1 | fixed | 14000 | 14000 | Northlake quote |
| R-06 | Refresher training lab | 1 | fixed | 2800 | 2800 | A. Lee estimate |
| R-08 | Bill insert to every account | 38400 | accounts | 0.1 | 3840 | Parthenon Mail quote |
| R-08 | Overflow call center, firm booking | 8 | weeks | 2150 | 17200 | Eight-week minimum, paid whether used or not |
| R-08 | Overflow call center, standby retainer | 1 | one time | 2400 | 2400 | Ridgetop quote |
| R-09 | Four customer service temps, three weeks, 40 hours | 480 | hours | 24 | 11520 | Excludes four days of induction, which would add cost |
| R-10 | Masking tool | 1 | fixed | 7500 | 7500 | SOW 9.2 |
| R-11 | Load closed history ahead of the weekend | 1 | fixed | 5600 | 5600 | Northlake quote |
| R-12 | Pre-certification review | 1 | fixed | 4800 | 4800 | Halyard quote |
| R-14 | Parallel bill run, two full cycles | 1 | fixed | 9600 | 9600 | B. Moreno estimate |
| R-14 | Revenue given up if new rates move from August 1 to October 1 | 2 | months | 46000 | 92000 | Workshop notes; October 1 is the next date the Board would take |
| R-16 | Extension notice, then withdraw by August 21 | 1 | one time | 2460 | 2460 | 10% of the block. The block itself is already in the price of a missed August |

**Sheet: Inputs**

| Inputs: scales, rates, ledger and schedule dates |   |   |   |   |
|---|---|---|---|---|
| Typed from the source documents (blue). Rates, scales, ledger entries and dates are entered here once and linked. Dollar figures from the workshop notes are entered in Costs. |   |   |   |   |
| PM-07 section 4: probability |   |   |   |   |
| Probability | Chance | Pricing value |   |   |
| 1 | Under 10% | 0.05 |   |   |
| 2 | 10% to 30% | 0.2 |   |   |
| 3 | 31% to 50% | 0.4 |   |   |
| 4 | 51% to 70% | 0.6 |   |   |
| 5 | Over 70% | 0.85 |   |   |
| PM-07 section 4: impact thresholds (lower bound of each level) |   |   |   |   |
| Level | Schedule measure | Cost from (\$) | Accounts from |   |
| 1 | No milestone moves | 0 | 0 |   |
| 2 | A milestone moves, inside its float | 10000 | 100 |   |
| 3 | A milestone moves beyond its float, go-live window holds | 30000 | 1000 |   |
| 4 | One go-live window missed | 75000 | 5000 |   |
| 5 | Two or more go-live windows missed | 150000 | 20000 |   |
| PM-07 sections 4 and 6.6: rating and approval |   |   |   |   |
| Score from | Rating |   |   |   |
| 1 | Low |   |   |   |
| 6 | Medium |   |   |   |
| 12 | High |   |   |   |
|   | A single response above this needs steering committee approval (6.6) | 15000 |   |   |
| Rates and quotes (P-2519 Rates and Quotes, March 13, 2026) |   |   |   |   |
| Ref | Item | Price (\$) | Unit | Source |
| Q-01 | Northlake project team hold if go-live moves | 10400 | per week | SOW clause 8.3 |
| Q-02 | Backfill for two billing clerks on the project | 4200 | per week | Finance, 2026 rates |
| Q-03 | Legacy CIS maintenance extension, one three-month block | 24600 | per block | Brightwell letter, Feb 20, 2026 |
| Q-04 | Withdrawal fee if extension notice is withdrawn in time | 2460 | one time | Brightwell letter, Feb 20, 2026 |
| Q-05 | Legacy CIS support with no maintenance in force | 310 | per hour | Brightwell letter, Feb 20, 2026 |
| Q-06 | Brightwell data specialist | 145 | per hour | Brightwell letter, Feb 20, 2026 |
| Q-07 | Additional mock conversion (a fourth) | 18500 | each | SOW clause 4.3 |
| Q-08 | Temporary data clerk | 31 | per hour | Fenwick Staffing, Mar 12, 2026 |
| Q-09 | Temporary customer service representative | 24 | per hour | Fenwick Staffing, Mar 12, 2026 |
| Q-10 | Contract interface developer | 130 | per hour | Existing call-off, PO 26-0188 |
| Q-11 | Northlake: configure standard flat-file meter import | 6400 | fixed | Northlake email, K. Fox, Mar 13, 2026 |
| Q-12 | Northlake: take the whole Tallis interface at a fixed price | 14000 | fixed | Northlake email, K. Fox, Mar 13, 2026 |
| Q-13 | Northlake consultant, time and materials | 170 | per hour | SOW clause 8.4 |
| Q-14 | Northlake: load closed history ahead of cutover weekend | 5600 | fixed | Northlake email, K. Fox, Mar 13, 2026 |
| Q-15 | Northlake: masking tool for non-production data | 7500 | fixed | SOW clause 9.2 |
| Q-16 | Processor pre-certification review | 4800 | fixed | Halyard Payments, Mar 11, 2026 |
| Q-17 | Parallel bill run, old and new systems, two full cycles | 9600 | fixed | B. Moreno estimate, Mar 12, 2026 |
| Q-18 | Bill insert, printed and stuffed | 0.1 | per account | Parthenon Mail, Mar 12, 2026 |
| Q-19 | Overflow call center, firm booking | 2150 | per week | Ridgetop Contact, Mar 12, 2026 |
| Q-20 | Overflow call center, standby retainer | 2400 | one time | Ridgetop Contact, Mar 12, 2026 |
| Q-21 | Overflow call center, standby agents when called | 2350 | per week used | Ridgetop Contact, Mar 12, 2026 |
| Q-22 | Refresher training lab | 2800 | fixed | A. Lee estimate, Mar 12, 2026 |
| Project facts |   |   |   |   |
| Ref | Item | Value | Unit | Source |
| F-01 | Customer accounts | 38400 | accounts | Mock 1 reconciliation, accounts converted |
| F-02 | Billing cycles in a month | 20 | cycles | Mock 1 reconciliation, By cycle |
| F-03 | Accounts in one billing day | 1920 | accounts | F-01 divided by F-02; agrees with Bonnie’s 1,920 |
| F-04 | Autopay customers who must sign up again | 11900 | accounts | Workshop notes, Customers |
| F-05 | August window opens | 2026-07-31 | date | Schedule v3; SOW 6.1 |
| F-06 | September window opens | 2026-09-04 | date | Schedule v3; SOW 6.1 |
| F-07 | Weeks from the August window to September | 5 | weeks | Calculated; agrees with the workshop |
| F-08 | Float on Mock 3 and on UAT | 6 | working days | Schedule v3, tasks 2.5 and 4.2 |
| F-09 | Accounts out of balance at Mock 1 | 1498 | accounts | Mock 1 reconciliation, By cause |
| F-10 | Of those, errors in the legacy source data | 1106 | accounts | By cause: 412 + 287 + 236 + 171 |
| F-11 | Exit criterion at Mock 3 | 0.998 | in balance | SOW 4.4 |
| F-12 | Most accounts that can be out of balance and still pass | 76 | accounts | Calculated |

… (12 more rows in the original file)

**Sheet: Closed and moved**

| November register carried forward, closed risks, and items moved elsewhere |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All ten November IDs are accounted for. IDs are unchanged. |   |   |   |   |   |   |   |   |
| The ten November risks |   |   |   |   |   |   |   |   |
| ID | November wording | Owner (Nov) | P (Nov) | I (Nov) | Score (Nov) | Status now | What happened | Where to find it |
| R-01 | Northlake contract negotiation may run past year end and delay the start. | M. Abebe | 3 | 3 | 9 | Closed | Closed March 11, 2026. Contract signed December 18, 2025. | Register, closed risks |
| R-02 | Legacy account data may be poor and balances may not convert. | E. Cook | 3 | 4 | 12 | Open | Open. Probability up from 3 to 4 after Mock 1 read 96.1%. | Register, open risks |
| R-03 | Ebony is the only person who knows the legacy files. | S. Guzman | 2 | 4 | 8 | Open | Open. Priced, with a response that lets someone else step in. | Register, open risks |
| R-04 | Board may not approve the full budget in December. | R. Dubois | 2 | 5 | 10 | Closed | Closed March 11, 2026. Board approved the full budget December 11, 2025. | Register, closed risks |
| R-05 | Tallis meter interface may be late. | S. Guzman | 3 | 3 | 9 | Open | Open. The late specification is now an issue; the risk is the build overrunning. | Register, open risks |
| R-06 | Staff may forget training before go-live. | A. Lee | 2 | 2 | 4 | Open | Open. Accepted. | Register, open risks |
| R-07 | Server hardware may be on back order. | S. Guzman | 3 | 3 | 9 | Closed | Closed March 11, 2026. Northlake hosts; no server to buy. | Register, closed risks |
| R-08 | Call volume may jump after go-live. | A. Lee | 3 | 4 | 12 | Open | Open. Rewritten around the 11,900 autopay sign-ups. Probability up from 3 to 4. | Register, open risks |
| R-09 | Customer service may not be able to release UAT testers. | A. Lee | 3 | 2 | 6 | Open | Open. Accepted. Probability up from 3 to 4. | Register, open risks |
| R-10 | Customer bank details in test systems could be exposed. | S. Guzman | 2 | 5 | 10 | Open | Open. Widened to names and Social Security numbers. November response was “TBC”; now has one. | Register, open risks |
|   | Open / closed / total |   |   |   |   | 7 / 3 / 10 |   |   |
|   | New risks from the March 11 workshop: R-11 to R-16 (six). Open risks now: 13. |   |   |   |   |   |   |   |
| Raised as risks and moved elsewhere |   |   |   |   |   |   |   |   |
|   | Item | Raised by |   |   |   | Went to | Why | Who has it |
|   | Tallis meter interface specification is late (due February 20, now promised March 27) | Workshop |   |   |   | Issue log | It has already happened. What may follow from it is R-05. | Malia Abebe |
|   | Second test environment ran out of disk on March 9 | Workshop |   |   |   | Issue log | It has already happened. Expected back by March 18. | Sven Guzman |
|   | Server room air conditioning at the Operations Center | Workshop |   |   |   | Facilities list | Nothing to do with this project. | Paul Willis |
|   | Cards not working on day one | Amber Lee |   |   |   | R-12 | Same risk as the payment certification. Entered once. | Sven Guzman |
|   | Autopay customers calling Billing instead | Bonnie Moreno |   |   |   | R-08 | Same risk as the call surge. Entered once. | Amber Lee |

**Sheet: Notes**

| Judgments made, and points to confirm |   |   |   |
|---|---|---|---|
| What I decided where the papers left room, and what could change a number. |   |   |   |
| No. | Subject | What I did, and what would change it | Who can confirm |
| 1 | Probabilities | Taken from the workshop notes as settled, before and after response. None changed. | - |
| 2 | Owners and dates | Owners follow the notes. Due dates, and the triggers and plans the notes do not give, are proposals set against schedule v3. The owners have not yet agreed them. Amber Lee in particular has to agree to accept R-06 and R-09. | Each owner |
| 3 | Price of a missed August | \$97,600, as agreed at the workshop, for every cause. If the cause is a failed Mock 3 (R-02), a new reading would be needed before September and SOW 4.3 charges \$18,500 for a further mock. That is not in the agreed price. Adding it would raise the reserve by \$3,700 and the shortfall to \$24,550. The … | Ruth Dubois, Gabriel Barnes |
| 4 | R-15 owner | Kelly Fox offered to look after this one. PM-07 section 3 requires a District employee, so Malia Abebe owns it. Only the lead consultant was discussed; SOW 6.2 allows three names. | Malia Abebe |
| 5 | R-16 response cost | Priced at the \$2,460 withdrawal fee. The \$24,600 block is needed only if August is missed, and is already in that price. If August is missed the fee is not paid, so the total is slightly cautious. | - |
| 6 | R-10 Mock 1 copy | The purge is set for April 17, after masking is tested. If round 1 fixes still need the data after that, reload it masked; do not keep the real copy. | Ebony Cook |
| 7 | R-05 fixed price | Northlake’s \$14,000 is compared with the overrun only. If it would also release developer hours already in the project budget, that saving is not counted. It would need to be more than \$3,200 to change the ranking on money, and the delay would remain. | Kelly Fox, Sven Guzman |
| 8 | R-12 early submission | The gateway build ends May 15 and submission is May 18. Going early uses up the ten days of float the build has in the baseline. A late build loses the early slot; June 8 is still there. | Sven Guzman |
| 9 | R-11 early history load | Up to 14 hours come out of the weekend. Any period still open that week, such as July, has to load on the weekend, so the saving may be a little less. The Mock 3 trial will show it. | Kelly Fox |
| 10 | R-03 until mid-May | The specialist cannot start before about April 20 and the handover ends May 15. Until then an absence would still threaten August. | Sven Guzman |
| 11 | R-06 if August is missed | Training would be six weeks old by September and this risk would have to be scored again. | Amber Lee |
| 12 | Not yet assessed: August rates in the old system | If August is missed, the old system has to bill the August 1 rates until September. Nobody at the workshop said whether it can, or who would load them. No probability was settled, so it is not scored or priced here. It should be raised with Bonnie before March 26. | Bonnie Moreno |
| 13 | Level 1 for customers | Where the notes give no customer effect (R-05, R-06, R-09, R-15) that measure is scored 1. Cost or schedule sets the impact in each case. | - |
