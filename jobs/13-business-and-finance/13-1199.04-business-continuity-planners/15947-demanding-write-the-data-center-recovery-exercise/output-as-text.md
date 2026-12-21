# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dry\_Lightning\_2026\_Exercise\_Report.docx

[Open the file](output/Dry_Lightning_2026_Exercise_Report.docx) · Word document, 373 KB

**Executive summary.** Exercise held Saturday 20 June 2026. Report dated 17 July 2026, for the Continuity Steering Committee on 22 July.

**Can we recover our critical processes inside target? Not yet.**

Once a year we act out the loss of the Chandler data center and bring our systems up in Albuquerque. This year card payments were back in 19 minutes and store ordering was inside target. Pharmacy and distribution center (DC) picking each ran 38 minutes over.

A real outage would go worse. Our recovery team was already in Albuquerque, and they were handed a password they could not get for themselves. With no warning, the drive alone would put pharmacies back after about 11 hours. The business has said it can bear 8. Without that password, recovery would have stopped at staff sign-on.

| **Critical process**           | **Time from loss** | **Target** | **Result**                                                         |
|--------------------------------|--------------------|------------|--------------------------------------------------------------------|
| **Store card payments**        | 0:19               | 2:00       | Met                                                                |
| **Pharmacy dispensing**        | 4:38               | 4:00       | Missed by 38 minutes                                               |
| **Store ordering**             | 6:02               | 8:00       | Met, after help with the password                                  |
| **DC picking**                 | 6:38               | 6:00       | Missed by 38 minutes. A 47-minute real safety stop accounts for it |
| **Food temperatures, by hand** | Up to 2:21         | 1:00       | Missed at one site of seven                                        |
| **Payroll**                    | Not run            | 24:00      | Not tested                                                         |

| **Rating**     | **Our seven objectives. None was fully met**                                                                            |
|----------------|-------------------------------------------------------------------------------------------------------------------------|
| **Partly met** | Recover systems. Run critical processes. Work by hand. Show that last year's fixes work                                 |
| **Not met**    | Declare a disaster within 45 minutes (it took 91). Have 90 percent of stores confirm within 30 minutes (62 percent did) |
| **Not tested** | Return to Chandler                                                                                                      |

**What we learned**

- We lose the most time before recovery starts, in deciding to declare and in getting people to Albuquerque.

- Closed did not mean fixed. Of 11 actions closed since last year, 5 worked on the day, 4 did not and 2 were never tried.

- Pharmacy records came back 22 minutes old against a limit of 15, and the system sent 214 store orders to the DC twice. The DC supervisor caught them before a case moved.

**What will be fixed before the holidays, if the Steering Committee agrees.** Clear authority to declare. Trained hands in Albuquerque around the clock. A password store that works when Chandler does not. The pharmacy claims link set up ahead of time, a block on repeated orders, fresher pharmacy data, mobiles as the first call to stores, and a payroll check. This uses 49 of the 60 engineer-days free before the 30 October freeze. We estimate it brings pharmacy to about 3 hours 50, which is inside target with little to spare. **A retest on 10 and 11 October will show whether it does.**

**What will still be open.** We will not have rehearsed the return to Chandler, nor shown that Albuquerque can carry all 131 stores. A full return rehearsal is the first job in January. And until trained hands are in place in September, losing Chandler with no warning would still keep pharmacies down for 10 hours or more.

**A correction to last summer.** We told the Audit Committee that all four timed processes met their targets. That clock started at the declaration. Our own rules start it at the loss. Counted that way, in 2025 pharmacy took 4:29 against 4:00 and card payments 3:16 against 2:00. Both missed.

#### 1. What we set out to do

Palo Brea runs 131 stores, 96 with a pharmacy, and one distribution center in Tolleson. Most of their systems run from one data center in Chandler. If it fails in storm season, we have to bring those systems up at our recovery site in Albuquerque and keep people able to buy food, collect medicine and pay for both.

The continuity policy asks for one exercise a year that recovers live copies of the most important systems. The first was on 14 June 2025. This one used the same story, a dust storm and grid fault that take out Chandler at 06:00 on a Saturday, to find out whether the fixes made since then work.

The plan set seven objectives. They appear with their targets and ratings in Table 3.

**In scope.** Recovery from the real replicated copies, cut at 06:00, on a separate network in Albuquerque. Six stores took part (Glendale, Mesa, Tempe, Tucson, Yuma and Albuquerque), each with one lane, one pharmacy terminal and the back office. One DC crew picked from exercise orders. The store alert went to the real contacts at all 131 stores. Live trading carried on at Chandler throughout, so customers saw no change.

**Out of scope.** Store desk phones, loyalty, online ordering, fuel and month-end close.

#### 2. How we planned and scheduled it

Planning took four months and three meetings. Version 1.3 of the plan went out 11 days before the exercise.

Table 1. Planning steps

| **Date, 2026**  | **Step**                                                                              |
|-----------------|---------------------------------------------------------------------------------------|
| **12 February** | First planning meeting. Scenario and scope agreed                                     |
| **20 February** | Return to Chandler and payroll checks added to scope                                  |
| **16 April**    | Mid-term meeting. Six stores chosen, event list drafted                               |
| **4 June**      | Final meeting. Decision to go                                                         |
| **9 June**      | Plan issued. Players told the date, start time and scenario                           |
| **19 June**     | Eight-person recovery team travels to Albuquerque. Network isolation checked at 21:00 |
| **20 June**     | Exercise, planned 06:00 to 16:30, then hot wash                                       |

Ninety-one people played: a crisis team of 11, 27 in IT recovery (8 of them in Albuquerque), 23 at the DC and 30 in stores. Four evaluators watched from Phoenix, Albuquerque, Tolleson and the stores. Donna Soto directed the exercise and Douglas Santiago sponsored it.

Three planning choices shaped what the day could prove:

- **Everyone knew the date, time and story, and the recovery team was in the cage by 05:30.** That was sensible for a second exercise. It also means the results say nothing about how long it takes to find people and get them there.

- **The return to Chandler could not have fitted.** The runbook needs 210 minutes for it. The plan left 150, from 14:00 to the planned finish at 16:30. Running late only made that certain.

- **The untested items from last year were put last again.** Payroll depended only on storage, which was ready at 08:13, yet its restore was planned for noon. Nobody from Payroll was on the bridge when the check came up.

#### 3. How the day ran

Of 39 planned events, 33 ran, one ran in part and five were dropped. All times in this report are Phoenix time.

Table 2. The day as planned and as it happened

| **Planned** | **Actual** | **What happened**                                                                                        |
|-------------|------------|----------------------------------------------------------------------------------------------------------|
| 06:00       | 06:00      | Chandler lost. Operations center recognizes a site loss at 06:11                                         |
| 06:15       | 06:24      | Duty major incident manager paged, after 13 minutes finding the right name. The rota page was a week old |
| 06:30       | 06:52      | Crisis bridge opens. The chief operating officer is out of contact, as scripted                          |
| 06:45       | 07:31      | Disaster declared by the alternate                                                                       |
| 07:00       | 07:44      | Store alert sent to 131 stores                                                                           |
| 07:30       | 08:09      | Directory restore needs an emergency password. The sealed copy in the Albuquerque safe is rejected       |
| Not planned | 08:34      | Controller hands over the current password so that play can go on                                        |
| Not planned | 09:12      | **Real emergency.** Heat illness at Tolleson. All play stops until 09:59                                 |
| 09:30       | 10:38      | Sixth of six pharmacies fills a prescription with a live claim                                           |
| 10:00       | 11:10      | Store orders released to the DC                                                                          |
| Not planned | 11:32      | DC supervisor spots orders repeated. 214 removed by 12:02                                                |
| 10:30       | 12:08      | First wave on the DC floor. Above the minimum rate by 12:38                                              |
| 12:30       | Dropped    | Payroll check of one pay group                                                                           |
| 14:00       | Dropped    | Return to Chandler. A ten-minute discussion took place at 14:10                                          |
| 16:30       | 15:30      | Exercise ends an hour early. Tolleson needed the crew for second shift                                   |

**The real emergency.** At 09:10 a receiving associate at Tolleson became dizzy and stopped sweating. It was 96 degrees at dock door 14. A co-worker spotted it, the safety evaluator called "real world" at 09:12, and every site had stopped within two minutes. The associate was cooled, taken to hospital to be checked, and was home by the evening. The dock crew was relieved and fans were moved. Everyone involved acted quickly and well.

**What went well.** Cashiers kept selling through the card gap and knew the \$75 limit. Pharmacists used their downtime cards correctly in all six stores. All 44 DC scanners connected first time, after failing last year. When the network engineer was taken out of play, the deputy carried on from the printed runbook. The press statement was approved in 16 minutes.

**What people felt.** We had 46 forms back from 91 players. Asked whether we could do this for real, IT recovery scored 4.7 out of 5. Stores and pharmacies, the people who would face customers, scored 2.8. The overall 4.2 mostly reflects IT, who sent in over half the forms.

#### 4. Results

**How we measured.** The business impact analysis (BIA) counts recovery time from the disruption until the process runs at its minimum level. We used that. A server showing green does not count if nobody can work. We left the 47-minute safety hold in the main results because it is what the clock showed, and we show the figure without it where it matters.

**How we rated.** Met: the whole target. Partly met: at least one separate part of the target was reached in full, and the rest was not. Not met: a target with a single measure was missed. Not tested: the work was not run.

Table 3. The seven objectives

| **Objective**                                   | **Target**                                                               | **Rating** | **Evidence in short**                                                                          |
|-------------------------------------------------|--------------------------------------------------------------------------|------------|------------------------------------------------------------------------------------------------|
| **O1. Detect the loss and declare**             | Declared within 45 minutes                                               | Not met    | 91 minutes                                                                                     |
| **O2. Recover Tier 0, 1 and 2 systems**         | Within BIA times and data limits                                         | Partly met | 6 of 10 systems in time. Sign-on and pharmacy late. Pharmacy data too old. Outside help needed |
| **O3. Run critical processes from Albuquerque** | Minimum level, within BIA time                                           | Partly met | Cards and ordering inside. Pharmacy and DC each 38 minutes over. Payroll not tested            |
| **O4. Work by hand until systems return**       | Downtime steps used. Temperatures within 1 hour at six stores and the DC | Partly met | Steps used everywhere. DC and five stores in time, Yuma after 2:21                             |
| **O5. Reach every store quickly**               | 90 percent confirm in 30 minutes                                         | Not met    | 62 percent by mobile                                                                           |
| **O6. Return to Chandler in good order**        | Done and reconciled by the end                                           | Not tested | Dropped                                                                                        |
| **O7. Show that closed 2025 actions work**      | Every closed action confirmed                                            | Partly met | 5 of 11 confirmed                                                                              |

##### 4.1 Detect and declare (O1): Not met

The operations center called it a site loss in 11 minutes, which was quick and right. Declaration came at 91 minutes, seven later than last year. Most of the wait was in three places: 13 minutes to find the on-call manager, 28 more to get the bridge open, and 29 from the alternate joining to his decision.

That last part was a paperwork fault. The delegation letter lets the alternate act "in the absence of" the chief operating officer. Nobody could say whether being out of reach for two hours counts as absence, and the plan has no list of triggers to point to. He asked a fair question and nobody had an answer. Once he decided, he was crisp and calm.

##### 4.2 Recover the systems (O2): Partly met

Six of the ten Tier 0 to 2 systems recovered in Albuquerque were inside their times from the loss.

Table 4. Systems recovered, from the loss at 06:00

| **System**          | **Time** | **Target** | **Result** | **System**    | **Time** | **Target** | **Result** |
|---------------------|----------|------------|------------|---------------|----------|------------|------------|
| **IDM sign-on**     | 4:14     | 2:00       | Missed     | WMS warehouse | 3:12     | 6:00       | Met        |
| **RxCore pharmacy** | 4:12     | 4:00       | Missed     | OrderPoint    | 4:41     | 8:00       | Met        |
| **ClaimsGate**      | 4:20     | 4:00       | Missed     | ItemMaster    | 3:08     | 6:00       | Met        |
| **ColdWatch**       | 4:30     | 1:00       | Missed     | FileBridge    | 4:50     | 8:00       | Met        |
| **PaySwitch**       | 0:17     | 2:00       | Met        | PriceBook     | 5:19     | 12:00      | Met        |

**Help was needed.** Restoring sign-on needs an emergency password. The live copy sits in KeyHaven, which runs in Chandler and cannot be restored until sign-on is back. The sealed copy in the Albuquerque safe dated from 6 November, and the password changes every 90 days. It was rejected three times. There was no other way in, in the binder or in the room. The controller stepped in after 14 minutes, with the Exercise Director's agreement. Pharmacy, ordering, DC picking and payroll all depend on sign-on, so their times exist only because of that help. Only PaySwitch, ItemMaster and PriceBook came back in time without it.

**A live password was exposed.** The card held the current production password. It was read aloud on the bridge and typed into the bridge chat, which about 40 people could see. It is also written in an evaluator log. Nothing we were given shows it has been changed. This should be done now.

**Data limits.** Pharmacy data came back 22 minutes old against a limit of 15. Ordering was 49 minutes old against an hour, and the warehouse 3 minutes. The Glendale pharmacist found the gap: three fills on the paper log were missing from the screen.

**Capacity was not tested.** Peak processor use was 11 percent, with six stores and one DC crew. A real failover brings 131 stores, 96 pharmacies and the whole DC.

##### 4.3 Run the critical processes (O3): Partly met

Figure 1. Time from the loss to running at the minimum level

(picture: Bar chart of hours from loss to running for four processes in 2025 and 2026 against target. Card payments improved from 3:16 to 0:19. Pharmacy 4:38 and DC picking 6:38 are over target in 2026.)

- **Card payments: 19 minutes.** Recovery was automatic, with 99.1 percent of cards approved. Last year it took over three hours.

- **Pharmacy: 4 hours 38.** Six of six stores filled a prescription with a live claim. The hold cost only 11 minutes, because the database and the claims vendor both kept working through it. Without the hold it would still have missed, at 4:27.

- **Store ordering: 6 hours 2.** Orders reached the DC at 11:10 but were not correct until the repeats came out at 12:02. Without the hold, 5:15.

- **DC picking: 6 hours 38.** The minimum is half the normal rate, or 600 cases an hour. The crew passed it by 12:38 and settled at 748. This work did stop for the whole hold. Without it the time would have been 5:51, nine minutes inside target.

- **Payroll: not tested.** The login page loaded at 13:20. The minimum is a pay file that Payroll has checked and the bank has accepted. The payroll copy is also sent only nightly, against a data limit of four hours.

Apart from card payments, we were no faster than last year. The 2025 report does not say what level counted as running, so treat that comparison with some care.

##### 4.4 Work by hand (O4): Partly met

The DC took its first paper temperatures at 06:31 and kept to the hour all morning, through the hold as well. Five of the six stores started within 55 minutes. Yuma started at 08:21. Its log pack was in the manager's office, still wrapped, and the shift lead had never heard of it. She began after reading the alert on her phone. Trucks were checked in on paper without trouble.

Pharmacies asking when systems would return were told "about 10". The bridge had nothing behind that estimate, and the last pharmacy was back at 10:38.

##### 4.5 Reach every store (O5): Not met

The target is 118 of 131 stores confirming in 30 minutes. By mobile, 81 did, or 62 percent. Another 26 confirmed only because someone answered the store desk line. Desk lines run from Chandler with no standby, so in a real loss they would be dead. Counting them gives 107 stores, or 82 percent, the fair comparison with last year's 78.

Eight stores never confirmed. The "97 percent" quoted on the day is messages delivered, not stores confirmed. In addition, the alert went out 1 hour 44 after the loss, because it waited for the declaration. In Tucson, managers leave mobiles in lockers and answer the desk phone. Albuquerque asked why the alert gave only Phoenix time.

##### 4.6 Return to Chandler (O6): Not tested

Nothing was run. This was also untested in 2025, so we have never practiced coming home.

##### 4.7 Last year's fixes (O7): Partly met

Five of 11 closed actions were confirmed: live card switch, scripted network, scanner profiles, pharmacy downtime cards and the printed runbook. Four did not hold up: authority to declare, temperature log packs, the sealed password and the store contact list. Two, payroll and return to Chandler, were closed when they were added to this exercise, then dropped from it. The twelfth, the pharmacy claims link, was due on 31 March and is still open. The vendor took 101 minutes on the day. Appendix A has the detail.

#### 5. What the results mean

##### 5.1 What sets the pace for pharmacy

Pharmacy needs three things at once: sign-on, the RxCore database, and a claims link that an outside vendor switches on. They run side by side, so only the slowest matters.

Figure 2. What pharmacy was waiting for

(picture: Timeline of pharmacy recovery from 06:00 to 10:38 showing 91 minutes to declare, network and storage, password, sign-on, claims vendor, RxCore and final fills against a 10:00 target.)

We rebuilt this chain from the runbook log and tested each proposal against it. Infrastructure has asked for flash storage, which cuts 40 minutes from the RxCore database step. The claims vendor is only seven minutes behind RxCore, so **flash storage alone would bring pharmacy back 7 minutes sooner, not 40.** The full 40 appears only once the claims link is set up ahead of time. That job takes 5 engineer-days. Flash storage takes 42.

The largest saving costs no engineering at all. Declaring at 45 minutes instead of 91 brings every process after it forward by 46.

##### 5.2 A real event would be slower

The network and storage steps need hands in the Albuquerque cage. None of our people are based there. The network lead told our evaluator that on an ordinary Saturday, "We would drive. Six and a half hours." The provider's technicians were on shift that morning but have never been shown our racks.

Table 5. Pharmacy and DC picking under different conditions (estimates, safety hold taken out)

| **Condition**                                           | **Pharmacy** | **DC picking** |
|---------------------------------------------------------|--------------|----------------|
| Target                                                  | 4:00         | 6:00           |
| The most the business can bear                          | 8:00         | 16:00          |
| 20 June, team in place                                  | 4:27         | 5:51           |
| **Today, no notice, team drives once declared**         | **10:50**    | **12:14**      |
| Today, no notice, team leaves when the bridge opens     | 10:11        | 11:35          |
| After the pre-freeze work                               | 3:52         | 4:31           |
| As above, provider starts cabling when the bridge opens | 3:35         | 4:14           |
| Pre-freeze work plus flash storage                      | 3:12         | 4:31           |

The two "today" rows assume the team has a working password. On 20 June it did not. The rows below them assume the provider's technicians work as fast as our team did, and that sign-on can be finished from Phoenix. The retest is there to find out. Eight minutes of margin is thin.

##### 5.3 Averages hid the stale pharmacy data

RxCore's copy in Albuquerque ran 3.5 minutes behind on average. But between 05:00 and 06:30 each morning the price and claims batch fills the link (91 to 99 percent in the hour before the cut) and the copy falls behind. It was 22 minutes behind at 06:00 on the day and 19 at 06:00 the day before. What counts is the lag at the moment of loss.

Figure 3. How far behind Albuquerque was running, 19 to 20 June

(picture: Line chart of replication lag over 24 hours. RxCore and OrderPoint sit under 10 minutes most of the day and climb to 22 and 49 minutes at 06:00.)

##### 5.4 The system repeated the orders, not the operators

The hot wash ended with two views: operators re-keyed the orders, or nobody did. The order file settles it. OrderPoint came back to 05:11 and the warehouse system to 05:57, so OrderPoint had forgotten 46 minutes of releases that the warehouse still held. When the link between them started, OrderPoint sent them again.

All 214 orders first released after 05:11 came twice, and none from before. Every copy was created by the system's own account, and all were in before the first scanner came on. The DC operators did nothing wrong, and retraining them would not have prevented it. The repeats came to 29,478 cases, about 25 hours of picking for one crew.

##### 5.5 Closed is not the same as fixed

The four actions that failed had been closed when something was filed, shipped, loaded or put in a safe. No one had then tried it in the conditions it was meant for. We recommend that an action closes only when someone outside the owning team has seen it work.

##### 5.6 Last summer's result, restated

The 2025 report counted from the declaration at 07:24. Counted from the loss at 06:00, two of its four results change.

Table 6. 2025 results on both clocks

| **Process**             | **As reported** | **From the loss** | **Target** | **Result from the loss** |
|-------------------------|-----------------|-------------------|------------|--------------------------|
| **Store card payments** | 1:52            | 3:16              | 2:00       | Missed by 1:16           |
| **Pharmacy dispensing** | 3:05            | 4:29              | 4:00       | Missed by 29 minutes     |
| **Store ordering**      | 3:55            | 5:19              | 8:00       | Met                      |
| **DC picking**          | 4:10            | 5:34              | 6:00       | Met                      |

The BIA we hold was approved in January 2026. If the 2025 version defined recovery time differently, the wording of the correction should say so. The Audit Committee should hear it from us on 5 August, alongside this year's result.

#### 6. What we recommend

The ideas put forward add up to 186 engineer-days. There are 60 before the freeze. We chose the 49 that decide whether recovery starts at all, then whether pharmacy and the DC make their targets, and kept 11 in reserve for what the retest finds. Dates and some owners are our proposals and have not yet been agreed with the teams.

##### 6.1 What to do before the freeze

Table 7. Recommendations in order of priority

| **No.**                                                               | **What we should do**                                                                                                                                                                      | **Owner**                                     | **By**                       | **Days** | **How we will know it worked**                                                               |
|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|------------------------------|----------|----------------------------------------------------------------------------------------------|
| **Now, before the Steering Committee meets**                          |                                                                                                                                                                                            |                                               |                              |          |                                                                                              |
| **1**                                                                 | Change the exposed password. Remove it from the bridge chat and black it out in the evaluator log. Check its use since 20 June. Put the new one, sealed, in the Albuquerque safe.          | Vikram Smith, with Identity Eng               | At once. Confirm on 22 July  | \*       | The old password fails. The sealed copy signs in, tested by someone from IT Risk             |
| **First: without these, recovery starts late or not at all**          |                                                                                                                                                                                            |                                               |                              |          |                                                                                              |
| **2**                                                                 | Rewrite the delegation letter so "out of reach for 15 minutes" is enough. Agree a short trigger list, and let the duty major incident manager declare. Check the on-call page every week.  | Donna Soto. Letter signed by Douglas Santiago | Letter 31 July. Rest 21 Aug  | 0        | An unannounced drill in September reaches a declaration within 45 minutes of the first alarm |
| **3**                                                                 | Train and badge the provider's technicians for the first network and storage steps. Let them start cabling when the bridge opens. Move the sign-on steps so they can be done from Phoenix. | Vikram Smith                                  | 4 Sept                       | 4        | With none of our people there, they finish in 35 minutes, as our team did                    |
| **4**                                                                 | Keep an offline password store in Albuquerque, updated each time a password changes.                                                                                                       | Identity Eng                                  | 4 Sept                       | 12       | Surprise check after the next change: the Albuquerque copy signs in with Chandler cut off    |
| **Next: to bring pharmacy, the DC and the stores inside target**      |                                                                                                                                                                                            |                                               |                              |          |                                                                                              |
| **5**                                                                 | Set up the standby pharmacy claims link ahead of time (open since 2025).                                                                                                                   | App Support                                   | 11 Sept                      | 5        | A test claim clears from Albuquerque with no call to the vendor                              |
| **6**                                                                 | Make the order link refuse an order number it already holds. Add a compare step to the runbook.                                                                                            | Integration                                   | 18 Sept                      | 6        | A batch is sent twice on purpose. Every repeat is refused and the counts match               |
| **7**                                                                 | Call store mobiles first. The manager on duty carries the phone. Send the alert when the bridge opens, in local time. Test every quarter.                                                  | Aaron Marshall, with Business Continuity      | 28 Aug                       | 2        | At least 118 of 131 stores confirm by mobile within 30 minutes. Desk lines do not count      |
| **8**                                                                 | Give pharmacy data its own bandwidth during the morning batch.                                                                                                                             | Network Eng                                   | 25 Sept                      | 8        | RxCore under 15 minutes behind in every sample from 05:00 to 06:30 for 14 days               |
| **9**                                                                 | Restore payroll and have Payroll check one pay group.                                                                                                                                      | Human Resources                               | 25 Sept                      | 2        | Payroll signs that the test pay file matches the live one                                    |
| **Proof**                                                             |                                                                                                                                                                                            |                                               |                              |          |                                                                                              |
| **10**                                                                | Retest pharmacy and DC recovery (section 6.3).                                                                                                                                             | Donna Soto, with Vikram Smith                 | 10 and 11 Oct. Result 16 Oct | 10       | All pass marks in section 6.3 met                                                            |
| **Alongside: no time from the engineering pool, except where marked** |                                                                                                                                                                                            |                                               |                              |          |                                                                                              |
| **11**                                                                | Check that every store has its temperature pack open, at the cooler, and known to each shift lead.                                                                                         | Aaron Marshall, with Food Safety              | 14 Aug                       | 0        | Unannounced visits to 20 stores: first reading within the hour at all 20                     |
| **12**                                                                | Work out on paper whether Albuquerque can carry all stores, pharmacies and the full DC at holiday peak.                                                                                    | Vikram Smith, with Systems Eng                | 18 Sept                      | †        | A written comparison of peak load and capacity, reviewed by IT Risk. Any gap costed          |
| **13**                                                                | Review heat protection on the Tolleson dock, and confirm whether the illness needs to be reported.                                                                                         | Jordan Flores, with Crystal Salazar           | 31 July                      | 0        | Water, fans and relief checked at each dock door on every hot shift, with a log              |
| **14**                                                                | Count recovery from the loss in every report. Close actions only when seen to work. Reopen the six that were not confirmed. Correct the 2025 statement.                                    | Donna Soto, with Anna Weber                   | 31 July                      | 0        | Audit Committee told on 5 August. Each reopened action has a named witness                   |
| **15**                                                                | Update the BIA: KeyHaven belongs with sign-on, payroll needs more than a nightly copy, and the 2-hour sign-on target needs review.                                                         | Donna Soto                                    | 30 Sept                      | 0        | Steering Committee approves the new version before the freeze                                |

\* Not estimated. It falls before the pool opens on 3 August and should not wait for it. † No estimate yet. It draws on the 11-day reserve.

**If days are lost,** give up the reserve first, then recommendation 8, then 9. A slightly older pharmacy record does less harm than a pharmacy that stays shut.

**Storm season is running now,** and recommendations 3 and 4 land in September. Until then, the recovery team should set off for Albuquerque as soon as the bridge opens, without waiting for a declaration. That saves about 39 minutes and can be started today. It is not enough: until recommendation 3 is done, pharmacy would still be past the 8 hours the business can bear.

Figure 4. Work before the freeze, with engineer-days

(picture: Gantt chart of recommendations 2 to 10 from late July to the retest on 10 and 11 October, then 11 days held in reserve until the 30 October freeze.)

The work bunches. It needs 39 engineer-days by 25 September, against about 37 if the 60 are spread evenly. Engineering should confirm that shape before 22 July.

##### 6.2 What waits

Table 8. Ideas that wait, and one we advise against

| **Idea**                                                   | **Days** | **When**                | **Why it can wait, and what covers us**                                                                                                                                                                             |
|------------------------------------------------------------|----------|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Rehearse the return to Chandler, a full weekend**        | 18       | January 2027, first job | It matters most after a failover, and getting there comes first. With 49 days committed it does not fit. By 23 October, Vikram Smith and Business Continuity should write the steps and walk through them at a desk |
| **Flash storage for RxCore**                               | 42       | Decide after the retest | Worth 7 minutes today and 40 after recommendation 5. If the retest puts pharmacy over 3:30, it goes next. On our estimate, it will                                                                                  |
| **Recover ordering and warehouse data to the same moment** | 22       | Decide after the retest | Recommendation 6 stops the repeats. If pharmacy makes 3:30 or better, this goes ahead of flash storage                                                                                                              |
| **Standby for store desk lines**                           | 30       | After January to March  | Mobiles do the same job for 2 days of work. BIA target is 48 hours                                                                                                                                                  |
| **ColdWatch live at both sites**                           | 25       | After January to March  | A paper log meets the BIA. Recommendation 11 makes it dependable                                                                                                                                                    |
| **Refresher training for DC operators on order entry**     | 0        | Do not do               | The operators did not enter the orders (section 5.4)                                                                                                                                                                |

January to March has 75 engineer-days, still provisional. The return rehearsal and flash storage use 60. The rehearsal and the ordering work use 40. All three need 82, so one must wait again.


… (the rest is in the original file)

## Dry\_Lightning\_2026\_Results\_Workbook.xlsx

[Open the file](output/Dry_Lightning_2026_Results_Workbook.xlsx) · Excel workbook, 195 KB

**Sheet: Start here**

| Dry Lightning 2026: results workbook |   |   |
|---|---|---|
| Timings and counts behind the exercise report of 17 July 2026. Exercise held Saturday 20 June 2026. |   |   |
| How to follow a number |   |   |
| Step 1 | Find it on the Numbers sheet. It gives the value, where it appears in the report, the evidence file and the row or reference. |   |
| Step 2 | Click the value. The formula leads to the calculation sheet, and from there to the raw data or the figure as written in the source. |   |
| Step 3 | Open the evidence file at that reference and compare. Raw data sheets are unchanged copies, so they can also be checked side by side. |   |
| Rules used |   |   |
| Clock | Every time is Phoenix time. Runbook, alert and replication files are in UTC (minus 7 hours). The Albuquerque evaluator and store 112 wrote local time (minus 1 hour). Order receipts are already in Phoenix time. |   |
| Recovery time | From the loss at 06:00 until the process runs at its minimum level in the BIA. Not from the declaration. |   |
| Safety hold | Results are on the clock, hold included. A second figure takes out only the minutes that really held that process up. |   |
| Colors | Blue text is typed in from a source. Black is a formula or a description. Yellow marks the result to look at, or a setting you can change. |   |
| Left out on purpose | Evaluator note B13 contains a working password. It is not repeated here. |   |
| Evidence files |   |   |
| 01 | Exercise plan v1.3 | Objectives, targets, players, schedule |
| 02 | MSEL as run | Event list with planned and actual times. Cited by event number |
| 03 | Runbook execution log | UTC. Cited by step, for example R037 |
| 04 | Evaluator logs | A crisis room, B Albuquerque, C Tolleson, D stores. Cited by reference |
| 05 | BIA extract v6.2 | Targets, minimum levels, definitions. Cited by process ID |
| 06 | Store notification export | UTC, 393 messages |
| 07 | Replication lag export | UTC, 10-minute samples and four PROMOTED rows |
| 08 | WMS order receipts | Phoenix time, 985 receipts |
| 09 | Recovery summary, 23 June 2026 | Compared on sheet Against 23 June |
| 10 | 2025 report summary | Restated on sheet Processes |
| 11 | 2025 actions and 2026 ideas | Status, effort, engineer time |
| 12 | Hot wash notes | Comments, disagreements, feedback |
| Sheets |   |   |
| Numbers | Index of every figure in the report |   |
| Ratings | Objectives and the rule for rating them |   |
| Key times | Main events on one clock |   |
| Processes | Recovery time for each critical process, 2026 and 2025 |   |
| Systems | Recovery time and data age for each system |   |
| Critical path | What set the pace, and what each fix would save |   |
| Store alert | Confirmation by store |   |
| Repeat orders | Who or what doubled the orders |   |
| DC and temperatures | Pick rates and paper readings |   |
| 2025 actions | Closed actions tested against the day |   |
| Engineer days | What fits before the freeze |   |
| Against 23 June | Differences from the earlier summary |   |
| Events and feedback | Event count and forms |   |
| Runbook log, Alert raw, Lag raw, Orders raw | Source data, unchanged, with calculated columns at the right |   |

**Sheet: Numbers**

| Every number in the report, traced to its source |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Values are live formulas into the calculation sheets. The last columns give the evidence file and the row or reference to look up in it. |   |   |   |   |   |   |
| ID | Number | Value | Unit | Where in the report | Evidence file and reference | Calculated on sheet |
| N01 | Loss to declaration | 91 | minutes | Page 1; 3; 4.1 | 04 A02, A12; 02 no. 10 | Key times |
| N02 | Loss to recognition | 11 | minutes | 4.1 | 04 A03 | Key times |
| N03 | Looking for the right on-call name | 13 | minutes | 4.1 | 04 A03, A04 | Key times |
| N04 | Alternate joins to declaration | 29 | minutes | 4.1 | 04 A08, A12 | Key times |
| N05 | Safety hold | 47 | minutes | Page 1; 3; 4 | 02 H1, H2; 04 A20, A21 | Key times |
| N06 | Card payments, from loss | 0:19:00 | h:mm | Page 1; 4.3 | 04 D table | Processes |
| N07 | Pharmacy, from loss | 4:38:00 | h:mm | Page 1; 4.3 | 04 D table; 03 R037 | Processes |
| N08 | Store ordering, from loss | 6:02:00 | h:mm | Page 1; 4.3 | 03 R057; 04 C12 | Processes |
| N09 | DC picking, from loss | 6:38:00 | h:mm | Page 1; 4.3 | 04 C15 | Processes |
| N10 | Temperatures at store 088, from loss | 2:21:00 | h:mm | Page 1; 4.3; 4.4 | 04 D table | Processes |
| N11 | Pharmacy over target | 38 | minutes | Page 1; 4.3 | 05 BP-03 | Processes |
| N12 | DC picking over target | 38 | minutes | Page 1; 4.3 | 05 BP-07 | Processes |
| N13 | Pharmacy, hold taken out | 4:27:00 | h:mm | 4.3 | 03; 02 H1, H2 | Processes; Critical path |
| N14 | Store ordering, hold taken out | 5:15:00 | h:mm | 4.3 | 03; 02 H1, H2 | Processes; Critical path |
| N15 | DC picking, hold taken out | 5:51:00 | h:mm | 4.3 | 03; 02 H1, H2 | Processes; Critical path |
| N16 | Hold time that affected pharmacy | 11 | minutes | 4.3; Appendix B | 03 R031, R032, R034 | Processes |
| N17 | 2025 card payments, from loss | 3:16:00 | h:mm | Page 1; 5.6 | 10 results table | Processes |
| N18 | 2025 pharmacy, from loss | 4:29:00 | h:mm | Page 1; 5.6 | 10 results table | Processes |
| N19 | 2025 store ordering, from loss | 5:19:00 | h:mm | 5.6 | 10 results table | Processes |
| N20 | 2025 DC picking, from loss | 5:34:00 | h:mm | 5.6 | 10 results table | Processes |
| N21 | Tier 0 to 2 systems inside recovery time | 6 | of 10 | 4.2 | 03; 05 Applications | Systems |
| N22 | IDM sign-on, from loss | 4:14:00 | h:mm | 4.2 | 03 R023 | Systems |
| N23 | RxCore, from loss | 4:12:00 | h:mm | 4.2 | 03 R033 | Systems |
| N24 | ClaimsGate, from loss | 4:20:00 | h:mm | 4.2 | 03 R035 | Systems |
| N25 | ColdWatch, from loss | 4:30:00 | h:mm | 4.2 | 03 R062 | Systems |
| N26 | RxCore data age at the loss | 22 | minutes | Page 1; 4.2; 5.3 | 07 PROMOTED rows | Systems |
| N27 | OrderPoint data age at the loss | 49 | minutes | 4.2; 5.3 | 07 PROMOTED rows | Systems |
| N28 | WMS data age at the loss | 3 | minutes | 5.3 | 07 PROMOTED rows | Systems |
| N29 | RxCore average lag | 3.4759 | minutes | 5.3 | 07 SAMPLE rows | Systems |
| N30 | RxCore lag at 06:00 the day before | 19 | minutes | 5.3 | 07 SAMPLE rows | Systems |
| N31 | Link use in the batch, lowest | 91 | percent | 5.3 | 07 link\_util\_pct | Systems |
| N32 | Link use in the batch, highest | 99 | percent | 5.3 | 07 link\_util\_pct | Systems |
| N33 | Claims vendor step | 101 | minutes | 4.7; Appendix A | 03 R034 | Runbook log |
| N34 | Network and storage steps (R010, R012) | 35 | minutes | 6.1 | 03 R010, R012 | Runbook log |
| N35 | Credential rejected to credential handed over | 14 | minutes | 4.2 | 04 B10, B12 | Key times |
| N36 | Pharmacy saving: flash storage only | 7 | minutes | 5.1 | 03; 11 A01, A06 | Critical path |
| N37 | Pharmacy saving: claims endpoint only | 0 | minutes | 5.1 | 03; 11 A01, A06 | Critical path |
| N38 | Pharmacy saving: both | 40 | minutes | 5.1 | 03; 11 A01, A06 | Critical path |
| N39 | Pharmacy after pre-freeze package (estimate) | 3:52:00 | h:mm | Page 1; 5.2; 6.3 | 03; 04 B06; 11 | Critical path |
| N40 | Same, cabling started when bridge opens (estimate) | 3:35:00 | h:mm | 5.2 | 03; 04 B06; 11 | Critical path |
| N41 | Package plus flash storage (estimate) | 3:12:00 | h:mm | 5.2 | 03; 04 B06; 11 | Critical path |
| N42 | DC picking after pre-freeze package (estimate) | 4:31:00 | h:mm | 5.2 | 03; 04 B06; 11 | Critical path |
| N43 | Pharmacy today with no notice (estimate) | 10:50:00 | h:mm | Page 1; 5.2 | 03; 04 B06; 11 | Critical path |
| N44 | Same, team leaves at bridge opening (estimate) | 10:11:00 | h:mm | 5.2 | 03; 04 B06; 11 | Critical path |
| N45 | DC picking today with no notice (estimate) | 12:14:00 | h:mm | 5.2 | 03; 04 B06; 11 | Critical path |
| N46 | Sign-on after pre-freeze package (estimate) | 2:34:00 | h:mm | 5.2; 6.1 | 03; 11 | Critical path |
| N47 | Stores confirming by mobile in 30 minutes | 81 | stores | Page 1; 4.5 | 06 | Store alert |
| N48 | as a share of 131 | 0.6183 |   | Page 1; 4.5 | 06 | Store alert |
| N49 | Stores confirming by any route in 30 minutes | 107 | stores | 4.5 | 06 | Store alert |
| N50 | as a share of 131 | 0.8168 |   | 4.5 | 06 | Store alert |
| N51 | Stores counted only through the desk line | 26 | stores | 4.5 | 06; 05 StoreVoice | Store alert |
| N52 | Stores needed for 90 percent | 118 | stores | 4.5; 6.1 | 01 section 2 | Store alert |
| N53 | Stores that never confirmed | 8 | stores | 4.5 | 06 | Store alert |
| N54 | Messages delivered | 0.9695 |   | 4.5; Appendix B | 06 delivery\_status | Store alert |
| N55 | Loss to store alert | 1:44:00 | h:mm | 4.5 | 06; 04 A13 | Key times |
| N56 | Repeated orders | 214 | orders | Page 1; 3; 5.4 | 08 | Repeat orders |
| N57 | Cases on repeated orders | 29478 | cases | 5.4 | 08 cases | Repeat orders |

… (39 more rows in the original file)

**Sheet: Ratings**

| Seven objectives: rating, rule and evidence |   |   |   |   |   |
|---|---|---|---|---|---|
| Rating rule. Met: the whole target was reached. Partly met: at least one separate part of the target was reached in full and the rest was not. Not met: a target with a single measure was missed. Not tested: the work was not run. |   |   |   |   |   |
| No. | Objective | Target | Rating | Evidence | Source |
| O1 | Detect the loss, raise it and declare | Declared within 45 minutes of the loss | Not met | Declared after 91 minutes. Site loss recognized in 11 | 04 A02 to A12; sheet Key times |
| O2 | Recover Tier 0, 1 and 2 systems at ABQ | Within BIA recovery times and recovery points | Partly met | 6 of 10 systems inside recovery time. IDM, RxCore, ClaimsGate and ColdWatch late. RxCore data 22 minutes old against 15. Sign-on needed controller help | 03; 07; sheet Systems |
| O3 | Run critical processes from ABQ | At minimum level within the BIA recovery time | Partly met | Cards and ordering inside target. Pharmacy and DC each 38 minutes over. Payroll not tested | 04 D table, C12, C15; sheet Processes |
| O4 | Work by hand until systems return | Downtime steps in use. Temperatures by hand at six stores and DC within 1 hour | Partly met | Downtime steps used everywhere. DC and five stores inside the hour. Store 088 at 2:21 | 04 C02, D; sheet DC and temperatures |
| O5 | Reach every store quickly | 90 percent of 131 stores confirm within 30 minutes | Not met | 81 stores (62 percent) by mobile. 107 (82 percent) counting desk lines that a real loss would silence | 06; sheet Store alert |
| O6 | Return to Chandler in good order | Tier 1 and 2 failed back and reconciled by ENDEX | Not tested | Ten-minute discussion. Nothing run | 02 nos. 34 to 37 |
| O7 | Show that closed 2025 actions work | Every closed action confirmed | Partly met | 5 of 11 confirmed, 4 did not hold up, 2 not tested | 11; sheet 2025 actions |

**Sheet: Key times**

| Key times, all put on one clock |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Phoenix time is used throughout. Albuquerque clocks (evaluator log B, store 112) run one hour ahead in June. Systems log in UTC, seven hours ahead. Blue = as written in the source. |   |   |   |   |   |   |   |
| Key | Event | As written | Clock | Hours to Phoenix | Phoenix time | Source | Cross-check |
| LOSS | Chandler lost (STARTEX) | 06:00 | Phoenix | 0 | 06:00 | 02 no. 2; 04 A02 | 04 B02 shows 07:00 Albuquerque |
| SEEN | Operations center recognizes a site loss | 06:11 | Phoenix | 0 | 06:11 | 04 A03 |   |
| PAGE | Duty major incident manager paged | 06:24 | Phoenix | 0 | 06:24 | 04 A04; 02 no. 5 | Planned 06:15 |
| ACK | Page acknowledged | 06:36 | Phoenix | 0 | 06:36 | 04 A05 |   |
| BRIDGE | Crisis bridge open | 06:52 | Phoenix | 0 | 06:52 | 04 A06; 02 no. 7 | Planned 06:30 |
| ALT | Alternate declaring authority joins | 07:02 | Phoenix | 0 | 07:02 | 04 A08 |   |
| DECL | Disaster declared | 07:31 | Phoenix | 0 | 07:31 | 04 A12; 02 no. 10 | 03 R001 starts 14:31 UTC. Planned 06:45 |
| ALERT | Store alert 26-0620-A sent | 14:44 | UTC | -7 | 07:44 | 06 sent\_utc (first 14:44:02) | 04 A13; 02 no. 12 |
| CARD1 | Albuquerque credential rejected | 09:20 | Albuquerque | -1 | 08:20 | 04 B10 | 03 R020 note |
| CARD2 | Controller hands over current credential | 09:34 | Albuquerque | -1 | 08:34 | 04 B12 | 02 no. 14a 08:34; 04 A17 08:33 |
| CARDS | Card approvals back, last store | 06:19 | Phoenix | 0 | 06:19 | 04 D table, 066 and 088 | 03 S001 ends 13:17 UTC. Store 112 wrote 07:18 = 06:18 Phoenix |
| HOLD1 | Safety hold called | 09:12 | Phoenix | 0 | 09:12 | 02 H1; 04 A20, C06 | 04 B15 10:12 Albuquerque |
| HOLD2 | Safety hold lifted | 09:59 | Phoenix | 0 | 09:59 | 02 H2; 04 A21, C08 | 04 B19 10:59 Albuquerque |
| RXLAST | Sixth pharmacy fills a prescription with a live claim | 11:38 | Albuquerque | -1 | 10:38 | 04 D table, store 112 | 03 R037 ends 17:38 UTC; 02 no. 21 |
| ORD1 | Order release run finished (repeats included) | 18:10 | UTC | -7 | 11:10 | 03 R055 | 02 no. 23 |
| FOUND | DC supervisor spots repeated orders | 11:32 | Phoenix | 0 | 11:32 | 04 C10 |   |
| CLEAN | Repeated orders removed: orders correct | 19:02 | UTC | -7 | 12:02 | 03 R057 | 04 C12 12:02 |
| WAVE | First wave on the DC floor | 12:08 | Phoenix | 0 | 12:08 | 04 C13 | 03 R058 ends 19:08 UTC |
| RATE | DC crew first measured above 600 cases an hour | 12:38 | Phoenix | 0 | 12:38 | 04 C15 (612) | 12:23 reading was 455 |
| TKUP | Payroll system login page loads | 20:20 | UTC | -7 | 13:20 | 03 R076 | 04 B26 14:20 Albuquerque |
| END | ENDEX | 15:30 | Phoenix | 0 | 15:30 | 02 no. 38; 04 A27 | Planned 16:30 |
| Intervals used in the report |   |   |   |   |   |   |   |
|   | Loss to recognition |   |   |   | 0:11:00 |   |   |
|   | Recognition to page (looking for the right on-call name) |   |   |   | 0:13:00 |   |   |
|   | Loss to bridge open |   |   |   | 0:52:00 |   |   |
|   | Alternate joins to declaration |   |   |   | 0:29:00 |   |   |
|   | Loss to declaration |   |   |   | 1:31:00 |   |   |
|   | Safety hold |   |   |   | 0:47:00 |   |   |
|   | Loss to store alert |   |   |   | 1:44:00 |   |   |
|   | Credential first rejected to credential handed over |   |   |   | 0:14:00 |   |   |
|   | ENDEX brought forward |   |   |   | 1:00:00 |   |   |

**Sheet: Processes**

| Critical processes: from loss of Chandler to running at the minimum level |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The BIA counts recovery time from the disruption, for the process at its minimum level (file 05, Terms). That is the measure used for the result. The other columns show what the answer would be on other clocks. |   |   |   |   |   |   |   |   |   |   |
| Process | Moment it counted as running | Running (PHX) | From loss | Target (RTO) | Over target | Result on the clock | Hold time on its path | From loss, hold taken out | Why that much hold | Sources |
| Store card payments | Online approval back at the last of six stores (one lane each) | 06:19 | 0:19:00 | 2:00:00 | - | Met | 0:00:00 | 0:19:00 | Finished before the hold | 04 D table; 05 BP-01 |
| Pharmacy dispensing | Sixth of six pharmacies fills with a live claim | 10:38 | 4:38:00 | 4:00:00 | 0:38:00 | Missed | 0:11:00 | 4:27:00 | Log replay and the vendor carried on through the hold, so only 11 min were lost. See Critical path, scenario 1 | 04 D table; 03 R037; 05 BP-03 |
| Store replenishment ordering | Orders in WMS complete and correct, repeats removed | 12:02 | 6:02:00 | 8:00:00 | - | Met | 0:47:00 | 5:15:00 | Waiting on sign-on, which stopped for the whole hold | 03 R055, R057; 05 BP-06 |
| DC picking and shipping | One crew measured above 50 pct of normal rate (600 an hour) | 12:38 | 6:38:00 | 6:00:00 | 0:38:00 | Missed | 0:47:00 | 5:51:00 | Waiting on sign-on, which stopped for the whole hold | 04 C15; 05 BP-07 |
| Cold-chain temperatures | First paper reading at the last of six stores (088 Yuma). The DC and five stores were inside the hour | 08:21 | 2:21:00 | 1:00:00 | 1:21:00 | Missed at 1 of 7 sites | 0:00:00 | 2:21:00 | Done before the hold | 04 D table, C02; 05 BP-04 (a paper log counts as running) |
| Payroll | One full pay file made, checked by Payroll and accepted by the bank | not run |   | 1 day, 0:00:00 |   | Not tested |   |   | Login page loaded at 13:20. No pay file was made | 03 R076, R077; 04 B26; 05 BP-12 |
| Dry Lightning 2025, counted from the loss at 06:00 |   |   |   |   |   |   |   |   |   |   |
| Process | As reported in July 2025 | Running (PHX) | From loss | Target (RTO) | Over target | Result on the clock | From declaration (07:24) | 2025 result as reported | Note | Sources |
| Store card payments | Met on the clock from declaration | 09:16 | 3:16:00 | 2:00:00 | 1:16:00 | Missed | 1:52:00 | Met | File 10 does not say what level counted as running in 2025 | 10, results table |
| Pharmacy dispensing | Met on the clock from declaration | 10:29 | 4:29:00 | 4:00:00 | 0:29:00 | Missed | 3:05:00 | Met |   | 10, results table |
| Store replenishment ordering | Met on the clock from declaration | 11:19 | 5:19:00 | 8:00:00 | - | Met | 3:55:00 | Met |   | 10, results table |
| DC picking and shipping | Met on the clock from declaration | 11:34 | 5:34:00 | 6:00:00 | - | Met | 4:10:00 | Met |   | 10, results table |

**Sheet: Systems**

| Tier 0, 1 and 2 systems: recovery times and recovery points |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Service-up times are from the runbook log. Systems that sit in the cloud or in stores, or were out of scope, are left off. TimeKeep is Tier 3 and shown for completeness. |   |   |   |   |   |   |   |   |   |
| System | Tier | Step that counts as service up | Service up (PHX) | From loss | Target (RTO) | Result | From declaration less 47 min (23 June method) | Needs IDM sign-on | Note |
| PaySwitch | 1 | S001: PaySwitch ABQ node takes card traffic (automatic) | 06:17 | 0:17:00 | 2:00:00 | Met | 0:17:00 | No | Automatic |
| IDM | 0 | R023: Single sign-on test, 12 test users | 10:14 | 4:14:00 | 2:00:00 | Missed | 1:56:00 | - | Only after controller help |
| RxCore | 1 | R033: RxCore: start application services | 10:12 | 4:12:00 | 4:00:00 | Missed | 1:54:00 | Yes |   |
| ClaimsGate | 1 | R035: Claims gateway: connect and test claim | 10:20 | 4:20:00 | 4:00:00 | Missed | 2:02:00 | No | Vendor step R034 took 101 minutes |
| WMS | 2 | R042: WMS: start application services | 09:12 | 3:12:00 | 6:00:00 | Met | 1:41:00 | Yes | Server up 09:12. Nobody could sign on until 10:14, still inside target |
| OrderPoint | 2 | R053: OrderPoint: rebind to single sign-on and service accounts | 10:41 | 4:41:00 | 8:00:00 | Met | 2:23:00 | Yes |   |
| ItemMaster | 2 | R043: ItemMaster: restore and start | 09:08 | 3:08:00 | 6:00:00 | Met | 1:37:00 | No |   |
| FileBridge | 2 | R060: File transfer service: start and key exchange | 10:50 | 4:50:00 | 8:00:00 | Met | 2:32:00 | Yes |   |
| ColdWatch | 2 | R062: ColdWatch: start and bind to sign-on | 10:30 | 4:30:00 | 1:00:00 | Missed | 2:12:00 | Yes | Paper log covered the process. 412 of 415 sensors answered |
| PriceBook | 2 | R074: Price file push to six stores | 11:19 | 5:19:00 | 12:00:00 | Met | 3:01:00 | No | Not in the 23 June summary. Price file reached 6 of 6 stores |
| TimeKeep | 3 | R076: TimeKeep: start application services | 13:20 | 7:20:00 | 1 day, 0:00:00 | Not validated | 5:02:00 | Yes | Login page only. Payroll did not check it, so not counted as recovered |
| Tier 0 to 2 inside target |   |   |   | 6 | of | 10 |   |   |   |
| Recovery points: age of the data each system came back with |   |   |   |   |   |   |   |   |   |
| System | Tier | Process and limit | Last commit applied (PHX) | Age at loss | Limit (RPO) | Result |   |   | Source |
| RxCore | 1 | Pharmacy dispensing, 15 min | 05:38 | 0:22:00 | 0:15:00 | Missed |   |   | 07, row 584 of the CSV (PROMOTED) |
| OrderPoint | 2 | Store replenishment ordering, 1 h | 05:11 | 0:49:00 | 1:00:00 | Met |   |   | 07, row 583 of the CSV (PROMOTED) |
| WMS | 2 | DC picking and shipping, 1 h | 05:57 | 0:03:00 | 1:00:00 | Met |   |   | 07, row 585 of the CSV (PROMOTED) |
| PaySwitch | 1 | Store card payments, 0 |   |   |   | No evidence kept |   |   | Both sites run live, but no transaction count was taken at the cut |
| TimeKeep | 3 | Payroll, 4 h |   |   |   | At risk by design |   |   | 05 Applications: copied to Albuquerque nightly, so data can be up to a day old |
| Why the averages hid it: lag by application, 24 hours to 06:00 |   |   |   |   |   |   |   |   |   |
| System |   |   | Average lag, min | Highest lag, min | Lag at 06:00 on 20 June | Lag at 06:00 on 19 June | Limit, min | Samples | Note |
| RxCore |   |   | 3.4759 | 22 | 22 | 19 | 15 | 145 | Above 15 at 05:50 and 06:00 on 20 June, and at 06:00 on 19 June |
| OrderPoint |   |   | 7.1724 | 49 | 49 | 44 | 60 | 145 | Sampled every 10 minutes |
| WMS |   |   | 2.0138 | 4 | 3 | 3 | 60 | 145 | Sampled every 10 minutes |
| ItemMaster |   |   | 5.2483 | 8 | 8 | 7 |   | 145 | Sampled every 10 minutes |
| Link use in the batch |   |   | 91 | 99 |   |   |   |   | Lowest and highest link use, pct, 05:00 to 06:00 on 20 June |

**Sheet: Critical path**

| What sets the pace: the recovery chain rebuilt step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Durations are the actual minutes from the runbook log. Each step starts when the steps it waits for are done. Change a blue cell to test an idea. Scenario 1 is the day as run with the safety hold taken out; its match to the log is checked at the bottom. Scenarios 2 to 12 are estimates. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | What | 1. As run, no hold | 2. Flash storage only (A01) | 3. Claims endpoint only (A06) | 4. Flash and claims endpoint | 5. Credential store only (A03) | 6. Faster declaration only (A02) | 7. Pre-freeze package (A02, A03, A05, A06, A15) | 8. Package, cabling started when bridge opens | 9. Package plus flash | 10. Today, no notice: team drives from declaration | 11. Today, no notice: team leaves at bridge opening | 12. As 10, with flash |
| Settings |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Declared at (Phoenix) | 07:31 | 07:31 | 07:31 | 07:31 | 07:31 | 06:45 | 06:45 | 06:45 | 06:45 | 07:31 | 07:31 | 07:31 |
|   | Hands available in the cage at | 07:31 | 07:31 | 07:31 | 07:31 | 07:31 | 06:45 | 06:45 | 06:45 | 06:45 | 14:01 | 13:22 | 14:01 |
|   | Phoenix staff work through remote access (1 = yes) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| Minutes per step (yellow = changed from the day) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R001 | Declaration received, open recovery bridge, start clock | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| R004 | Open vendor tickets (minutes from declaration to done) | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 |
| R010 | Recovery network up: cable consoles, power core switches, load config | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 0 | 17 | 17 | 17 | 17 |
| R011 | DNS and firewall cutover to ABQ | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| R012 | Break replication and promote recovery volumes | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| R015 | Remote access open for Phoenix staff | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| R020 | Retrieve break-glass credential for directory restore | 27 | 27 | 27 | 27 | 5 | 27 | 5 | 5 | 5 | 27 | 27 | 27 |
| R021 | Restore directory from replica | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |
| R022 | Re-point federation, rebind certificates (hold taken out) | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 |
| R023 | Single sign-on test, 12 test users | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| R030 | RxCore: attach volumes, start database (local admin) | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 |
| R031 | RxCore: log replay | 67 | 27 | 67 | 27 | 67 | 67 | 67 | 67 | 27 | 67 | 67 | 27 |
| R032 | RxCore: database integrity check and open | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| R033 | RxCore: start application services | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| R034 | PBM switch vendor enables standby claims endpoint | 101 | 101 | 0 | 0 | 101 | 101 | 0 | 0 | 0 | 101 | 101 | 101 |
| R035 | Claims gateway: connect and test claim | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| R037 | Pharmacy sign-on and first live-claim fill, all six pharmacies | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| R040 | WMS: attach volumes, start database (local admin) | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| R041 | WMS: log replay | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 | 39 |
| R042 | WMS: start application services | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| R050 | OrderPoint: attach volumes | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| R051 | OrderPoint: log replay | 47 | 47 | 47 | 47 | 47 | 47 | 47 | 47 | 47 | 47 | 47 | 47 |
| R052 | OrderPoint: start application services | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| R053 | OrderPoint: rebind to single sign-on and service accounts | 27 | 27 | 27 | 27 | 27 | 27 | 27 | 27 | 27 | 27 | 27 | 27 |
| R054 | Start OrderPoint to WMS order interface | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| R055 | Order release run to WMS | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| R056 | DC supervisors and scanners sign on | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| R057 | WMS: hold and purge duplicate orders | 30 | 30 | 30 | 30 | 30 | 30 | 0 | 0 | 0 | 30 | 30 | 30 |
| R058 | First wave released to floor | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| RAMP | First wave to measured rate above 600 an hour | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| Finish times (Phoenix) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Recovery network up (R010) | 07:55 | 07:55 | 07:55 | 07:55 | 07:55 | 07:09 | 07:09 | 06:52 | 07:09 | 14:18 | 13:39 | 14:18 |
|   | Recovery volumes promoted (R012) | 08:13 | 08:13 | 08:13 | 08:13 | 08:13 | 07:27 | 07:27 | 07:10 | 07:27 | 14:36 | 13:57 | 14:36 |
|   | Remote access open (R011, R015) | 08:24 | 08:24 | 08:24 | 08:24 | 08:24 | 07:38 | 07:38 | 07:21 | 07:38 | 14:47 | 14:08 | 14:47 |
|   | Application work can begin | 08:13 | 08:13 | 08:13 | 08:13 | 08:13 | 07:27 | 07:38 | 07:21 | 07:38 | 14:36 | 13:57 | 14:36 |
|   | Sign-on open (R020 to R023) | 09:27 | 09:27 | 09:27 | 09:27 | 09:05 | 08:41 | 08:34 | 08:17 | 08:34 | 15:50 | 15:11 | 15:50 |
|   | RxCore up (R030 to R033) | 10:01 | 09:21 | 10:01 | 09:21 | 10:01 | 09:15 | 09:26 | 09:09 | 08:46 | 16:24 | 15:45 | 15:44 |
|   | Claims vendor endpoint enabled (R034) | 09:54 | 09:54 | 08:13 | 08:13 | 09:54 | 09:08 | 07:27 | 07:10 | 07:27 | 16:17 | 15:38 | 16:17 |
|   | Claims gateway up (R035) | 10:09 | 10:02 | 10:09 | 09:29 | 10:09 | 09:23 | 09:34 | 09:17 | 08:54 | 16:32 | 15:53 | 16:25 |
|   | What pharmacy is waiting for | RxCore | Claims vendor | RxCore | RxCore | RxCore | RxCore | RxCore | RxCore | RxCore | RxCore | RxCore | Claims vendor |
|   | Pharmacy running, six of six | 10:27 | 10:20 | 10:27 | 09:47 | 10:27 | 09:41 | 09:52 | 09:35 | 09:12 | 16:50 | 16:11 | 16:43 |
|   | Store orders complete and correct | 11:15 | 11:15 | 11:15 | 11:15 | 11:00 | 10:29 | 09:55 | 09:38 | 09:55 | 17:38 | 16:59 | 17:38 |
|   | DC picking above 600 an hour | 11:51 | 11:51 | 11:51 | 11:51 | 11:36 | 11:05 | 10:31 | 10:14 | 10:31 | 18:14 | 17:35 | 18:14 |
| From loss of Chandler |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Pharmacy (target 4:00, most we can bear 8:00) | 4:27:00 | 4:20:00 | 4:27:00 | 3:47:00 | 4:27:00 | 3:41:00 | 3:52:00 | 3:35:00 | 3:12:00 | 10:50:00 | 10:11:00 | 10:43:00 |
|   | Pharmacy: minutes saved against scenario 1 | 0 | 7 | 0 | 40 | 0 | 46 | 35 | 52 | 75 | -383 | -344 | -376 |
|   | Store ordering (target 8:00) | 5:15:00 | 5:15:00 | 5:15:00 | 5:15:00 | 5:00:00 | 4:29:00 | 3:55:00 | 3:38:00 | 3:55:00 | 11:38:00 | 10:59:00 | 11:38:00 |
|   | DC picking (target 6:00, most we can bear 16:00) | 5:51:00 | 5:51:00 | 5:51:00 | 5:51:00 | 5:36:00 | 5:05:00 | 4:31:00 | 4:14:00 | 4:31:00 | 12:14:00 | 11:35:00 | 12:14:00 |
|   | Pharmacy against 4:00 | Over | Over | Over | Inside | Over | Inside | Inside | Inside | Inside | Over | Over | Over |
| Does scenario 1 match the log? (log times less the hold where the step was stopped by it) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Model | Log | Check |   |   |   |   |   |   |   |   |   |
|   | Sign-on open | 09:27 | 09:27 | Match |   |   |   |   |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Store alert**

| Store alert 26-0620-A: which stores confirmed, how fast, and by which route |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A store counts when any contact replies within 30 minutes. Desk lines run on StoreVoice, which lives at Chandler with no standby (file 05), so in a real loss they would be silent. The result therefore counts mobiles only. |   |   |   |   |   |   |   |   |   |
| Store | State | Manager mobile, min | Assistant mobile, min | Desk line, min | Any route in 30 min | Mobile in 30 min | Count | Stores | Pct |
| 001 | AZ | 14.4167 |   |   | 1 | 1 | Stores | 131 |   |
| 002 | AZ | 20.15 |   |   | 1 | 1 | Target: 90 pct, rounded up | 118 | 0.9008 |
| 003 | AZ | 15.85 |   |   | 1 | 1 | Confirmed by mobile in 30 minutes (the result) | 81 | 0.6183 |
| 004 | AZ |   |   | 6.75 | 1 | 0 | Confirmed by any route in 30 minutes (how 2025 counted) | 107 | 0.8168 |
| 005 | AZ | 82.7667 |   | 26.25 | 1 | 0 | Confirmed in 30 minutes only because someone answered the desk line | 26 | 0.1985 |
| 006 | AZ | 38.3667 |   |   | 0 | 0 | Short of target, mobiles | 37 |   |
| 007 | AZ | 53.9167 |   | 15.3167 | 1 | 0 | Never confirmed by any route | 8 | 0.0611 |
| 008 | AZ | 82.75 |   | 20.3167 | 1 | 0 | Messages sent | 393 |   |
| 009 | AZ | 8.8 | 21.65 |   | 1 | 1 | Messages delivered (the 97 percent in the 23 June summary) | 381 | 0.9695 |
| 010 | AZ | 25.4667 | 50.4 |   | 1 | 1 | 2025: any route, 30 minutes (file 10) |   | 0.78 |
| 011 | AZ |   |   |   | 0 | 0 |   |   |   |
| 012 | AZ | 69.4 |   | 16.6167 | 1 | 0 | Stores that never confirmed: 011, 018, 019, 039, 068, 083, 089, 125 |   |   |
| 013 | AZ |   | 1.8 |   | 1 | 1 | Store 088 replied at 32.4 minutes (08:16 Phoenix), which matches evaluator note D03. |   |   |
| 014 | AZ | 11.8333 | 46.9833 |   | 1 | 1 |   |   |   |
| 015 | AZ | 11.3 |   |   | 1 | 1 |   |   |   |
| 016 | AZ | 20.7333 |   |   | 1 | 1 |   |   |   |
| 017 | AZ |   | 60.1 |   | 0 | 0 |   |   |   |
| 018 | AZ |   |   |   | 0 | 0 |   |   |   |
| 019 | AZ |   |   |   | 0 | 0 |   |   |   |
| 020 | AZ | 5.1333 | 6.75 |   | 1 | 1 |   |   |   |
| 021 | AZ |   | 10.75 |   | 1 | 1 |   |   |   |
| 022 | AZ |   |   | 12.85 | 1 | 0 |   |   |   |
| 023 | AZ | 10.75 | 13.3333 | 11.3 | 1 | 1 |   |   |   |
| 024 | AZ |   |   | 16.6333 | 1 | 0 |   |   |   |
| 025 | AZ | 57.6333 |   | 21.8667 | 1 | 0 |   |   |   |
| 026 | AZ |   |   | 14.9167 | 1 | 0 |   |   |   |
| 027 | AZ | 87.4 |   |   | 0 | 0 |   |   |   |
| 028 | AZ |   | 9.7 | 10.6 | 1 | 1 |   |   |   |
| 029 | AZ | 16.3833 |   | 6.85 | 1 | 1 |   |   |   |
| 030 | AZ | 92.65 |   | 11.9667 | 1 | 0 |   |   |   |
| 031 | AZ | 3.95 |   | 19.1333 | 1 | 1 |   |   |   |
| 032 | AZ | 21.45 |   |   | 1 | 1 |   |   |   |
| 033 | AZ |   |   | 10.2833 | 1 | 0 |   |   |   |
| 034 | AZ | 9.5333 | 20.6833 |   | 1 | 1 |   |   |   |
| 035 | AZ | 82.0833 |   | 17.8333 | 1 | 0 |   |   |   |
| 036 | AZ | 20.15 |   |   | 1 | 1 |   |   |   |
| 037 | AZ | 6.75 | 51.45 |   | 1 | 1 |   |   |   |
| 038 | AZ | 67.0833 |   |   | 0 | 0 |   |   |   |
| 039 | AZ |   |   |   | 0 | 0 |   |   |   |
| 040 | AZ | 2.5 | 14.15 |   | 1 | 1 |   |   |   |
| 041 | AZ | 10.9333 | 44.9667 | 18.3 | 1 | 1 |   |   |   |
| 042 | AZ |   |   | 22.5667 | 1 | 0 |   |   |   |
| 043 | AZ |   | 10.3667 |   | 1 | 1 |   |   |   |
| 044 | AZ | 18.5667 |   | 26.6 | 1 | 1 |   |   |   |
| 045 | AZ | 16.1667 | 32.6833 |   | 1 | 1 |   |   |   |
| 046 | AZ | 23.4333 | 10.7667 | 8.3833 | 1 | 1 |   |   |   |
| 047 | AZ | 15.35 |   | 13.1667 | 1 | 1 |   |   |   |
| 048 | AZ | 20.4667 | 40.9333 | 12.7833 | 1 | 1 |   |   |   |
| 049 | AZ | 4.4833 |   | 22.5333 | 1 | 1 |   |   |   |
| 050 | AZ |   |   | 15.55 | 1 | 0 |   |   |   |
| 051 | AZ | 28 |   | 21.1833 | 1 | 1 |   |   |   |
| 052 | AZ |   |   | 24.25 | 1 | 0 |   |   |   |
| 053 | AZ | 13.8833 | 53.8333 |   | 1 | 1 |   |   |   |
| 054 | AZ | 21.65 | 7.7167 | 3.5667 | 1 | 1 |   |   |   |
| 055 | AZ |   | 61.4333 |   | 0 | 0 |   |   |   |
| 056 | AZ | 22.1667 | 55.3667 |   | 1 | 1 |   |   |   |
| 057 | AZ | 23.1 |   |   | 1 | 1 |   |   |   |

… (74 more rows in the original file)

**Sheet: Repeat orders**

| The 214 repeated orders: who or what sent them twice |   |   |   |   |
|---|---|---|---|---|
| Two explanations were offered in the hot wash: operators keyed orders in again, or the system sent them again. Each test below separates the two. |   |   |   |   |
| No. | Test | Result | Expected if re-sent by system | What it shows |
| 1 | Receipts in the file | 985 |   | Two batches: 762 before the cut, 223 after recovery |
| 2 | Different order numbers | 771 |   | 771 |
| 3 | Order numbers received twice | 214 |   | Matches the 214 removed by hand (03 R057; 04 C12) |
| 4 | OrderPoint came back to (last commit, Phoenix) | 2026-06-20 05:11 |   | 07, PROMOTED row |
| 5 | WMS came back to (last commit, Phoenix) | 2026-06-20 05:57 |   | 07, PROMOTED row |
| 6 | Gap between the two, minutes | 46 | More than 0 | OrderPoint had forgotten 46 minutes of work that WMS remembered |
| 7 | First release time of the earliest repeated order | 2026-06-20 05:12 | Just after C8 | 05:12:02, the first order after the 05:11 cut |
| 8 | Orders first released after OrderPoint's last commit | 214 | 214 | Every order in the gap |
| 9 | Of those, how many came twice | 214 | 214 | All of them |
| 10 | Orders released before that commit that came twice | 0 | 0 | None. A person re-keying would not stop exactly at the commit |
| 11 | Receipts created by anyone other than the interface account | 0 | 0 | No operator created any order |
| 12 | Last receipt in the second batch | 2026-06-20 11:09 |   | 11:09:29. Scanners began coming on at 11:10 (04 C09), after the repeats were already in |
| 13 | Cases on the repeated orders | 29478 |   | Extra stock that would have been picked and shipped |
| 14 | New, genuine orders in the second batch | 9 |   | 9 |
| 15 | Hours of work for one crew at the normal 1,200 an hour | 24.565 |   | 01 section 4 gives the normal rate |
|   | Conclusion |   |   | The interface sent them again. OrderPoint came back 46 minutes behind WMS, did not know those orders had gone, and released them a second time. The DC operators did nothing wrong (also 04 C11: WMS has no screen for keying orders). |

**Sheet: DC and temperatures**

| DC picking rate and hand-recorded temperatures |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Store times are as written off the store clock. Store 112 in Albuquerque is one hour ahead of Phoenix. |   |   |   |   |   |   |   |   |
| Reading | Time (PHX) | Cases an hour | Pct of 1,200 | At or above 50 pct? | Source |   |   |   |
| 1 | 12:23 | 455 | 0.3792 | No | 04 C14 |   |   |   |
| 2 | 12:38 | 612 | 0.51 | Yes | 04 C15 |   |   |   |
| 3 | 12:53 | 690 | 0.575 | Yes | 04 C16 |   |   |   |
| 4 | 13:08 | 748 | 0.6233 | Yes | 04 C17 |   |   |   |
| The rate was read every 15 minutes, so the crew crossed 600 at some moment between 12:23 and 12:38. The later time is used. |   |   |   |   |   |   |   |   |
| Site | First reading, as written | Clock | Second reading, as written | First reading (PHX) | From loss | Within 1 hour? | Minutes to second reading | Note |
| DC Tolleson | 06:31 | Phoenix | 07:30 | 06:31 | 0:31:00 | Yes | 59 | 04 C02, C03. 14 zones, hourly after that, also during the hold |
| 014 Glendale | 06:38 | Phoenix | 07:36 | 06:38 | 0:38:00 | Yes | 58 |   |
| 031 Mesa | 06:44 | Phoenix | 07:45 | 06:44 | 0:44:00 | Yes | 61 | One minute over the hour between readings |
| 047 Tempe | 06:52 | Phoenix | 07:50 | 06:52 | 0:52:00 | Yes | 58 |   |
| 066 Tucson | 06:55 | Phoenix | 07:52 | 06:55 | 0:55:00 | Yes | 57 |   |
| 088 Yuma | 08:21 | Phoenix | 09:20 | 08:21 | 2:21:00 | No | 59 | 04 D03. Log pack still wrapped in the office |
| 112 Albuquerque | 07:49 | Albuquerque | 08:45 | 06:49 | 0:49:00 | Yes | 56 | As written, looks late. On the Phoenix clock it is 06:49 |
| Stores within 1 hour |   |   |   |   |   | 5 |   |   |

**Sheet: 2025 actions**

| Corrective actions from 2025: did the closed ones hold up? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Status on 12 June 2026 from file 11. The last columns are the test against what happened on 20 June. |   |   |   |   |   |   |   |
| Ref | Area | Action | Status | Closed on the basis of | Shown on 20 June? | What we saw | Source |
| CA-25-01 | Payments | Run ABQ node live alongside CH1 | Closed | Change CHG-30882, node live | Confirmed | Cards back in 17 minutes with no operator | 03 S001; 04 D table |
| CA-25-02 | Network | Script the config load | Closed | Script in repository | Confirmed | Network up in 17 minutes, no typing | 03 R010; 04 B05 |
| CA-25-03 | Command | Confirm delegation of authority to declare | Closed | Delegation letter signed and filed | Did not hold up | Letter says "in the absence of". The alternate was not willing to act on it. Declaration took 91 minutes, 7 longer than in 2025 | 04 A09 to A12 |
| CA-25-04 | DC | Add ABQ profile to all scanners | Closed | Profile pushed | Confirmed | 44 of 44 scanners connected first time | 03 R056; 04 C09 |
| CA-25-05 | Stores | Send log pack to all stores | Closed | 131 packs shipped | Did not hold up | Five of six stores used it. At 088 the pack was still wrapped and the shift lead had not heard of it | 04 D03, D table |
| CA-25-06 | Pharmacy | Downtime card at each pharmacy | Closed | Cards delivered | Confirmed | Used correctly in all six | 04 D02 |
| CA-25-07 | Identity | Put sealed copy in ABQ safe | Closed | Envelope placed in safe 6 Nov | Did not hold up | Credential rejected three times. It changes every 90 days and the envelope had not | 04 B09, B10; 03 R020 |
| CA-25-08 | DR | Printed runbook at ABQ | Closed | Two binders at ABQ | Confirmed | Used all day. The deputy took over from it | 04 B04, B20 |
| CA-25-09 | Stores | Refresh store contact list | Closed | List reloaded to BeaconCall | Did not hold up | 62 percent by mobile, 82 percent by any route, against 90 | 06 |
| CA-25-10 | Pharmacy | Have claims endpoint set up ahead of time | Open | Due 31 March 2026, waiting on vendor paperwork | Open, and it mattered | Vendor took 101 minutes | 03 R034 |
| CA-25-11 | DR | Rehearse failback | Closed | Added to 2026 exercise scope | Not tested | Dropped for time | 02 no. 35 to 37; 03 R090 to R092 |
| CA-25-12 | Payroll | Payroll to check one pay group | Closed | Added to 2026 exercise scope | Not tested | Dropped. No payroll staff on the bridge | 02 no. 31; 03 R077 |
|   |   |   |   | Closed actions | 11 |   |   |
|   |   |   |   | Confirmed | 5 |   |   |
|   |   |   |   | Did not hold up | 4 |   |   |
|   |   |   |   | Not tested | 2 |   |   |

**Sheet: Engineer days**

| What fits before the freeze, and what waits |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Days and elapsed weeks are the owning teams' own estimates from file 11. Start and finish dates are proposals. Put 1 or 0 in the yellow column to try another mix. |   |   |   |   |   |   |   |   |   |
| Ref | Idea | Owner team | Engineer-days | Before freeze? (1/0) | Days used | Elapsed weeks | Start | Finish | Decision and why |
| A15 | Provider technicians do the first network and storage steps | DR Lead | 4 | 1 | 4 | 5 | 2026-08-03 | 2026-09-04 | First. Without it the 6.5 hour drive decides everything |
| A03 | Offline credential store at ABQ | Identity Eng | 12 | 1 | 12 | 5 | 2026-08-03 | 2026-09-04 | First. Without it recovery stops at sign-on |
| A02 | Triggers for declaring, standing authority for duty manager | Business Continuity | 0 | 1 | 0 | 4 | 2026-07-23 | 2026-08-21 | First. Saves up to 46 minutes on every process, no engineer time |
| A08 | Manager mobiles first, live call test each quarter | Store Ops | 2 | 1 | 2 | 4 | 2026-08-03 | 2026-08-28 | Before freeze |
| A06 | Standby claims endpoint set up ahead | App Support | 5 | 1 | 5 | 6 | 2026-08-03 | 2026-09-11 | Before freeze. Overdue from 2025. Flash storage is worth little until this is done |
| A05 | Order interface rejects repeats, compare step in runbook | Integration | 6 | 1 | 6 | 4 | 2026-08-24 | 2026-09-18 | Before freeze. Stops the fault that doubled 214 orders |
| A14 | Own bandwidth for RxCore logs in the morning batch | Network Eng | 8 | 1 | 8 | 6 | 2026-08-17 | 2026-09-25 | Before freeze. Pharmacy data was 22 minutes old against 15. First to give up if days are lost |
| A12 | Payroll restore and check of one pay group | Human Resources | 2 | 1 | 2 | 2 | 2026-09-14 | 2026-09-25 | Before freeze |
| A10 | Retest of pharmacy and DC recovery | Business Continuity | 10 | 1 | 10 | 3 | 2026-09-21 | 2026-10-11 | Before freeze. The only proof that the rest worked |
| A11 | Failback rehearsal, full weekend | DR Lead | 18 | 0 | 0 | 6 |   |   | Waits. First job in January |
| A01 | Flash storage for RxCore | DR Lead | 42 | 0 | 0 | 10 |   |   | Waits. Decide after the retest |
| A04 | OrderPoint and WMS as one consistency group | Storage Eng | 22 | 0 | 0 | 8 |   |   | Waits. A05 covers the fault meanwhile. Decide after the retest |
| A07 | Standby for store desk lines at ABQ | Network Eng | 30 | 0 | 0 | 14 |   |   | Waits. Mobiles first (A08) is cheaper |
| A13 | ColdWatch live at both sites | Facilities Sys | 25 | 0 | 0 | 12 |   |   | Waits. A paper log meets the BIA |
| A09 | Refresher training for DC operators on order entry | DR Lead | 0 | 0 | 0 | 3 |   |   | Do not do. Operators did not key the orders |
|   | All ideas, engineer-days |   | 186 |   |   |   |   |   |   |
|   | Chosen before the freeze |   | 49 |   |   |   |   |   |   |
|   | Free 3 August to 29 October (file 11) |   | 60 |   |   |   |   |   |   |
|   | Held in reserve |   | 11 |   |   |   |   |   |   |
|   | Chosen work due by 25 September (all but the retest) |   | 39 |   |   |   |   |   |   |
|   | Pool by 25 September if spread evenly (54 of 88 days) |   | 36.8182 |   |   |   |   |   |   |
|   | Free 5 January to 31 March 2027, provisional (file 11) |   | 75 |   |   |   |   |   |   |
|   | January choice 1: failback and flash storage |   | 60 |   |   |   |   |   |   |
|   | January choice 2: failback and consistency group |   | 40 |   |   |   |   |   |   |
|   | All three |   | 82 |   |   |   |   |   |   |
|   | Failback needs, planned minutes (R090 to R092) |   | 210 |   |   |   |   |   | 03 planned\_min |
|   | Time the plan left for it, 14:00 to 16:30 |   | 150 |   |   |   |   |   | 02 no. 35 and no. 38, planned times |

… (6 more sheets in the original file: Against 23 June, Events and feedback, Runbook log, Alert raw, Lag raw, Orders raw)
