# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-QA-012\_RouteHand\_Release\_Readiness\_Standard.docx

[Open the file](output/FS-QA-012_RouteHand_Release_Readiness_Standard.docx) · Word document, 46 KB

| **Number**    | FS-QA-012, version 1.0              | **Owner**     | Kathryn Ruiz, QA Manager              |
|---------------|-------------------------------------|---------------|---------------------------------------|
| **Effective** | December 1, 2026, once approved     | **Approval**  | Olga Dean and Lawrence Sandoval, both |
| **Replaces**  | Go/No-Go Checklist v1.3, March 2023 | **Used with** | RouteHand Go/No-Go Scorecard (Excel)  |

#### 1. In short

A RouteHand release goes on the trucks when fifteen checks are met. Each check is a yes/no or a number, and each has a name against it. Thirteen are settled at the go/no-go meeting. The last two are made before wave 1 starts. A blank counts as a miss. The standard covers every planned release from 7.10 on. Hotfixes have their own short lane (Section 7).

**Olga Dean makes the go/no-go call** once the signatures are in. If a check misses, the release waits. Going anyway takes a written waiver from both Olga and Lawrence Sandoval. Nobody can waive gallons, price and tax, or the leak check.

Run against our last 14 releases, these checks would have stopped all four that we had to chase with a fix. They would also have held three that turned out fine (Section 9).

#### 2. What has to be true

| **\#**           | **What has to be true**                                                                               | **How we know**                                                                                                                           | **Who signs**   | **Waiver?**   |
|------------------|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-----------------|---------------|
| **The software** |                                                                                                       |                                                                                                                                           |                 |               |
| 1                | **Same build.** What we tested, what we piloted and what goes on the trucks is one and the same.      | The three build numbers match. If the build changed, it passed the retest in Section 5.                                                   | Paul            | Yes           |
| 2                | **Critical path.** The jobs a driver cannot do without all work.                                      | 100% of critical-path cases run and 100% passed, with the five must-have cases in Section 3 among them.                                   | Kathryn         | Yes           |
| 3                | **Full test set.** Nothing was skipped.                                                               | 100% of cases run. Each failure has a written reason: a logged defect that check 7 allows, or an out-of-date test.                        | Kathryn         | Yes           |
| 4                | **Gallons.** Net gallons on the ticket equal net gallons on the truck's meter register, to the tenth. | 0 differences, in test and in the pilot.                                                                                                  | Kathryn, Lisa\* | **No**        |
| 5                | **Price and tax** are right on every ticket.                                                          | 100% of price and tax cases passed. 0 open defects that put a wrong price or tax on a ticket.                                             | Kathryn, Lisa\* | **No**        |
| 6                | **Leak check.** An out-of-gas ticket cannot close without one.                                        | 100% of leak-check cases passed. 0 tickets closed without one, in test or pilot.                                                          | Kathryn, Lisa\* | **No**        |
| 7                | **Known defects** are ones we can live with.                                                          | 0 open S1. Every open S2 has a workaround on the known-issues sheet. Open S3s and S4s do not count against a release.                     | Kathryn         | Yes           |
| 8                | **The way back works.** We have gone back to the old version from this build.                         | Done on real tablets, sent remotely, with unsent tickets on board and none lost. Yes/no.                                                  | Paul            | Yes           |
| **The pilot**    |                                                                                                       |                                                                                                                                           |                 |               |
| 9                | **Enough branches and days.**                                                                         | At least 3 branches, at least 1 of them a dead-zone branch, at least 5 delivery days at each.                                             | Maxine          | Yes           |
| 10               | **Every ticket matches Hearth** in the nightly reconciliation, or somebody has checked why not.       | 0 unexplained tickets.                                                                                                                    | Madison         | Yes           |
| 11               | **Tablets sync.**                                                                                     | Failed syncs 1.5% or less over the whole pilot, and 3.0% or less at every branch.                                                         | Maxine          | Yes           |
| 12               | **The app stays up.**                                                                                 | 0.7% of app sessions or fewer end in a crash (7 in 1,000).                                                                                | Maxine          | Yes           |
| **The rollout**  |                                                                                                       |                                                                                                                                           |                 |               |
| 13               | **The dates are safe.**                                                                               | No wave starts on a Friday or the day before an office holiday. Wave 1 is not in the last three working days of a month or the first two. | Olga            | Yes           |
| 14               | **The service desk is ready.**                                                                        | Gerald has the known-issues sheet two full working days before wave 1. For a Tuesday start, that is close of business Friday.             | Gerald          | Yes           |
| 15               | **Still the same build** on the morning of wave 1.                                                    | The build being loaded is the build that got the go. Yes/no.                                                                              | Paul            | New go needed |

\* Lisa signs checks 4 to 6 when a release touches metering, price or tax, or the leak check. Kathryn signs them every time.

##### Words used here

| **Build**                  | One exact, numbered copy of the software. Change one line and it is a new build.                                                                                                                                     |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Critical path**          | The short list of test cases for what a driver must be able to do: load a route, turn a meter reading into a ticket, get price and tax right, do the leak check, print, and sync to Hearth. There were 76 for 7.9.1. |
| **Full test set**          | Every test case we have, critical path included. There were 252 for 7.9.                                                                                                                                             |
| **Code freeze**            | The date after which nothing new goes into the release.                                                                                                                                                              |
| **Pilot**                  | A few branches use the new version on real deliveries before everyone gets it.                                                                                                                                       |
| **Wave**                   | A group of branches that gets the release on the same day. We roll out in three.                                                                                                                                     |
| **Nightly reconciliation** | Billing's nightly check that every RouteHand ticket is in Hearth once, with the same gallons and amount.                                                                                                             |
| **Known-issues sheet**     | What is still wrong in the release and what to tell drivers about it.                                                                                                                                                |
| **Dead-zone branch**       | A branch marked "Dead zones" in our branch list, such as Walden, Saratoga or Lusk.                                                                                                                                   |
| **Workaround**             | Another way to finish the job correctly, simple enough for the desk to explain by phone.                                                                                                                             |

#### 3. How we measure it

##### The five must-have cases

Each one is here because of something that went wrong, or nearly did. When a fault gets past us, its case joins this list.

| **Case**                                                                                              | **Why**                                                                                                                  |
|-------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Tablet offline for nine hours with tickets on it, then reconnected. Every ticket reaches Hearth once. | 7.9 billed customers twice. Our longest offline test was 20 minutes. Walden trucks can be without signal from 7 until 4. |
| Meter reading to ticket with product below 20 °F.                                                     | 7.3 printed net gallons 0.1 to 0.6 off in the cold.                                                                      |
| Split-tank ticket for a tax-exempt account.                                                           | 7.6 charged exempt farms sales tax.                                                                                      |
| Driver backs out of the leak-check form on an out-of-gas ticket.                                      | Testing caught this in 7.3 before it shipped.                                                                            |
| A ticket printed on every printer model on the trucks.                                                | 7.0.1 printed blank tickets on older belt printers.                                                                      |

##### The pilot

- Maxine names the pilot branches and a spare dead-zone branch before code freeze. If the dead-zone branch drops out, the spare takes its place. For 7.9, Rapid City replaced Saratoga and nobody piloted without signal.

- Plan for five to seven delivery days. Seven is a courtesy to the branches, not a check.

- Each pilot truck compares at least one ticket a day with its meter register. Any difference at all is a miss on check 4.

- A ticket that does not match Hearth is explained only when somebody has found the cause and checked the tablet log. "Driver error" with no log is unexplained.

##### How bad is a defect?

Rate the worst it could do, not how often it happens. "Seen once" and "could not repeat" never lower a rating. An S1 we cannot repeat stays open until we know the cause. QA sets the rating and Olga settles disagreements.

| **Level** | **Meaning**                                                                                                             | **Example from our history**                                           |
|-----------|-------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| **S1**    | A ticket is lost, doubled or wrong in gallons, price or tax. Or a leak check can be skipped. Or drivers cannot deliver. | Tickets sent twice after a long offline spell (7.9)                    |
| **S2**    | A job cannot be done the normal way, but tickets stay right.                                                            | Handing over stops fails if the receiving truck has no route yet (7.5) |
| **S3**    | A nuisance. The job gets done the normal way and the ticket is right.                                                   | First print of a cold day takes 20 seconds (7.8)                       |
| **S4**    | Looks only.                                                                                                             | Logo prints off center (6.9)                                           |

#### 4. Who signs, and when

| **When**                                       | **What**                                                                                          | **Who**                     |
|------------------------------------------------|---------------------------------------------------------------------------------------------------|-----------------------------|
| Before code freeze                             | Pilot branches and the spare are named.                                                           | Maxine                      |
| Before the pilot                               | Testing is finished. The build that passed is the build that pilots.                              | Kathryn, Paul               |
| During the pilot                               | Nightly reconciliation, meter comparisons, and the practice run of going back to the old version. | Madison, Maxine, Paul       |
| 9:00 on go/no-go morning                       | The pilot report is in and the scorecard is filled in.                                            | Madison, then all           |
| Go/no-go meeting                               | Signers initial checks 1 to 13. Olga says go or no-go for one build number.                       | Olga                        |
| Two full working days before wave 1            | The known-issues sheet is with the service desk (check 14).                                       | Kathryn sends, Gerald signs |
| Morning of wave 1, before any tablet is loaded | The build number is checked again (check 15). If it has changed, nothing is loaded.               | Paul                        |

A signer who will be away names a stand-in, in writing, before the meeting. Nobody stands in for Olga or Lawrence on a waiver.

#### 5. When the build changes

Any change after testing, even one line, means a retest of the new build:

1.  The whole critical path, with the five must-have cases. All passed.

2.  Every case for the part that changed. All passed.

3.  Going back to the old version, tried again.

4.  At least half a delivery day on real trucks at a pilot branch, with every ticket matched to Hearth and compared with the meter. A change to wording, color or layout alone can skip this step.

Pilot days already done still count, and the full test set does not have to be run again. Anything that touches metering, price or tax, or the leak check needs Lisa's signature again. **A change after the go/no-go cancels the go.** Olga decides again once the retest is signed.

#### 6. When something misses

| **If**                                                | **Then**                                                                                                                                                                                                    | **Who decides**                   |
|-------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| A check misses at the meeting                         | No-go. Fix it, redo the check, meet again. If the fix changes the build, Section 5 applies. New dates must pass checks 13 and 14.                                                                           | Olga                              |
| Check 14 misses                                       | Wave 1 moves, or a waiver is signed.                                                                                                                                                                        | Olga, or Olga and Lawrence        |
| Check 15 misses                                       | Nothing is loaded. Section 5, then a new go.                                                                                                                                                                | Olga                              |
| We want to go anyway                                  | A written waiver signed by **both** Olga and Lawrence. It names the check, the reason and the date it runs out, and covers that one release. If the check is still not met on that date, they decide again. | Olga and Lawrence together        |
| The miss is check 4, 5 or 6                           | No waiver. The release waits. This also holds for any ticket in check 10 that is wrong in gallons, price or tax.                                                                                            | Nobody can waive                  |
| **The rollout has started**                           |                                                                                                                                                                                                             |                                   |
| More than 25 RouteHand calls in one day               | The next wave is held until somebody has found out why.                                                                                                                                                     | Gerald holds, Olga releases       |
| A ticket in the nightly reconciliation is unexplained | The next wave is held until the cause is checked.                                                                                                                                                           | Madison holds, Olga releases      |
| An S1 shows up on the trucks                          | All further waves stop. Olga decides the same day whether to go back to the old version.                                                                                                                    | Olga decides, Paul carries it out |

#### 7. The short lane for hotfixes

For when trucks already have an S1, or an S2 with no workaround. Olga opens the lane. The build holds the fix and nothing else.

**It still needs:**

- The full Section 5 retest, including the half day on trucks, at a branch where the problem shows up. If the fix touches sync or offline work, that means a full shift at a dead-zone branch.

- Signatures from Kathryn (test results), Paul (build and the way back) and Madison (pilot tickets match). Lisa signs too if it touches metering, price or tax, or the leak check.

- A note to Gerald on what is changing, before the first tablet is loaded.

- Olga's go, in writing, for one build number. Email is fine.

**It skips** the five-day, three-branch pilot, the full test set, the meeting, the two-day notice and the date limits in check 13. The full test set catches up at the next planned release. The waiver rules and the holds in Section 6 still apply.

Unless it needs the full dead-zone shift, a hotfix can be on the trucks the next day. Here is what our five hotfixes had:

| **Hotfix** | **Change made to release** | **Tested before release**                                                         | **Result**                     |
|------------|----------------------------|-----------------------------------------------------------------------------------|--------------------------------|
| 7.0.1      | 16 hours                   | 20-minute smoke test, no trucks                                                   | Blank tickets on belt printers |
| 7.0.2      | 19 hours                   | Smoke test, all printers, one afternoon at Cheyenne                               | Good                           |
| 7.3.1      | 19 hours                   | Metering and critical path, one morning at Cheyenne                               | Good                           |
| 7.6.1      | 21 hours                   | Price, tax and critical path, one afternoon at Sidney                             | Good                           |
| 7.9.1      | 6 days                     | Sync, critical path, nine-hour offline test, three days at two dead-zone branches | Good                           |

On testing and truck time, 7.3.1, 7.6.1 and 7.9.1 would have met this lane. 7.0.1 and 7.0.2 would not.

#### 8. Where the numbers come from

| **Check** | **Limit**                       | **What our last 14 releases show**                                                                                                                     |
|-----------|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3         | No pass-rate limit              | 7.7 had the lowest pass rate (238 of 246) and the fewest calls. 7.9 passed 251 of 252. What matters is why a case failed.                              |
| 7         | S2 allowed with a workaround    | 7.1 and 7.5 each shipped with one open S2 and a workaround, and were fine. Open S3s and S4s ran from 3 to 24 and had no bearing on how a release went. |
| 9         | 5 days, 3 branches, 1 dead-zone | It takes a week for the keep-full routes to come round. 7.6 had two days at two branches. 7.9 had no dead-zone branch.                                 |
| 10        | 0 unexplained                   | Twelve pilots had a ticket that did not match. In ten, every one was explained. The two that left some unexplained were 7.0 and 7.9.                   |
| 11        | 1.5% overall, 3.0% any branch   | Thirteen pilots ran 0.39% to 0.82%. 7.0 ran 2.31%. The worst branch in the other thirteen was 1.53%. In 7.0, Walden was 8.68%.                         |
| 12        | 0.7%                            | Thirteen pilots ran 0.16% to 0.44%. 7.0 ran 0.98%.                                                                                                     |
| 13        | Clear of month-end              | Billing is closing. 7.6 started on the third-to-last working day of April. A release tied to the first of a month has to start earlier.                |
| Rollout   | 25 calls a day                  | The desk's own figure. A normal day is 8 to 12 and it can take about 25. We have no daily counts by release to test it against.                        |

The sync and crash limits rest on one bad release, so they are the ones most likely to need adjusting.

#### 9. Would it have caught the last four?

Yes, all four would have been stopped. The limits were set with these releases in view, so the real test is the next few.

| **Release** | **What went wrong**                                   | **What stops it now**                                                                                                                                                                    |
|-------------|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **7.0**     | Tickets stuck on tablets. Billing corrected 61.       | Checks 2, 7, 10, 11 and 12. Two critical-path cases had failed and three Walden tickets were unexplained.                                                                                |
| **7.3**     | Wrong net gallons in the cold. Billing corrected 212. | Check 15 only. It would have passed the meeting. The gallons calculation was changed the next day and never retested. The cold-product case is there so that the retest finds the fault. |
| **7.6**     | Sales tax on exempt farms. Billing corrected 88.      | Checks 2, 3, 9, 13 and 14. 32 cases were skipped, six of them critical path. We cannot tell whether a skipped case would have found the fault.                                           |
| **7.9**     | Customers billed twice. Billing corrected 143.        | Checks 7, 8, 9 and 10. No dead-zone branch, no practice run of going back, and two early sightings waved through.                                                                        |

**Held for nothing: 6.6, 6.8 and 6.9.** For 6.6 and 6.8 nobody had tried going back to the old version, and a storm cut the 6.8 pilot to four days. For 6.9 a wording change to the ticket footer was not retested. We estimate a day or less to clear each one. The scorecard workbook shows all 14, check by check.

One question is open. For three more releases that went fine (7.1, 7.2 and 7.7), the defect log shows a fix made during the pilot, but the build server shows no new build number. If those were new builds, they would have been held too, which makes six.

#### 10. Records, review and approval

Kathryn keeps the completed scorecard, any waiver and the evidence behind each check for three years. Hotfix records are kept the same way. Olga and Lawrence approve any change to this standard. Kathryn reviews the limits after 7.13, then once a year, and after any release that needs an unplanned fix.

| **Approved by**                  | **Signature** | **Date** |
|----------------------------------|---------------|----------|
| Olga Dean, Field Systems         |               |          |
| Lawrence Sandoval, VP Operations |               |          |

## RouteHand\_GoNoGo\_Scorecard.xlsx

[Open the file](output/RouteHand_GoNoGo_Scorecard.xlsx) · Excel workbook, 35 KB

**Sheet: Scorecard**

| RouteHand Go/No-Go Scorecard |   |   |   |   |   |   | Form for FS-QA-012 |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fill in the blue cells. The sheet works out the rest. A blank is not a yes. Section numbers refer to FS-QA-012. |   |   |   |   |   |   |   |   |   |
| Release | Main changes | Build to ship | Go/no-go | Wave 1 | Wave 2 | Wave 3 |   | Touches metering, price or tax, or the leak check? |   |
| 7.10 | Cylinder exchange ticket, tank-monitor fill suggestion, login timeout |   | 2026-12-03 | 2026-12-08 | 2026-12-10 | 2026-12-15 |   | Yes |   |
| NOT READY: 12 of 13 checks still blank |   |   |   |   |   |   |   |   |   |
| Pilot results by branch (feeds checks 9 to 12) |   |   |   |   |   |   |   |   |   |
| Branch |   | Coverage | Delivery days | Sync attempts | Failed syncs | App sessions | Ended in crash | Tickets not matching Hearth | Of those, cause found and checked against the tablet log |
| Cheyenne |   | Good |   |   |   |   |   |   |   |
| Walden |   | Dead zones |   |   |   |   |   |   |   |
| Sidney |   | Good |   |   |   |   |   |   |   |
| # | What must be true | Result |   |   |   | Met? | Can it be waived? | Who signs | Comment or where the evidence is |
| 1 | The build tested, piloted and shipping is the same one. If not, the retest in Section 5 is done. | Build tested | Build piloted | Build to ship | If different: retest passed? |   | Yes | Paul |   |
| 2 | Every critical-path case was run and passed, with the five must-have cases among them. | Cases planned | Run | Passed | Five must-haves in? |   | Yes | Kathryn |   |
| 3 | Every case in the full test set was run. Every failure has a written reason. | Cases planned | Run | Failed | Failures with a reason |   | Yes | Kathryn |   |
| 4 | Net gallons on the ticket equal the truck's meter register, to the tenth, every time. | Tickets compared | Different | Product below 20 °F tested? |   |   | NO | Kathryn and Lisa |   |
| 5 | Every price and tax case passes. No open defect puts a wrong price or tax on a ticket. | Cases planned | Passed | Open price or tax defects |   |   | NO | Kathryn and Lisa |   |
| 6 | An out-of-gas ticket cannot be closed without a completed leak check. | Cases planned | Passed | Closed without one, test and pilot |   |   | NO | Kathryn and Lisa |   |
| 7 | No S1 defect is open. Every open S2 has a workaround on the known-issues sheet. | S1 open | S2 open | S2 with a workaround |   |   | Yes | Kathryn |   |
| 8 | Going back to the old version was tried on real tablets with this build. | Build tried | Sent remotely? | Unsent tickets all kept? |   |   | Yes | Paul |   |
| 9 | The pilot ran at 3 branches or more, one of them dead-zone, for 5 delivery days or more at each. | Branches | Dead-zone | Fewest days |   |   | Yes | Maxine |   |
|   |   | 3 | 1 |   |   |   |   |   |   |
| 10 | Every pilot ticket matches Hearth, or has a cause somebody checked. Unexplained: zero. | Not matching | Explained | Unexplained |   |   | Yes | Madison |   |
| 11 | Failed syncs: 1.5% or less over the whole pilot, and 3.0% or less at every branch. | Whole pilot | Worst branch |   |   |   | Yes | Maxine |   |
| 12 | App sessions that end in a crash: 0.7% or less over the whole pilot. | Whole pilot |   |   |   |   | Yes | Maxine |   |
| 13 | No wave starts on a Friday or the day before a holiday. Wave 1 stays clear of month-end close. | Wave 1 is working day no. | Working days left, with wave 1 | Waves on a bad day |   | YES | Yes | Olga |   |
|   |   | 6 | 17 | 0 |   |   |   |   |   |
| Sign-off: initials and date. Checks 14 and 15 are signed before wave 1. |   |   |   |   |   |   |   |   |   |
| Kathryn Ruiz, test results |   | Checks 2 to 7 |   |   | Maxine Pierce, pilot |   |   | Checks 9, 11, 12 |   |
| Paul Sanchez, build and rollback |   | Checks 1, 8, 15 |   |   | Madison Young, reconciliation |   |   | Check 10 |   |
| Lisa Lindqvist, compliance: signature needed |   | Checks 4, 5, 6 |   |   | Gerald Phillips, service desk |   |   | Check 14 |   |
| Waiver, if used: checks waived and why |   | Runs out on |   | Olga Dean, signature and date |   |   |   | Lawrence Sandoval, signature and date |   |
| Olga Dean's decision |   |   |   | Signature, date and time |   |   |   |   |   |
| Before wave 1 starts |   | Not checked yet |   |   |   |   |   |   |   |
| 14 | The service desk had the known-issues sheet two full working days before wave 1. | Sheet received | Due by close on |   |   |   | Yes | Gerald |   |
|   |   |   | 2026-12-04 |   |   |   |   |   |   |
| 15 | The build being loaded is still the build that got the go. | Build being loaded | Build that got the go |   |   |   | Needs a new go | Paul |   |
| During the rollout (Section 6): hold the next wave if the desk takes more than 25 RouteHand calls in a day, or if any ticket in the nightly reconciliation is unexplained. Keep this record and its evidence for three years. |   |   |   |   |   |   |   |   |   |

**Sheet: Last 14 releases**

| The last 14 releases, run through FS-QA-012 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 4 releases that needed an unplanned fix would have been stopped. 3 of the 10 that went fine would have been held for nothing. The other 7 would have gone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| yes = met.  NO = missed.  n/r = our records do not say. An n/r is not counted as a miss here; from December 1 a blank is. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Main changes | At the go/no-go meeting |   |   |   |   |   |   |   |   |   |   |   |   | Before wave 1 |
|   |   | 1. Same build | 2. Critical path passed | 3. Full set run | 4. Gallons match meter | 5. Price and tax right | 6. Leak check enforced | 7. No open S1, S2s covered | 8. Rollback tried | 9. Pilot: branches and days | 10. Pilot tickets explained | 11. Failed syncs | 12. Crashes | 13. Dates | 14. Known-issues sheet |
| 6.6 | Winter delivery notes, driver clock-in | yes | yes | yes | n/r | n/r | n/r | yes | NO | yes | yes | yes | yes | yes | n/r |
| 6.7 | Prepay balance on ticket | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 6.8 | Route re-sort, downloaded maps | yes | yes | yes | n/r | n/r | n/r | yes | NO | NO | yes | yes | yes | yes | yes |
| 6.9 | New printed ticket layout | NO | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.0 | New sync engine, Android 13 | yes | NO | yes | n/r | n/r | n/r | NO | yes | yes | NO | NO | NO | yes | yes |
| 7.1 | Tank inspection photos | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.2 | Budget-plan price on ticket | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.3 | Cold-weather net gallons display, leak-check form | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.4 | Driver message inbox | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.5 | Route handover between trucks | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.6 | Tax table update, split-tank tickets | yes | NO | NO | n/r | n/r | n/r | yes | yes | NO | yes | yes | yes | NO | NO |
| 7.7 | Summer fill program, new map style | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.8 | New truck printer | yes | yes | yes | n/r | n/r | n/r | yes | yes | yes | yes | yes | yes | yes | yes |
| 7.9 | Offline storage rework, faster route sheet | yes | yes | yes | n/r | n/r | n/r | NO | NO | NO | NO | yes | yes | yes | yes |
| How to read this |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The limits were set from these same 14 releases, so stopping all four is partly by design. The fair test is the next few releases. The standard has us review the limits after 7.13. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checks 4 to 6 were not recorded separately before now. The critical-path totals in check 2 include those cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checks 2 and 3 are scored on cases run and passed. The old test set had no full-shift offline case, and reasons for failures were kept only for 7.7. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check 1 uses the build server's numbers. In 6.6, 7.0, 7.1, 7.2, 7.6, 7.7 and 7.9 the defect export shows a fix made during the pilot and marked as shipped in the same release, with no change of build number. If those builds did change without a retest, 7.1, 7.2 and 7.7 would also have been held for … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: History data**

| History data behind the Last 14 releases tab |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the release history workbook, the November 11 defect export and the branch list. Columns X to AD are worked out from the pilot table below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Go/no-go | Wave 1 | Build tested | Build piloted | Build at the meeting | Build loaded | Retested after a change? | Full set planned | Full set run | Full set passed | Critical path planned | Critical path run | Critical path passed | S1 open at meeting | S2 open at meeting |
| 6.6 | 2025-01-16 | 2025-01-21 | b212 | b212 | b212 | b212 | - | 188 | 188 | 186 | 54 | 54 | 54 | 0 | 0 |
| 6.7 | 2025-03-06 | 2025-03-11 | b231 | b231 | b231 | b231 | - | 194 | 194 | 192 | 56 | 56 | 56 | 0 | 0 |
| 6.8 | 2025-04-10 | 2025-04-15 | b249 | b249 | b249 | b249 | - | 197 | 197 | 195 | 56 | 56 | 56 | 0 | 0 |
| 6.9 | 2025-05-15 | 2025-05-20 | b266 | b266 | b267 | b267 | No | 201 | 201 | 200 | 58 | 58 | 58 | 0 | 0 |
| 7.0 | 2025-07-10 | 2025-07-15 | b318 | b318 | b318 | b318 | - | 226 | 226 | 222 | 64 | 64 | 62 | 0 | 3 |
| 7.1 | 2025-08-14 | 2025-08-19 | b340 | b340 | b340 | b340 | - | 229 | 229 | 227 | 64 | 64 | 64 | 0 | 1 |
| 7.2 | 2025-10-02 | 2025-10-07 | b361 | b361 | b361 | b361 | - | 233 | 233 | 232 | 66 | 66 | 66 | 0 | 0 |
| 7.3 | 2025-11-13 | 2025-11-18 | b388 | b388 | b388 | b391 | No | 238 | 238 | 237 | 68 | 68 | 68 | 0 | 0 |
| 7.4 | 2026-01-15 | 2026-01-20 | b409 | b409 | b409 | b409 | - | 240 | 240 | 239 | 68 | 68 | 68 | 0 | 0 |
| 7.5 | 2026-03-05 | 2026-03-10 | b430 | b430 | b430 | b430 | - | 242 | 242 | 240 | 70 | 70 | 70 | 0 | 1 |
| 7.6 | 2026-04-23 | 2026-04-28 | b452 | b452 | b452 | b452 | - | 246 | 214 | 213 | 72 | 66 | 66 | 0 | 0 |
| 7.7 | 2026-06-11 | 2026-06-16 | b471 | b471 | b471 | b471 | - | 246 | 246 | 238 | 72 | 72 | 72 | 0 | 0 |
| 7.8 | 2026-08-06 | 2026-08-11 | b489 | b489 | b489 | b489 | - | 250 | 250 | 248 | 72 | 72 | 72 | 0 | 0 |
| 7.9 | 2026-09-17 | 2026-09-22 | b513 | b513 | b513 | b513 | - | 252 | 252 | 251 | 74 | 74 | 74 | 1 | 0 |
| S1 and S2 counts are defects created on or before the meeting and not resolved by then. RH-2953 (7.9, the doubled ticket seen once in test) is counted as S1 under the new definitions; it was logged S3. No other open defect needed re-rating. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Workarounds: 7.1 (medium photo size) and 7.5 (dispatch builds an empty route first) are in the release notes column. None is recorded for the three S2s open at 7.0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Build at the meeting: b267 for 6.9, because its two footer fixes were closed May 14, the day before the meeting. b388 for 7.3, because b391 was merged the day after the meeting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pilot totals by branch, added up from the daily telemetry |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Branch | Coverage | Delivery days | Sync attempts | Failed syncs | App sessions | Crashes | Tickets | Not matching Hearth | Explained | Failed sync rate |   |   |   |   |
| 6.6 | Cheyenne | Good | 6 | 2275 | 11 | 738 | 1 | 1280 | 0 | 0 | 0.0048 |   |   |   |   |
| 6.6 | Lusk | Dead zones | 6 | 622 | 7 | 197 | 1 | 383 | 2 | 2 | 0.0113 |   |   |   |   |
| 6.6 | Torrington | Good | 6 | 910 | 6 | 275 | 1 | 523 | 0 | 0 | 0.0066 |   |   |   |   |
| 6.7 | Cheyenne | Good | 6 | 2323 | 14 | 653 | 2 | 1363 | 1 | 1 | 0.006 |   |   |   |   |
| 6.7 | Saratoga | Dead zones | 6 | 843 | 3 | 251 | 0 | 499 | 0 | 0 | 0.0036 |   |   |   |   |
| 6.7 | Sidney | Good | 6 | 1039 | 3 | 295 | 0 | 605 | 0 | 0 | 0.0029 |   |   |   |   |
| 6.8 | Laramie | Good | 4 | 869 | 7 | 260 | 0 | 355 | 0 | 0 | 0.0081 |   |   |   |   |
| 6.8 | Walden | Dead zones | 4 | 420 | 3 | 124 | 1 | 180 | 0 | 0 | 0.0071 |   |   |   |   |
| 6.8 | Scottsbluff | Good | 4 | 902 | 6 | 257 | 1 | 385 | 0 | 0 | 0.0067 |   |   |   |   |
| 6.9 | Cheyenne | Good | 5 | 1861 | 6 | 587 | 0 | 545 | 0 | 0 | 0.0032 |   |   |   |   |
| 6.9 | Lusk | Dead zones | 5 | 562 | 4 | 162 | 0 | 165 | 0 | 0 | 0.0071 |   |   |   |   |
| 6.9 | Greeley | Good | 5 | 1674 | 8 | 515 | 2 | 500 | 1 | 1 | 0.0048 |   |   |   |   |
| 7.0 | Cheyenne | Good | 6 | 2353 | 34 | 668 | 6 | 692 | 1 | 1 | 0.0144 |   |   |   |   |
| 7.0 | Walden | Dead zones | 6 | 657 | 57 | 182 | 4 | 209 | 5 | 2 | 0.0868 |   |   |   |   |
| 7.0 | Rapid City | Good | 6 | 1845 | 21 | 575 | 4 | 526 | 0 | 0 | 0.0114 |   |   |   |   |
| 7.1 | Laramie | Good | 6 | 1292 | 10 | 396 | 1 | 385 | 1 | 1 | 0.0077 |   |   |   |   |
| 7.1 | Saratoga | Dead zones | 6 | 832 | 8 | 245 | 2 | 246 | 1 | 1 | 0.0096 |   |   |   |   |
| 7.1 | Greeley | Good | 6 | 2029 | 16 | 591 | 1 | 599 | 0 | 0 | 0.0079 |   |   |   |   |
| 7.2 | Cheyenne | Good | 7 | 2725 | 12 | 795 | 3 | 1562 | 1 | 1 | 0.0044 |   |   |   |   |
| 7.2 | Lusk | Dead zones | 7 | 724 | 5 | 218 | 0 | 431 | 1 | 1 | 0.0069 |   |   |   |   |
| 7.2 | Scottsbluff | Good | 7 | 1490 | 11 | 429 | 0 | 895 | 1 | 1 | 0.0074 |   |   |   |   |
| 7.3 | Cheyenne | Good | 6 | 2422 | 11 | 718 | 2 | 1406 | 1 | 1 | 0.0045 |   |   |   |   |
| 7.3 | Walden | Dead zones | 6 | 674 | 6 | 186 | 1 | 358 | 0 | 0 | 0.0089 |   |   |   |   |
| 7.3 | Torrington | Good | 6 | 914 | 5 | 261 | 0 | 544 | 0 | 0 | 0.0055 |   |   |   |   |
| 7.4 | Laramie | Good | 6 | 1274 | 8 | 388 | 2 | 785 | 1 | 1 | 0.0063 |   |   |   |   |
| 7.4 | Pinedale | Dead zones | 6 | 842 | 11 | 241 | 0 | 501 | 0 | 0 | 0.0131 |   |   |   |   |
| 7.4 | Sidney | Good | 6 | 919 | 4 | 280 | 2 | 569 | 1 | 1 | 0.0044 |   |   |   |   |
| 7.5 | Cheyenne | Good | 7 | 2664 | 12 | 750 | 0 | 1629 | 0 | 0 | 0.0045 |   |   |   |   |
| 7.5 | Saratoga | Dead zones | 7 | 904 | 6 | 263 | 0 | 561 | 0 | 0 | 0.0066 |   |   |   |   |
| 7.5 | Rapid City | Good | 7 | 2252 | 12 | 666 | 3 | 1340 | 1 | 1 | 0.0053 |   |   |   |   |
| 7.6 | Cheyenne | Good | 2 | 761 | 5 | 225 | 1 | 348 | 1 | 1 | 0.0066 |   |   |   |   |
| 7.6 | Lusk | Dead zones | 2 | 146 | 1 | 45 | 0 | 76 | 0 | 0 | 0.0068 |   |   |   |   |
| 7.7 | Greeley | Good | 6 | 1960 | 10 | 578 | 0 | 549 | 0 | 0 | 0.0051 |   |   |   |   |
| 7.7 | Walden | Dead zones | 6 | 640 | 5 | 190 | 1 | 181 | 0 | 0 | 0.0078 |   |   |   |   |
| 7.7 | Torrington | Good | 6 | 945 | 2 | 268 | 1 | 304 | 0 | 0 | 0.0021 |   |   |   |   |
| 7.8 | Cheyenne | Good | 6 | 2274 | 7 | 696 | 2 | 714 | 0 | 0 | 0.0031 |   |   |   |   |
| 7.8 | Saratoga | Dead zones | 6 | 717 | 11 | 223 | 0 | 226 | 0 | 0 | 0.0153 |   |   |   |   |
| 7.8 | Scottsbluff | Good | 6 | 1340 | 8 | 394 | 1 | 400 | 1 | 1 | 0.006 |   |   |   |   |

… (3 more rows and more columns in the original file)

**Sheet: Lists and limits**

| Lists and limits |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The Scorecard and the Last 14 releases tab both read the limits below. They are the limits in FS-QA-012. Change them only when the standard changes. |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Add each new year's holidays below the last one. |   |
| Limit | Value | Used in | Branch | State | Tablets | Coverage on routes | Wave | Office holiday | Name |
| Pilot branches, at least | 3 | Check 9 | Cheyenne | WY | 14 | Good | 1 | 2026-11-26 | Thanksgiving |
| Dead-zone branches, at least | 1 | Check 9 | Laramie | WY | 8 | Good | 2 | 2026-11-27 | Day after Thanksgiving |
| Delivery days at every pilot branch, at least | 5 | Check 9 | Wheatland | WY | 6 | Patchy | 2 | 2026-12-25 | Christmas |
| Failed syncs, whole pilot, at most | 0.015 | Check 11 | Torrington | WY | 6 | Good | 2 | 2027-01-01 | New Year's Day |
| Failed syncs, any one branch, at most | 0.03 | Check 11 | Douglas | WY | 6 | Patchy | 2 | 2027-05-31 | Memorial Day |
| App sessions ending in a crash, at most | 0.007 | Check 12 | Casper | WY | 11 | Good | 3 | 2027-07-05 | Independence Day (observed) |
| Working days closed to wave 1 at the start of a month | 2 | Check 13 | Glenrock | WY | 4 | Patchy | 3 | 2027-09-06 | Labor Day |
| Working days closed to wave 1 at the end of a month | 3 | Check 13 | Gillette | WY | 9 | Good | 3 |   |   |
| Working days the service desk has the known-issues sheet before wave 1 | 2 | Check 14 | Buffalo | WY | 5 | Patchy | 3 |   |   |
|   |   |   | Sheridan | WY | 8 | Good | 3 |   |   |
|   |   |   | Newcastle | WY | 4 | Patchy | 3 |   |   |
|   |   |   | Lusk | WY | 4 | Dead zones | 1 |   |   |
|   |   |   | Rawlins | WY | 5 | Patchy | 2 |   |   |
|   |   |   | Saratoga | WY | 5 | Dead zones | 1 |   |   |
|   |   |   | Rock Springs | WY | 7 | Patchy | 3 |   |   |
|   |   |   | Pinedale | WY | 5 | Dead zones | 2 |   |   |
|   |   |   | Kemmerer | WY | 4 | Dead zones | 3 |   |   |
|   |   |   | Evanston | WY | 6 | Patchy | 3 |   |   |
|   |   |   | Riverton | WY | 8 | Patchy | 3 |   |   |
|   |   |   | Lander | WY | 6 | Patchy | 3 |   |   |
|   |   |   | Thermopolis | WY | 4 | Dead zones | 3 |   |   |
|   |   |   | Worland | WY | 5 | Patchy | 3 |   |   |
|   |   |   | Greybull | WY | 4 | Patchy | 3 |   |   |
|   |   |   | Cody | WY | 7 | Patchy | 3 |   |   |
|   |   |   | Powell | WY | 5 | Good | 3 |   |   |
|   |   |   | Pine Bluffs | WY | 4 | Patchy | 1 |   |   |
|   |   |   | Baggs | WY | 3 | Dead zones | 2 |   |   |
|   |   |   | Chugwater | WY | 3 | Patchy | 1 |   |   |
|   |   |   | Kimball | NE | 5 | Patchy | 1 |   |   |
|   |   |   | Sidney | NE | 6 | Good | 2 |   |   |
|   |   |   | Scottsbluff | NE | 8 | Good | 2 |   |   |
|   |   |   | Alliance | NE | 6 | Patchy | 2 |   |   |
|   |   |   | Chadron | NE | 6 | Patchy | 2 |   |   |
|   |   |   | Ogallala | NE | 6 | Good | 3 |   |   |
|   |   |   | North Platte | NE | 8 | Good | 3 |   |   |
|   |   |   | Valentine | NE | 6 | Dead zones | 3 |   |   |
|   |   |   | Broken Bow | NE | 6 | Patchy | 3 |   |   |
|   |   |   | McCook | NE | 6 | Good | 3 |   |   |
|   |   |   | Wellington | CO | 6 | Good | 1 |   |   |
|   |   |   | Greeley | CO | 12 | Good | 1 |   |   |
|   |   |   | Sterling | CO | 7 | Good | 2 |   |   |
|   |   |   | Fort Morgan | CO | 7 | Good | 2 |   |   |
|   |   |   | Walden | CO | 4 | Dead zones | 1 |   |   |
|   |   |   | Craig | CO | 6 | Dead zones | 2 |   |   |
|   |   |   | Granby | CO | 6 | Patchy | 2 |   |   |
|   |   |   | Yuma | CO | 6 | Patchy | 2 |   |   |
|   |   |   | Limon | CO | 6 | Patchy | 2 |   |   |
|   |   |   | Kiowa | CO | 4 | Patchy | 2 |   |   |
|   |   |   | Billings | MT | 10 | Good | 3 |   |   |
|   |   |   | Hardin | MT | 4 | Patchy | 3 |   |   |
|   |   |   | Miles City | MT | 5 | Patchy | 3 |   |   |
|   |   |   | Red Lodge | MT | 4 | Patchy | 3 |   |   |
|   |   |   | Columbus | MT | 4 | Good | 3 |   |   |
|   |   |   | Broadus | MT | 3 | Dead zones | 3 |   |   |
|   |   |   | Glendive | MT | 5 | Patchy | 3 |   |   |
|   |   |   | Lewistown | MT | 5 | Patchy | 3 |   |   |

… (8 more rows in the original file)
