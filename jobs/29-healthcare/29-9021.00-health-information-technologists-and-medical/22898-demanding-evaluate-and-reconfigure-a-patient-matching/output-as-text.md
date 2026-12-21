# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Patient\_index\_memo\_2026-03-19.docx

[Open the file](output/Patient_index_memo_2026-03-19.docx) · Word document, 65 KB

**To:** Robert Hoffman, CIO, and the IT Steering Committee  
**From:** Health Information Management  
**Date:** March 16, 2026, for decision on March 19

#### Recommendation

**Buy four things for \$138,500 of the \$140,000:** the Corvane 8.1 upgrade, the dental merge listener, the online booking search, and 1,000 hours of contract chart reviewers. Do not buy RefMatch, and do not fund front desk retraining from this money.

**Load our settings, not Corvane's, with automatic merging switched off.** It goes on when three things are done, June 8 at the earliest: the pharmacy link is corrected, the dental link is working, and Dr. Martinez has seen 3,000 of our own pairs read with none wrong.

**We will not reach 1.0% by October 2. We expect about 1.6%,** and between 1.3% and 1.9% if automatic merging passes its test. About one duplicate in eight is so different from its twin chart that no Corvane setting shows it to us, and more money would not change that.

#### One thing that cannot wait for the 19th

Since the evening of November 14, when the ScriptLine link was rebuilt, our merge messages to the pharmacy appear to carry the two chart numbers the wrong way round. All five we could check since then are reversed; the three before it are right. Those patients' medications are probably filed under the number we retired. That is up to **1,201 patients** to February 27, and more since. ScriptLine answers "accepted" either way, so nothing warned us.

We ask that merging of pharmacy patients stop today, that Raul confirm the fault, correct the link and resend those merges, and that Dr. Martinez decide what prescribers and the pharmacy should be told meanwhile.

#### Why not Corvane's settings

The software gives each pair of charts points for every detail that agrees and merges those above a chosen score. Corvane proposes a score of 85 with everything else as it comes from the factory.

|                                             | **Corvane's settings** | **Our settings**                      |
|---------------------------------------------|------------------------|---------------------------------------|
| Merged without anyone looking               | 19,140                 | about 29,600                          |
| Wrong, in the sample our team read          | 8 of 480               | 0 of 1,353                            |
| Wrong per 1,000 (Dr. Martinez's limit is 1) | about 16               | not proved yet; could be as high as 2 |
| Wrong merges to expect                      | about 300              | about 32 at most, if the limit is met |

**The 99.2% in the proposal is too generous.** Corvane's staff read half of those pairs and found no errors in 480. Our team read the other half, picked at random, and found 8. All eight are twins or other siblings with the same birth date. Four that Corvane called one person have different first names and different Medicaid numbers.

**Ours are safer and also merge more.** They ignore details that are not really the patient's, such as 999-99-9999, a clinic's own phone number, a farm camp address or a January 1 birth date. They send possible twins, and every confidential, substance use, legal hold or adoption chart, to a person. They also recognize that Garcia and Garcia Lopez may be one family name. With those in place the score can drop to 64, which means name, birth date, sex and a phone or address all agree, or something at least as strong.

#### Where we will be on October 2

|                                                                                                   | **Duplicate charts** |
|---------------------------------------------------------------------------------------------------|----------------------|
| In the index on February 1 (10.3% of records; Corvane's 8.6% counts only what its settings found) | 44,400               |
| New ones before October 2, after the booking search prevents about 600                            | \+ 3,900             |
| Merged automatically, from June 8                                                                 | \- 30,800            |
| Merged by our team and the contract reviewers                                                     | \- 10,900            |
| **Left in the extract: 6,000 the software never shows us, and 600 we will not get to**            | **6,600, or 1.6%**   |

Corvane's own count that day will show about 0.1%, because it leaves out what it cannot find. We should give Brightwater both figures and not claim the target is met. Other ways this could go:

| **Course**                                                  | **October 2** | **What comes with it**                                                           |
|-------------------------------------------------------------|---------------|----------------------------------------------------------------------------------|
| **Recommended**                                             | **1.6%**      | **\$138,500; meets the 1 in 1,000 limit or stays off**                           |
| Our test forces a stricter score of 75                      | 3.3%          | About 8,100 more pairs need a person, with no money left for them                |
| Automatic merging is never approved                         | 8.1%          | Reviewers alone cannot catch up                                                  |
| Corvane's proposal, taking its RefMatch claim at face value | 2.7%          | About 300 wrong merges; \$26,422 over the limit; pharmacy and dental left behind |
| Carry on as now                                             | 9.2%          | New duplicates arrive at about 130 a week; version 7.4 loses support December 31 |

#### What to pay for

| **Request**           | **Cost**      | **Answer** | **Why**                                                                                                                                                                                                                                                                                           |
|-----------------------|---------------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Corvane 8.1           | \$46,000      | Yes        | Needed for any automatic merging, and Brightwater will keep using Corvane.                                                                                                                                                                                                                        |
| Dental merge listener | \$21,500      | Yes        | Three merges in ten involve a dental chart. Without it we would hand Jamal's clerk about 9,200 more to key by hand, over four years of work.                                                                                                                                                      |
| Online booking search | \$27,000      | Yes        | Online booking opens 15% of new charts and 46% of new duplicates. This is the only request that stops them at the source: about 1,900 a year.                                                                                                                                                     |
| Contract reviewers    | \$44,000      | Yes        | 1,000 hours at \$44, June to September. They close about 7,400 pairs the software must not decide.                                                                                                                                                                                                |
| **Total**             | **\$138,500** |            | **\$1,500 left unspent**                                                                                                                                                                                                                                                                          |
| RefMatch              | \$120,422     | No         | With 8.1 it breaks the limit by itself. It merges charts nobody reads, and its 71% comes from insured adults. Only 11% of Corvane's review pairs are adults with a usable SSN on both charts; 23% are children. Reading the whole list once costs about \$71,000; RefMatch is charged every year. |
| Front desk retraining | \$24,000      | Not now    | The front desk has the lowest duplicate rate of any route.                                                                                                                                                                                                                                        |

**Duplicates found for every 100 new charts opened in 2025, by how the chart was opened**

(picture: Bar chart: online booking 33, mobile unit 11, hospital referral feed 10, call center 7, front desk 6 duplicates per 100 new charts)

Ethan is right that Plant City Main has the most duplicates, but it also opens the most charts. We closed 19 duplicates there per 100 new charts against 18 across all sites, and every site falls between 16 and 20. Online booking links a patient to a chart only when name, birth date and phone match exactly; otherwise it opens a new one.

#### What has to happen before anything merges on its own

| **By**    | **Step**                                                                                                                                   | **Who**             |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| March 20  | Order 8.1, the dental listener and the booking search. Corvane starts repeating the February test with our settings, free; result March 27 | Robert, Jamal, Raul |
| May 1     | 8.1 installed, automatic merging off                                                                                                       | Joe Nichols         |
| May 8     | **Pharmacy link corrected** and past merges resent, before the message archive starts to expire on May 13                                  | Raul                |
| May 15    | **Our team reads 3,000 pairs** the software would have merged. One wrong, and merging stays off until we fix the cause and test again      | Duane's team        |
| May 29    | **Dental listener live.** Dr. Martinez signs the test result, or sends it back                                                             | Jamal, Dr. Martinez |
| June 5    | Test merges looked up in all five clinical systems: pharmacy, dental, lab, portal, health information exchange                             | Raul, HIM           |
| June 8    | Merging switched on at 100 a night, then 1,300 from June 11. The lab can take 1,500                                                        | Yuki                |
| October 2 | Extract                                                                                                                                    | Robert              |

The limit matters because undoing a merge restores our two charts but tells no other system; each mistake has to be put right by hand in all five. The state immunization registry takes no merge messages from us and matches patients itself, so it falls outside what we can promise.

#### What we give up

- **The 1.0% target.** About 2,400 duplicates above it go to Brightwater and we clean them up afterwards, mostly as patients come in.

- **Three weeks.** Corvane proposed merging on May 16; we say June 8.

- **Seven weeks of backlog work.** Our team closes no pairs from March 30 to May 15 while it reads the test sample.

- **A slightly lower October figure.** Spending the booking search money on reviewers would give 1.5%. That lead would be gone by the end of the year, because the duplicates keep coming.

#### What we are least sure of

- **How many duplicates go unseen.** We judged it from 400 that clinic staff happened to find. The true number could be higher, and so could the October rate.

- **Passing the test first time.** Even software ten times better than the limit has a one in four chance of failing on a single pair. A second test would move the start to early July.

- **The booking search.** We assumed it stops 60% of online duplicates. Nobody has measured that here.

- **The privacy office.** About 1,800 pairs carry a chart flag and need its agreement. We have not yet asked whether it has the time.

#### Decisions for March 19

1.  Approve \$138,500 for the four items above; decline RefMatch and retraining.

2.  Sign for 8.1 only, with our settings sheet and automatic merging off.

3.  Agree that merging starts only when the pharmacy, the dental link and Dr. Martinez's test are all done.

4.  Accept about 1.6% on October 2 as the planning figure.

The workbook has the settings sheet, the analysis behind each number and the dated plan.

## Patient\_index\_workbook\_2026-03-19.xlsx

[Open the file](output/Patient_index_workbook_2026-03-19.xlsx) · Excel workbook, 571 KB

**Sheet: Start here**

| Patient index clean-up: workbook for HIM's recommendation of March 19, 2026 |   |   |
|---|---|---|
| Goes with the memo to Robert Hoffman and the IT Steering Committee |   |   |
| Key figure | Value | How to read it |
| Duplicate rate expected October 2 | 0.0158 | Between 1.3% and 1.9% in the good and bad cases. Target 1.0%. |
| Duplicates on February 1 | 44442.7 | About 10.3% of person records. Corvane reports 8.6%, which leaves out what its settings do not find. |
| merged automatically | 29553.6 | Once proved and switched on |
| needing a person | 9555.88 | HIM and contract reviewers |
| never listed by any setting | 5333.12 | That alone is 1.2% of records, which is why 1.0% is out of reach |
| Wrong merges per 1,000 at Corvane's settings | 15.7872 | Limit is 1 |
| Wrong in sample at our settings | 0 | In 1,353 pairs HIM read. Promising, not yet proof |
| Money to spend | 138500 | Of \$140,000 |
| Sheets |   |   |
| Sheet | For | What is in it |
| Settings | Corvane | Load as it stands. Merging is off. Send this sheet alone |
| Settings explained | Everyone | The reason for each setting, the switch-on changes, and what was left out |
| Landing Oct 2 | Duane, committee | The October figure, step by step, in eight cases |
| Requests and money | Committee | Each request, in or out, and the total |
| Work plan | Everyone | Dated tasks with people, hours, dollars and the three gates |
| Week by week | Duane | Hours and spending each week |
| Proof test | Dr. Martinez | What has to be shown before anything merges on its own |
| Accuracy results | Duane | Wrong merges by threshold and by setting |
| Missed duplicates | Duane | What the software does not find |
| Where they come from | Ethan, Duane | New duplicates by route and by site |
| Systems | Raul, Jamal | Which systems follow a merge, and the pharmacy problem |
| Rules | Duane | Points and switches. Change a yellow cell and the results follow |
| Pair data, Ticket data | Duane | The 2,400 pairs and 400 tickets as codes. No names or chart numbers |
| What was assumed |   |   |
| 1. The 400 clinic tickets stand for all our duplicates. They are the ones people noticed, so the number missed could be higher. |   |   |
| 2. For pairs at 85 and over only HIM reads are used, not Corvane's. |   |   |
| 3. New charts and duplicates keep coming at the 2025 rate. |   |   |
| 4. The booking search stops 60% of online duplicates. Nobody has measured it here; the cases use 40% to 80%. |   |   |
| 5. Contract reviewers close 7.5 pairs an hour, as ours do, after a half-speed first week. In 2024 they did. |   |   |
| 6. The order goes in on March 20, and vendors meet their quoted lead times. |   |   |
| 7. The pharmacy correction needs our time only. ScriptLine accepts a second, corrected merge message for the same patient. |   |   |
| 8. The DentaWorks listener can take the Friday-list backlog as messages. Jamal to confirm with the vendor before ordering. |   |   |
| 9. Brightwater counts duplicates as surplus charts over person records, as Corvane does. |   |   |

**Sheet: Settings**

| SETTING | FIELD | VALUE |
|---|---|---|
| BLOCKING\_PASSES |   | P1, P2, P3, P4, P5 |
| DEFAULT\_VALUES | SSN | 999-99-9999 |
| DEFAULT\_VALUES | SSN | 000-00-0000 |
| DEFAULT\_VALUES | SSN | 123-45-6789 |
| DEFAULT\_VALUES | SSN | 111-11-1111 |
| DEFAULT\_VALUES | SSN | 078-05-1120 |
| DEFAULT\_VALUES | DOB | 1900-01-01 |
| DEFAULT\_VALUES | FIRST | BABYGIRL |
| DEFAULT\_VALUES | FIRST | BABYBOY |
| DEFAULT\_VALUES | FIRST | BABY GIRL |
| DEFAULT\_VALUES | FIRST | BABY BOY |
| DEFAULT\_VALUES | PHONE | 8135550100 |
| DEFAULT\_VALUES | PHONE | 8135550103 |
| DEFAULT\_VALUES | PHONE | 8135550106 |
| DEFAULT\_VALUES | PHONE | 8135550109 |
| DEFAULT\_VALUES | PHONE | 8135550112 |
| DEFAULT\_VALUES | PHONE | 8135550115 |
| DEFAULT\_VALUES | PHONE | 8135550118 |
| DEFAULT\_VALUES | PHONE | 8135550121 |
| DEFAULT\_VALUES | PHONE | 8135550124 |
| DEFAULT\_VALUES | PHONE | 8135550127 |
| DEFAULT\_VALUES | PHONE | 8135550130 |
| DEFAULT\_VALUES | PHONE | 8135550133 |
| DEFAULT\_VALUES | PHONE | 8135550136 |
| DEFAULT\_VALUES | PHONE | 8135550139 |
| DEFAULT\_VALUES | PHONE | 8135550142 |
| DEFAULT\_VALUES | PHONE | 8135550145 |
| DEFAULT\_VALUES | PHONE | 8135550148 |
| DEFAULT\_VALUES | PHONE | 8135550151 |
| DEFAULT\_VALUES | PHONE | 8135550154 |
| DEFAULT\_VALUES | PHONE | 8135550157 |
| DEFAULT\_VALUES | PHONE | 3525550160 |
| DEFAULT\_VALUES | PHONE | 8135550163 |
| DEFAULT\_VALUES | PHONE | 3525550166 |
| DEFAULT\_VALUES | PHONE | 8135550169 |
| DEFAULT\_VALUES | PHONE | 8635550172 |
| DEFAULT\_VALUES | PHONE | 8635550175 |
| DEFAULT\_VALUES | PHONE | 8635550178 |
| DEFAULT\_VALUES | PHONE | 8635550181 |
| DEFAULT\_VALUES | PHONE | 8635550184 |
| DEFAULT\_VALUES | PHONE | 8635550187 |
| DEFAULT\_VALUES | PHONE | 8135550190 |
| DEFAULT\_VALUES | ADDRESS | HOMELESS |
| DEFAULT\_VALUES | ADDRESS | GENERAL DELIVERY |
| DEFAULT\_VALUES | ADDRESS | 4410 HARVEST CAMP RD |
| DEFAULT\_VALUES | ADDRESS | 15990 BALM RIVERVIEW RD |
| DEFAULT\_VALUES | ADDRESS | 3630 N 50TH ST |
| DEFAULT\_VALUES | ADDRESS | 2217 STRAWBERRY LOOP |
| DEFAULT\_VALUES | ADDRESS | 1405 N FLORIDA AVE |
| DEFAULT\_VALUES | ADDRESS | 6112 CITRUS GROVE LN |
| DEFAULT\_VALUES | ADDRESS | 3005 SAM ALLEN RD |
| DEFAULT\_VALUES | ADDRESS | 702 COLLEGE AVE E LOT |
| DEFAULT\_VALUES | ADDRESS | 38200 TRILBY RD |
| DEFAULT\_VALUES | ADDRESS | 801 W LUTZ LAKE CAMP |
| DOB\_JAN1 |   | PARTIAL |
| COMPOUND\_SURNAME |   | ON |
| MULTIPLE\_BIRTH\_GUARD |   | C |
| AUTO\_HOLD\_FLAGS |   | P2, CNF, LGL, ADP |
| REVIEW\_FLOOR |   | 55 |

… (4 more rows in the original file)

**Sheet: Settings explained**

| Why each setting |   |   |   |   |
|---|---|---|---|---|
| The Settings sheet is laid out as section 8 of the guide asks: one row per setting, one row per default value. Send Corvane that sheet only. |   |   |   |   |
| Setting | Our value | Corvane default | Why | Evidence |
| BLOCKING\_PASSES | P1, P2, P3, P4, P5 | P1, P2, P3 | Two charts are only compared if a pass brings them together. P4 (first name and birth date) catches changed and compound surnames. P5 (Medicaid ID) catches wrong birth dates. Five is the limit. | Of 400 known duplicates the default finds 315 and ours 352. No other set of five finds more. |
| DEFAULT\_VALUES: SSN | 5 numbers | Empty | Typed when there is no number. Two strangers with 999-99-9999 score +40 for sharing it. | 15,103 records carry one. 5 of the 8 wrong pairs at 85 and over are siblings sharing one. The other 3 are siblings with consecutive real SSNs, which the twins guard catches. |
| DEFAULT\_VALUES: DOB | 1900-01-01 | Empty | Stands for "unknown". | 522 records. |
| DEFAULT\_VALUES: FIRST | 4 baby names | Empty | BABYBOY and the like are not names. All four spellings are needed because values must match exactly. | 2,869 records. |
| DEFAULT\_VALUES: PHONE | 31 clinic numbers | Empty | Desks enter the clinic's own number when the patient has none. | Main numbers of all 31 sites; each is on 82 to 655 records. |
| DEFAULT\_VALUES: ADDRESS | 12 addresses | Empty | HOMELESS, GENERAL DELIVERY, and camps, shelters and group addresses shared by many people. | Each is on 139 to 1,431 records. The next most common address is on 4. |
| DOB\_JAN1 | PARTIAL | FULL | 1 January is used when the birth date is not known. FULL gives two strangers full credit for it. | Without it, 4 wrong pairs in the sample would merge at 64. |
| COMPOUND\_SURNAME | ON | OFF | GARCIA and GARCIA LOPEZ otherwise count as different surnames. | Corvane counts 799 more pairs listed with it on. |
| MULTIPLE\_BIRTH\_GUARD | C | OFF | Sends possible twins to a person. B lets through twins with the same first name. A also lets through similar names and unnamed babies. | At 64: OFF 57 wrong, A 13, B 2, C 0. |
| AUTO\_HOLD\_FLAGS | P2, CNF, LGL, ADP | Empty | Substance use program, confidential, legal hold and adoption charts are never merged without the privacy office. | Duane's notes. About 4% of listed pairs. |
| REVIEW\_FLOOR | 55 | 55 | Already as low as the software allows. | Lower scores cannot be listed at all. |
| AUTO\_ENABLED | NO | NO | Stays NO until the three gates in the Work plan are met. | Dr. Martinez's condition. |
| AUTO\_THRESHOLD | 64 | 85 | Name, birth date, sex and an address or phone all agree, or something at least as strong. With the settings above, 64 is safer than 85 was without them, and it merges more. | 0 wrong in 1,353 HIM-read pairs, against 8 in 480 at Corvane's settings. |
| AUTO\_NIGHTLY\_MAX | 1300 | 0 (no limit) | The lab takes 1,500 merges a night. 1,300 leaves room for about 120 a day done by hand. No limit would send 19,000 or more over one weekend. | Interface inventory, BAYREFLAB. |
| SNAPSHOT\_DAYS | 180 | 30 | The longest undo period there is. June merges can be undone until December, after the move to Brightwater. | Guide, section 5. |
| Changes on the day merging is switched on (not before) |   |   |   |   |
| Setting | New value | When | Why | Who says so |
| AUTO\_NIGHTLY\_MAX | 100 | Jun 8, 2026 | A small first batch to check in all five systems next morning | Gates signed |
| AUTO\_ENABLED | YES | Jun 8, 2026 | Starts with the nightly run | Dr. Martinez and Robert Hoffman |
| AUTO\_NIGHTLY\_MAX | 1300 | Jun 11, 2026 | After three clean mornings | Yuki Nakamura |
| Left out on purpose |   |   |   |   |
| Value | Records | Field | Why it is not on the sheet | What to do |
| Numbers starting with 9 (4th and 5th digits 70 to 99) | 5,572 | SSN | These are taxpayer numbers (ITINs). Nearly every one belongs to a single person, so they help find duplicates. The software also takes no wildcards. | Nothing |
| 8131669765 and 8130372799 (scrambled) | 380 and 330 | PHONE | Far too common to be personal numbers, but our copy has scrambled digits, so these would match nothing if loaded. | Raul to look up the real numbers by March 19. If found, add two PHONE rows before the repeat test. Results do not change without them. |
| 49 phones on 25 to 63 records (scrambled) | about 2,100 | PHONE | Nearly all are on camp addresses, so probably crew phones. Listing them would weaken the twins guard: it needs a phone or address match, and the camp address is already taken out. | Leave out. The sample shows no wrong merges without them. |
| 1 January in other years | about 7,800 in the top 39 | DOB | DOB\_JAN1 deals with these and keeps the year. | Nothing |
| Common names, Medicaid IDs |   | FIRST, MEDICAID | Real values. No Medicaid ID is on more than 2 records. | Nothing |
| Assumed: SSNs are loaded with dashes, as they appear in the index count. The guide gives formats for dates and phones but not SSN; Joe Nichols should confirm when he receives the sheet. |   |   |   |   |

**Sheet: Landing Oct 2**

| Where the duplicate rate lands on October 2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each column is one case, worked from top to bottom. Yellow cells are assumptions; the rest are formulas or linked results. |   |   |   |   |   |   |   |   |   |
| The good and bad cases assume the proof test is passed first time. The next columns show what happens if it is not. |   |   |   |   |   |   |   |   |   |
|   | Recommended | If most goes well | If most goes badly | Reviewers, no booking search | Threshold has to rise to 75 | Automatic merging never approved | Corvane's proposal | Carry on as now on 7.4 | Where it comes from |
| Start: 1 February |   |   |   |   |   |   |   |   |   |
| Person records | 431620 | 431620 | 431620 | 431620 | 431620 | 431620 | 431620 | 431620 | Test run R0206 |
| Duplicates in the test run list, corrected | 34998.6 | 34998.6 | 34998.6 | 34998.6 | 34998.6 | 34998.6 | 34998.6 | 34998.6 | Accuracy results, table 2 |
| Share of real duplicates that list catches | 0.7875 | 0.7875 | 0.7875 | 0.7875 | 0.7875 | 0.7875 | 0.7875 | 0.7875 | 400 clinic tickets |
| Real duplicates | 44442.7 | 44442.7 | 44442.7 | 44442.7 | 44442.7 | 44442.7 | 44442.7 | 44442.7 | Row 7 / row 8 |
| Share that can be listed in this case | 0.88 | 0.9083 | 0.8445 | 0.88 | 0.88 | 0.88 | 0.7875 | 0.7875 | Tickets: 352 of 400 under our settings, 315 under Corvane's. Good and bad cases use the 95% range |
| merged automatically (first 3 passes) | 26998.2 | 26998.2 | 26998.2 | 26998.2 | 20724.6 | 26998.2 | 18837.8 | 18837.8 | Accuracy results, table 3. Corvane: 19,140 less wrong merges |
| added by passes P4, P5 and compound surnames | 2555.45 | 2555.45 | 2555.45 | 2555.45 | 1555.49 | 2555.45 | 0 | 0 | Tickets, scaled to the list |
| Never listed | 5333.12 | 4076.05 | 6911.48 | 5333.12 | 5333.12 | 5333.12 | 9444.06 | 9444.06 | No setting reaches these |
| Needs a person | 9555.88 | 10812.9 | 7977.52 | 9555.88 | 16829.4 | 9555.88 | 16160.8 | 16160.8 | The rest of what is listed |
| Can be merged automatically | 29553.6 | 29553.6 | 29553.6 | 29553.6 | 22280.1 | 29553.6 | 18837.8 | 18837.8 |   |
| Duplicate share of pairs needing a person | 0.8393 | 0.8393 | 0.8393 | 0.8393 | 0.9037 | 0.8393 | 0.9038 | 0.9038 | The others are twins, other people, or cannot be settled |
| New duplicates, 1 February to 2 October |   |   |   |   |   |   |   |   |   |
| Weeks | 34.7143 | 34.7143 | 34.7143 | 34.7143 | 34.7143 | 34.7143 | 34.7143 | 34.7143 |   |
| New duplicates a week | 129.337 | 109.937 | 148.738 | 129.337 | 129.337 | 129.337 | 129.337 | 129.337 | Where they come from. Plus or minus 15% in the good and bad cases |
| share never listed | 0.1936 | 0.1936 | 0.1936 | 0.1936 | 0.1936 | 0.1936 | 0.278 | 0.278 | By route, from the tickets |
| share merged automatically | 0.5511 | 0.5511 | 0.5511 | 0.5511 | 0.3096 | 0.5511 | 0.3886 | 0.3886 | Share of listed 2025 duplicates above the threshold and not held |
| share needing a person | 0.2553 | 0.2553 | 0.2553 | 0.2553 | 0.4968 | 0.2553 | 0.3334 | 0.3334 |   |
| New duplicates in all | 4489.86 | 3816.38 | 5163.33 | 4489.86 | 4489.86 | 4489.86 | 4489.86 | 4489.86 |   |
| Prevented by the booking search |   |   |   |   |   |   |   |   |   |
| Online booking duplicates a week | 60.3502 | 51.2977 | 69.4027 | 60.3502 | 60.3502 | 60.3502 | 60.3502 | 60.3502 | Where they come from |
| Weeks live before October 2 | 16 | 16 | 16 | 0 | 16 | 16 | 0 | 0 | 12 weeks from order on March 20 is June 12 |
| Share of online duplicates it stops | 0.6 | 0.8 | 0.4 | 0.6 | 0.6 | 0.6 | 0 | 0 | ASSUMED. In 63% of online tickets the birth date matches and both names match or nearly match |
| Prevented | 579.362 | 656.61 | 444.178 | 0 | 579.362 | 579.362 | 0 | 0 |   |
| Work done by people |   |   |   |   |   |   |   |   |   |
| HIM hours on review pairs to September 30 | 547 | 547 | 547 | 547 | 547 | 547 | 647 | 891 | Week by week. No proof test in the last two columns |
| Contract hours that count | 980 | 980 | 980 | 1593.64 | 980 | 980 | 0 | 0 | \$27,000 at \$44 in column E. Corvane's proposal leaves no money for reviewers |
| Pairs closed per hour | 7.5132 | 8.2646 | 6.7619 | 7.5132 | 7.5132 | 7.5132 | 7.5132 | 7.5132 | Duane's 12 weeks: 2,979 pairs in 396.5 hours |
| Pairs people can close | 11472.7 | 12620 | 10325.4 | 16083.1 | 11472.7 | 11472.7 | 4861.07 | 6694.3 |   |
| Duplicates merged by hand, February 1 to March 27 | 1248.67 | 1248.67 | 1248.67 | 1248.67 | 1248.67 | 1248.67 | 1248.67 | 1248.67 | Merge log for February, then four weeks at the usual pace. 87% of pairs closed are merges |
| End: October 2 |   |   |   |   |   |   |   |   |   |
| Never listed, still there | 5992.89 | 4583.85 | 7739.4 | 6154.57 | 5992.89 | 5992.89 | 10692.3 | 10692.3 | Less the 48 tickets our settings still miss, merged by hand |
| Automatic group still to merge | 0 | 0 | 0 | 0 | 0 | 30840.6 | 0 | 19910.5 | Zero once automatic merging has run |
| Duplicates needing a person | 10223 | 11255.5 | 8896.85 | 10397 | 18348.6 | 10223 | 4953.49 | 17081 | Corvane column takes RefMatch's 71% at face value |
| Pairs for people to read | 12179.7 | 13409.9 | 10599.8 | 12387 | 20303.8 | 43020.3 | 5480.46 | 38808.7 | Row 42 / row 16, plus row 41 |
| Pairs they get through | 11472.7 | 12620 | 10325.4 | 12387 | 11472.7 | 11472.7 | 4861.07 | 6694.3 |   |
| Share of the pile cleared | 0.942 | 0.9411 | 0.9741 | 1 | 0.5651 | 0.2667 | 0.887 | 0.1725 |   |
| Duplicates on the list, not reached | 593.432 | 663.021 | 230.239 | 0 | 7980.68 | 30112.7 | 559.837 | 30610.7 |   |
| Duplicates never listed | 5992.89 | 4583.85 | 7739.4 | 6154.57 | 5992.89 | 5992.89 | 10692.3 | 10692.3 |   |
| Duplicates in the extract | 6586.32 | 5246.87 | 7969.64 | 6154.57 | 13973.6 | 36105.6 | 11252.2 | 41303 |   |
| DUPLICATE RATE ON OCTOBER 2 | 0.0158 | 0.0126 | 0.0191 | 0.0148 | 0.033 | 0.0811 | 0.0268 | 0.0917 | Target 1.0% |
| Person records on October 2 | 415615 | 414949 | 416325 | 415183 | 423002 | 445134 | 420281 | 450332 | New charts at the 2025 rate, less merges |
| Rate if we count only what Corvane lists | 0.0014 | 0.0016 | 0.0006 | 0 | 0.0189 | 0.0676 | 0.0013 | 0.068 | What Corvane's own report would show. It leaves out row 47 |
| Duplicates above the 1.0% target | 2430.17 | 1097.38 | 3806.39 | 2002.74 | 9743.55 | 31654.2 | 7049.35 | 36799.7 |   |
| Wrong merges to expect | 32.0278 | 31.6567 | 32.399 | 32.0278 | 23.67 | 0 | 302.167 | 0 | Ours: at Dr. Martinez's limit of 1 per 1,000. Corvane: from HIM reads at 85 |
| Not counted: about 400 pairs in the February list that our readers could not settle. They stay as two charts until the patient comes in. Some will be duplicates; if all were, the rate would be 0.1 point higher. |   |   |   |   |   |   |   |   |   |
| About 1,800 of the pairs needing a person carry a chart flag (P2, CNF, LGL, ADP) and cannot be merged without the privacy office. If that office cannot keep pace, every 400 left adds 0.1 point. |   |   |   |   |   |   |   |   |   |

**Sheet: Requests and money**

| What to pay for |   |   |   |   |   |
|---|---|---|---|---|---|
| One-time limit \$140,000 to October 2. Quotes: CQ-11873, DW-2281, 26-0117, committee direction of 26 February. |   |   |   |   |   |
| Request | From | Cost | Decision | Why | What it does by October 2 |
| Corvane 8.1 upgrade | J. Nichols / R. Hoffman | 46000 | Buy | 7.4 loses support December 31 and Brightwater keeps Corvane as the index. Needed for any automatic merging. | Merges about two thirds of the duplicates without a reader, once proved. |
| Merge listener for DentaWorks | J. West | 21500 | Buy | 31% of merges involve a dental chart. The clerk clears 40 a week and is about 900 behind. Without the listener the committee's rule that every clinical system follows the merge cannot be met. | Takes about 9,200 dental merges that would otherwise be keyed by hand, more than four years of work. |
| Online booking: live index search | R. Gomez | 27000 | Buy | Online booking opens 15% of new charts and 46% of new duplicates. | Live for the last 16 weeks. Prevents about 580 before October 2 and about 1,900 a year after. |
| Contract chart reviewers | At \$44.00/hour | 44000 | Buy | Pairs that need a person are more than our four can read by October. | Adds 1,000 hours, about 7,400 pairs closed. |
| Total to spend |   | 138500 |   |   |   |
| Limit |   | 140000 |   |   |   |
| Left unspent |   | 1500 |   |   |   |
| Corvane RefMatch | J. Nichols | 120422 | Do not buy | With 8.1 it comes to \$166,421.98, over the limit before anything else is bought. It would merge charts nobody reads, the 71% is from commercially insured and Medicare adults, and nothing has been shown on our patients. About 23% of Corvane's review pairs are under 18, and only 11% are adults with a … | Reading the whole review list once costs about \$71,000 at the contract rate. |
| Front desk retraining, all sites | E. Jensen | 24000 | Do not buy now | The front desk has the lowest rate of any route: 6 duplicates per 100 new charts, against 33 for online booking. Plant City Main's rate is near average. | If it cut front desk duplicates by a quarter from mid-May it would prevent about 160 by October 2, some \$150 each. A contract reviewer clears one for about \$7. |
| No charge is shown for correcting the ScriptLine map or for repeating the test run. The first is our own staff time; Corvane offers the second free until 30 September. |   |   |   |   |   |
| If the booking search money went to reviewers instead |   |   |   |   |   |
| Duplicate rate October 2, as recommended |   | 0.0158 |   |   |   |
| With \$27,000 more reading, no booking search |   | 0.0148 |   |   |   |
| Weeks until the booking search plan is ahead |   | 11.9235 |   | After that the index without the search is worse every week. More reading stops helping once the visible list is finished. |   |

**Sheet: Work plan**

| Work plan to October 2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| HIM hours are counted on Week by week. Hours for other people are estimates for them to confirm. Dollars are one-time money from the \$140,000. |   |   |   |   |   |   |   |   |   |
| # | Start | Finish | Task | Who | HIM hours | Contract hours | Other staff hours | Dollars | Depends on / notes |
| Now: pharmacy |   |   |   |   |   |   |   |   |   |
| 1 | 2026-03-16 | 2026-03-16 | Tell Dr. Martinez and the pharmacy that merged patients' medications may be under the retired number. Stop merging anyone with a pharmacy profile | Janice McCoy, Yuki Nakamura |   |   | 4 |   | On the day this is read; do not wait for the 19th. Other pairs can still be closed |
| 2 | 2026-03-16 | 2026-03-27 | Correct the ScriptLine map (v4) so the surviving and retired numbers are the right way round; test with a merge | Raul Gomez |   |   | 16 |   | Raul is free after the lab cutover. Keep the billing field v4 added |
| 3 | 2026-03-30 | 2026-05-08 | Resend the affected merges to ScriptLine, five patients first, then the rest; check 50 at random | Raul Gomez, pharmacy |   |   | 30 |   | 1,201 to February 27, plus later ones. Must finish before May 13, when the archive starts to drop them |
| Decide and order |   |   |   |   |   |   |   |   |   |
| 4 | 2026-03-19 | 2026-03-19 | Committee decides | Robert Hoffman |   |   |   |   |   |
| 5 | 2026-03-20 | 2026-03-20 | Sign for 8.1 only. RefMatch struck from CQ-11873 | Robert Hoffman |   |   | 2 | 46000 | Price good to April 30. Six weeks to install |
| 6 | 2026-03-20 | 2026-03-20 | Order DentaWorks merge listener, DW-2281 | Jamal West |   |   | 2 | 21500 | Ten weeks. Price good to June 30 |
| 7 | 2026-03-20 | 2026-03-20 | Order booking search, Bookwell 26-0117 | Raul Gomez |   |   | 2 | 27000 | Twelve weeks |
| 8 | 2026-03-20 | 2026-04-30 | Book contract reviewers for June 1 under the staffing agreement | Janice McCoy |   |   | 8 |   | No new positions |
| Prove it |   |   |   |   |   |   |   |   |   |
| 9 | 2026-03-16 | 2026-03-27 | HIM keeps closing pairs in 7.4, leaving out pharmacy patients | Duane Knight and team | 66 |   |   |   |   |
| 10 | 2026-03-20 | 2026-03-27 | Corvane repeats the test run with our Settings sheet, merging off | Joe Nichols, Yuki Nakamura |   |   | 8 |   | Free; five working days. Add the two shared phones first if Raul has them |
| 11 | 2026-03-30 | 2026-05-15 | Draw and read the proof sample: 3,300 reads, then write up | Duane Knight and team | 231 |   | 12 |   | 220 hours reading, 11 drawing and reporting. No pairs are closed in these seven weeks |
| 12 | 2026-05-20 | 2026-05-29 | Result to Dr. Martinez; she signs or sends it back | Dr. Martinez, Janice McCoy |   |   | 6 |   | GATE 1 |
| Install and connect |   |   |   |   |   |   |   |   |   |
| 13 | 2026-04-17 | 2026-04-17 | Signed Settings sheet to Corvane | Yuki Nakamura |   |   | 4 |   | Ten working days before go-live |
| 14 | 2026-05-01 | 2026-05-04 | 8.1 in production with AUTO\_ENABLED = NO. Full-index run lists every pair | Joe Nichols, Yuki Nakamura |   |   | 24 |   | Includes two days of training |
| 15 | 2026-05-29 | 2026-06-05 | DentaWorks listener live. Resend the Friday-list backlog through it | Jamal West, Raul Gomez |   |   | 24 |   | About 900 at the end of February. Clerk stops keying once checked |
| 16 | 2026-06-01 | 2026-06-05 | Send ten test merges to each of the five clinical systems and look at the patient in each, not at the acknowledgment | Raul Gomez, system owners, HIM | 25 |   | 20 |   | GATE 2. ScriptLine, DentaWorks, lab, exchange, portal |
| 17 | 2026-06-12 | 2026-06-19 | Booking search live; check a week of new online charts | Raul Gomez, Ethan Jensen |   |   | 24 |   | Agree with Bookwell what happens when it finds a near match |
| Merge |   |   |   |   |   |   |   |   |   |
| 18 | 2026-05-18 | 2026-05-29 | Set up the review list and reviewer guide | Duane Knight | 20 |   |   |   | Flagged charts separated for the privacy office |
| 19 | 2026-06-01 | 2026-09-25 | Contract reviewers close unflagged pairs, highest scores first | Contract reviewers |   | 1000 |   | 44000 | \$44.00 an hour. Week one is training |
| 20 | 2026-05-18 | 2026-09-30 | HIM closes flagged pairs with the privacy office, then held twins, then the rest | Duane Knight and team | 547 |   |   |   | About 1,800 flagged pairs. Privacy office time is not costed: ask now. No dental patients before May 29 |
| 21 | 2026-06-01 | 2026-06-05 | Merge the 48 clinic tickets our settings still miss | Duane Knight |   |   |   |   | Inside the hours above |
| 22 | 2026-06-05 | 2026-06-05 | Go or no-go: proof signed, pharmacy corrected, dental live | Robert Hoffman, Dr. Martinez |   |   | 3 |   | GATE 3. All three or it stays off |
| 23 | 2026-06-08 | 2026-06-10 | Switch on at 100 a night; check every merge in all five systems next morning | Yuki Nakamura, HIM | 25 |   | 10 |   | Full-index run on request so the backlog is picked up |
| 24 | 2026-06-11 | 2026-07-06 | 1,300 a night until the backlog is done; check 20 merges a week in all five systems | Yuki Nakamura, HIM | 20 |   | 20 |   | About 30,000 merges, 23 nights. Stop if one wrong merge is found |
| Close out |   |   |   |   |   |   |   |   |   |
| 25 | 2026-08-03 | 2026-08-07 | Checkpoint: pairs closed, new duplicates a week, revised October figure to the committee | Yuki Nakamura, Janice McCoy |   |   | 6 |   | Move unspent money to reviewers if behind |
| 26 | 2026-09-28 | 2026-10-01 | Last merges September 30. Full count October 1, reported both ways: listed, and including those never listed | Yuki Nakamura, HIM | 10 |   | 8 |   |   |
| 27 | 2026-10-02 | 2026-10-02 | Index frozen. Brightwater extract | Robert Hoffman |   |   |   |   |   |
|   |   |   | Total |   | 944 | 1000 | 233 | 138500 | Agrees with Week by week and Requests and money |

**Sheet: Week by week**

| Week by week, hours and dollars |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HIM hours are the 33 a week the team averaged on pairs over 12 ordinary weeks (396.5 / 12), holidays and absences included. Yellow cells can be changed. |   |   |   |   |   |   |   |   |   |   |   |
| Week of (Monday) | HIM hours | Closing pairs in 7.4 | Proof test reading | Sample and report | Go-live and system checks | Closing review pairs | Contract hours paid | Contract hours that count | Contract \$ | Total \$ committed | What happens |
| 2026-03-16 | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 94500 | Memo Mar 16. Committee Mar 19. Order Mar 20: 8.1, dental listener, booking search |
| 2026-03-23 | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 94500 | Test run repeated with our settings; result Mar 27. Pharmacy map corrected |
| 2026-03-30 | 33 | 0 | 29 | 4 | 0 | 0 | 0 | 0 | 0 | 94500 | Proof reading starts. No pairs are closed while it runs |
| 2026-04-06 | 33 | 0 | 32 | 1 | 0 | 0 | 0 | 0 | 0 | 94500 |   |
| 2026-04-13 | 33 | 0 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 94500 | Settings sheet to Corvane by Apr 17 |
| 2026-04-20 | 33 | 0 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 94500 |   |
| 2026-04-27 | 33 | 0 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 94500 | 8.1 in production May 1, merging switched off |
| 2026-05-04 | 33 | 0 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 94500 |   |
| 2026-05-11 | 33 | 0 | 27 | 6 | 0 | 0 | 0 | 0 | 0 | 94500 | Proof reading ends May 15. Pharmacy correction complete before archive starts to expire May 13 |
| 2026-05-18 | 33 | 0 | 0 | 0 | 10 | 23 | 0 | 0 | 0 | 94500 | Result to Dr. Martinez May 20 |
| 2026-05-25 | 33 | 0 | 0 | 0 | 10 | 23 | 0 | 0 | 0 | 94500 | Dental listener due May 29 |
| 2026-06-01 | 33 | 0 | 0 | 0 | 25 | 8 | 40 | 20 | 1760 | 96260 | Reviewers start; merge messages tested in five systems |
| 2026-06-08 | 33 | 0 | 0 | 0 | 25 | 8 | 60 | 60 | 2640 | 98900 | Automatic merging on, Jun 8: 100 a night, then 1,300 from Jun 11. Booking search due Jun 12 |
| 2026-06-15 | 33 | 0 | 0 | 0 | 10 | 23 | 60 | 60 | 2640 | 101540 |   |
| 2026-06-22 | 33 | 0 | 0 | 0 | 5 | 28 | 60 | 60 | 2640 | 104180 |   |
| 2026-06-29 | 33 | 0 | 0 | 0 | 5 | 28 | 60 | 60 | 2640 | 106820 | Backlog of automatic merges finishes about Jul 4 |
| 2026-07-06 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 109460 |   |
| 2026-07-13 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 112100 |   |
| 2026-07-20 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 114740 |   |
| 2026-07-27 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 117380 |   |
| 2026-08-03 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 120020 |   |
| 2026-08-10 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 122660 |   |
| 2026-08-17 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 125300 |   |
| 2026-08-24 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 127940 |   |
| 2026-08-31 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 130580 |   |
| 2026-09-07 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 133220 |   |
| 2026-09-14 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 135860 |   |
| 2026-09-21 | 33 | 0 | 0 | 0 | 0 | 33 | 60 | 60 | 2640 | 138500 | Last week for reviewers |
| 2026-09-28 | 20 | 0 | 0 | 0 | 10 | 10 | 0 | 0 | 0 | 138500 | Last merges Sep 30. Count Oct 1. Extract Oct 2 |
| Total | 944 | 66 | 220 | 11 | 100 | 547 | 1000 | 980 | 44000 | 138500 |   |
| Contract reviewers start at half speed in week one (40 hours, 20 counted). From June 8, 60 hours a week is two or three part-time reviewers. Corrections, release of information and birth certificates keep their usual hours throughout. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Proof test**

| Proof test for Dr. Martinez |   |   |   |   |
|---|---|---|---|---|
| Her condition: no more than 1 wrong merge in 1,000, shown on our own patients before automatic merging is switched on. |   |   |   |   |
| How many pairs |   |   |   |   |
| Highest wrong-merge rate allowed | 0.001 |   |   |   |
| Confidence wanted | 0.95 |   |   |   |
| Pairs to read with none wrong | 2995 |   |   | If the true rate were 1 in 1,000 or worse, a clean run this long would happen less than 5 times in 100 |
| Pairs we will read | 3000 |   |   |   |
| What February already shows | 1353 | 0 | 0.0022 | HIM-read pairs, number wrong, and the highest true rate that still fits |
| Hours |   |   |   |   |
| Reading | Pairs | Minutes each | Hours | Why |
| Sample from pairs that would merge | 3000 | 4 | 200 | The test itself |
| Read again by a second person, not told the first answer | 240 | 4 | 16 | Shows whether readers agree |
| Known different pairs mixed in | 60 | 4 | 4 | Twins already identified in February, unmarked. Shows readers are still looking |
| Total | 3300 |   | 220 | Read by the HIM team, seven weeks from March 30 |
| Rules, agreed before anyone reads |   |   |   |   |
| 1. Corvane repeats the February test on its copy of our index with the Settings sheet loaded and merging off. Free, five working days. |   |   |   |   |
| 2. We draw 3,000 pairs at random from all the pairs marked to merge, whatever their score. |   |   |   |   |
| 3. The four HIM readers read them by the rules in Duane's notes. Corvane staff do not read. |   |   |   |   |
| 4. Different or Cannot tell counts as wrong. |   |   |   |   |
| 5. None wrong in 3,000: the condition is met, and the settings tested are the settings switched on. Any later change to a setting needs a new test. |   |   |   |   |
| 6. One or more wrong: merging stays off. We find the cause, change the setting, repeat the run and read a new sample. If the wrong pairs all score under 75, we raise AUTO\_THRESHOLD to 75 and test that. |   |   |   |   |
| 7. Dr. Martinez sees the result and every disputed pair, and signs before June 8. |   |   |   |   |
| Chance of passing first time |   |   |   |   |
| If the true rate is | Chance of none wrong in 3,000 |   |   |   |
| 0 | 1 |   |   |   |
| 0.0001 | 0.7408 |   |   |   |
| 0.0003 | 0.4065 |   |   |   |
| 0.0005 | 0.223 |   |   |   |
| 0.001 | 0.0497 |   |   |   |
| Even software ten times better than the limit has about a one in four chance of failing on a single unlucky pair. The plan therefore leaves room for a second test: with the reviewers helping it takes about four weeks in June and costs about 150 contract hours, so merging would start in early July. … |   |   |   |   |

**Sheet: Accuracy results**

| How often the software would be wrong |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "Wrong" means our rules called the pair Different or Cannot tell. Counts are live formulas on Pair data unless marked. |   |   |   |   |   |   |   |   |
| 1. The same score bands, read by HIM and by Corvane |   |   |   |   |   |   |   |   |
| Band | HIM read | HIM: not the same person | Corvane read | Corvane: not the same person | Pairs in band | Expected wrong merges, from HIM reads |   |   |
| 100 and over | 240 | 2 | 240 | 0 | 10580 | 88.1667 |   |   |
| 85-99 | 240 | 6 | 240 | 0 | 8560 | 214 |   |   |
| 85 and over | 480 | 8 | 480 | 0 | 19140 | 302.167 |   |   |
| Wrong merges per 1,000 at 85 (HIM reads, weighted) | 15.7872 |   |   |   |   |   |   |   |
| The pairs were split at random, so both groups should have found about the same number. HIM found 8 in 480, Corvane none in 480. A gap that large happens by chance less than 1 time in 100 (Fisher exact, p = 0.008). Corvane marked Same on R0206-07393, -14059, -32437 and -32848, where the two charts … |   |   |   |   |   |   |   |   |
| 2. Duplicates in the test run list, corrected |   |   |   |   |   |   |   |   |
| Band | HIM read | Same person | Share | Pairs listed | Duplicates |   |   |   |
| 100 and over | 240 | 238 | 0.9917 | 10580 | 10491.8 |   |   |   |
| 85-99 | 240 | 234 | 0.975 | 8560 | 8346 |   |   |   |
| 75-84 | 480 | 463 | 0.9646 | 2632 | 2538.78 |   |   |   |
| 65-74 | 480 | 419 | 0.8729 | 6446 | 5626.82 |   |   |   |
| 55-64 | 480 | 436 | 0.9083 | 8802 | 7995.15 |   |   |   |
| Total |   |   | 0.9454 | 37020 | 34998.6 |   |   |   |
| 3. Our settings: what happens at each threshold |   |   |   |   |   |   |   |   |
| Merge at this score and over | Pairs merged (estimate, first 3 passes) | HIM-read pairs | Of those, wrong | Wrong per 1,000 HIM reads | Highest rate that still fits (95%) | Pairs left for people | Duplicates among those left | Duplicate share of those left |
| 56 | 32230.9 | 1642 | 17 | 10.3532 | 15.4892 | 4154.05 | 2957.76 | 0.712 |
| 58 | 29550 | 1495 | 6 | 4.0134 | 7.9059 | 6834.94 | 5436.94 | 0.7955 |
| 60 | 28981 | 1463 | 5 | 3.4176 | 7.1724 | 7403.98 | 5987.64 | 0.8087 |
| 61 | 27565.4 | 1385 | 0 | 0 | 2.1606 | 8819.58 | 7311.55 | 0.829 |
| 64 | 26998.2 | 1353 | 0 | 0 | 2.2117 | 9386.74 | 7878.72 | 0.8393 |
| 66 | 24926.5 | 1233 | 0 | 0 | 2.4267 | 11458.5 | 9950.43 | 0.8684 |
| 70 | 22527.6 | 1052 | 0 | 0 | 2.8436 | 13857.4 | 12349.3 | 0.8912 |
| 75 | 20724.6 | 920 | 0 | 0 | 3.2509 | 15660.3 | 14152.3 | 0.9037 |
| 80 | 19899.7 | 790 | 0 | 0 | 3.7849 | 16485.2 | 14977.2 | 0.9085 |
| 85 | 18797.4 | 611 | 0 | 0 | 4.891 | 17587.6 | 16079.6 | 0.9143 |
| 90 | 17036.5 | 549 | 0 | 0 | 5.4418 | 19348.5 | 17840.4 | 0.9221 |
| Why 64. The pairs that fail sit at 60 and below: at 60 the two charts share only name, birth date, sex and sometimes a middle name, and our readers could not settle 5 of the 78 HIM read. At 64 an address or phone also agrees, which meets our own rule for Same. Between 61 and 63 there are pairs with … |   |   |   |   |   |   |   |   |
| What this does not prove. 0 wrong in 1,353 fits any true rate up to 2.2 per 1,000, so it is short of Dr. Martinez's limit of 1. The settings were also chosen on these same pairs, and the two added passes and the compound surname setting bring in pairs nobody has read. A new sample is needed: see … |   |   |   |   |   |   |   |   |
| 4. What each setting does (fixed values, worked out from the sample; add in this order) |   |   |   |   |   |   |   |   |
| Settings | At 85: pairs merged | At 85: HIM-read | At 85: wrong | At 64: pairs merged | At 64: HIM-read | At 64: wrong | Highest score of a wrong pair |   |
| Corvane defaults | 19140 | 480 | 8 | 30272 | 1552 | 87 | 110 |   |
| + stand-in SSNs listed | 19137 | 501 | 3 | 30091 | 1531 | 64 | 96 |   |
| + phones, addresses, baby names, 1900-01-01 | 19208 | 511 | 2 | 30060 | 1528 | 64 | 90 |   |
| + DOB\_JAN1 = PARTIAL | 19083 | 506 | 2 | 29755 | 1506 | 57 | 90 |   |
| + COMPOUND\_SURNAME = ON | 20296 | 666 | 2 | 29902 | 1514 | 57 | 90 |   |
| + MULTIPLE\_BIRTH\_GUARD = C | 19553 | 642 | 0 | 28190 | 1422 | 0 | 60 |   |
| + chart flags held | 18797 | 611 | 0 | 26998 | 1353 | 0 | 60 |   |
| 5. Choice of multiple birth guard at 64 (fixed values) |   |   |   |   |   |   |   |   |
| Guard | Pairs merged | HIM-read | Wrong | What gets through |   |   |   |   |
| OFF | 28696 | 1444 | 57 | Twins of every kind |   |   |   |   |
| A | 28105 | 1400 | 13 | Twins with similar names, and unnamed babies once "BABYBOY" is listed |   |   |   |   |
| B | 27069 | 1355 | 2 | Two pairs of twins with the same first name and different middle names |   |   |   |   |
| C | 26998 | 1353 | 0 | None in the sample |   |   |   |   |

**Sheet: Missed duplicates**

| Duplicates the software never lists |   |   |   |   |   |
|---|---|---|---|---|---|
| 400 duplicates that clinic staff tripped over in 2025, found without Corvane, confirmed by hand. |   |   |   |   |   |
| Measure | Tickets | Share of 400 | Low (95%) | High (95%) | Meaning |
| Tickets | 400 | 1 |   |   | All confirmed as one person with two charts |
| Listed in the February test run | 315 | 0.7875 | 0.7448 | 0.8248 | Corvane defaults, passes P1 to P3 |
| Listed under our settings | 352 | 0.88 | 0.8445 | 0.9083 | Compound surnames on, passes P1 to P5 |
| of which merged automatically | 280 | 0.7 | 0.6534 | 0.7428 | At our threshold, not held |
| of which left for people | 72 | 0.18 |   |   | Below the threshold, or held |
| Still never listed | 48 | 0.12 | 0.0917 | 0.1555 | 47 score under 55 and one shares no active pass |
| Added by our settings, all | 39 | 0.0975 |   |   | Not in the test run list, listed now |
| Added by our settings, merged automatically | 23 | 0.0575 |   |   | Used to size the automatic merge |
| Added at the fallback threshold | 14 | 0.035 |   |   | Used in the fallback column |
| How many duplicates there really are |   |   |   |   |   |
| Duplicates in the test run list, corrected | 34998.6 |   |   |   |   |
| Share of real duplicates that list catches | 0.7875 |   |   |   |   |
| Real duplicates on 1 February | 44442.7 | 42435 | 46992.3 |   | Middle, low and high |
| As a share of 431,620 person records | 0.103 | 0.0983 | 0.1089 |   | Corvane reports 8.6% |
| Weak point: these are duplicates somebody noticed. Pairs whose details differ a lot are less likely to be noticed, so the real number missed may be higher than this, not lower. |   |   |   |   |   |
| Which two passes to add to P1, P2 and P3 (fixed values; our other settings on) |   |   |   |   |   |
| Added passes | Tickets listed | Share of 400 |   |   |   |
| P4 + P5 | 352 | 0.88 |   |   |   |
| P5 + P7 | 350 | 0.875 |   |   |   |
| P4 + P6 | 349 | 0.8725 |   |   |   |
| P4 + P9 | 349 | 0.8725 |   |   |   |
| P4 + P7 | 346 | 0.865 |   |   |   |
| P6 + P7 | 344 | 0.86 |   |   |   |
| P7 + P9 | 344 | 0.86 |   |   |   |
| P5 + P6 | 343 | 0.8575 |   |   |   |
| P5 + P9 | 343 | 0.8575 |   |   |   |
| P5 + P8 | 342 | 0.855 |   |   |   |
| P4 + P8 | 340 | 0.85 |   |   |   |
| P7 + P8 | 340 | 0.85 |   |   |   |
| P6 + P9 | 332 | 0.83 |   |   |   |
| P6 + P8 | 331 | 0.8275 |   |   |   |
| P8 + P9 | 331 | 0.8275 |   |   |   |
| We also tried every set of five out of the nine. None lists more than 352. Four sets tie, and P1 to P5 is the one that keeps the passes Corvane has already run on our index. Turning on all nine would list 353. |   |   |   |   |   |
| Cross-check against Corvane's own counts (compound surnames on) |   |   |   |   |   |
| Pass added alone | New tickets listed | Implied new pairs | Corvane counted | Ratio |   |
| P4 | 19 | 2111.03 | 1846 | 1.1436 |   |
| P5 | 20 | 2222.13 | 2037 | 1.0909 |   |
| P6 | 9 | 999.96 | 940 | 1.0638 |   |
| P7 | 19 | 2111.03 | 1705 | 1.2381 |   |
| P9 | 9 | 999.96 | 1030 | 0.9708 |   |
| The tickets predict Corvane's counts for each pass to within about a quarter, which is good support for using them to size what is missed. P8 is left out: Corvane added 466 pairs but the tickets added none. |   |   |   |   |   |

**Sheet: Where they come from**

| Where new duplicates come from |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Charts opened in 2025 that the test run listed as a duplicate of an older chart and a reader called Same, weighted to the whole list. |   |   |   |   |   |   |   |   |
| How the chart was opened | New charts 2025 | Duplicates listed | Per 100 new charts | Share of new charts | Share of duplicates | Tickets: listed / total | Real duplicates (estimate) | Share never listed under our settings |
| Online booking | 6122 | 2049.1 | 33.4711 | 0.1547 | 0.4646 | 28 / 43 | 3146.83 | 0.2791 |
| Mobile unit | 2004 | 217.1 | 10.8333 | 0.0506 | 0.0492 | 22 / 35 | 345.386 | 0.2 |
| Hospital referral feed | 2334 | 241.5 | 10.347 | 0.059 | 0.0548 | 18 / 22 | 295.167 | 0.0455 |
| Call center | 6960 | 500.9 | 7.1968 | 0.1759 | 0.1136 | 58 / 79 | 682.26 | 0.1519 |
| Front desk | 22146 | 1402 | 6.3307 | 0.5597 | 0.3179 | 189 / 221 | 1639.38 | 0.0724 |
| All | 39566 | 4410.6 | 11.1474 |   |   | 315 / 400 | 6109.02 | 0.1936 |
| Based on 292 sampled pairs, 135 of them online. Online booking links to a chart only when surname, first name, birth date and phone all match exactly, and otherwise opens a new one. It went live on 18 March 2024; duplicates opened that year rose from about 2,700 to 3,500 and reached 4,400 in 2025. |   |   |   |   |   |   |   |   |
| To ask before the booking search is configured: in 88 of 239 sampled online duplicates the two charts agree today on all four of those fields. The link should have caught them, unless the older chart was corrected later. Raul or Bookwell should look at a few. |   |   |   |   |   |   |   |   |
| New duplicates per week |   |   |   |   |   |   |   |   |
| Real duplicates opened in 2025, still there 1 Feb | 6109.02 |   |   |   |   |   |   |   |
| Opened in 2025 and already merged, Jul 2025 to Jan 2026 | 635 |   |   |   |   |   |   |   |
| New duplicates a week | 129.337 |   |   |   |   |   |   |   |
| Online booking, a week | 60.3502 |   |   |   |   |   |   |   |
| Listed 2025 duplicates merged automatically | 0.6834 |   |   |   |   |   |   |   |
| online booking only | 0.5834 |   |   |   |   |   |   |   |
| at the fallback threshold, all | 0.3839 |   |   |   |   |   |   |   |
| Row 16 dates the newer chart by its number, since chart numbers run in date order. It misses 2025 charts merged before July, so the weekly figure is a little low. |   |   |   |   |   |   |   |   |
| By site: duplicates closed in 2025 against new charts opened |   |   |   |   |   |   |   |   |
| Site | New charts 2025 | Duplicates closed | Per 100 new charts | Rank by count | Rank by rate |   |   |   |
| Plant City Main | 3498 | 675 | 19.2967 | 1 | 4 |   |   |   |
| Wimauma | 2116 | 400 | 18.9036 | 2 | 6 |   |   |   |
| Plant City Pediatrics | 1939 | 354 | 18.2568 | 3 | 17 |   |   |   |
| Ruskin | 1906 | 332 | 17.4187 | 4 | 25 |   |   |   |
| Brandon | 1624 | 322 | 19.8276 | 5 | 2 |   |   |   |
| Town 'n' Country | 1710 | 318 | 18.5965 | 6 | 8 |   |   |   |
| University | 1607 | 298 | 18.5439 | 7 | 10 |   |   |   |
| West Tampa | 1738 | 292 | 16.8009 | 8 | 27 |   |   |   |
| Ybor City | 1459 | 282 | 19.3283 | 9 | 3 |   |   |   |
| Sulphur Springs | 1534 | 279 | 18.1877 | 10 | 18 |   |   |   |
| Balm Mobile Base | 1462 | 264 | 18.0575 | 11 | 19 |   |   |   |
| Riverview | 1418 | 261 | 18.4062 | 12 | 13 |   |   |   |
| Dade City | 1348 | 259 | 19.2136 | 13 | 5 |   |   |   |
| Dover | 1352 | 247 | 18.2692 | 14 | 16 |   |   |   |
| Egypt Lake | 1481 | 243 | 16.4078 | 15 | 29 |   |   |   |
| Lakeland North | 1340 | 240 | 17.9104 | 16 | 21 |   |   |   |
| Haines City | 1126 | 196 | 17.4067 | 17 | 26 |   |   |   |
| Zephyrhills | 1085 | 195 | 17.9724 | 18 | 20 |   |   |   |
| Tampa Heights | 1179 | 195 | 16.5394 | 18 | 28 |   |   |   |
| Temple Terrace | 1052 | 187 | 17.7757 | 20 | 24 |   |   |   |
| Progress Village | 996 | 182 | 18.2731 | 21 | 15 |   |   |   |
| Winter Haven | 893 | 179 | 20.0448 | 22 | 1 |   |   |   |
| Gibsonton | 860 | 159 | 18.4884 | 23 | 11 |   |   |   |
| Seffner | 794 | 150 | 18.8917 | 24 | 7 |   |   |   |
| Lakeland South | 797 | 147 | 18.4442 | 25 | 12 |   |   |   |
| Mulberry | 695 | 124 | 17.8417 | 26 | 23 |   |   |   |
| Port Tampa | 594 | 106 | 17.8451 | 27 | 22 |   |   |   |
| Bartow | 538 | 100 | 18.5874 | 28 | 9 |   |   |   |
| Lacoochee | 452 | 83 | 18.3628 | 29 | 14 |   |   |   |
| Wesley Chapel | 494 | 78 | 15.7895 | 30 | 31 |   |   |   |
| Lutz | 479 | 77 | 16.0752 | 31 | 30 |   |   |   |
| All sites | 39566 | 7224 | 18.2581 |   |   |   |   |   |
| Plant City Main has the most duplicates because it opens the most charts. Its rate is close to the average and all 31 sites fall in a narrow range, which is not what a training problem at particular desks would look like. |   |   |   |   |   |   |   |   |

**Sheet: Systems**

| Will every clinical system follow a merge? |   |   |   |   |   |
|---|---|---|---|---|---|
| From the interface inventory (March 2026), the message sample pulled March 4 and the merge log. |   |   |   |   |   |
| System | What it is | How a merge arrives | Last merge test | Ready? | What we found and what is needed |
| SCRIPTLINE | 340B pharmacy | Automatic message | Not tested since the map changed Nov 14, 2025 | NO: backwards | All 5 sampled messages since the new map went in carry the surviving and retired numbers the wrong way round; the 3 before it are right. ScriptLine answers "accepted" either way. Correct the map, then resend the affected merges the right way round. |
| DENTAWORKS | Dental charting and imaging | Friday list, merged by hand | None: takes no merge message | NO | About 900 merges behind at the end of February, at 40 a week. Needs the listener (DW-2281): \$21,500, 10 weeks. |
| BAYREFLAB | Reference lab | Automatic message | Sep 18, 2025 | Yes, with a limit | 5 of 5 sampled messages correct. Takes no more than 1,500 merges a night, so ours are capped at 1,300. |
| GULFHIE | Health information exchange | Automatic message | Mar 21, 2025 | Yes | 3 of 3 correct. Retest with 8.1; ask if they have a nightly limit. |
| MYALAFIA | Patient portal | Automatic message | Jun 12, 2025 | Yes | 2 of 2 correct. Retest with 8.1. |
| FLSHOTS | State immunization registry | Not sent | Not applicable | Outside our control | The state matches patients on its side and takes no merge message. Dr. Martinez should know this one cannot meet her condition through us. |
| DWH | Reporting warehouse | Number list in nightly file | Nightly row count | Yes | Nothing to do for each merge. |
| ScriptLine messages checked against the merge log |   |   |   |   |   |
| Message ID | Sent | Number kept in message | Number kept in merge log | Result |   |
| CV740211 | Oct 7, 2025 14:49 | Surviving | Surviving | Right |   |
| CV742953 | Oct 27, 2025 09:06 | Surviving | Surviving | Right |   |
| CV745695 | Nov 13, 2025 13:16 | Surviving | Surviving | Right |   |
| CV747066 | Nov 17, 2025 16:59 | Retired | Surviving | Backwards |   |
| CV749808 | Dec 9, 2025 11:45 | Retired | Surviving | Backwards |   |
| CV753921 | Jan 13, 2026 12:46 | Retired | Surviving | Backwards |   |
| CV759405 | Feb 5, 2026 13:38 | Retired | Surviving | Backwards |   |
| CV763518 | Feb 18, 2026 14:35 | Retired | Surviving | Backwards |   |
| How many patients |   |   |   |   |   |
| Merges affected | 1201 |   |   |   | Merges of patients with a pharmacy profile, Nov 14, 2025 21:00 to Feb 27, 2026 |
| The log ends February 27, so the number is higher today. It assumes every ScriptLine message since the change is reversed, as all five sampled are; Raul should confirm in ScriptLine on a handful first. To list them, filter the merge log on PHARMACY\_PROFILE = Y and MERGED\_AT after 2025-11-14 21:00. … |   |   |   |   |   |
| CV759405 shows it plainly: the same merge went to the lab the right way round and to the pharmacy reversed, in the same second. |   |   |   |   |   |
| If a merge has to be undone |   |   |   |   |   |
| Corvane restores both charts but sends nothing to other systems. Each wrong merge has to be put right by hand in all five clinical systems. That is the practical reason for the 1 in 1,000 limit. SNAPSHOT\_DAYS = 180 keeps the undo available until December for merges made in June. |   |   |   |   |   |

… (3 more sheets in the original file: Rules, Pair data, Ticket data)
