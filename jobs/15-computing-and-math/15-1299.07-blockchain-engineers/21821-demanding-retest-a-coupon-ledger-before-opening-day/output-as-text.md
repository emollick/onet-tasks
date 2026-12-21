# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Coupon\_Ledger\_Review.docx

[Open the file](output/Coupon_Ledger_Review.docx) · Word document, 201 KB

For the Board of North Coast Coupon Clearing Cooperative, meeting May 21, 2026. Raymond Barnes, May 20, 2026.

**Not yet. June 8 is still within reach, but not with the ledger set up the way it was tested.** The technology works. The setup has four faults, and finished files that correct most of them come with this report. The rest is a server move, a firewall rule and four days of tests, May 26 to 29. If any test misses, stay on the old switch and move the date. It is under contract until August 31.

#### What is wrong today

A validator is one of the computers that must agree before a coupon counts. Tremont tested seven.

1.  **One computer down breaks our promise to the stores.** We promised that 95 of 100 coupons clear within 12 seconds. With one computer off, only 6 in 100 did, and some waits passed a minute. The test report started its clock too late to see this.

2.  **Losing the Cleveland building stops every coupon.** Three of the seven computers are there, not two. The one listed in Erie appears to be in our Cleveland cage. Five must agree, and only four would be left.

3.  **A stranger got in.** During the security test, an account nobody had approved put a transaction on the ledger through the stores' own gateway.

4.  **Anyone on a store's network could change who the validators are.** Schedule C leaves that to this Board alone.

These cost money. A missed 12-second promise is a 5 percent credit on the month's fees to each affected store. A stop of more than 10 minutes is 15 percent plus refused paper slips. For either access fault, stores may leave on 10 days' notice.

#### Your four questions

| **Question**                      | **Answer**                                                                                                                                                                                                     |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Open June 8?                  | Not yet. Yes if the steps in section 1 are done and every test passes by May 29. Glenda confirms on June 2.                                                                                                    |
| 2\. Which computers, and where?   | Six, two each in Cleveland, Columbus and Toledo. Then any one computer or building can fail and 95 in 100 coupons still clear within about 10 seconds. That is calculated, and the May tests have to prove it. |
| 3\. Secure enough for 650 stores? | No, as tested. Yes once the new files are loaded, one more door is closed and the access test passes.                                                                                                          |
| 4\. Reggie's own validator?       | Not before we open. With three buildings, an eighth computer makes the ledger easier to stop, not harder. There is a real route for him later (section 6).                                                     |

#### What I ask the Board to decide on Thursday

**A.** Name the six opening validators: val-02, val-03, val-04, val-05, val-06 and val-07. The Cooperative's own computer, val-01, stands down, so every member organization keeps its seat.

**B.** Open on June 8 only if every test in section 5 passes. Otherwise the old switch carries on and the Board sets a new date.

**C.** Add no eighth validator until it can be done without weakening the ledger.

#### 1. What has to happen first, and by when

| **Step**                                                                                                                                                                                            | **Who**           | **By**                                     |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|--------------------------------------------|
| Resolve the six validators (Schedule C, C3.4) and the condition on opening                                                                                                                          | Board             | Thu May 21                                 |
| Look in the Prospect Ave cage and confirm val-04 is there                                                                                                                                           | Vernon            | Fri May 22                                 |
| Put the spare server in Toledo as val-06, with val-06's existing key. Wipe the old one. Confirm the drive that failed in April was destroyed, because it held that key                              | Vernon, H. Boyd   | Fri May 22                                 |
| Tell Glenda which building the gateway is in. No document says. If it is in one of the three, or is a single machine, set up a second one in another building. val-01's old server is free for this | Olga, Vernon      | Location Fri May 22; second one Wed May 27 |
| On val-03, close port 8545 to everything except the gateway, as val-07 already is. The files cannot do this                                                                                         | Olga, K. Austin   | Tue May 26                                 |
| Load the supplied files on cleared machines and run tests A to G                                                                                                                                    | Olga              | Tue May 26 to Fri May 29                   |
| Match each of the nine approved accounts to its holder. Remove any that is not ours                                                                                                                 | Glenda            | Fri May 29                                 |
| Send the raw files. Go or no-go against the pass marks                                                                                                                                              | Olga, then Glenda | Noon Mon June 1; Tue June 2                |
| Clear every machine again, start the live ledger, load the contract, remove the builder's account                                                                                                   | Olga              | June 6 and 7                               |
| Open, with the old switch kept ready                                                                                                                                                                | All               | Mon June 8                                 |

If the spare, the gateway or the firewall rule slips past its date, the tests cannot prove the real setup. Move the opening.

#### 2. How the test results compare with Schedule C

| **Schedule C**                                    | **Report said**      | **The raw files show**                                                                       | **With the opening-day files**\* |
|---------------------------------------------------|----------------------|----------------------------------------------------------------------------------------------|----------------------------------|
| **C3.1** All up: 95% in 4 s, 99% in 6 s           | Pass, 3.2 s          | Meets it on the Sunday mix (3.2 s and 3.7 s). Wednesday's heavier load was not run           | 3.2 s and 3.3 s, Wednesday load  |
| **C3.2** One validator out: 95% in 12 s, no queue | Pass, 4.2 s average  | Misses. 6% in 12 s during the outage. The 95% figure was 57 s and the queue grew each minute | 8.6 s, no queue                  |
| **C3.2** One building out: same                   | Pass, by calculation | Misses. Cleveland holds three. Four are left, five must agree                                | 9.7 s, no queue                  |
| **C3.3** One dishonest validator                  | Pass, tolerates two  | Meets it (two of seven)                                                                      | Meets it (one of six)            |
| **C3.4** Only the Board changes the list          | No high findings     | Misses. Four validators take a list vote from anyone; four are enough                        | Closed                           |
| **C3.5** Approved accounts only                   | Pass                 | Misses. The unlisted account was recorded in block 0x38783                                   | Closed                           |

\*Calculated at Design Peak, the worse of two loads, worst single loss. Not yet tested. The method follows the May runs to within 16 percent (workbook, Opening-day forecast).

##### Why my figures differ from the report

**The clock.** Schedule C counts from when the lane is ready, waiting included. The report counted from when the test machine sent the transaction, and that machine held back whenever the ledger slowed. In R3 it held some back for 58 seconds.

(picture: Figure 1. Run R3, one validator off from minute 2 to minute 8. Same run, two clocks.)

Figure 1. Run R3, one validator off from minute 2 to minute 8. Same run, two clocks.

**The 33-second gaps in R4** are not the links between sites, which all answer in under 6 ms. Validators take turns writing blocks. When a missing one's turn comes, the rest wait out the timeout, and the wait doubles for a second in a row. With val-03 and val-04 off, that is 10 plus 20 seconds.

**The 193 per second** came from redemptions of one coupon each, and one in ten was refused as a repeat. Real traffic is heavier. At 30M gas the ledger carries about 97 a second of Sunday's mix (54 needed) and 46 of Wednesday's (31 needed). That is enough, but with far less room than 3.6 times.

**The busiest five minutes.** By count it is Sunday, April 19 at 5:20 p.m., and Tremont's 54 a second is right. By work it is Wednesday, May 6 at 7 p.m., when shoppers clip about 18 coupons at a time. That load is 19 percent heavier, so I sized for both.

#### 3. The opening-day network

(picture: Figure 2. Red: the two machines that cause trouble. Green: val-06 on the spare server.)

Figure 2. Red: the two machines that cause trouble. Green: val-06 on the spare server.

| **Validator** | **Member**                        | **Building**                                  | **Job on opening day**                              |
|---------------|-----------------------------------|-----------------------------------------------|-----------------------------------------------------|
| val-02        | Kinsman Road Wholesale Grocers    | Cleveland, Prospect Ave                       | Validator                                           |
| val-04        | Presque Isle Food Stores          | Cleveland, Prospect Ave (inventory says Erie) | Validator                                           |
| val-03        | Scioto Independent Markets        | Columbus, Dublin Rd                           | Validator, feeds the gateway                        |
| val-05        | Olentangy Grocery Buyers Group    | Columbus, Dublin Rd                           | Validator                                           |
| val-06        | Maumee Valley Grocers Association | Toledo, Monroe St                             | Validator, on the spare server NC-2208              |
| val-07        | Glass City Coupon Services        | Toledo, Monroe St                             | Validator, feeds the gateway                        |
| val-01        | North Coast (the Cooperative)     | Cleveland, Prospect Ave                       | Off. Its server becomes the spare or second gateway |

**Why val-04 is in Cleveland.** It answers val-01 and val-02 in 0.2 to 0.3 ms, the same as machines in one room. Toledo takes 3.8 ms. Its address is in the Cleveland block, and the Erie circuit was shut off on March 31.

**Why six.** Seven machines in three buildings always leave three in one of them, and losing three stops the ledger. Six split evenly, and four can still agree. The price is that six tolerate one dishonest validator where seven tolerate two. Schedule C asks for one.

**Why val-01 stands down.** Turns follow the validators' addresses. With val-01 off, the order alternates between buildings, so a lost building never leaves two missing turns in a row. Drop val-04 or val-02 instead and the Columbus or Toledo pair sits together. I found no setting that then meets 12 seconds on both loads.

**Why val-06 moves to the spare.** It checks blocks 2.7 times slower than the others since its drive was replaced in April. With Cleveland or Columbus out, every block has to wait for it, and the queue never clears.

| **Setting**                      | **Tested**                    | **Opening day** | **Why**                                                                                                                 |
|----------------------------------|-------------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------|
| Request timeout                  | 10 s                          | **4 s**         | At 10 s each missing turn costs 10 s. At 2 s (R6) healthy validators were skipped, because a full block takes about 3 s |
| Block gas limit                  | 30M                           | **60M**         | Room to clear the queue after a pause. It has to change in genesis and on every node, or it drifts back                 |
| Block period                     | 2 s                           | 2 s             | Fixed by C4.1                                                                                                           |
| Gateway wait on a dead validator | 60 s to connect, 30 s to read | **1 s and 5 s** | Lanes give up at 12 s                                                                                                   |

Both 60M and a 4-second limit have already run on these machines: 60M in R5, and 4 seconds in the second attempts in R6, where all 28 blocks went through. Design Peak with 10 percent more load still passes on paper. With 10 percent more load and machines 10 percent slower, it does not.

#### 4. Access

Tremont's gateway encryption is right, and the metrics ports are closed. These findings are not "Low":

| **Finding**                                                                                                    | **Evidence**                                                                                                                                                                                                                            | **Fix**                                                                                                        |
|----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| **Critical. Unlisted accounts are accepted.** val-03 does not check accounts, and the others accept its blocks | Probe section 4: val-01 refused the throwaway account, then the gateway took it. Status 0x1, block written by val-03. The gas used matches a one-coupon redemption, so it probably marked a coupon as used                              | In the files: check on at val-03. Test B tries 20 times, because the gateway alternates between two validators |
| **Critical. The validator list is open.** More than half must vote; that is four of seven                      | val-01, val-02 and val-04 take the calls from any lane with no login. val-07 takes them through the gateway. The probe's one gateway try must have reached val-03, which does not offer them. Read from the config; nobody tried a vote | In the files: list votes off everywhere. CHANGES.txt says how to turn them on after a Board resolution         |
| **High. val-02 offers admin calls** with no login                                                              | nodes/val-02/config.toml, port open in the scan                                                                                                                                                                                         | In the files: removed                                                                                          |
| **High. Lanes can skip the gateway** (C4.3)                                                                    | Five validators answered the laptop directly                                                                                                                                                                                            | In the files for four. val-03 needs the firewall rule in section 1                                             |
| **Medium. Nine approved accounts, no list of holders.** One is the builder's                                   | permissions.toml, genesis.json                                                                                                                                                                                                          | Glenda to match them by May 29. Remove the builder's once the contract is loaded                               |

One weakness stays after opening. Each validator polices accounts itself, so one member switching its check off would reopen the first finding. Check the setting daily on all six, and put a check in the contract in the September release. The workbook lists four smaller findings.

#### 5. Tests for May 26 to 29

**Rules.** Use the supplied files unchanged. The load keeps to its plan, so turn off the generator's hold-back. The clock starts at scheduled_ms. Refused or unanswered counts as a miss. **Load W** is 30.6 a second: 14.1 redemptions (3.9 coupons each), 0.8 voids, 15.7 clips (17.9 coupons). **Load S** is the Sunday mix at 54 a second.

| **Test**                      | **Run**                                                                                                               | **Pass mark**                                                                        | **I expect**    |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|-----------------|
| **A** Machines (Tue)          | Start on cleared machines, 10 min of load W                                                                           | Six validators in block 0. Every one checks a block in 30 ms per million gas or less | 23 to 26 ms     |
| **B** Access (Tue)            | From a store lane and through the gateway: port scan, then unlisted account, list vote and admin calls, 20 tries each | Port 8545 closed on all seven addresses. Every try refused, nothing recorded         | All refused     |
| **C, D** All up (Tue)         | Load W 15 min, then load S 15 min                                                                                     | 95% in 4 s, 99% in 6 s, no round changes                                             | 3.2 s, 3.3 s    |
| **E** One validator out (Wed) | Load W. Each of the six off for 10 min. Pull the plug on val-03 and val-07                                            | 95% in 12 s. The 95% figure in the last 5 min is within 1 s of the first 5           | 8.6 s, flat     |
| **F** One building out (Thu)  | Load W. Each building off for 10 min, with the gateway if it is there. Columbus again on load S                       | As E. Back to normal within 5 min of power returning, with no manual work            | 9 to 10 s, flat |
| **G** Full blocks (Fri)       | The R5 load through the gateway, 10 min                                                                               | No round changes. No block over 3.5 s to write and check                             | 3.1 s           |

All must pass. If one misses, do not adjust a setting and open on the old results. A new setting means running C to G again. For test F, unplug our machines, not the members' buildings. Please agree times with K. Austin and H. Boyd.

#### 6. Reggie's validator

**The answer is no for June 8.** More machines are safer only if they stand in more buildings. With eight, six must agree instead of five, and still only two can be dishonest. Three buildings means one of them holds at least three. Lose that one and five are left, so the ledger stops. Adding his to the opening six fails the same way. The only spare server is also needed for val-06.

**The route to yes.** Each needs a Board resolution and a rerun of tests C to G.

- **Nine validators, three to a building.** It needs one more server and a new drive for the old val-06, both possible after the July 1 budget. Lose a building and six are left, with six needed.

- **Eight validators in four buildings,** two in each, once Erie has its fiber in late October.

**What you could tell him:** "Not for opening day. With only three buildings, an eighth machine would make it easier for one power cut to stop everybody. There is a way to do it later, when we go to nine machines or when Erie comes back in the fall."

#### 7. What I assumed, and what I could not check

- **The figures for the new setup are calculated.** I could not run the ledger. The files parse and agree with each other, but test A will be their first real start.

- **The May 26 rig is the production machines and links,** as on May 12 and 13. If it is a lab, run A, E and F on the real ones.

- **"Load" in Schedule C means work, not only a count.** By count alone, Sunday's easier figures apply.

- **Five-minute traffic figures hide a rush inside the first minute** after 7 p.m. on Wednesdays.

- **While a building is down there is nothing in reserve.** One more failure stops the ledger. Schedule C plans for one loss at a time.

## Coupon\_Ledger\_Workbook.xlsx

[Open the file](output/Coupon_Ledger_Workbook.xlsx) · Excel workbook, 2.2 MB

**Sheet: Summary**

| Coupon ledger review: the numbers behind the report |   |   |   |   |   |
|---|---|---|---|---|---|
| Each line of Schedule C, what the acceptance report said, what the raw files show, and what the opening-day files should do. |   |   |   |   |   |
| Opening-day figures are calculated, not tested. The May 26 to 29 runs (Test plan sheet) have to prove them. |   |   |   |   |   |
| Schedule C | Acceptance report | Report status | Raw files show (as delivered) | Opening-day files (calculated) | Opening-day status |
| C3.1 All in service: 95% within 4 s, 99% within 6 s | 3.2 s at the 95th percentile | PASS | Right for Sunday's mix: 95% within 3.2 s. Wednesday's heavier rush was not run. | 95% within 3.2 s, 99% within 3.3 s | PASS, to be tested |
| C3.2 One validator out: 95% within 12 s, no queue building | 4.2 s average, all confirmed | PASS | FAIL: only 6% within 12 s. The 95th percentile was 57 s and the queue grew | 95% within 8.6 s at worst, no queue | PASS, to be tested |
| C3.2 One building out: 95% within 12 s | Not run; "by calculation" | PASS | FAIL: losing Cleveland leaves 4 machines, 5 needed. Ledger stops | 95% within 9.7 s at worst, no queue | PASS, to be tested |
| C3.3 At least one dishonest validator | Tolerates two | PASS | Meets it: tolerates 2 of 7 | Tolerates 1 of 6 | PASS |
| C3.4 Only the Board changes the validator list | No high findings | PASS | FAIL: 4 validators take a list vote from anyone on the store network; 4 are enough | List votes switched off on all six | PASS, to be tested |
| C3.5 Only approved accounts | Unlisted account refused | PASS | FAIL: the same unlisted account got in through the gateway and was recorded | Account check on at all six | PASS, to be tested |
| C4.3 Stores come only through the gateway | Low | (Low) | FAIL: five validators answered a store lane directly | Four closed by config; val-03 needs a firewall rule | PASS once rule is in, to be tested |
| Throughput at Design Peak | 193 TPS against 54 | PASS | R1 used one-coupon redemptions. On real mixes: 97 TPS Sunday (needs 54), 46 TPS Wednesday (needs 31) | Covered by the lines above | PASS, to be tested |
| Where to look |   |   |   |   |   |
| Demand | The busiest five minutes, by count and by work |   |   |   |   |
| Re-timed runs | R1 to R4 with the clock started where Schedule C starts it |   |   |   |   |
| Blocks and nodes | Round changes, the slow machine, and where val-04 is |   |   |   |   |
| Buildings | Quorum arithmetic; change the counts and see |   |   |   |   |
| Model | Live calculator: choose a layout, a loss, a load and settings |   |   |   |   |
| Settings | All the settings compared, and the stress cases |   |   |   |   |
| Opening-day forecast | Expected result for every single loss, and how well the calculation matched the May runs |   |   |   |   |
| Access | Who could reach what, and nine findings |   |   |   |   |
| Config changes | Every changed line |   |   |   |   |
| Test plan | Runs, pass marks, space for results |   |   |   |   |
| Assumptions | What I assumed and what would change the answer |   |   |   |   |
| Switch data | The thirteen weeks, with gas added |   |   |   |   |
| Yellow cells with blue text are inputs. Times are seconds. "Gas" is the ledger's measure of work; M or Mgas = one million. |   |   |   |   |   |

**Sheet: Demand**

| How much work is the busiest five minutes? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every formula here reads the Switch data sheet (all 26,196 five-minute intervals, Feb 9 to May 10, 2026). |   |   |   |   |   |   |
| The ledger is limited by gas (its measure of work), not by the number of transactions. A clip carrying 18 coupons costs about six times a one-coupon redemption. |   |   |   |   |   |   |
| Gas per transaction, fitted from the R2 receipts |   |   |   |   |   |   |
| Method | Fixed gas | Gas per coupon | R2 average | R2 coupons per transaction |   |   |
| redeem | 51000 | 26400 | 150247 | 3.76 |   |   |
| voidRedemption | 44000 | 9100 | 62058 | 1.98 |   |   |
| clipOffers | 46000 | 24900 | 281305 | 9.45 |   |   |
| The two candidate peaks |   |   |   |   |   |   |
|   | Busiest by transactions | Busiest by gas (work) |   |   |   |   |
| Row in Switch data | 20070 | 24986 |   |   |   |   |
| Interval start (local) | 2026-04-19 17:20 | 2026-05-06 19:00 |   |   |   |   |
| Weekday | Sunday | Wednesday |   |   |   |   |
| Redemptions | 11325 | 3391 |   |   |   |   |
| Redeemed coupons | 42227 | 13173 |   |   |   |   |
| Voids | 627 | 190 |   |   |   |   |
| Voided coupons | 1284 | 353 |   |   |   |   |
| Clips | 952 | 3756 |   |   |   |   |
| Clipped coupons | 9080 | 67144 |   |   |   |   |
| Transactions | 12904 | 7337 |   |   |   |   |
| Transactions per second | 43.0133 | 24.4567 |   |   |   |   |
| Gas in the interval, millions | 2001.52 | 2376.94 |   |   |   |   |
| Design Peak margin (Schedule C2) | 0.25 | 0.25 |   |   |   |   |
| Design Peak, transactions per second | 53.7667 | 30.5708 |   |   |   |   |
| Design Peak, Mgas per second | 8.3397 | 9.9039 |   |   |   |   |
| Design Peak, Mgas per 2 s block | 16.6794 | 19.8079 |   |   |   |   |
| Average gas per transaction | 155109 | 323966 |   |   |   |   |
| What that means for capacity with everything running (30M gas every 2 s = 15 Mgas per second) |   |   |   |   |   |   |
| Load | Gas per transaction | Transactions per second at 30M | Design Peak needs | Room |   |   |
| R1 as tested: one-coupon redemptions | 77400 | 193.798 |   |   |   |   |
| Sunday peak mix | 155109 | 96.7063 | 53.7667 | 1.7986 |   |   |
| Wednesday 7 p.m. clip rush | 323966 | 46.3011 | 30.5708 | 1.5146 |   |   |
| The report's "3.6 times what is needed" compares one-coupon redemptions with a real-life mix. On real mixes the room is 1.5 to 1.8 times, and only while every machine is up. |   |   |   |   |   |   |
| Ten heaviest intervals each way (from Switch data) |   |   |   |   |   |   |
| By transactions | TPS | Mgas/s |   | By gas | TPS | Mgas/s |
| Sun Apr 19 17:20 | 43.0133 | 6.6717 |   | Wed May 06 19:00 | 24.4567 | 7.9231 |
| Sun Apr 19 17:10 | 41.7133 | 6.4739 |   | Wed Apr 08 19:00 | 24.1467 | 7.9006 |
| Sun Apr 26 17:15 | 41.44 | 6.4113 |   | Wed Feb 25 19:00 | 24.3333 | 7.6854 |
| Sun Mar 01 17:05 | 41.1533 | 6.4169 |   | Wed Feb 18 19:00 | 23.8167 | 7.6631 |
| Sun Apr 19 17:15 | 41.14 | 6.4135 |   | Wed Apr 29 19:00 | 24.0033 | 7.6628 |
| Sun Apr 19 17:30 | 41.1233 | 6.3864 |   | Wed Mar 25 19:00 | 23.7 | 7.5763 |
| Sun Apr 19 17:00 | 41.02 | 6.383 |   | Wed Apr 22 19:00 | 23.35 | 7.5047 |
| Sun Apr 26 17:05 | 40.9467 | 6.4038 |   | Wed Feb 11 19:00 | 23.2567 | 7.4746 |
| Sun Mar 15 17:15 | 40.7467 | 6.3398 |   | Wed Mar 11 19:00 | 22.57 | 7.3488 |
| Sun Mar 15 17:20 | 40.5867 | 6.3246 |   | Wed Mar 18 19:00 | 23.0633 | 7.3067 |
| Data check: 13 weeks would be 26,208 intervals. The 12 missing are 2 to 3 a.m. on March 8, when the clocks changed. No duplicates, no blanks. |   |   |   |   |   |   |
| Limit: five-minute averages hide any rush inside the first minute after 7 p.m. The switch does not record finer detail. |   |   |   |   |   |   |

**Sheet: Re-timed runs**

| Olga's runs, timed the way Schedule C says |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Schedule C2 starts the clock when the lane has the transaction ready (scheduled\_ms), and "time spent waiting to be sent counts". |   |   |   |   |   |   |
| The report started it at sent\_ms. The generator held transactions back when the ledger slowed, so that wait was left out. Values computed from tx\_results.zip. |   |   |   |   |   |   |
| Measure | R1 | R2 | R3 | R4 | R3, outage only | R4, outage only |
| Transactions in the load plan | 57600 | 32400 | 32400 | 32400 | 19440 | 19440 |
| Sent | 46898 | 32400 | 32400 | 22211 | 19440 | 15731 |
| Confirmed (status 1) | 41792 | 32400 | 32400 | 21951 | 19440 | 15471 |
| Recorded but refused (status 0) | 4466 | 0 | 0 | 0 | 0 | 0 |
| Never answered | 11342 | 0 | 0 | 10449 | 0 | 3969 |
| As reported: sent to receipt, average s | 3.32 | 2.23 | 4.19 | 6.3 | 5.25 | 8.01 |
| As reported: sent to receipt, 95th pct s | 4.51 | 3.18 | 13.93 | 34.14 | 14.68 | 34.49 |
| Schedule C: ready to confirmed, median s | 36.86 | 2.22 | 24.32 | 227.38 | 36.92 | 227.38 |
| Schedule C: ready to confirmed, 95th pct s | No answer | 3.18 | 54.84 | No answer | 56.74 | No answer |
| Schedule C: ready to confirmed, 99th pct s | No answer | 3.71 | 59.7 | No answer | 60.65 | No answer |
| Share confirmed within 4 s | 0.0211 | 0.9999 | 0.2406 | 0.2133 | 0 | 0.0222 |
| Share confirmed within 6 s | 0.0455 | 1 | 0.2504 | 0.2133 | 0.0034 | 0.0222 |
| Share confirmed within 12 s | 0.1253 | 1 | 0.3139 | 0.2133 | 0.0634 | 0.0222 |
| Longest hold-back before sending, s | 48 | 0 | 58 | 259.2 | 58 | 259.2 |
| Definition used: percentile = the value at position ROUNDUP(p x planned transactions); a transaction refused or never answered counts as later than any limit. Outage = scheduled from 2:00 to 8:00. |   |   |   |   |   |   |
| Against Schedule C |   |   |   |   |   |   |
| Level | Needed | Run | Found | Result |   |   |
| C3.1: within 4 s | 0.95 | R2 (Sunday mix) | 0.9999 | PASS |   |   |
| C3.1: within 6 s | 0.99 | R2 (Sunday mix) | 1 | PASS |   |   |
| C3.2: one machine out, within 12 s | 0.95 | R3, outage only | 0.0634 | FAIL |   |   |
| What R1 measured |   |   |   |   |   |   |
| Transactions in blocks / 240 s (the reported 193 TPS) | 194.558 |   |   |   |   |   |
| Average gas, confirmed one-coupon redemption | 77400 |   |   |   |   |   |
| Average gas, Sunday mix (R2) | 156666 |   |   |   |   |   |
| 46,694 transactions in blocks, 4,466 of them refused as repeats. 46,694 / 240 s is 195; the report rounds over a slightly different length. The point is the same: light transactions, and 1 in 10 of them refused. |   |   |   |   |   |   |
| Minute by minute with a machine out |   |   |   |   |   |   |
| Minute of run | R3 reported way, 95th pct s | R3 Schedule C way, 95th pct s | R3 within 12 s | R4 reported way, 95th pct s | R4 Schedule C way, 95th pct s | R4 within 12 s |
| 0:00 to 1:00 | 3.2 | 3.17 | 1 | 3.2 | 3.15 | 1 |
| 1:00 to 2:00 | 3.5 | 3.55 | 0.9664 | 3.3 | 3.26 | 1 |
| 2:00 to 3:00 (out) | 14.7 | 21.6 | 0.3802 | 35.9 | 120.75 | 0.133 |
| 3:00 to 4:00 (out) | 14.7 | 30.4 | 0 | 36 | 262.01 | 0 |
| 4:00 to 5:00 (out) | 14.7 | 39.51 | 0 | 4.4 | 259.58 | 0 |
| 5:00 to 6:00 (out) | 14.7 | 48.61 | 0 | 4.5 | 236.37 | 0 |
| 6:00 to 7:00 (out) | 14.7 | 57.37 | 0 | 4.5 | No answer | 0 |
| 7:00 to 8:00 (out) | 13.8 | 60.85 | 0 | None sent | No answer | 0 |
| 8:00 to 9:00 | 4.4 | 38.28 | 0 | None sent | No answer | 0 |
| 9:00 to 10:00 | 4.3 | 16.06 | 0.792 | None sent | No answer | 0 |

(1 chart on this sheet)

**Sheet: Blocks and nodes**

| Why the ledger pauses, and which machine is slow |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From blocks.csv and node\_block\_times.csv. The validators take turns to write a block. If the one whose turn it is has gone, the rest wait out the timeout, then move on. |   |   |   |   |   |   |   |
| Two missing in a row cost one timeout plus a doubled one: 10 + 20 = 30 s. That is the 33 s gap in R4. The links (all under 6 ms) are not the cause. |   |   |   |   |   |   |   |
| Speed of each validator, ms of checking per million gas (median) |   |   |   |   |   |   |   |
| Validator | R1 | R2 | R3 | R4 | R5 | R6 | Against the six healthy ones |
| val-01 | 24.3 | 25 | 24.7 | 24.6 | 24 | 24.6 | 0.9731 |
| val-02 | 25.4 | 26.2 | 25.7 | 25.9 | 25.1 | 26.1 | 1.0207 |
| val-03 | 24.7 | 25.4 | 25.1 | 25.2 | 24.4 | 25.5 | 0.9936 |
| val-04 | 25.9 | 26.8 | 26.5 | 26.2 | 25.7 | 26.4 | 1.0412 |
| val-05 | 24.3 | 25 | 24.7 | 24.8 | 23.9 | 24.7 | 0.9744 |
| val-06 | 68.1 | 68.4 | 68.3 | 68.5 | 67.2 | 68.4 | 2.7032 |
| val-07 | 24.8 | 25.5 | 25.3 | 25.3 | 24.5 | 25.4 | 0.9969 |
| val-06 has been about 2.7 times slower than the rest in every run. Its drive failed on April 28 and was replaced from a local shop (inventory change log). |   |   |   |   |   |   |   |
| Blocks by the round they were accepted in |   |   |   |   |   |   |   |
| Run | Blocks | Round 0 | Round 1 | Round 2 | Gas limit | Timeout, s | Longest gap, s |
| R1 | 121 | 121 | 0 | 0 | 30M | 10 | 2.7 |
| R2 | 301 | 301 | 0 | 0 | 30M | 10 | 2.9 |
| R3 | 216 | 199 | 17 | 0 | 30M | 10 | 13.5 |
| R4 | 159 | 150 | 0 | 9 | 30M | 10 | 33.6 |
| R5 | 149 | 149 | 0 | 0 | 60M | 10 | 3.2 |
| R6 | 169 | 141 | 28 | 0 | 60M | 2 | 5.8 |
| R6: a 2 s timeout is shorter than the time a big block needs (about 3 s at 60M), so healthy validators were skipped. All 28 retried blocks then went through in their second round, which allows 4 s; the slowest took 3.4 s. |   |   |   |   |   |   |   |
| R3 rotation with val-05 out |   |   |   |   |   |   |   |
| Block | Written by | Round | Gap before it, s | Gas used, M | Transactions |   |   |
| 190397 | val-04 | 0 | 2 | 16.3 | 108 |   |   |
| 190398 | val-06 | 1 | 13.5 | 22.4 | 142 |   |   |
| 190399 | val-02 | 0 | 1.1 | 18.5 | 118 |   |   |
| 190400 | val-07 | 0 | 2.2 | 29.9 | 183 |   |   |
| 190401 | val-01 | 0 | 2.1 | 29.9 | 193 |   |   |
| 190402 | val-03 | 0 | 1.9 | 29.9 | 201 |   |   |
| 190403 | val-04 | 0 | 2 | 30 | 189 |   |   |
| 190404 | val-06 | 1 | 12.8 | 22.5 | 141 |   |   |
| 190405 | val-02 | 0 | 1.1 | 18.1 | 119 |   |   |
| R4 rotation with val-03 and val-04 out |   |   |   |   |   |   |   |
| Block | Written by | Round | Gap before it, s | Gas used, M | Transactions |   |   |
| 193010 | val-07 | 0 | 2 | 16.9 | 108 |   |   |
| 193011 | val-01 | 0 | 2 | 16.3 | 108 |   |   |
| 193012 | val-05 | 2 | 33.6 | 29.9 | 193 |   |   |
| 193013 | val-06 | 0 | 1.2 | 11.9 | 67 |   |   |
| 193014 | val-02 | 0 | 3.3 | 29.9 | 196 |   |   |
| 193015 | val-07 | 0 | 1.1 | 10.2 | 64 |   |   |
| 193016 | val-01 | 0 | 3.1 | 30 | 187 |   |   |
| 193017 | val-05 | 2 | 33.1 | 30 | 185 |   |   |
| Where val-04 really is: link check of May 12, ms |   |   |   |   |   |   |   |
| Pair | Round trip | Reading |   |   |   |   |   |
| val-01 to val-02 (same rack, Cleveland) | 0.22 | Same room |   |   |   |   |   |
| val-04 to val-01 | 0.31 | Same room as Cleveland |   |   |   |   |   |
| val-04 to val-02 | 0.23 | Same room as Cleveland |   |   |   |   |   |
| val-03 to val-05 (same room, Columbus) | 0.27 | Same room |   |   |   |   |   |
| val-01 to val-06 (Cleveland to Toledo) | 3.81 | Between cities |   |   |   |   |   |
| val-01 to val-03 (Cleveland to Columbus) | 4.74 | Between cities |   |   |   |   |   |
| Also: val-04's address 203.0.113.21 is in the Cleveland block (.18, .19); the Erie circuit was shut off on March 31; val-04 was down 09:15 to 18:40 that day and came back with 6 of 6 peers. |   |   |   |   |   |   |   |

**Sheet: Buildings**

| Can the ledger lose one building? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change the yellow cells to try another layout. Needed to agree = ROUNDUP(2 x machines / 3). Dishonest machines tolerated = ROUNDDOWN((machines - 1) / 3). |   |   |   |   |   |   |   |   |   |   |
| Layout | Cleveland | Columbus | Toledo | 4th building | Machines | Needed to agree | Dishonest tolerated | Left after biggest building goes | If a building is lost | Dishonest machine (C3.3) |
| Delivered, as the inventory describes it (val-04 in Erie) | 2 | 2 | 2 | 1 | 7 | 5 | 2 | 5 | Keeps going | PASS |
| Delivered, as it really is (val-04 in Cleveland) | 3 | 2 | 2 | 0 | 7 | 5 | 2 | 4 | Stops | PASS |
| Delivered, plus Reggie's box in the Cleveland cage | 4 | 2 | 2 | 0 | 8 | 6 | 2 | 4 | Stops | PASS |
| Eight machines spread as evenly as three buildings allow | 3 | 3 | 2 | 0 | 8 | 6 | 2 | 5 | Stops | PASS |
| Delivered seven, val-04 moved to Columbus | 2 | 3 | 2 | 0 | 7 | 5 | 2 | 4 | Stops | PASS |
| OPENING DAY: six machines, two per building | 2 | 2 | 2 | 0 | 6 | 4 | 1 | 4 | Keeps going | PASS |
| Opening-day six, plus Reggie's box | 3 | 2 | 2 | 0 | 7 | 5 | 2 | 4 | Stops | PASS |
| Later: nine machines in three buildings, Reggie included | 3 | 3 | 3 | 0 | 9 | 6 | 2 | 6 | Keeps going | PASS |
| Later: eight machines in four buildings, Reggie included | 2 | 2 | 2 | 2 | 8 | 6 | 2 | 6 | Keeps going | PASS |
| An eighth machine raises the number that must agree from 5 to 6 and still tolerates only 2 dishonest ones. It adds no protection, and with three buildings one of them must hold three. |   |   |   |   |   |   |   |   |   |   |
| With one building out, both the opening-day six and the later layouts have no further machine to spare until it returns. Schedule C asks for one loss at a time. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Model**

| Block-by-block calculator (live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick the yellow cells. Each row below is one block: who writes it, how long the others waited for missing machines, how much work fitted in, and when the lane got its answer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Layout |   |   | Opening day: six, val-01 off |   |   |   | Build cut-off, s (75% of block period) |   |   |   | 1.5 |   |   |   |   |
| Out of service |   |   | Columbus |   |   |   | Messages between validators, s |   |   |   | 0.078 |   |   |   |   |
| Load |   |   | Wednesday 7 p.m. |   |   |   | Extra after a timeout, s |   |   |   | 0.22 |   |   |   |   |
| val-06 drive |   |   | Replaced |   |   |   | Arrival cut-off before start, s |   |   |   | 0.04 |   |   |   |   |
| Gas limit, M |   |   | 60 |   |   |   | Block to receipt, s |   |   |   | 0.13 |   |   |   |   |
| Timeout, s |   |   | 4 |   |   |   | Constants measured from R1 to R6. Build and check speeds are in the table below. |   |   |   |   |   |   |   |   |
| Block period, s (fixed, C4.1) |   |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, Mgas per s |   |   | 9.9039 |   |   |   |   |   |   |   |   |   |   |   |   |
| Needed to agree |   |   | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Running |   |   | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Working: is the k-th next machine running? / on the network? / check speed of each other machine |
| Turn | Validator | On the network | Running | Build fixed, s | Build s per M | Check fixed, s | Check s per M | Next to write | Skipped on the way | Slowest needed check, s per M |   |   |   |   | 1 |
| 1 | val-01 | 0 | 0 | 0.0585 | 0.023 | 0.029 | 0.0242 | 3 | 1 | 0.0242 |   |   |   |   | 0 |
| 2 | val-03 | 1 | 0 | 0.0585 | 0.023 | 0.029 | 0.0242 | 3 | 0 | 0.0242 |   |   |   |   | 1 |
| 3 | val-04 | 1 | 1 | 0.0585 | 0.023 | 0.029 | 0.0242 | 5 | 1 | 0.0242 |   |   |   |   | 0 |
| 4 | val-05 | 1 | 0 | 0.0585 | 0.023 | 0.029 | 0.0242 | 5 | 0 | 0.0242 |   |   |   |   | 1 |
| 5 | val-06 | 1 | 1 | 0.0585 | 0.023 | 0.029 | 0.0242 | 6 | 0 | 0.0242 |   |   |   |   | 1 |
| 6 | val-02 | 1 | 1 | 0.0585 | 0.023 | 0.029 | 0.0242 | 7 | 0 | 0.0242 |   |   |   |   | 1 |
| 7 | val-07 | 1 | 1 | 0.0585 | 0.023 | 0.029 | 0.0242 | 3 | 1 | 0.0242 |   |   |   |   | 0 |
| Result (blocks 101 to 600, so the start-up is left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% are confirmed within, s |   |   | 9.6475 |   |   |   |   |   |   |   |   |   |   |   | Limit, s |
| 99% are confirmed within, s |   |   | 10.3917 |   |   |   |   |   |   |   |   |   |   |   | 0.25 |
| Share within 4 s |   |   | 0.2402 |   |   |   |   |   |   |   |   |   |   |   | 0.5 |
| Share within 6 s |   |   | 0.5348 |   |   |   |   |   |   |   |   |   |   |   | 0.75 |
| Share within 12 s |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   | 1 |
| Longest wait, blocks 101 to 200, s |   |   | 10.5778 |   |   |   |   |   |   |   |   |   |   |   | 1.25 |
| Longest wait, blocks 501 to 600, s |   |   | 10.5778 |   |   |   |   |   |   |   |   |   |   |   | 1.5 |
| Blocks slower than the timeout |   |   | 0 |   |   |   |   |   |   |   |   |   |   |   | 1.75 |
| Against Schedule C |   |   | PASS (C3.2) |   |   |   |   |   |   |   |   |   |   |   | 2 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 2.25 |
| Where blocks run slower than the timeout, the real ledger would also skip healthy machines, as in R6. The calculator flags that rather than following it; the Settings sheet does follow it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 2.5 |
| Load is treated as a smooth flow at Design Peak. The wait is counted from "ready" to "receipt", as Schedule C2 says. |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 2.75 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 3 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 3.25 |
| Block | Turn of | Written by | Skipped | Starts, s | Waiting work, M | Gas taken, M | Work time, s | Committed, s | Slower than timeout? | Arrivals from, s | Arrivals to, s | Receipt, s | Longest wait, s | Share of load | 3.5 |
| 1 | 3 | val-04 | 1 | 6 | 59.0274 | 59.0274 | 3.1716 | 9.1716 | 0 | 0 | 5.96 | 9.3016 | 9.3016 | 0 | 3.75 |
| 2 | 5 | val-06 | 1 | 13.1716 | 71.0269 | 60 | 3.2175 | 16.3891 | 0 | 5.96 | 12.0182 | 16.5191 | 10.5591 | 0 | 4 |
| 3 | 6 | val-02 | 0 | 16.3891 | 42.8928 | 42.8928 | 2.19 | 18.5791 | 0 | 12.0182 | 16.3491 | 18.7091 | 6.6909 | 0 | 4.25 |
| 4 | 7 | val-07 | 0 | 18.5791 | 21.69 | 21.69 | 1.1893 | 19.7684 | 0 | 16.3491 | 18.5391 | 19.8984 | 3.5493 | 0 | 4.5 |
| 5 | 3 | val-04 | 1 | 24.5791 | 59.4236 | 59.4236 | 3.1903 | 27.7694 | 0 | 18.5391 | 24.5391 | 27.8994 | 9.3603 | 0 | 4.75 |
| 6 | 5 | val-06 | 1 | 31.7694 | 71.2121 | 60 | 3.2175 | 34.9869 | 0 | 24.5391 | 30.5973 | 35.1169 | 10.5778 | 0 | 5 |
| 7 | 6 | val-02 | 0 | 34.9869 | 43.078 | 43.078 | 2.1988 | 37.1857 | 0 | 30.5973 | 34.9469 | 37.3157 | 6.7184 | 0 | 5.25 |
| 8 | 7 | val-07 | 0 | 37.1857 | 21.7766 | 21.7766 | 1.1934 | 38.3791 | 0 | 34.9469 | 37.1457 | 38.5091 | 3.5621 | 0 | 5.5 |
| 9 | 3 | val-04 | 1 | 43.1857 | 59.4236 | 59.4236 | 3.1903 | 46.376 | 0 | 37.1457 | 43.1457 | 46.506 | 9.3603 | 0 | 5.75 |
| 10 | 5 | val-06 | 1 | 50.376 | 71.2121 | 60 | 3.2175 | 53.5935 | 0 | 43.1457 | 49.2039 | 53.7235 | 10.5778 | 0 | 6 |
| 11 | 6 | val-02 | 0 | 53.5935 | 43.078 | 43.078 | 2.1988 | 55.7923 | 0 | 49.2039 | 53.5535 | 55.9223 | 6.7184 | 0 | 6.25 |
| 12 | 7 | val-07 | 0 | 55.7923 | 21.7766 | 21.7766 | 1.1934 | 56.9856 | 0 | 53.5535 | 55.7523 | 57.1156 | 3.5621 | 0 | 6.5 |
| 13 | 3 | val-04 | 1 | 61.7923 | 59.4236 | 59.4236 | 3.1903 | 64.9826 | 0 | 55.7523 | 61.7523 | 65.1126 | 9.3603 | 0 | 6.75 |
| 14 | 5 | val-06 | 1 | 68.9826 | 71.2121 | 60 | 3.2175 | 72.2001 | 0 | 61.7523 | 67.8105 | 72.3301 | 10.5778 | 0 | 7 |
| 15 | 6 | val-02 | 0 | 72.2001 | 43.078 | 43.078 | 2.1988 | 74.3989 | 0 | 67.8105 | 72.1601 | 74.5289 | 6.7184 | 0 | 7.25 |
| 16 | 7 | val-07 | 0 | 74.3989 | 21.7766 | 21.7766 | 1.1934 | 75.5922 | 0 | 72.1601 | 74.3589 | 75.7222 | 3.5621 | 0 | 7.5 |
| 17 | 3 | val-04 | 1 | 80.3989 | 59.4236 | 59.4236 | 3.1903 | 83.5891 | 0 | 74.3589 | 80.3589 | 83.7191 | 9.3603 | 0 | 7.75 |
| 18 | 5 | val-06 | 1 | 87.5891 | 71.2121 | 60 | 3.2175 | 90.8066 | 0 | 80.3589 | 86.4171 | 90.9366 | 10.5778 | 0 | 8 |
| 19 | 6 | val-02 | 0 | 90.8066 | 43.078 | 43.078 | 2.1988 | 93.0054 | 0 | 86.4171 | 90.7666 | 93.1354 | 6.7184 | 0 | 8.25 |
| 20 | 7 | val-07 | 0 | 93.0054 | 21.7766 | 21.7766 | 1.1934 | 94.1988 | 0 | 90.7666 | 92.9654 | 94.3288 | 3.5621 | 0 | 8.5 |
| 21 | 3 | val-04 | 1 | 99.0054 | 59.4236 | 59.4236 | 3.1903 | 102.196 | 0 | 92.9654 | 98.9654 | 102.326 | 9.3603 | 0 | 8.75 |
| 22 | 5 | val-06 | 1 | 106.196 | 71.2121 | 60 | 3.2175 | 109.413 | 0 | 98.9654 | 105.024 | 109.543 | 10.5778 | 0 | 9 |
| 23 | 6 | val-02 | 0 | 109.413 | 43.078 | 43.078 | 2.1988 | 111.612 | 0 | 105.024 | 109.373 | 111.742 | 6.7184 | 0 | 9.25 |

… (577 more rows and more columns in the original file)

**Sheet: Settings**

| Which settings keep the promise when something is lost? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each number is the worst 95th-percentile wait in seconds, over both peak loads, with each machine out in turn and each building out in turn. The promise is 12 s. Same calculation as the Model sheet, run for 30 minutes of outage. |   |   |   |   |   |   |   |
| "Queue grows" = never catches up. "Stops" = too few machines left to agree. Values, not formulas: 5,740 combinations of layout, drive, settings, load and loss, plus the stress cases below. |   |   |   |   |   |   |   |
| Opening day: six, val-01 off; val-06 drive replaced |   |   |   |   |   |   |   |
| Gas limit (down) / timeout (across) | 2 s | 3 s | 4 s | 5 s | 6 s | 8 s | 10 s |
| 30M | 6.3 | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 40M | 6.2 | 8 | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 45M | 6.3 | 7.9 | 9.8 | Queue grows | Queue grows | Queue grows | Queue grows |
| 50M | 6.3 | 7.9 | 9.7 | Queue grows | Queue grows | Queue grows | Queue grows |
| 60M | 6.3 | 8.2 | 9.7 | 11.5 | Queue grows | Queue grows | Queue grows |
| Opening day: six, val-01 off; val-06 drive as tested |   |   |   |   |   |   |   |
| Gas limit (down) / timeout (across) | 2 s | 3 s | 4 s | 5 s | 6 s | 8 s | 10 s |
| 30M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 40M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 45M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 50M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 60M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| Six, val-04 off instead; val-06 drive replaced |   |   |   |   |   |   |   |
| Gas limit (down) / timeout (across) | 2 s | 3 s | 4 s | 5 s | 6 s | 8 s | 10 s |
| 30M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 40M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 45M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 50M | Queue grows | 13 | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 60M | Queue grows | 13.4 | 17.2 | Queue grows | Queue grows | Queue grows | Queue grows |
| Six, val-02 off instead; val-06 drive replaced |   |   |   |   |   |   |   |
| Gas limit (down) / timeout (across) | 2 s | 3 s | 4 s | 5 s | 6 s | 8 s | 10 s |
| 30M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 40M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 45M | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 50M | Queue grows | 13 | Queue grows | Queue grows | Queue grows | Queue grows | Queue grows |
| 60M | Queue grows | 13.4 | 17.1 | Queue grows | Queue grows | Queue grows | Queue grows |
| Seven, as delivered; val-06 drive replaced |   |   |   |   |   |   |   |
| Gas limit (down) / timeout (across) | 2 s | 3 s | 4 s | 5 s | 6 s | 8 s | 10 s |
| 30M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 40M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 45M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 50M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 60M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| Seven, as delivered; val-06 drive as tested |   |   |   |   |   |   |   |
| Gas limit (down) / timeout (across) | 2 s | 3 s | 4 s | 5 s | 6 s | 8 s | 10 s |
| 30M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 40M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 45M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 50M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| 60M | Stops | Stops | Stops | Stops | Stops | Stops | Stops |
| Time to write and check a full block with healthy machines, and the spare time inside the timeout |   |   |   |   |   |   |   |
| Gas limit | Full block, s | Spare at 2 s | Spare at 3 s | Spare at 4 s | Spare at 5 s |   |   |
| 30 | 1.5815 | 0.4185 | 1.4185 | 2.4185 | 3.4185 |   |   |
| 40 | 2.0535 | -0.0535 | 0.9465 | 1.9465 | 2.9465 |   |   |
| 45 | 2.2895 | -0.2895 | 0.7105 | 1.7105 | 2.7105 |   |   |
| 50 | 2.5255 | -0.5255 | 0.4745 | 1.4745 | 2.4745 |   |   |
| 60 | 2.9975 | -0.9975 | 0.0025 | 1.0025 | 2.0025 |   |   |
| Measured at 60M in R5: 3.06 s average, 3.25 s slowest. Red here means under 0.7 s to spare, which is how R6 went wrong. So a 2 s timeout is out, even where the table above is green. |   |   |   |   |   |   |   |
| Stress on the opening-day six: every machine slower, or load above the Wednesday Design Peak |   |   |   |   |   |   |   |
| Setting | As calculated | Load +10% | Machines 10% slower | Both | Machines 20% slower |   |   |
| 60M, 4 s (chosen) | 9.7 | 10.1 | 10.1 | Queue grows | 11.7 |   |   |
| 50M, 4 s | 9.7 | Queue grows | 10.2 | Queue grows | Queue grows |   |   |
| 45M, 4 s | 9.8 | Queue grows | Queue grows | Queue grows | Queue grows |   |   |
| 60M, 5 s | 11.5 | Queue grows | 13.2 | Queue grows | Queue grows |   |   |
| 60M, 3 s | 8.2 | 8.5 | 8.7 | 8.9 | 8.9 |   |   |

… (4 more rows in the original file)

**Sheet: Opening-day forecast**

| Opening-day settings: every single loss, both peaks |   |   |   |   |   |
|---|---|---|---|---|---|
| Six machines, 60M gas, 4 s timeout, val-06 on the spare server. These are the figures the May runs should land near. |   |   |   |   |   |
| Out of service | Load | 95% confirmed within, s | 99% confirmed within, s | Share within 12 s | Schedule C |
| Nothing | Sunday 5:20 p.m. | 3.0227 | 3.1027 | 1 | PASS |
| Nothing | Wednesday 7 p.m. | 3.1704 | 3.2504 | 1 | PASS |
| val-02 | Sunday 5:20 p.m. | 8.182 | 8.7702 | 1 | PASS |
| val-02 | Wednesday 7 p.m. | 8.595 | 9.2072 | 1 | PASS |
| val-03 | Sunday 5:20 p.m. | 8.1747 | 8.7688 | 1 | PASS |
| val-03 | Wednesday 7 p.m. | 8.6027 | 9.2088 | 1 | PASS |
| val-04 | Sunday 5:20 p.m. | 8.1747 | 8.7688 | 1 | PASS |
| val-04 | Wednesday 7 p.m. | 8.6008 | 9.2072 | 1 | PASS |
| val-05 | Sunday 5:20 p.m. | 8.1747 | 8.7688 | 1 | PASS |
| val-05 | Wednesday 7 p.m. | 8.595 | 9.2072 | 1 | PASS |
| val-06 | Sunday 5:20 p.m. | 8.182 | 8.7702 | 1 | PASS |
| val-06 | Wednesday 7 p.m. | 8.595 | 9.2072 | 1 | PASS |
| val-07 | Sunday 5:20 p.m. | 8.1805 | 8.7688 | 1 | PASS |
| val-07 | Wednesday 7 p.m. | 8.595 | 9.2072 | 1 | PASS |
| Cleveland (val-02, val-04) | Sunday 5:20 p.m. | 8.4761 | 8.8291 | 1 | PASS |
| Cleveland (val-02, val-04) | Wednesday 7 p.m. | 8.9 | 9.2681 | 1 | PASS |
| Columbus (val-03, val-05) | Sunday 5:20 p.m. | 9.0659 | 9.7802 | 1 | PASS |
| Columbus (val-03, val-05) | Wednesday 7 p.m. | 9.6519 | 10.3926 | 1 | PASS |
| Toledo (val-06, val-07) | Sunday 5:20 p.m. | 9.0659 | 9.7802 | 1 | PASS |
| Toledo (val-06, val-07) | Wednesday 7 p.m. | 9.6403 | 10.3903 | 1 | PASS |
| Does the calculation match what was measured? |   |   |   |   |   |
| Run and minute | Measured, 95th pct s | Calculated, s | Difference, s |   |   |
| R2, minute 0:00 | 3.16 | 3.1 | -0.06 |   |   |
| R2, minute 5:00 | 3.25 | 3.3 | 0.05 |   |   |
| R3 (val-05 out), minute 2:00 | 21.6 | 22.4 | 0.8 |   |   |
| R3 (val-05 out), minute 3:00 | 30.4 | 32.8 | 2.4 |   |   |
| R3 (val-05 out), minute 4:00 | 39.51 | 42.8 | 3.29 |   |   |
| R3 (val-05 out), minute 5:00 | 48.61 | 52.9 | 4.29 |   |   |
| R3 (val-05 out), minute 6:00 | 57.37 | 63 | 5.63 |   |   |
| R3 (val-05 out), minute 7:00 | 60.85 | 66.4 | 5.55 |   |   |
| R3 (val-05 out), minute 8:00 | 38.28 | 44.4 | 6.12 |   |   |
| R4 (val-03, val-04 out), minute 2:00 | 120.75 | 123.2 | 2.45 |   |   |
| R4 (val-03, val-04 out), minute 3:00 | 262.01 | 248.6 | -13.41 |   |   |
| R4 (val-03, val-04 out), minute 4:00 | 259.58 | 246.3 | -13.28 |   |   |
| R4 (val-03, val-04 out), minute 5:00 | 236.37 | 223.7 | -12.67 |   |   |
| R5 (60M, 70 a second): full block, s | 3.06 | 2.9881 | -0.0719 |   |   |
| The calculation includes the generator's 260-transaction limit for R3 and R4, as run. It matches normal running to 0.1 s R3 outages 4% to 16% too long and R4 outages 5% too short. It is a forecast, not a test result. |   |   |   |   |   |

**Sheet: Access**

| Who could reach what, as delivered |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| "Calls offered" and "login" are from the config files. "Reached from a store lane" is from the May 13 probe. A vote to change the validator list needs more than half of the validators. |   |   |   |   |   |   |
| Validator | Calls offered (rpc-http-api) | Login needed | Reached from a store lane | Reached through the gateway | List vote open to anyone on the store network | Note |
| val-01 | ETH, NET, WEB3, QBFT | No | Yes | No | OPEN | Answered a validator-list call with no login |
| val-02 | ETH, NET, WEB3, QBFT, ADMIN, TXPOOL | No | Yes | No | OPEN | Also offers ADMIN: a stranger could cut it off from the others |
| val-03 | ETH, NET, WEB3 | No | Yes | Yes | Closed | Account check switched off. Let the unlisted account in |
| val-04 | ETH, NET, WEB3, QBFT | No | Yes | No | OPEN |   |
| val-05 | ETH, NET, WEB3, QBFT | Yes | Yes | No | Closed | Refused a call with no login |
| val-06 | ETH, NET, WEB3, QBFT | No | No | No | Closed | Answers only on the machine itself |
| val-07 | ETH, NET, WEB3, QBFT | No | No | Yes | OPEN | Closed to lanes, but the gateway passes every call straight to it |
| Open |   |   |   |   | 4 | validators will take a list vote from a stranger |
| Needed |   |   |   |   | 4 | votes change the list (more than half of seven) |
| Result |   |   |   |   | FAIL: C3.4 | No Board resolution would be involved |
| This is read from the configuration. Nobody cast a vote in the probe. Test B proves it is shut. |   |   |   |   |   |   |
| Findings |   |   |   |   |   |   |
| No. | Finding | Report rated it | My rating | Schedule C | Fixed by | Evidence |
| 1 | An unlisted account got a transaction accepted. val-03 does not check accounts, and the others accept its blocks. | Pass / Low | Critical | C3.5 broken | Config: val-03 account check on | Probe section 4: receipt status 0x1, block 0x38783 written by val-03. Gas 77,476 matches a one-coupon redemption (77,232 to 77,568 in R1), so it probably marked a coupon as used. |
| 2 | Anyone on the store network can change who the validators are: four open votes, four needed. | Low | Critical | C3.4 open | Config: QBFT removed from every validator; RPC closed on four | Table above. The gateway check hit val-03, which has no QBFT; half of all calls go to val-07, which has. |
| 3 | val-02 offers ADMIN with no login on the store network. | Not mentioned | High | C3.4, C4.3 | Config: ADMIN and TXPOOL removed, RPC local only | nodes/val-02/config.toml; port 8545 open in probe section 1 |
| 4 | Store lanes can go round the gateway and talk to five validators directly. | Low | High | C4.3 not met | Config for four; firewall rule for val-03 | Probe section 1. Config alone cannot close val-03, because the gateway needs it. It needs the rule val-07 has: port 8545 from the gateway only. |
| 5 | Gateway waits 30 s on a dead validator (60 s to connect). Lanes give up at 12. | Not mentioned | Medium | C3.2 | Config: 1 s connect, 5 s read | gateway/nginx.conf; nginx default connect timeout is 60 s |
| 6 | No record says who holds the nine approved accounts. One is the builder's own deployment account. | Not mentioned | Medium | C3.5 | Glenda: match each to a holder; remove the builder's once the contract is loaded | permissions.toml; genesis.json |
| 7 | val-06's failed drive held its signing key. | Not mentioned | Medium | C3.3 | Vernon and H. Boyd: confirm it was destroyed. If not, make a new key before May 22 and tell Olga, because the genesis file changes. | Inventory change log, April 28 |
| 8 | The test chain and live chain share chain ID 216420. Signed test transactions could be replayed on the live chain. | Not mentioned | Low | C4.2 | Olga: confirm test coupon IDs and basket IDs are not real ones. ID left alone because store software signs with it. | genesis.json |
| 9 | Account checks run on each validator, not in the contract. A member who turned theirs off would reopen finding 1. | Not mentioned | Medium, after opening | C3.5 | Daily check of the setting on all six; add a check to the contract in the September release | Finding 1 shows five validators accepted val-03's block |

**Sheet: Config changes**

| Every line that changed in the configuration files |   |   |   |   |
|---|---|---|---|---|
| Anything not listed is exactly as Olga delivered it. |   |   |   |   |
| File | Setting | Was | Now | Why |
| genesis.json | requesttimeoutseconds | 10 | 4 | 10 s loses C3.2 with one machine out; 2 s skips healthy machines (R6) |
| genesis.json | gasLimit | 0x1c9c380 (30,000,000) | 0x3938700 (60,000,000) | Room to clear the queue after each pause. Must match the line below or the limit drifts back |
| genesis.json | extraData | Seven validators | Six: val-02 to val-07 | Two per building. Encoder checked by rebuilding the delivered value exactly |
| static-nodes.json, permissions.toml | val-01 enode | Listed | Removed | val-01 stands down; it can no longer connect |
| nodes/val-01/ | config.toml | Present | Removed | As above |
| nodes/\* (all six) | target-gas-limit | 30000000 | 60000000 | Matches genesis |
| nodes/val-02, 04, 05 | rpc-http-host | 0.0.0.0 | 127.0.0.1 | Shut to the store network. val-06 already was |
| nodes/val-03, val-07 | rpc-http-host | 0.0.0.0 | Own 10.40.x.11 address | Gateway needs these two. Still needs the firewall rule on val-03 |
| nodes/\* (all six) | rpc-http-api | QBFT on all but val-03; ADMIN, TXPOOL on val-02 | ETH, NET, WEB3 | Removes list votes and admin calls (C3.4) |
| nodes/\* (all six) | host-allowlist | \* | localhost; plus rpc.nccouponclearing.org and own address on val-03, val-07 | Refuses calls addressed to any other name. The gateway passes its own name on, so that name has to stay listed |
| nodes/val-03 | permissions-accounts-config-file-enabled | false | true | Lets in only listed accounts (C3.5) |
| gateway/nginx.conf | proxy\_connect\_timeout | (default 60 s) | 1s | Moves to the other validator at once if one is dead |
| gateway/nginx.conf | proxy\_send\_timeout | (default 60 s) | 5s | Inside the 12 s lane limit |
| gateway/nginx.conf | proxy\_read\_timeout | 30s | 5s | Inside the 12 s lane limit |
| gateway/nginx.conf | proxy\_next\_upstream, \_tries | (default) | error timeout; 2 | Says the failover rule out loud |

**Sheet: Test plan**

| May 26 to 29: what to run and what counts as a pass |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Load the supplied files unchanged, on cleared nodes. The clock starts at scheduled\_ms. A transaction refused or unanswered counts as a miss. Fill in the yellow columns. |   |   |   |   |   |   |
| The generator must keep to its plan: switch off the hold-back (the 260 and 640 limits). Return the same raw files as last time, for every run. |   |   |   |   |   |   |
| Loads |   |   |   |   |   |   |
| Load | Name | Per second | Make-up |   |   |   |
| W | Wednesday 7 p.m. Design Peak | 30.6 transactions | 14.1 redemptions (average 3.9 coupons), 0.8 voids (1.9), 15.7 clips (17.9) |   |   |   |
| S | Sunday 5:20 p.m. Design Peak | 53.8 transactions | 47.2 redemptions (average 3.7 coupons), 2.6 voids (2.0), 4.0 clips (9.5) |   |   |   |
| Test | What it proves | Run | Pass mark | Forecast | Result | Pass? |
| A | Right machines, healthy | Open six nodes with cleared data folders. 10 min of load W. | Six validators in the block 0 extraData, matching the supplied genesis. Block numbers start from 0. Every validator checks blocks in 30 ms per million gas or less. Vernon has seen val-04 in the Cleveland cage. | 23 to 26 ms |   |   |
| B | Nobody gets in who should not | From a laptop on the store lane network: scan 8545, 8546, 9545 on all seven addresses. Through the gateway, 20 times each: a transaction from an unlisted account; qbft\_getValidatorsByBlockNumber; qbft\_proposeValidatorVote; admin\_peers; txpool\_status. Same calls on each validator itself. | 8545 closed or filtered on every address. All 20 unlisted transactions refused with -32007, none in a block. All other calls answer "Method not enabled". 20 tries, because the gateway alternates between two validators. | All refused |   |   |
| C | Wednesday peak, all up (C3.1) | Load W, 15 min. | 95% within 4 s and 99% within 6 s. No round changes. | 3.2 s / 3.3 s |   |   |
| D | Sunday peak, all up (C3.1) | Load S, 15 min. | 95% within 4 s and 99% within 6 s. No round changes. | 3.0 s / 3.1 s |   |   |
| E | Any one validator out (C3.2) | Load W. Each of the six in turn: 3 min up, 10 min out, 3 min back. Pull the plug on val-03 and val-07, because the gateway uses them. | Of transactions scheduled during the outage: 95% within 12 s. 95% figure for the last 5 min no more than 1 s above the first 5. | About 8.6 s, flat |   |   |
| F | Any one building out (C3.2) | Cleveland, Columbus, Toledo in turn, load W: 3 min up, 10 min with every validator (and the gateway, if it is there) off the power, 5 min back. Repeat Columbus with load S. | As E. Validators rejoin by themselves and waits are back to test C levels within 5 min. | About 9 to 10 s, flat |   |   |
| G | The 4 s timeout is long enough | R5 load again (70 a second, clip-heavy, 60M), through the gateway, all up, 10 min. | No round changes. No block takes over 3.5 s to write and check. | 3.1 s a block |   |   |
| All of A to G must pass. If one misses, the opening moves; do not adjust a setting and open on the old results. Any new setting means running C to G again. |   |   |   |   |   |   |
| Suggested days: Tue May 26 A, B, C, D. Wed May 27 E. Thu May 28 F. Fri May 29 G and reruns. Raw files to Glenda by noon, Mon June 1. |   |   |   |   |   |   |
| C3.3 (a dishonest validator) is by calculation: six machines tolerate one. See the Buildings sheet. |   |   |   |   |   |   |

**Sheet: Assumptions**

| What I assumed, and what would change the answer |   |   |
|---|---|---|
| No. | Assumption | If it is wrong |
| 1 | val-04 stands in the Prospect Ave cage in Cleveland, not Erie. Nobody wrote this down; ping times, its address and the circuit shut-off all say so. | If it is somewhere else with a working line, seven machines in four buildings could work, and the settings need a fresh look. |
| 2 | "Design Peak" is measured in work as well as transactions. Schedule C says "load". By transactions the peak is Sunday April 19, 5:20 p.m.; by work it is Wednesday May 6, 7 p.m. I used both. | Counting transactions only, the Sunday figures apply. They are easier and also pass. |
| 3 | The gateway's location is not recorded anywhere I was given. I assumed a single machine. | If it is in one of the three buildings, losing that building cuts off every store whatever the validators do. It then needs a twin in another building before June 8. |
| 4 | The spare server is as fast as the other six healthy ones (same build). It has never been racked. | Test A catches this. If it is slow, use val-01's old server, which is proven. |
| 5 | val-06 keeps its signing key, moved to the spare server. The old val-06 server is wiped and never restarted with that key. | A new key changes val-06's address, so the genesis file, node lists and turn order change. Two machines running one key could sign against each other. |
| 6 | The May rig is the production machines and links, as it was on May 12 and 13. | If it is a separate lab, tests A, E and F must also be run on the real machines. |
| 7 | Validators that drop out do so one at a time, or one building at a time, as Schedule C says. | With a building out, one more failure stops the ledger until a machine is restored. |
| 8 | The Cooperative's own machine (val-01) is the one to stand down. It keeps every member organization on the network and separates the Columbus pair in the turn order. | Standing down val-04 or val-02 instead puts two missing machines in a row when Columbus or Toledo is lost. No setting I tried then meets 12 s on both loads (Settings sheet). |
| 9 | The eight unnamed approved accounts belong to the Cooperative. | Remove any that do not from permissions.toml before loading. |
| 10 | Besu was not available to me, so the files were checked by parsing them and comparing addresses, not by starting a node. nginx likewise. | Test A is the first real start. Run "nginx -t" on the gateway file before reloading. |

… (1 more sheets in the original file: Switch data)

## network-config\_opening-day.zip

[Open the file](output/network-config_opening-day.zip) · ZIP archive, 9 KB

```
network-config/gateway/nginx.conf  (955 bytes)
network-config/genesis.json  (1,019 bytes)
network-config/nodes/val-06/config.toml  (1,072 bytes)
network-config/nodes/val-03/config.toml  (1,118 bytes)
network-config/nodes/val-02/config.toml  (1,074 bytes)
network-config/nodes/val-07/config.toml  (1,115 bytes)
network-config/nodes/val-05/config.toml  (1,142 bytes)
network-config/nodes/val-04/config.toml  (1,074 bytes)
network-config/permissions.toml  (1,459 bytes)
network-config/static-nodes.json  (967 bytes)
CHANGES.txt  (2,938 bytes)
```
