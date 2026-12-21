# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Committee\_paper\_HF\_alert\_rules.docx

[Open the file](output/Committee_paper_HF_alert_rules.docx) · Word document, 43 KB

Joint Telemonitoring Committee, Wednesday, December 2, 2026. For decision. From Evelyn Ferguson, Health Informatics, Old Harbor VNA

**Recommendation: switch on none of the three. Switch on a new set of six rules, called v4 here, on Monday, January 4.** Replayed on July to September, it is the only set that both catches 7 in 10 heart failure admissions and leaves the nurses a list they can finish.

It would have caught **27 of 37** admissions (73%). At 330 patients, with a phone call for every alert, it takes about **45 nurse minutes on a weekday** out of the 180 set aside, and about 30 of Olga’s 120. It needs no new staff.

What we run now would need about 23 nurse hours a day at that size. Carewick’s pack does cut alerts by 91%, as their rep says, but it catches 17 of 37. Dr. Crawford’s list catches 35, but would need about 20 nurse hours a day, and the system rejects any file with more than six rules. His has eight.

**We ask the committee for three things on December 2:**

- Approve v4 for January 4, after the sandbox tests and a three-week silent run.

- Sign off the clinical content and staff wording: Dr. Crawford for Tremont, Timothy Tidwell for Old Harbor.

- Release 11 of the 20 HL-3 hubs in the stockroom to replace the old HL-1 hubs still in use. That leaves 9 for new patients until the January order arrives.

#### How the sets compare

All four were run over the same 92 days under the committee’s October 21 rules. Of the 75 stays in Tremont’s file, 37 count. We left out planned stays, ED-only visits, patients off service or on hold, and second legs of transfers, and we counted heart failure coded with hypertension (I11.0, I13.0, I13.2) as well as I50. Loads are scaled to 330 patients, at the call times in our own log (14 minutes on average, longer for low pressure and slow pulse).

|                                                                        | **Today (v3)** | **Carewick** | **Dr. Crawford** | **v4**       |
|------------------------------------------------------------------------|----------------|--------------|------------------|--------------|
| **Admissions caught, of 37 (goal: 26)**                                | 25 (68%)       | 17 (46%)     | 35 (95%)         | **27 (73%)** |
| **Alerts in the quarter**                                              | 5,028          | 450          | 5,774            | **302**      |
| **Nurse minutes, average weekday (180 set aside)**                     | 1,383          | 124          | 1,219            | **43**       |
| **Nurse minutes, average weekend day (120 set aside)**                 | 1,386          | 120          | 1,186            | **54**       |
| **Days over the nurse limit: weekdays of 66, weekend days of 26**      | 66 and 26      | 8 and 15     | 66 and 26        | **0 and 1**  |
| **Can it be loaded (six rules at most)?**                              | Yes            | Yes          | No, eight rules  | **Yes**      |
| **Patients with no such admission who had an alert in a typical week** | 63%            | 14%          | 77%              | **10%**      |

**The last row explains the high scores of v3 and Dr. Crawford’s list.** When most patients have an alert in any given week, most admissions will have one too, largely by chance. And an alert only helps if somebody acts on it. Of the 37 patients, 24 had a v3 alert on the screen in time. Eight got a call. None had a medication changed or a nurse sent.

**The replay can be trusted.** Run on v3, it matches all 4,936 alerts in the real log once the August 18 and 19 outage is taken out. All sets were scored with the outage filled in.

**Carewick’s pack has gaps beyond the count.** It has nothing for low pressure, slow pulse or a patient who goes silent. Its one-day weight rule looks back exactly 24 hours, so when a patient weighs in a few minutes later than the day before, there is nothing to compare with. That was true on more than half of mornings.

#### What v4 does

| **Rule**                   | **Fires when**                                          | **List** | **Repeats after** | **Alerts in Q3** | **What it brought in Q3**                           |
|----------------------------|---------------------------------------------------------|----------|-------------------|------------------|-----------------------------------------------------|
| **1. Weight**              | 4 lb or more above the lowest weight of the past 7 days | RN       | 7 days            | 104              | 17 admissions                                       |
| **2. Low systolic**        | Under 90, one reading                                   | RN       | 3 days            | 32               | All 22 medication changes this rule led to under v3 |
| **3. Slow pulse**          | Under 50, one reading                                   | RN       | 3 days            | 10               | All 10 medication changes this rule led to under v3 |
| **4. Oxygen, no COPD tag** | Under 92, one reading                                   | RN       | 3 days            | 7                | 5 admissions                                        |
| **5. Oxygen, everyone**    | Under 88, one reading                                   | RN       | 1 day             | 2                | Safety net for lung patients                        |
| **6. Nothing received**    | 60 hours of silence, not while on hold                  | Olga     | 3 days            | 147              | 6 admissions                                        |

Two settings do quiet work. A weight more than 15 lb from the last one is set aside, because in four homes someone else also uses the scale. And weight is compared with the past week, not with enrollment day. Enrollment weights are never updated, which is why about 30 patients set off today’s weight rule every morning.

Olga passes on anyone with symptoms and anyone she cannot reach. There is room for that: even if she passed on every call, the nurses would average under 100 minutes on a weekday.

**Wording for sign-off.** This is exactly what staff will see.

| **Rule**                           | **List** | **Message on the screen**                                                                                             |
|------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------|
| **Weight up 4 lb in a week**       | RN       | Up 4 lb or more in a week. Call today: swelling, breathing, salt, missed pills. Ask if anyone else used the scale.    |
| **Low systolic**                   | RN       | Systolic under 90. Call first: dizzy, faint, any fall? Repeat seated after 5 min. Symptoms or still low: call doctor. |
| **Slow pulse**                     | RN       | Pulse under 50. Call first: faint, very tired? Count pulse by hand. Check digoxin and beta blocker. Call the doctor.  |
| **Low oxygen, no COPD tag**        | RN       | Oxygen under 92, no COPD. Call: short of breath? Warm hands and repeat. Still under 92 or symptoms: call the doctor.  |
| **Very low oxygen, every patient** | RN       | Oxygen under 88. Call first: warm hands, check O2 tubing, repeat. Still low: doctor now. Struggling to breathe: 911.  |
| **Nothing received for 60 hours**  | TECH     | Nothing received for 60 hours. Call: are you all right? Check hub and scale. Symptoms or no answer: pass to RN today. |

#### Dr. Crawford’s eight rules, one by one

| **His rule**               | **In v4**              | **Why**                                                                                                                                                                                                                                                                                                                                                              |
|----------------------------|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Up 2 lb overnight**   | 4 lb in a week instead | As written it has the same 24-hour gap as Carewick’s and catches 11. With the gap closed it catches 17, the same as ours, but takes 683 alerts against 104. At 330 patients this one rule would take about 185 nurse minutes a day.                                                                                                                                  |
| **2. Up 5 lb in a week**   | Tightened to 4 lb      | 5 lb catches 11, 4 lb catches 17.                                                                                                                                                                                                                                                                                                                                    |
| **3. Systolic over 150**   | **Left out**           | 650 alerts and not one of the 37 admissions. Of the 56 that got a call, 52 patients had not yet taken their morning pills and 4 had amlodipine raised. High pressure does harm over months, so it belongs in a visit, not on a daily alert list. Instead, Terry will send each practice a monthly list of patients averaging over 150. In September there were four. |
| **4. Systolic under 90**   | Kept                   | Repeats after 3 days, not 1. Every medication change came from the first alert in a run.                                                                                                                                                                                                                                                                             |
| **5. Pulse over 100**      | **Left out**           | This is the hardest one to lose. Over 100 gives 523 alerts, mostly known AF. Over 110 on two readings gives only 6 and would catch one more admission, but it needs a seventh rule. We kept slow pulse because 10 of its 11 alerts ended in a medication change. If Carewick lifts the limit, this rule is the first to add.                                         |
| **6. Pulse under 50**      | Kept                   | Repeats after 3 days.                                                                                                                                                                                                                                                                                                                                                |
| **7. Oxygen under 92**     | Split in two           | 99% of these alerts came from COPD patients, most at their usual 90 or 91. They now alert under 88. Everyone else stays at 92. Nobody is without an oxygen alert.                                                                                                                                                                                                    |
| **8. Silent for 24 hours** | 60 hours, to Olga      | At 24 hours, weighing in an hour late is enough to set it off: 3,071 alerts. 60 hours means two missed mornings.                                                                                                                                                                                                                                                     |

#### What we give up

v4 misses 10 of the 37. Three showed nothing beyond the patient’s usual numbers. Three went silent too close to the admission, one of them over a weekend. Two had only a fast pulse; one of those was over 110 four mornings running, and that miss is a real cost. One gained 3 lb, not 4. One was on an HL-1 hub that delivered the weights days late; with a new hub, v4 catches that patient too, making 28.

- **Earlier silence calls.** At 48 hours we would catch up to three more, but Olga’s list would overflow on 16 of 66 weekdays. Silence over a weekend waits for her until Monday.

- **Repeat weight alerts.** After one weight alert the rule stays quiet for that patient for 7 days. The nurse who makes the call must book the follow-up herself.

- **A little weekend slack.** About one weekend day a quarter will run past the 120 minutes. In the replay it was 14 minutes over. The nurse takes slow pulse, low pressure and oxygen under 88 first.

**How sure we are.** The settings were chosen on the same quarter they are scored on, and 37 is a small number. The true rate could be anywhere from 57% to 85%, so we should expect somewhat less than 73% and check.

#### From here to January 4

| **When**            | **What**                                                                                                                                                                                                                                      | **Who**                      |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| **Nov 30 to Dec 9** | Load v4 in the sandbox and run the 37 test cases. Every one must match.                                                                                                                                                                       | Lucas                        |
| **Dec 2**           | Committee decides. Clinical content and staff wording signed off.                                                                                                                                                                             | Dr. Crawford, Timothy        |
| **By Dec 11**       | Replace the 11 HL-1 hubs. They hold readings for days, so alerts come late. Support for them ends March 31 anyway.                                                                                                                            | Olga, Lucas                  |
| **Dec 14 to Jan 3** | Silent run beside v3: v4 writes to the log, staff see nothing new. Expect about 2 RN alerts and 2 for Olga a day. Each week, compare with the log by hand.                                                                                    | Lucas, Graciela              |
| **Dec 14 to 23**    | Show all RNs, per diems included, and Olga the new lists, the wording and the rule that every RN alert gets a call.                                                                                                                           | Graciela, Terry              |
| **Dec 30**          | Go or no-go. Go only if all tests passed, the silent run is in line, hubs are replaced and both sign-offs are in. Correct the enrollment weight of anyone now more than 15 lb away from it, or the weight rule ignores them for up to a week. | Terry, Dr. Crawford, Timothy |
| **Jan 4**           | Live from midnight. Keep the nurses’ morning clear: alerts that have built up arrive at once, up to 15 on the first day. If alerts fail to show, Lucas reloads v3 the same day as a stopgap.                                                  | Lucas, Terry                 |

#### How we will know it is working

| **We check**                                          | **Expected**                                        | **Act if**                                                                              | **Who, how often**                               |
|-------------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------------------------------------------|--------------------------------------------------|
| **Lists cleared the same day**                        | RN: about 3 alerts a day. Olga: 4, and 8 on Mondays | Either list is left over two days running, or RN alerts average over 8 a day for a week | Terry, daily in January, then weekly             |
| **RN alerts that got a call**                         | All                                                 | Under 95% in a week                                                                     | Graciela, weekly                                 |
| **Admissions caught, same rules as here**             | At least 7 in 10 of about 20 a month                | Under 6 in 10 over two months                                                           | Tremont sends admissions, Evelyn scores, monthly |
| **Every missed admission**                            | Read one by one                                     | The same cause shows up twice                                                           | Graciela and Dr. Crawford, monthly               |
| **Heart failure admissions per 100 patients a month** | 6.5 in Q3. Should fall                              | No fall by the April review                                                             | Maxine, quarterly                                |

In April we replay January to March and bring back the 4 lb setting, fast pulse and high systolic for a fresh look.

#### Sign-off of clinical content and wording

| **For**        | **Name**            | **Signature** | **Date** |
|----------------|---------------------|---------------|----------|
| **Tremont**    | Dwight Crawford, MD |               |          |
| **Old Harbor** | Timothy Tidwell     |               |          |

## HF\_alert\_rules\_numbers\_and\_tests.xlsx

[Open the file](output/HF_alert_rules_numbers_and_tests.xlsx) · Excel workbook, 685 KB

**Sheet: Read me**

| Heart failure alert rules: the numbers and the test cases |   |
|---|---|
| July 1 to September 30, 2026, replayed. Backs up the paper for the committee meeting of December 2, 2026. |   |
| Sheet | What it holds |
| Summary | How the four sets compare on the two things the committee agreed on October 21. Calculated from the sheets behind it. |
| Assumptions | Patients, staff minutes and call times. Yellow cells can be changed; Summary, Daily load and By rule follow. |
| Stays | All 75 Q3 stays from the Tremont file: which 37 count, why the others do not, and which sets caught each one. |
| By rule | Every rule in every set: alerts, stays caught, stays only that rule caught. |
| Stay by rule | The 37 stays against every rule. Feeds By rule. |
| Daily load | Alerts and minutes for each of the 92 days, scaled to the January patient count. |
| v3 log | What the nurses recorded under v3: calls, outcomes and minutes. Source of the call times. |
| Options tested | Single changes to the recommended set, and what each does. Calculated outside Excel; values only. |
| Checks | Does the replay match the real log? And how much do the results move if the assumptions move? |
| Alerts | Every alert in the replay, all four sets (11,554 rows). |
| Test cases | 37 sandbox cases with the expected answer for each. |
| Test patients / Test readings / Test expected | The same cases as data to load and a list to compare with. |
| How the replay was done |   |
| Each rule set was run over the 15,276 readings following the Rules Engine Guide 4.2: receipt time, late readings, lockouts, look-back windows and the weight filter. |   |
| For v3, the replay gives 5,028 alerts and the log has 4,936. The whole difference is the August 18 and 19 outage. With those two days switched off, the replay matches the log alert for alert (see Checks). All sets are compared on the replay, so none is marked down for the outage. |   |
| A stay counts if it was an unplanned inpatient or observation stay with heart failure as principal diagnosis (I50.x, or I11.0, I13.0, I13.2, which are the required principal codes when heart failure comes with hypertension), for a patient on service and not on hold. I13.10 is without heart failure. … |   |
| Caught means at least one alert was in front of staff between 7 days and 24 hours before the admission, using the shift hours in the October 21 minutes. |   |
| Dr. Crawford's list has 8 rules and the engine takes 6, so it cannot be loaded. It was replayed here as if it could be. Fields he left open are at the Hearthline default. |   |
| Readings start July 1, so one-week windows are short for the first week. This affects all sets alike. |   |
| Patient numbers are Old Harbor IDs. Handle this file as patient information. |   |

**Sheet: Summary**

| How the four sets compare |   |   |   |   |   |
|---|---|---|---|---|---|
| Same 92 days, same patients, same 37 stays. Loads are at the January patient count, with a phone call for every RN alert. |   |   |   |   |   |
|   | Today (v3) | Carewick pack | Dr. Crawford's list | Recommended (v4) | Test |
| Rules in the set (engine limit 6) | 6 | 5 | 8 | 6 | 6 or fewer, or the file is rejected |
| Stays that count | 37 | 37 | 37 | 37 |   |
| Stays caught | 25 | 17 | 35 | 27 |   |
| Share caught | 0.6757 | 0.4595 | 0.9459 | 0.7297 | At least 7 in 10 |
| Alerts in Q3, both lists | 5028 | 450 | 5774 | 302 |   |
| Alerts per stay caught | 201.12 | 26.4706 | 164.971 | 11.1852 |   |
| RN minutes, average weekday | 1383.26 | 123.97 | 1219.32 | 43.4131 | 180 set aside |
| RN minutes, busiest weekday | 2257.28 | 385.906 | 1471.95 | 129.447 |   |
| Weekdays over the RN limit (of 66) | 66 | 8 | 66 | 0 | List cleared the day it lands |
| RN minutes, average weekend day | 1385.93 | 119.808 | 1186.26 | 54.1326 | 120 set aside |
| RN minutes, busiest weekend day | 1936.13 | 205.727 | 1391.65 | 133.99 |   |
| Weekend days over the RN limit (of 26) | 26 | 15 | 26 | 1 | List cleared the day it lands |
| TECH minutes, average weekday | no TECH alerts | no TECH alerts | no TECH alerts | 31.1574 | 120 set aside |
| TECH minutes, busiest weekday | no TECH alerts | no TECH alerts | no TECH alerts | 104.039 |   |
| Weekdays over the TECH limit (of 66) | no TECH alerts | no TECH alerts | no TECH alerts | 0 |   |
| For comparison: patients with no counted stay who had an alert in the same kind of 6-day window | 0.628 | 0.135 | 0.767 | 0.099 | Lower is better. Near the share caught = close to chance. |
| Red = fails the test in the last column. |   |   |   |   |   |
| v3, Carewick and Dr. Crawford's list send everything to the RN list. |   |   |   |   |   |
| One weekend day, Saturday September 19, goes over with the recommended set: four alerts, two of them slow pulse calls, which run long. |   |   |   |   |   |
| Dr. Crawford's 8 rules break the engine limit of 6. His results are what the list would do if it could be loaded. |   |   |   |   |   |
| The last row is a value, not a formula: for every patient without a counted stay, every day from July 8 after their first week on service, was there an alert 1 to 7 days earlier? |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Change one and the workbook recalculates. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Patients on service from the first full week of January | 330 | patients | Minutes October 21, item 2 |
| RN time for alerts, Monday to Friday | 180 | min a day | Minutes, item 3: two nurses, 90 minutes each |
| RN time for alerts, Saturday and Sunday | 120 | min a day | Minutes, item 3 |
| TECH time for calls, Monday to Friday | 120 | min a day | Minutes, item 3 |
| RN call: all alerts not listed below | 14.2 | min | v3 log: mean of all 507 alerts where somebody was phoned (14.17) |
| RN call: low systolic | 17.8 | min | v3 log: mean of 47 V3-3 alerts, all phoned |
| RN call: slow pulse | 24.4 | min | v3 log: mean of 11 V3-5 alerts, all phoned (24.36) |
| "Nothing received" call | 8 | min | Minutes, item 3: Olga's three-week timing. Also used where Dr. Crawford puts this call on the RN list. |
| Target: share of stays caught | 0.7 |   | Minutes, item 4.3: at least 7 in 10 |
| Lookup used by the Alerts sheet |   |   |   |
| OTHER | 14.2 |   |   |
| LOW\_SBP | 17.8 |   |   |
| SLOW\_PULSE | 24.4 |   |   |
| NO\_DATA | 8 |   |   |
| Every RN alert is counted as one phone call, as agreed on October 21. Two alerts for one patient on one day count as two calls, so the loads are on the high side. |   |   |   |

**Sheet: Stays**

| All 75 stays in the Tremont file, and who caught what |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Timely alerts = alerts in front of staff from 7 days to 24 hours before admission. A stay is caught if the count is 1 or more. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stay | Patient | Admitted | Type | Class | Principal dx | Hub | Tags | Counts? | Why not | Timely alerts: Today (v3) | Timely alerts: Carewick pack | Timely alerts: Dr. Crawford's list | Timely alerts: Recommended (v4) |
| TPN-260004 | OH-12183 | 2026-07-07 11:15 | Emergency | Inpatient | I11.0 | HL-3 |   | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260011 | OH-12659 | 2026-07-13 14:29 | Emergency | Inpatient | I13.0 | HL-3 | AFIB;CKD | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260014 | OH-11073 | 2026-07-14 14:57 | Emergency | Inpatient | I11.0 | HL-3 | AFIB;COPD;HOME\_O2 | Yes |   | 8 | 0 | 3 | 1 |
| TPN-260025 | OH-11073 | 2026-07-15 16:45 | Urgent | Inpatient | I11.0 | HL-3 | AFIB;COPD;HOME\_O2 | No | On hold when admitted (HOSPITAL); Transfer, continues stay TPN-260014 |   |   |   |   |
| TPN-260030 | OH-11411 | 2026-07-16 06:42 | Elective | Inpatient | M17.11 | HL-3 | CKD | No | Principal diagnosis not heart failure (M17.11); Elective |   |   |   |   |
| TPN-260038 | OH-11209 | 2026-07-17 17:52 | Emergency | Inpatient | J18.9 | HL-3 | CKD | No | Principal diagnosis not heart failure (J18.9) |   |   |   |   |
| TPN-260045 | OH-12270 | 2026-07-18 15:09 | Urgent | Inpatient | I11.0 | HL-3 |   | Yes |   | 0 | 0 | 1 | 0 |
| TPN-260050 | OH-12806 | 2026-07-20 15:03 | Emergency | Inpatient | I50.33 | HL-3 |   | Yes |   | 0 | 0 | 0 | 0 |
| TPN-260061 | OH-12045 | 2026-07-21 17:03 | Emergency | Observation | I11.0 | HL-3 |   | Yes |   | 2 | 2 | 3 | 1 |
| TPN-260063 | OH-10250 | 2026-07-22 15:46 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | Yes |   | 1 | 0 | 5 | 1 |
| TPN-260071 | OH-10667 | 2026-07-22 21:24 | Emergency | Inpatient | I13.0 | HL-3 | CKD | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260079 | OH-10683 | 2026-07-23 10:12 | Emergency | ED only | I13.0 | HL-3 | AFIB;CKD | No | ED only, no stay |   |   |   |   |
| TPN-260087 | OH-11749 | 2026-07-24 17:39 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | Yes |   | 4 | 2 | 3 | 1 |
| TPN-260093 | OH-10420 | 2026-07-27 17:07 | Emergency | Inpatient | I50.43 | HL-3 | AFIB | Yes |   | 2 | 0 | 1 | 1 |
| TPN-260098 | OH-11490 | 2026-07-27 20:06 | Emergency | Inpatient | I63.9 | HL-3 |   | No | Principal diagnosis not heart failure (I63.9) |   |   |   |   |
| TPN-260105 | OH-10735 | 2026-07-28 16:19 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | Yes |   | 4 | 2 | 6 | 1 |
| TPN-260112 | OH-10478 | 2026-07-30 13:02 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | Yes |   | 7 | 0 | 6 | 1 |
| TPN-260119 | OH-12064 | 2026-07-30 19:49 | Emergency | Inpatient | I50.23 | HL-3 |   | Yes |   | 0 | 0 | 2 | 0 |
| TPN-260126 | OH-10588 | 2026-08-02 19:13 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | Yes |   | 3 | 3 | 4 | 1 |
| TPN-260138 | OH-10486 | 2026-08-02 20:08 | Emergency | Inpatient | I13.10 | HL-3 | CKD | No | Principal diagnosis not heart failure (I13.10) |   |   |   |   |
| TPN-260141 | OH-11284 | 2026-08-03 10:27 | Emergency | Observation | I13.0 | HL-3 | AFIB;CKD | Yes |   | 5 | 1 | 1 | 0 |
| TPN-260150 | OH-11726 | 2026-08-05 13:12 | Urgent | Inpatient | I11.0 | HL-1 | COPD | Yes |   | 0 | 0 | 5 | 1 |
| TPN-260158 | OH-11371 | 2026-08-06 20:37 | Emergency | Inpatient | I50.33 | HL-3 | CKD | Yes |   | 2 | 1 | 2 | 1 |
| TPN-260162 | OH-11902 | 2026-08-07 14:25 | Emergency | Inpatient | I13.0 | HL-3 | AFIB;CKD;COPD | Yes |   | 4 | 2 | 4 | 1 |
| TPN-260169 | OH-11491 | 2026-08-08 16:49 | Emergency | Inpatient | I11.0 | HL-3 |   | Yes |   | 4 | 1 | 1 | 1 |
| TPN-260177 | OH-11965 | 2026-08-08 17:02 | Urgent | Observation | I13.2 | HL-3 | AFIB;CKD | Yes |   | 0 | 0 | 3 | 1 |
| TPN-260183 | OH-11560 | 2026-08-08 18:57 | Emergency | Inpatient | I11.0 | HL-3 |   | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260194 | OH-11403 | 2026-08-11 14:53 | Emergency | Inpatient | S72.141A | HL-3 | COPD;HOME\_O2 | No | Principal diagnosis not heart failure (S72.141A) |   |   |   |   |
| TPN-260197 | OH-11093 | 2026-08-13 18:52 | Emergency | Inpatient | A41.9 | HL-3 | CKD | No | Principal diagnosis not heart failure (A41.9) |   |   |   |   |
| TPN-260208 | OH-10479 | 2026-08-15 11:19 | Emergency | Inpatient | I50.33 | HL-3 |   | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260214 | OH-10417 | 2026-08-15 11:27 | Emergency | Inpatient | I13.0 | HL-3 | CKD | Yes |   | 2 | 1 | 3 | 1 |
| TPN-260222 | OH-10623 | 2026-08-18 06:55 | Elective | Inpatient | I50.22 | HL-3 | AFIB;CKD | No | Elective |   |   |   |   |
| TPN-260224 | OH-10444 | 2026-08-18 14:03 | Emergency | Inpatient | I50.43 | HL-3 | CKD | No | Not on service: admitted after leaving the program |   |   |   |   |
| TPN-260233 | OH-10820 | 2026-08-18 15:33 | Emergency | Observation | R55 | HL-3 | CKD | No | Principal diagnosis not heart failure (R55) |   |   |   |   |
| TPN-260241 | OH-11382 | 2026-08-19 11:12 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | Yes |   | 2 | 0 | 3 | 0 |
| TPN-260247 | OH-10277 | 2026-08-20 21:37 | Emergency | Inpatient | I13.0 | HL-3 | CKD | Yes |   | 3 | 1 | 4 | 1 |
| TPN-260255 | OH-12388 | 2026-08-21 14:29 | Emergency | Inpatient | I13.0 | HL-3 | AFIB;CKD | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260263 | OH-12659 | 2026-08-23 15:10 | Emergency | Inpatient | I13.0 | HL-3 | AFIB;CKD | Yes |   | 1 | 0 | 5 | 1 |
| TPN-260269 | OH-12052 | 2026-08-23 19:47 | Emergency | Inpatient | I50.23 | HL-3 | CKD | Yes |   | 10 | 1 | 5 | 2 |
| TPN-260273 | OH-12052 | 2026-08-24 16:48 | Urgent | Inpatient | I50.23 | HL-3 | CKD | No | Transfer, continues stay TPN-260269 |   |   |   |   |
| TPN-260285 | OH-11173 | 2026-08-24 21:05 | Urgent | Inpatient | I11.0 | HL-3 | COPD | Yes |   | 4 | 1 | 4 | 1 |
| TPN-260290 | OH-10339 | 2026-08-24 21:13 | Emergency | Inpatient | E11.649 | HL-3 | AFIB;COPD;HOME\_O2 | No | Principal diagnosis not heart failure (E11.649) |   |   |   |   |
| TPN-260299 | OH-10372 | 2026-08-25 21:07 | Emergency | Inpatient | I50.23 | HL-1 | AFIB;COPD | Yes |   | 0 | 0 | 5 | 1 |
| TPN-260302 | OH-12117 | 2026-08-26 06:17 | Elective | Inpatient | C18.2 | HL-3 |   | No | Principal diagnosis not heart failure (C18.2); Elective |   |   |   |   |
| TPN-260310 | OH-12277 | 2026-08-26 06:29 | Elective | Inpatient | I11.0 | HL-3 | CKD | No | Elective |   |   |   |   |
| TPN-260320 | OH-12822 | 2026-08-26 11:47 | Emergency | Inpatient | I50.33 | HL-3 |   | Yes |   | 3 | 2 | 3 | 0 |
| TPN-260323 | OH-12430 | 2026-08-26 17:56 | Emergency | Inpatient | I48.91 | HL-3 | CKD | No | Principal diagnosis not heart failure (I48.91) |   |   |   |   |
| TPN-260329 | OH-11908 | 2026-08-26 20:30 | Emergency | Inpatient | I11.0 | HL-3 | AFIB | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260338 | OH-11351 | 2026-08-27 06:31 | Elective | Inpatient | I50.22 | HL-3 |   | No | Elective |   |   |   |   |
| TPN-260347 | OH-11925 | 2026-08-28 18:51 | Emergency | Inpatient | I50.33 | HL-3 | CKD | Yes |   | 4 | 1 | 3 | 1 |
| TPN-260350 | OH-12006 | 2026-08-29 10:33 | Emergency | Inpatient | I11.0 | HL-3 |   | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260362 | OH-11910 | 2026-08-29 16:11 | Emergency | Inpatient | N17.9 | HL-3 | CKD | No | Principal diagnosis not heart failure (N17.9) |   |   |   |   |
| TPN-260366 | OH-12141 | 2026-08-29 17:23 | Emergency | Inpatient | I50.33 | HL-3 | CKD | No | Not on service: admitted before enrollment |   |   |   |   |
| TPN-260372 | OH-10608 | 2026-08-30 10:48 | Emergency | Inpatient | K92.2 | HL-3 | CKD | No | Principal diagnosis not heart failure (K92.2) |   |   |   |   |
| TPN-260381 | OH-10647 | 2026-08-30 14:25 | Emergency | Inpatient | I11.0 | HL-3 | COPD;HOME\_O2 | No | Not on service: admitted after leaving the program |   |   |   |   |
| TPN-260390 | OH-11583 | 2026-08-30 20:35 | Emergency | Inpatient | I50.23 | HL-3 | CKD | Yes |   | 0 | 0 | 1 | 1 |
| TPN-260397 | OH-10720 | 2026-09-02 17:36 | Emergency | Observation | I13.0 | HL-3 | CKD | Yes |   | 0 | 0 | 3 | 1 |

… (19 more rows in the original file)

**Sheet: By rule**

| What each rule brings in, and what it costs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Set | Rule | What it looks for | Repeat no sooner than (h) | List | Alerts in Q3 | Patients | Stays caught (of 37) | Caught by this rule alone | Alerts per stay caught | Minutes in Q3 |
| Today (v3) | V3-1 | Weight up 3 lb or more over enrollment weight | 24 | RN | 2864 | 132 | 20 | 11 | 143.2 | 40668.8 |
| Today (v3) | V3-2 | Systolic over 150 | 24 | RN | 650 | 84 | 0 | 0 | none | 9230 |
| Today (v3) | V3-3 | Systolic under 90 | 24 | RN | 47 | 27 | 0 | 0 | none | 836.6 |
| Today (v3) | V3-4 | Pulse over 100 | 24 | RN | 523 | 78 | 9 | 2 | 58.1111 | 7426.6 |
| Today (v3) | V3-5 | Pulse under 50 | 24 | RN | 11 | 10 | 0 | 0 | none | 268.4 |
| Today (v3) | V3-6 | Oxygen under 92 | 24 | RN | 933 | 55 | 8 | 2 | 116.625 | 13248.6 |
| Carewick pack | HFE-1 | Weight up 3 lb or more over lowest of the last 24 hours | 72 | RN | 85 | 51 | 5 | 1 | 17 | 1207 |
| Carewick pack | HFE-2 | Weight up 5 lb or more over lowest of the last 168 hours | 72 | RN | 119 | 46 | 11 | 9 | 10.8182 | 1689.8 |
| Carewick pack | HFE-3 | Systolic over 160 | 72 | RN | 120 | 34 | 0 | 0 | none | 1704 |
| Carewick pack | HFE-4 | Pulse over 110 | 72 | RN | 76 | 34 | 3 | 2 | 25.3333 | 1079.2 |
| Carewick pack | HFE-5 | Oxygen under 90 | 72 | RN | 50 | 23 | 2 | 1 | 25 | 710 |
| Dr. Crawford's list | DC-1 | Weight up 2 lb or more over lowest of the last 24 hours | 24 | RN | 355 | 157 | 11 | 2 | 32.2727 | 5041 |
| Dr. Crawford's list | DC-2 | Weight up 5 lb or more over lowest of the last 168 hours | 24 | RN | 184 | 46 | 11 | 3 | 16.7273 | 2612.8 |
| Dr. Crawford's list | DC-3 | Systolic over 150 | 24 | RN | 650 | 84 | 0 | 0 | none | 9230 |
| Dr. Crawford's list | DC-4 | Systolic under 90 | 24 | RN | 47 | 27 | 0 | 0 | none | 836.6 |
| Dr. Crawford's list | DC-5 | Pulse over 100 | 24 | RN | 523 | 78 | 9 | 3 | 58.1111 | 7426.6 |
| Dr. Crawford's list | DC-6 | Pulse under 50 | 24 | RN | 11 | 10 | 0 | 0 | none | 268.4 |
| Dr. Crawford's list | DC-7 | Oxygen under 92 | 24 | RN | 933 | 55 | 8 | 1 | 116.625 | 13248.6 |
| Dr. Crawford's list | DC-8 | Nothing received for 24 hours | 24 | RN | 3071 | 238 | 18 | 11 | 170.611 | 24568 |
| Recommended (v4) | V4-1 | Weight up 4 lb or more over lowest of the last 168 hours | 168 | RN | 104 | 82 | 17 | 16 | 6.1176 | 1476.8 |
| Recommended (v4) | V4-2 | Systolic under 90 | 72 | RN | 32 | 27 | 0 | 0 | none | 569.6 |
| Recommended (v4) | V4-3 | Pulse under 50 | 72 | RN | 10 | 10 | 0 | 0 | none | 244 |
| Recommended (v4) | V4-4 | Oxygen under 92, not COPD | 72 | RN | 7 | 6 | 5 | 4 | 1.4 | 99.4 |
| Recommended (v4) | V4-5 | Oxygen under 88 | 24 | RN | 2 | 1 | 1 | 0 | 2 | 28.4 |
| Recommended (v4) | V4-6 | Nothing received for 60 hours, holds respected | 72 | TECH | 147 | 97 | 6 | 6 | 24.5 | 1176 |

**Sheet: Stay by rule**

| The 37 stays against every rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number of timely alerts from each rule. "Rules" columns count how many rules in that set caught the stay. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stay | Patient | Admitted | V3-1 | V3-2 | V3-3 | V3-4 | V3-5 | V3-6 | HFE-1 | HFE-2 | HFE-3 | HFE-4 | HFE-5 | DC-1 | DC-2 |
| TPN-260014 | OH-11073 | 2026-07-14 14:57 | 5 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260045 | OH-12270 | 2026-07-18 15:09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| TPN-260050 | OH-12806 | 2026-07-20 15:03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260061 | OH-12045 | 2026-07-21 17:03 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| TPN-260063 | OH-10250 | 2026-07-22 15:46 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260087 | OH-11749 | 2026-07-24 17:39 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 3 |
| TPN-260093 | OH-10420 | 2026-07-27 17:07 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260105 | OH-10735 | 2026-07-28 16:19 | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 3 |
| TPN-260112 | OH-10478 | 2026-07-30 13:02 | 3 | 0 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260119 | OH-12064 | 2026-07-30 19:49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260126 | OH-10588 | 2026-08-02 19:13 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 1 | 0 |
| TPN-260141 | OH-11284 | 2026-08-03 10:27 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| TPN-260150 | OH-11726 | 2026-08-05 13:12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260158 | OH-11371 | 2026-08-06 20:37 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| TPN-260162 | OH-11902 | 2026-08-07 14:25 | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 2 |
| TPN-260169 | OH-11491 | 2026-08-08 16:49 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| TPN-260177 | OH-11965 | 2026-08-08 17:02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260214 | OH-10417 | 2026-08-15 11:27 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 2 |
| TPN-260241 | OH-11382 | 2026-08-19 11:12 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260247 | OH-10277 | 2026-08-20 21:37 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| TPN-260263 | OH-12659 | 2026-08-23 15:10 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| TPN-260269 | OH-12052 | 2026-08-23 19:47 | 5 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| TPN-260285 | OH-11173 | 2026-08-24 21:05 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| TPN-260299 | OH-10372 | 2026-08-25 21:07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260320 | OH-12822 | 2026-08-26 11:47 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| TPN-260347 | OH-11925 | 2026-08-28 18:51 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 2 |
| TPN-260390 | OH-11583 | 2026-08-30 20:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260397 | OH-10720 | 2026-09-02 17:36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260407 | OH-11091 | 2026-09-06 12:50 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| TPN-260413 | OH-11620 | 2026-09-09 14:53 | 3 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 2 |
| TPN-260424 | OH-11853 | 2026-09-09 16:21 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260431 | OH-10272 | 2026-09-09 21:27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260448 | OH-12320 | 2026-09-13 12:53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260458 | OH-10904 | 2026-09-13 14:32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260464 | OH-12252 | 2026-09-13 21:31 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TPN-260471 | OH-11142 | 2026-09-14 17:12 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| TPN-260493 | OH-12784 | 2026-09-17 21:26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: Daily load**

| Load by day, as it was and at the January patient count |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scaled minutes = minutes that day x patients in January / patients on service that day. Red = more than the time set aside. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Weekday | On service | RN limit (min) | TECH limit (min) | Today (v3): alerts | Today (v3): min at January count | Today (v3): over? | Carewick pack: alerts | Carewick pack: min at January count | Carewick pack: over? | Dr. Crawford's list: alerts | Dr. Crawford's list: min at January count | Dr. Crawford's list: over? | Recommended: RN: alerts | Recommended: RN: min at January count |
| 2026-07-01 | Wed | 164 | 180 | 120 | 79 | 2257.28 | 1 | 2 | 57.1463 | 0 | 24 | 685.756 | 1 | 0 | 0 |
| 2026-07-02 | Thu | 164 | 180 | 120 | 46 | 1314.37 | 1 | 5 | 142.866 | 0 | 45 | 948.951 | 1 | 0 | 0 |
| 2026-07-03 | Fri | 165 | 180 | 120 | 56 | 1590.4 | 1 | 3 | 85.2 | 0 | 55 | 1227.2 | 1 | 0 | 0 |
| 2026-07-04 | Sat | 166 | 120 | 0 | 48 | 1354.99 | 1 | 3 | 84.6867 | 0 | 41 | 886.229 | 1 | 0 | 0 |
| 2026-07-05 | Sun | 167 | 120 | 0 | 59 | 1675.69 | 1 | 0 | 0 | 0 | 52 | 1185.23 | 1 | 1 | 48.2156 |
| 2026-07-06 | Mon | 167 | 180 | 120 | 56 | 1578.47 | 1 | 4 | 112.24 | 0 | 57 | 1300.24 | 1 | 1 | 35.1737 |
| 2026-07-07 | Tue | 168 | 180 | 120 | 55 | 1541.18 | 1 | 6 | 167.357 | 0 | 41 | 955.821 | 1 | 1 | 27.8929 |
| 2026-07-08 | Wed | 168 | 180 | 120 | 45 | 1255.18 | 1 | 2 | 55.7857 | 0 | 52 | 1072.89 | 1 | 2 | 55.7857 |
| 2026-07-09 | Thu | 168 | 180 | 120 | 61 | 1708.54 | 1 | 6 | 167.357 | 0 | 57 | 1255.96 | 1 | 4 | 118.643 |
| 2026-07-10 | Fri | 166 | 180 | 120 | 50 | 1418.6 | 1 | 5 | 141.145 | 0 | 53 | 1108.88 | 1 | 0 | 0 |
| 2026-07-11 | Sat | 167 | 120 | 0 | 69 | 1936.13 | 1 | 7 | 196.419 | 1 | 52 | 1214.08 | 1 | 2 | 56.1198 |
| 2026-07-12 | Sun | 168 | 120 | 0 | 59 | 1665.71 | 1 | 5 | 139.464 | 1 | 55 | 1200.96 | 1 | 3 | 103.714 |
| 2026-07-13 | Mon | 167 | 180 | 120 | 71 | 1999.37 | 1 | 4 | 112.24 | 0 | 56 | 1284.43 | 1 | 2 | 63.2335 |
| 2026-07-14 | Tue | 167 | 180 | 120 | 63 | 1789.11 | 1 | 7 | 196.419 | 1 | 61 | 1353.2 | 1 | 3 | 98.4072 |
| 2026-07-15 | Wed | 169 | 180 | 120 | 53 | 1469.57 | 1 | 4 | 110.911 | 0 | 55 | 1137.62 | 1 | 2 | 55.4556 |
| 2026-07-16 | Thu | 170 | 180 | 120 | 60 | 1653.88 | 1 | 14 | 385.906 | 1 | 64 | 1427.15 | 1 | 3 | 82.6941 |
| 2026-07-17 | Fri | 171 | 180 | 120 | 57 | 1562 | 1 | 5 | 137.018 | 0 | 60 | 1225.44 | 1 | 1 | 27.4035 |
| 2026-07-18 | Sat | 171 | 120 | 0 | 57 | 1568.95 | 1 | 3 | 82.2105 | 0 | 54 | 1163.68 | 1 | 4 | 116.561 |
| 2026-07-19 | Sun | 173 | 120 | 0 | 58 | 1577.9 | 1 | 7 | 189.607 | 1 | 62 | 1236.83 | 1 | 3 | 81.2601 |
| 2026-07-20 | Mon | 174 | 180 | 120 | 48 | 1299.52 | 1 | 7 | 188.517 | 1 | 61 | 1179.28 | 1 | 2 | 60.6897 |
| 2026-07-21 | Tue | 173 | 180 | 120 | 49 | 1334.12 | 1 | 6 | 162.52 | 0 | 62 | 1225.01 | 1 | 0 | 0 |
| 2026-07-22 | Wed | 176 | 180 | 120 | 54 | 1437.75 | 1 | 3 | 79.875 | 0 | 53 | 1097.25 | 1 | 0 | 0 |
| 2026-07-23 | Thu | 176 | 180 | 120 | 58 | 1544.25 | 1 | 10 | 266.25 | 1 | 63 | 1282.12 | 1 | 2 | 53.25 |
| 2026-07-24 | Fri | 177 | 180 | 120 | 62 | 1641.42 | 1 | 5 | 132.373 | 0 | 64 | 1289.8 | 1 | 0 | 0 |
| 2026-07-25 | Sat | 177 | 120 | 0 | 53 | 1403.15 | 1 | 2 | 52.9492 | 0 | 61 | 1141.02 | 1 | 0 | 0 |
| 2026-07-26 | Sun | 178 | 120 | 0 | 62 | 1638.88 | 1 | 3 | 78.9775 | 0 | 66 | 1376.36 | 1 | 4 | 111.978 |
| 2026-07-27 | Mon | 181 | 180 | 120 | 49 | 1275.15 | 1 | 5 | 129.447 | 0 | 55 | 1080.07 | 1 | 2 | 58.3425 |
| 2026-07-28 | Tue | 182 | 180 | 120 | 58 | 1499.87 | 1 | 3 | 77.2418 | 0 | 77 | 1471.95 | 1 | 0 | 0 |
| 2026-07-29 | Wed | 181 | 180 | 120 | 49 | 1268.59 | 1 | 5 | 129.447 | 0 | 60 | 1135.13 | 1 | 1 | 25.8895 |
| 2026-07-30 | Thu | 182 | 180 | 120 | 61 | 1570.58 | 1 | 7 | 180.231 | 1 | 72 | 1370.41 | 1 | 0 | 0 |
| 2026-07-31 | Fri | 181 | 180 | 120 | 60 | 1553.37 | 1 | 5 | 129.447 | 0 | 63 | 1280.62 | 1 | 5 | 129.447 |
| 2026-08-01 | Sat | 182 | 120 | 0 | 54 | 1415.37 | 1 | 7 | 180.231 | 1 | 59 | 1173.13 | 1 | 3 | 102.264 |
| 2026-08-02 | Sun | 184 | 120 | 0 | 59 | 1515.49 | 1 | 6 | 152.804 | 1 | 70 | 1361.97 | 1 | 3 | 89.3152 |
| 2026-08-03 | Mon | 185 | 180 | 120 | 61 | 1551.54 | 1 | 3 | 75.9892 | 0 | 62 | 1211.9 | 1 | 3 | 82.4108 |
| 2026-08-04 | Tue | 187 | 180 | 120 | 53 | 1334.47 | 1 | 3 | 75.1765 | 0 | 67 | 1258.59 | 1 | 1 | 31.4118 |
| 2026-08-05 | Wed | 187 | 180 | 120 | 59 | 1497.53 | 1 | 2 | 50.1176 | 0 | 62 | 1233.53 | 1 | 2 | 50.1176 |
| 2026-08-06 | Thu | 188 | 180 | 120 | 69 | 1726.18 | 1 | 3 | 74.7766 | 0 | 70 | 1424.62 | 1 | 4 | 99.7021 |
| 2026-08-07 | Fri | 188 | 180 | 120 | 50 | 1246.28 | 1 | 5 | 124.628 | 0 | 58 | 1108.31 | 1 | 0 | 0 |
| 2026-08-08 | Sat | 188 | 120 | 0 | 59 | 1470.61 | 1 | 2 | 49.8511 | 0 | 56 | 1091.11 | 1 | 0 | 0 |
| 2026-08-09 | Sun | 187 | 120 | 0 | 65 | 1635.18 | 1 | 5 | 125.294 | 1 | 71 | 1391.65 | 1 | 3 | 81.5294 |
| 2026-08-10 | Mon | 187 | 180 | 120 | 45 | 1127.65 | 1 | 7 | 175.412 | 0 | 57 | 1100.12 | 1 | 0 | 0 |
| 2026-08-11 | Tue | 187 | 180 | 120 | 61 | 1534.94 | 1 | 4 | 100.235 | 0 | 53 | 1017.18 | 1 | 2 | 56.4706 |
| 2026-08-12 | Wed | 185 | 180 | 120 | 51 | 1298.24 | 1 | 5 | 126.649 | 0 | 69 | 1311.79 | 1 | 4 | 107.74 |
| 2026-08-13 | Thu | 183 | 180 | 120 | 53 | 1357.15 | 1 | 5 | 128.033 | 0 | 46 | 920.754 | 1 | 0 | 0 |
| 2026-08-14 | Fri | 182 | 180 | 120 | 58 | 1518.36 | 1 | 5 | 128.736 | 0 | 68 | 1382.37 | 1 | 3 | 102.264 |
| 2026-08-15 | Sat | 185 | 120 | 0 | 50 | 1266.49 | 1 | 5 | 126.649 | 1 | 54 | 1069.2 | 1 | 0 | 0 |
| 2026-08-16 | Sun | 186 | 120 | 0 | 58 | 1467.61 | 1 | 5 | 125.968 | 1 | 62 | 1194.39 | 1 | 1 | 31.5806 |
| 2026-08-17 | Mon | 186 | 180 | 120 | 49 | 1234.48 | 1 | 5 | 125.968 | 0 | 61 | 1129.81 | 1 | 4 | 100.774 |
| 2026-08-18 | Tue | 191 | 180 | 120 | 56 | 1373.91 | 1 | 6 | 147.204 | 0 | 70 | 1321.04 | 1 | 2 | 49.0681 |
| 2026-08-19 | Wed | 190 | 180 | 120 | 52 | 1282.48 | 1 | 4 | 98.6526 | 0 | 60 | 1113.66 | 1 | 3 | 73.9895 |
| 2026-08-20 | Thu | 190 | 180 | 120 | 54 | 1344.32 | 1 | 5 | 123.316 | 0 | 70 | 1329.73 | 1 | 4 | 111.158 |
| 2026-08-21 | Fri | 194 | 180 | 120 | 52 | 1256.04 | 1 | 3 | 72.4639 | 0 | 61 | 1093.76 | 1 | 2 | 48.3093 |
| 2026-08-22 | Sat | 198 | 120 | 0 | 49 | 1159.67 | 1 | 7 | 165.667 | 1 | 64 | 1173.67 | 1 | 0 | 0 |
| 2026-08-23 | Sun | 196 | 120 | 0 | 58 | 1398.8 | 1 | 6 | 143.449 | 1 | 60 | 1143.89 | 1 | 3 | 83.8469 |
| 2026-08-24 | Mon | 199 | 180 | 120 | 45 | 1059.65 | 1 | 5 | 117.739 | 0 | 71 | 1229.79 | 1 | 2 | 47.0955 |
| 2026-08-25 | Tue | 199 | 180 | 120 | 48 | 1136.26 | 1 | 8 | 188.382 | 1 | 69 | 1229.79 | 1 | 4 | 100.161 |
| 2026-08-26 | Wed | 200 | 180 | 120 | 49 | 1148.07 | 1 | 5 | 117.15 | 0 | 79 | 1390.62 | 1 | 0 | 0 |

… (35 more rows and more columns in the original file)

**Sheet: v3 log**

| What happened to the v3 alerts |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the alert log, 4,936 alerts. No alerts were raised August 18 and 19 (outage). |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | What it looks for | Reviewed, no call | Called, nothing changed | Called the doctor's office, no order | Medication changed | Visit | Alerts | Phoned | Share phoned | Medication change or visit, per 100 alerts | Minutes on phoned alerts | Minutes per phoned alert |
| V3-1 | Weight up 3 lb or more over enrollment weight | 2541 | 236 | 6 | 26 | 3 | 2812 | 271 | 0.0964 | 1.0313 | 3746 | 13.8229 |
| V3-2 | Systolic over 150 | 578 | 52 | 0 | 4 | 0 | 634 | 56 | 0.0883 | 0.6309 | 736 | 13.1429 |
| V3-3 | Systolic under 90 | 0 | 25 | 0 | 22 | 0 | 47 | 47 | 1 | 46.8085 | 837 | 17.8085 |
| V3-4 | Pulse over 100 | 472 | 38 | 1 | 2 | 0 | 513 | 41 | 0.0799 | 0.3899 | 522 | 12.7317 |
| V3-5 | Pulse under 50 | 0 | 1 | 0 | 10 | 0 | 11 | 11 | 1 | 90.9091 | 268 | 24.3636 |
| V3-6 | Oxygen under 92 | 838 | 73 | 4 | 0 | 4 | 919 | 81 | 0.0881 | 0.4353 | 1076 | 13.284 |
| All |   | 4429 | 425 | 11 | 64 | 7 | 4936 | 507 | 0.1027 | 1.4384 | 7185 | 14.1716 |
| The 37 stays that count: what the log shows between 7 days and 24 hours before admission |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Had at least one alert on the list in time | 24 |   |   |   |   |   |   |   |   |   |   |
|   | Somebody was phoned | 8 |   |   |   |   |   |   |   |   |   |   |
|   | A medication was changed or a nurse sent | 0 |   |   |   |   |   |   |   |   |   |   |
|   | The log shows 24 stays with a timely alert and the replay 25. The other one fell in the outage. |   |   |   |   |   |   |   |   |   |   |   |
| RN minutes a day actually spent on alerts in Q3, with 90% of alerts only reviewed |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Average weekday (180 set aside) | 238.266 |   |   |   |   |   |   |   |   |   |   |
|   | Average weekend day (120 set aside) | 234.692 |   |   |   |   |   |   |   |   |   |   |
|   | Weekdays over 180, of 64 with alerts | 60 |   |   |   |   |   |   |   |   |   |   |
|   | Weekend days over 120, of 26 | 26 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options tested**

| What happens if one thing in the recommended set changes |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line is the whole set of at most 6 rules with one change, replayed on Q3. Loads at 330 patients. Values, not formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change | Stays caught (of 37) | Caught if HL-1 hubs are swapped | RN alerts in Q3 | RN min, average weekday | RN min, busiest weekday | Weekdays over 180 | RN min, average weekend day | RN min, busiest weekend day | Weekend days over 120 | TECH alerts in Q3 | TECH min, average weekday | TECH min, busiest weekday | Weekdays TECH over 120 |
| Recommended set (v4), as written | 27 | 28 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 147 | 31 | 104 | 0 |
| Weight: 3 lb in a week | 29 | 30 | 426 | 110 | 289 | 7 | 144 | 281 | 16 | 147 | 31 | 104 | 0 |
| Weight: 3.5 lb in a week | 27 | 28 | 217 | 58 | 155 | 0 | 78 | 181 | 5 | 147 | 31 | 104 | 0 |
| Weight: 4.5 lb in a week | 24 | 24 | 106 | 32 | 111 | 0 | 36 | 110 | 0 | 147 | 31 | 104 | 0 |
| Weight: 5 lb in a week | 22 | 22 | 95 | 28 | 115 | 0 | 35 | 110 | 0 | 147 | 31 | 104 | 0 |
| Weight: 3 lb in 72 hours | 28 | 29 | 261 | 73 | 210 | 2 | 80 | 205 | 3 | 147 | 31 | 104 | 0 |
| Weight: 3 lb in 30 hours | 19 | 19 | 159 | 47 | 136 | 0 | 51 | 128 | 1 | 147 | 31 | 104 | 0 |
| Weight: 2 lb in 24 hours (Dr. Crawford no. 1) instead | 20 | 20 | 381 | 108 | 224 | 8 | 108 | 217 | 10 | 147 | 31 | 104 | 0 |
| Weight: 2 lb in 30 hours instead | 26 | 27 | 683 | 188 | 324 | 34 | 194 | 349 | 23 | 147 | 31 | 104 | 0 |
| Weight: 4 lb, repeat after 72 hours | 27 | 28 | 183 | 51 | 133 | 0 | 63 | 158 | 3 | 147 | 31 | 104 | 0 |
| Weight: 4 lb, repeat after 120 hours | 27 | 28 | 161 | 45 | 155 | 0 | 55 | 158 | 1 | 147 | 31 | 104 | 0 |
| Weight filter off | 27 | 28 | 187 | 52 | 129 | 0 | 64 | 134 | 2 | 147 | 31 | 104 | 0 |
| Weight filter 10 lb | 27 | 28 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 147 | 31 | 104 | 0 |
| Weight filter 20 lb | 27 | 28 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 147 | 31 | 104 | 0 |
| Low systolic: two readings in a row | 27 | 28 | 140 | 40 | 129 | 0 | 44 | 115 | 0 | 147 | 31 | 104 | 0 |
| Low systolic: repeat after 24 hours | 27 | 28 | 170 | 50 | 144 | 0 | 57 | 134 | 1 | 147 | 31 | 104 | 0 |
| Fast pulse over 110 twice, in place of slow pulse | 28 | 29 | 151 | 42 | 129 | 0 | 46 | 117 | 0 | 147 | 31 | 104 | 0 |
| Fast pulse over 110 once, in place of slow pulse | 29 | 30 | 221 | 61 | 155 | 0 | 66 | 144 | 4 | 147 | 31 | 104 | 0 |
| Fast pulse over 100 once, in place of slow pulse | 29 | 30 | 544 | 151 | 306 | 23 | 148 | 232 | 17 | 147 | 31 | 104 | 0 |
| High systolic over 150, in place of slow pulse | 27 | 28 | 795 | 221 | 440 | 48 | 217 | 365 | 24 | 147 | 31 | 104 | 0 |
| High systolic over 160 twice, in place of slow pulse | 27 | 28 | 160 | 45 | 136 | 0 | 47 | 117 | 0 | 147 | 31 | 104 | 0 |
| One oxygen rule for everyone: under 90; fast pulse over 110 twice in the freed slot | 25 | 26 | 202 | 56 | 176 | 0 | 67 | 158 | 4 | 147 | 31 | 104 | 0 |
| One oxygen rule for everyone: under 92 (in place of both) | 28 | 29 | 711 | 195 | 334 | 39 | 203 | 336 | 22 | 147 | 31 | 104 | 0 |
| Nothing received: 24 hours | 32 | 32 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 1775 | 379 | 954 | 63 |
| Nothing received: 48 hours | 30 | 30 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 444 | 94 | 248 | 16 |
| Nothing received: 72 hours | 27 | 28 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 140 | 30 | 104 | 0 |
| Nothing received: holds ignored | 27 | 28 | 155 | 43 | 129 | 0 | 54 | 134 | 1 | 299 | 64 | 243 | 9 |
| Red = fewer than 26 stays caught (7 in 10 of 37 is 25.9), or more days over the limit than the recommended set. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The settings were chosen on the same quarter they are scored on, so expect real results a little below these. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fast pulse over 110 twice would catch one more stay than slow pulse. Slow pulse was kept because 10 of its 11 v3 alerts ended in a medication change. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Can the replay be trusted, and how much do the results move? |   |   |   |   |   |
|---|---|---|---|---|---|
| 1. Replay of v3 against the real log |   |   |   |   |   |
| Rule | In the log | In the replay | Difference | Replay with August 18 and 19 switched off | Same alert, same second, same value |
| V3-1 | 2812 | 2864 | 52 | 2812 | 2812 |
| V3-2 | 634 | 650 | 16 | 634 | 634 |
| V3-3 | 47 | 47 | 0 | 47 | 47 |
| V3-4 | 513 | 523 | 10 | 513 | 513 |
| V3-5 | 11 | 11 | 0 | 11 | 11 |
| V3-6 | 919 | 933 | 14 | 919 | 919 |
| All | 4936 | 5028 | 92 | 4936 | 4936 |
| 2. Stays caught if we judge differently (values) |   |   |   |   |   |
|   | Stays | Today (v3) | Carewick pack | Dr. Crawford's list | Recommended (v4) |
| As judged by the committee rules | 37 | 25 | 17 | 35 | 27 |
| The 13 HL-1 patients already on HL-3 hubs | 37 | 28 | 19 | 35 | 28 |
| Only stays with an I50.x principal code (misses I11.0, I13.x) | 12 | 6 | 4 | 10 | 7 |
| ED-only heart failure visits counted too | 40 | 28 | 18 | 38 | 28 |
| Alert at least 48 hours ahead, not 24 | 37 | 25 | 15 | 34 | 21 |
| Alert up to 14 days ahead, not 7 | 37 | 32 | 18 | 37 | 27 |
| 3. Recommended set, stays caught by month (values) |   |   |   |   |   |
| Month | Stays | Caught |   |   |   |
| July | 10 | 7 |   |   |   |
| August | 17 | 14 |   |   |   |
| September | 10 | 6 |   |   |   |
| 27 of 37 is 73%. With this few stays the true rate could be anywhere from about 57% to 85% (95% interval, Wilson). |   |   |   |   |   |
| 4. Chance of a day over the limit at 330 patients (values, simulated) |   |   |   |   |   |
| 200,000 simulated days: alerts arrive at random at the Q3 rate, call times drawn from the log | Average min | 95th percentile | Chance over limit |   |   |
| RN, weekday, limit 180 | 42 | 91 | 0.0001 |   |   |
| RN, weekend day, limit 120 | 53 | 109 | 0.029 |   |   |
| In practice: about one weekend day a quarter over the 120 minutes. |   |   |   |   |   |

**Sheet: Alerts**

| Every alert in the replay |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| "In front of staff" is the raise time if that list was staffed, otherwise the start of its next shift. |   |   |   |   |   |   |   |   |   |   |
| Set | Patient | Rule | List | Raised | In front of staff | Day worked | Value | Compared with (lb) | Call type | Minutes |
| v3 | OH-10332 | V3-1 | RN | 2026-07-01 05:38 | 2026-07-01 08:00 | 2026-07-01 | 162.2 | 157.8 | OTHER | 14.2 |
| v3 | OH-10941 | V3-1 | RN | 2026-07-01 05:53 | 2026-07-01 08:00 | 2026-07-01 | 177 | 169 | OTHER | 14.2 |
| v3 | OH-10941 | V3-6 | RN | 2026-07-01 05:53 | 2026-07-01 08:00 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-11285 | V3-1 | RN | 2026-07-01 05:58 | 2026-07-01 08:00 | 2026-07-01 | 232.2 | 227.8 | OTHER | 14.2 |
| v3 | OH-11413 | V3-1 | RN | 2026-07-01 06:00 | 2026-07-01 08:00 | 2026-07-01 | 178.2 | 174.7 | OTHER | 14.2 |
| v3 | OH-11413 | V3-2 | RN | 2026-07-01 06:00 | 2026-07-01 08:00 | 2026-07-01 | 156 |   | OTHER | 14.2 |
| v3 | OH-10872 | V3-1 | RN | 2026-07-01 06:02 | 2026-07-01 08:00 | 2026-07-01 | 230.4 | 220.8 | OTHER | 14.2 |
| v3 | OH-11411 | V3-1 | RN | 2026-07-01 06:13 | 2026-07-01 08:00 | 2026-07-01 | 238.8 | 229.5 | OTHER | 14.2 |
| v3 | OH-10339 | V3-6 | RN | 2026-07-01 06:23 | 2026-07-01 08:00 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-11923 | V3-1 | RN | 2026-07-01 06:29 | 2026-07-01 08:00 | 2026-07-01 | 173.6 | 166.1 | OTHER | 14.2 |
| v3 | OH-11609 | V3-1 | RN | 2026-07-01 06:31 | 2026-07-01 08:00 | 2026-07-01 | 225 | 215.9 | OTHER | 14.2 |
| v3 | OH-11284 | V3-1 | RN | 2026-07-01 06:37 | 2026-07-01 08:00 | 2026-07-01 | 235.2 | 225.5 | OTHER | 14.2 |
| v3 | OH-11555 | V3-4 | RN | 2026-07-01 06:45 | 2026-07-01 08:00 | 2026-07-01 | 104 |   | OTHER | 14.2 |
| v3 | OH-10664 | V3-1 | RN | 2026-07-01 06:53 | 2026-07-01 08:00 | 2026-07-01 | 183.6 | 180.5 | OTHER | 14.2 |
| v3 | OH-11975 | V3-1 | RN | 2026-07-01 06:55 | 2026-07-01 08:00 | 2026-07-01 | 198.2 | 188.5 | OTHER | 14.2 |
| v3 | OH-11985 | V3-6 | RN | 2026-07-01 07:03 | 2026-07-01 08:00 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-11056 | V3-2 | RN | 2026-07-01 07:04 | 2026-07-01 08:00 | 2026-07-01 | 153 |   | OTHER | 14.2 |
| v3 | OH-12052 | V3-1 | RN | 2026-07-01 07:06 | 2026-07-01 08:00 | 2026-07-01 | 192.8 | 182.8 | OTHER | 14.2 |
| v3 | OH-12806 | V3-2 | RN | 2026-07-01 07:08 | 2026-07-01 08:00 | 2026-07-01 | 161 |   | OTHER | 14.2 |
| v3 | OH-11073 | V3-1 | RN | 2026-07-01 07:12 | 2026-07-01 08:00 | 2026-07-01 | 150 | 141.1 | OTHER | 14.2 |
| v3 | OH-11925 | V3-1 | RN | 2026-07-01 07:13 | 2026-07-01 08:00 | 2026-07-01 | 222.6 | 215.2 | OTHER | 14.2 |
| v3 | OH-10768 | V3-1 | RN | 2026-07-01 07:14 | 2026-07-01 08:00 | 2026-07-01 | 175.8 | 169 | OTHER | 14.2 |
| v3 | OH-10250 | V3-1 | RN | 2026-07-01 07:14 | 2026-07-01 08:00 | 2026-07-01 | 219.8 | 212.4 | OTHER | 14.2 |
| v3 | OH-12201 | V3-1 | RN | 2026-07-01 07:14 | 2026-07-01 08:00 | 2026-07-01 | 190.2 | 183.2 | OTHER | 14.2 |
| v3 | OH-10486 | V3-1 | RN | 2026-07-01 07:15 | 2026-07-01 08:00 | 2026-07-01 | 173.2 | 161.3 | OTHER | 14.2 |
| v3 | OH-12132 | V3-6 | RN | 2026-07-01 07:19 | 2026-07-01 08:00 | 2026-07-01 | 90 |   | OTHER | 14.2 |
| v3 | OH-10752 | V3-1 | RN | 2026-07-01 07:20 | 2026-07-01 08:00 | 2026-07-01 | 157.8 | 153.3 | OTHER | 14.2 |
| v3 | OH-10288 | V3-1 | RN | 2026-07-01 07:22 | 2026-07-01 08:00 | 2026-07-01 | 229.8 | 219.4 | OTHER | 14.2 |
| v3 | OH-12803 | V3-1 | RN | 2026-07-01 07:27 | 2026-07-01 08:00 | 2026-07-01 | 187.2 | 178.9 | OTHER | 14.2 |
| v3 | OH-10879 | V3-6 | RN | 2026-07-01 07:30 | 2026-07-01 08:00 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-11382 | V3-1 | RN | 2026-07-01 07:30 | 2026-07-01 08:00 | 2026-07-01 | 242.6 | 238.8 | OTHER | 14.2 |
| v3 | OH-11382 | V3-4 | RN | 2026-07-01 07:30 | 2026-07-01 08:00 | 2026-07-01 | 102 |   | OTHER | 14.2 |
| v3 | OH-10242 | V3-1 | RN | 2026-07-01 07:31 | 2026-07-01 08:00 | 2026-07-01 | 219.2 | 209.5 | OTHER | 14.2 |
| v3 | OH-12034 | V3-6 | RN | 2026-07-01 07:32 | 2026-07-01 08:00 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-11910 | V3-1 | RN | 2026-07-01 07:35 | 2026-07-01 08:00 | 2026-07-01 | 239.4 | 234.8 | OTHER | 14.2 |
| v3 | OH-10277 | V3-1 | RN | 2026-07-01 07:35 | 2026-07-01 08:00 | 2026-07-01 | 219.2 | 215.2 | OTHER | 14.2 |
| v3 | OH-11568 | V3-1 | RN | 2026-07-01 07:36 | 2026-07-01 08:00 | 2026-07-01 | 220.6 | 211.1 | OTHER | 14.2 |
| v3 | OH-10608 | V3-1 | RN | 2026-07-01 07:36 | 2026-07-01 08:00 | 2026-07-01 | 190.6 | 178.7 | OTHER | 14.2 |
| v3 | OH-10608 | V3-2 | RN | 2026-07-01 07:36 | 2026-07-01 08:00 | 2026-07-01 | 159 |   | OTHER | 14.2 |
| v3 | OH-10801 | V3-1 | RN | 2026-07-01 07:36 | 2026-07-01 08:00 | 2026-07-01 | 210.4 | 203.1 | OTHER | 14.2 |
| v3 | OH-12441 | V3-1 | RN | 2026-07-01 07:40 | 2026-07-01 08:00 | 2026-07-01 | 217.8 | 208.7 | OTHER | 14.2 |
| v3 | OH-12019 | V3-4 | RN | 2026-07-01 07:42 | 2026-07-01 08:00 | 2026-07-01 | 106 |   | OTHER | 14.2 |
| v3 | OH-10647 | V3-1 | RN | 2026-07-01 07:44 | 2026-07-01 08:00 | 2026-07-01 | 121.4 | 115.1 | OTHER | 14.2 |
| v3 | OH-11209 | V3-2 | RN | 2026-07-01 07:47 | 2026-07-01 08:00 | 2026-07-01 | 161 |   | OTHER | 14.2 |
| v3 | OH-12385 | V3-1 | RN | 2026-07-01 07:48 | 2026-07-01 08:00 | 2026-07-01 | 174.6 | 167.4 | OTHER | 14.2 |
| v3 | OH-12327 | V3-6 | RN | 2026-07-01 07:51 | 2026-07-01 08:00 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-12212 | V3-2 | RN | 2026-07-01 07:52 | 2026-07-01 08:00 | 2026-07-01 | 156 |   | OTHER | 14.2 |
| v3 | OH-11633 | V3-2 | RN | 2026-07-01 08:00 | 2026-07-01 08:00 | 2026-07-01 | 154 |   | OTHER | 14.2 |
| v3 | OH-11093 | V3-1 | RN | 2026-07-01 08:01 | 2026-07-01 08:01 | 2026-07-01 | 252.6 | 245.4 | OTHER | 14.2 |
| v3 | OH-11079 | V3-1 | RN | 2026-07-01 08:01 | 2026-07-01 08:01 | 2026-07-01 | 212.8 | 206.4 | OTHER | 14.2 |
| v3 | OH-12120 | V3-1 | RN | 2026-07-01 08:04 | 2026-07-01 08:04 | 2026-07-01 | 193.4 | 189.9 | OTHER | 14.2 |
| v3 | OH-11403 | V3-1 | RN | 2026-07-01 08:06 | 2026-07-01 08:06 | 2026-07-01 | 218.8 | 209.7 | OTHER | 14.2 |
| v3 | OH-11403 | V3-6 | RN | 2026-07-01 08:06 | 2026-07-01 08:06 | 2026-07-01 | 91 |   | OTHER | 14.2 |
| v3 | OH-11053 | V3-1 | RN | 2026-07-01 08:08 | 2026-07-01 08:08 | 2026-07-01 | 173.2 | 167.3 | OTHER | 14.2 |
| v3 | OH-11367 | V3-1 | RN | 2026-07-01 08:11 | 2026-07-01 08:11 | 2026-07-01 | 220.4 | 210 | OTHER | 14.2 |
| v3 | OH-10478 | V3-1 | RN | 2026-07-01 08:15 | 2026-07-01 08:15 | 2026-07-01 | 178.2 | 174.4 | OTHER | 14.2 |
| v3 | OH-12710 | V3-1 | RN | 2026-07-01 08:15 | 2026-07-01 08:15 | 2026-07-01 | 229.2 | 225.9 | OTHER | 14.2 |

… (11,497 more rows in the original file)

**Sheet: Test cases**

| Sandbox test cases for Old Harbor HF v4 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Load the rule set at 00:00 on Monday, December 7, 2026 (sandbox clock), then the patients and readings from the next sheets. To use other dates, move every date by whole weeks. |   |   |   |   |   |   |   |   |
| Case | Patient | What happens | What it proves | Readings | Expected alerts | Why | Actual alerts (Lucas) | Pass? |
| T01 | TEST-01 | Weight up exactly 4.0 lb over two days | V4-1 fires at the limit | Mon 07 07:00 150.0 lb<br>Tue 08 07:00 151.6 lb<br>Wed 09 07:00 154.0 lb | V4-1 at Wed 09 07:02 | 154.0 is 4.0 above the week low of 150.0. "4 or more" includes 4.0. |   |   |
| T02 | TEST-02 | Weight up 3.9 lb | V4-1 stays quiet just under the limit | Mon 07 07:00 150.0 lb<br>Tue 08 07:00 151.6 lb<br>Wed 09 07:00 153.9 lb | No alert | 3.9 is under 4. |   |   |
| T03 | TEST-03 | Low weight measured exactly 168 hours earlier | Window includes its edge (guide 2.2) | Mon 07 08:00 150.0 lb<br>Wed 09 08:00 151.0 lb<br>Fri 11 08:00 151.0 lb<br>Sun 13 08:00 151.0 lb<br>Mon 14 08:00 154.0 lb | V4-1 at Mon 14 08:02 | The 150.0 is exactly 168 hours old, so it still counts: +4.0. |   |   |
| T04 | TEST-04 | Low weight measured 168 hours and 1 minute earlier | Window ends at 168 hours | Mon 07 08:00 150.0 lb<br>Wed 09 08:00 151.0 lb<br>Fri 11 08:00 151.0 lb<br>Sun 13 08:00 151.0 lb<br>Mon 14 08:01 154.0 lb | No alert | The 150.0 has dropped out. The low is now 151.0: +3.0. |   |   |
| T05 | TEST-05 | Weight keeps climbing after an alert | V4-1 repeat lockout, 168 hours | Mon 07 08:00 150.0 lb<br>Wed 09 08:00 154.0 lb<br>Fri 11 08:00 156.0 lb<br>Sun 13 08:00 158.0 lb<br>Tue 15 08:00 159.0 lb<br>Wed 16 08:05 160.0 lb | V4-1 at Wed 09 08:02<br>V4-1 at Wed 16 08:07 | Days 4 to 8 are inside the 168-hour lockout. On day 9 the lockout is over and 160.0 is 6.0 above the low still in the window, 154.0. |   |   |
| T06 | TEST-06 | Weight up 2.4 lb overnight | No overnight rule in this set | Mon 07 07:00 150.0 lb<br>Tue 08 07:05 152.4 lb | No alert | Deliberate. An overnight gain only alerts when it reaches 4 lb. |   |   |
| T07 | TEST-07 | Someone lighter uses the scale once | Filter: wrong person not used as history | Mon 07 07:00 180.0 lb<br>Tue 08 07:00 131.0 lb<br>Wed 09 07:00 180.6 lb<br>Baseline 180.0 lb | No alert | 131.0 is 49 lb off, so it is set aside. Without the filter 180.6 would look like +49.6. |   |   |
| T08 | TEST-08 | Someone heavier uses the scale once | Filter: wrong person not used as the reading | Mon 07 07:00 181.0 lb<br>Tue 08 07:00 226.0 lb<br>Wed 09 07:00 181.2 lb<br>Baseline 180.0 lb | No alert | 226.0 is 45 lb off and is set aside. |   |   |
| T09 | TEST-09 | Weight differs from the last by exactly 15.0 lb | Filter accepts at its limit | Mon 07 07:00 180.0 lb<br>Tue 08 07:00 195.0 lb<br>Baseline 180.0 lb | V4-1 at Tue 08 07:02 | The filter sets aside "more than" 15. 15.0 is accepted, and +15.0 alerts. |   |   |
| T10 | TEST-10 | Weight differs from the last by 15.1 lb | Filter sets aside just over its limit | Mon 07 07:00 180.0 lb<br>Tue 08 07:00 195.1 lb<br>Baseline 180.0 lb | No alert | 15.1 is more than 15: set aside, no alert. |   |   |
| T11 | TEST-11 | A true new weight after a week of set-aside readings | Filter: 168-hour reset (guide 4.1) | Mon 07 08:00 180.0 lb<br>Wed 09 08:00 200.0 lb<br>Fri 11 08:00 200.0 lb<br>Sun 13 08:00 200.0 lb<br>Mon 14 09:00 200.0 lb<br>Tue 15 09:00 204.0 lb<br>Baseline 180.0 lb | V4-1 at Tue 15 09:02 | Days 2 to 6 are set aside. Day 7 comes 169 hours after the last accepted weight, so 200.0 is accepted, but no accepted weight is left in its window, so the rule is not evaluated. Day 8 is +4.0 on day 7. |   |   |
| T12 | TEST-12 | Enrollment weight is far out of date | Filter starts from baseline\_weight\_lb (guide 4.1) | Mon 07 07:00 176.0 lb<br>Tue 08 07:00 178.0 lb<br>Wed 09 07:00 181.0 lb<br>Baseline 160.0 lb | No alert | All three are more than 15 lb above the stored baseline, so all are set aside and a true +5.0 is missed. This is why baselines are checked before January 4. |   |   |
| T13 | TEST-13 | Systolic 89, once | V4-2 fires | Mon 07 07:00 systolic 89 | V4-2 at Mon 07 07:02 | 89 is under 90. One reading is enough. |   |   |
| T14 | TEST-14 | Systolic 90 | V4-2 stays quiet at the limit | Mon 07 07:00 systolic 90 | No alert | "Under 90" does not include 90. |   |   |
| T15 | TEST-15 | Systolic low several days running | V4-2 repeat lockout, 72 hours | Mon 07 07:00 systolic 88<br>Tue 08 07:00 systolic 85<br>Wed 09 07:00 systolic 86<br>Thu 10 07:05 systolic 84 | V4-2 at Mon 07 07:02<br>V4-2 at Thu 10 07:07 | Days 1 and 2 are inside 72 hours. Day 3 is 72 hours 5 minutes after the first alert. |   |   |
| T16 | TEST-16 | Pulse 49, then low for days | V4-3 fires once, then repeat lockout, 72 hours | Mon 07 07:00 pulse 49<br>Tue 08 07:00 pulse 47<br>Thu 10 07:05 pulse 46 | V4-3 at Mon 07 07:02<br>V4-3 at Thu 10 07:07 | 49 is under 50. Day 1 is inside 72 hours. Day 3 is 72 hours 5 minutes after the first alert. |   |   |
| T17 | TEST-17 | Pulse 50 | V4-3 stays quiet at the limit | Mon 07 07:00 pulse 50 | No alert | "Under 50" does not include 50. |   |   |
| T18 | TEST-18 | Oxygen 91, no COPD tag | V4-4 fires | Mon 07 07:00 oxygen 91<br>Tags: CKD | V4-4 at Mon 07 07:02 | 91 is under 92 and the patient has no COPD tag. |   |   |
| T19 | TEST-19 | Oxygen 92, no COPD tag | V4-4 stays quiet at the limit | Mon 07 07:00 oxygen 92 | No alert | "Under 92" does not include 92. |   |   |
| T20 | TEST-20 | Oxygen 90, COPD tag | Lung patient at usual level: no alert | Mon 07 07:00 oxygen 90<br>Tags: COPD;HOME\_O2 | No alert | V4-4 skips COPD. V4-5 needs under 88. |   |   |
| T21 | TEST-21 | Oxygen 88, COPD tag | V4-5 stays quiet at the limit | Mon 07 07:00 oxygen 88<br>Tags: COPD | No alert | "Under 88" does not include 88. |   |   |
| T22 | TEST-22 | Oxygen 87, COPD among four tags | V4-5 covers lung patients; tag found anywhere in the list | Mon 07 07:00 oxygen 87<br>Tags: AFIB;CKD;COPD;HOME\_O2 | V4-5 at Mon 07 07:02 | V4-4 must skip this patient. V4-5 applies to everyone. |   |   |
| T23 | TEST-23 | Oxygen 87, no COPD tag | Two rules can fire on one reading | Mon 07 07:00 oxygen 87 | V4-4 at Mon 07 07:02<br>V4-5 at Mon 07 07:02 | Under 92 and under 88. Expect two lines on the list and one call. |   |   |
| T24 | TEST-24 | Oxygen 86 two mornings running, no COPD tag | V4-5 repeats after 24 hours, V4-4 after 72 | Mon 07 07:00 oxygen 86<br>Tue 08 07:05 oxygen 86 | V4-4 at Mon 07 07:02<br>V4-5 at Mon 07 07:02<br>V4-5 at Tue 08 07:07 | The lockouts are separate. Only V4-5 is free again on day 1. |   |   |
| T25 | TEST-25 | Low systolic that arrives 25 hours late | Old readings do not alert (guide 1.2) | Mon 07 08:00 systolic 82 (received Tue 08 09:00) | No alert | More than 24 hours old on receipt: filed, no alert. |   |   |
| T26 | TEST-26 | Low systolic that arrives exactly 24 hours late | 24 hours is still in time | Mon 07 08:00 systolic 82 (received Tue 08 08:00) | V4-2 at Tue 08 08:00 | Not more than 24 hours old. Raise time is the receipt time. |   |   |
| T27 | TEST-27 | HL-1 batch: an old low weight and today's weight together | Old readings still count as history | Mon 07 07:00 150.0 lb (received Wed 09 07:10)<br>Tue 08 07:00 151.8 lb (received Wed 09 07:10)<br>Wed 09 07:00 154.2 lb (received Wed 09 07:10) | V4-1 at Wed 09 07:10 | The first reading is too old to alert but sets the low. 154.2 is +4.2. |   |   |
| T28 | TEST-28 | Systolic 84 while on hold | Holds do not silence reading rules (guide 1.4) | Tue 08 07:00 systolic 84<br>On hold Mon 07 12:00 to Fri 11 12:00 | V4-2 at Tue 08 07:02 | Readings sent during a hold are evaluated like any others. |   |   |
| T29 | TEST-29 | Blood pressure, oxygen and weight blank | Blanks raise nothing and cause no error | Mon 07 07:00 weight blank, systolic blank, oxygen blank<br>Tue 08 07:00 weight blank, systolic blank, oxygen blank | No alert | Only the pulse, 72, can be tested. |   |   |
| T30 | TEST-30 | Pulse 128 two days running and systolic 186 | Two things this set leaves out on purpose | Mon 07 07:00 systolic 186, pulse 128<br>Tue 08 07:00 systolic 186, pulse 128 | No alert | No fast pulse rule and no high systolic rule. See the committee paper. |   |   |
| T31 | TEST-31 | Last reading received exactly 60 hours before 9:00 | V4-6 fires at the limit, on the TECH list | Mon 07 20:58 normal readings | V4-6 at Thu 10 09:00 | Monday 21:00 to Thursday 09:00 is 60 hours. Wednesday 09:00 was 36. |   |   |
| T32 | TEST-32 | Last reading received 59 hours 59 minutes before 9:00 | V4-6 stays quiet just under the limit | Mon 07 20:58 normal readings | No alert | One minute short on Thursday at 09:00. |   |   |
| T33 | TEST-33 | Weighs Monday, then nothing all week | V4-6 timing, lockout and weekend | Mon 07 07:00 normal readings | V4-6 at Thu 10 09:00<br>V4-6 at Sun 13 09:00 | Wednesday is 50 hours: quiet. Thursday is 74: alert. Friday and Saturday are locked out. Sunday is 72 hours after the first alert: alert again, worked Monday 8:30. |   |   |
| T34 | TEST-34 | Silent while on hold | V4-6 respects holds | Mon 07 07:00 normal readings<br>On hold Tue 08 10:00 to Sun 13 12:00 | No alert | On hold at every 09:00 run once 60 hours have passed. |   |   |
| T35 | TEST-35 | Still silent when the hold ends | V4-6 starts again after a hold | Mon 07 07:00 normal readings<br>On hold Tue 08 10:00 to Fri 11 12:00 | V4-6 at Sat 12 09:00 | First 09:00 run after the hold ends is Saturday. 122 hours since the last reading. |   |   |
| T36 | TEST-36 | New patient, nothing ever received | V4-6 counts from 00:00 on the enrollment date | None | V4-6 at Fri 11 09:00 | Enrolled Tuesday. Thursday 09:00 is 57 hours: quiet. Friday is 81: alert. |   |   |
| T37 | TEST-37 | Only a set-aside weight is sent | A set-aside weight still counts as a transmission | Mon 07 07:00 150.0 lb<br>Wed 09 07:00 205.0 lb, systolic blank, oxygen blank | No alert | 205.0 is set aside for the weight rule but resets the 60-hour clock. Friday 09:00 is 50 hours. |   |   |
| Also check |   |   |   |   |   |   |   |   |
| - The file loads. A rejected file means a limit or field name is wrong; send back the message. |   |   |   |   |   |   |   |   |
| - On the worklist screen: V4-1 to V4-5 appear on the RN list and V4-6 on the TECH list, each with its full wording and no cut-off text (use T01, T13, T16, T18, T22 and T33). |   |   |   |   |   |   |   |   |
| - Load the SILENT file in place of the LIVE one and rerun T13: the alert must be in the log and on no list. |   |   |   |   |   |   |   |   |
| - Replay: if the sandbox takes the Q3 extract (load the set at 00:00 July 1, 2026), it should raise V4-1 104, V4-2 32, V4-3 10, V4-4 7, V4-5 2, V4-6 147. The full list is on the Alerts sheet, set v4. |   |   |   |   |   |   |   |   |
| - Every case must match exactly: same rule, same time to the minute, nothing extra. One mismatch stops the go-live until it is explained. |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Test patients, Test readings, Test expected)

## old\_harbor\_hf\_v4\_LIVE.json

[Open the file](output/old_harbor_hf_v4_LIVE.json) · JSON data, 2 KB

```
{
  "schema": "hearthline-rules/4",
  "set_name": "Old Harbor HF v4",
  "version": "4.0",
  "mode": "LIVE",
  "max_weight_step_lb": 15,
  "rules": [
    {
      "rule_id": "V4-1",
      "label": "Weight up 4 lb in a week",
      "type": "CHANGE",
      "metric": "WEIGHT",
      "value": 4,
      "compare_to": "WINDOW_MIN",
      "lookback_hours": 168,
      "lockout_hours": 168,
      "worklist": "RN",
      "message": "Up 4 lb or more in a week. Call today: swelling, breathing, salt, missed pills. Ask if anyone else used the scale."
    },
    {
      "rule_id": "V4-2",
      "label": "Low systolic",
      "type": "THRESHOLD",
      "metric": "SBP",
      "operator": "LT",
      "value": 90,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Systolic under 90. Call first: dizzy, faint, any fall? Repeat seated after 5 min. Symptoms or still low: call doctor."
    },
    {
      "rule_id": "V4-3",
      "label": "Slow pulse",
      "type": "THRESHOLD",
      "metric": "HR",
      "operator": "LT",
      "value": 50,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Pulse under 50. Call first: faint, very tired? Count pulse by hand. Check digoxin and beta blocker. Call the doctor."
    },
    {
      "rule_id": "V4-4",
      "label": "Low oxygen, no COPD tag",
      "type": "THRESHOLD",
      "metric": "SPO2",
      "operator": "LT",
      "value": 92,
      "consecutive": 1,
      "lockout_hours": 72,
      "exclude_tag": "COPD",
      "worklist": "RN",
      "message": "Oxygen under 92, no COPD. Call: short of breath? Warm hands and repeat. Still under 92 or symptoms: call the doctor."
    },
    {
      "rule_id": "V4-5",
      "label": "Very low oxygen, every patient",
      "type": "THRESHOLD",
      "metric": "SPO2",
      "operator": "LT",
      "value": 88,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "Oxygen under 88. Call first: warm hands, check O2 tubing, repeat. Still low: doctor now. Struggling to breathe: 911."
    },
    {
      "rule_id": "V4-6",
      "label": "Nothing received for 60 hours",
      "type": "NO_DATA",
      "hours": 60,
      "respect_hold": true,
      "lockout_hours": 72,
      "worklist": "TECH",
      "message": "Nothing received for 60 hours. Call: are you all right? Check hub and scale. Symptoms or no answer: pass to RN today."
    }
  ]
}
```

## old\_harbor\_hf\_v4\_SILENT.json

[Open the file](output/old_harbor_hf_v4_SILENT.json) · JSON data, 2 KB

```
{
  "schema": "hearthline-rules/4",
  "set_name": "Old Harbor HF v4",
  "version": "4.0",
  "mode": "SILENT",
  "max_weight_step_lb": 15,
  "rules": [
    {
      "rule_id": "V4-1",
      "label": "Weight up 4 lb in a week",
      "type": "CHANGE",
      "metric": "WEIGHT",
      "value": 4,
      "compare_to": "WINDOW_MIN",
      "lookback_hours": 168,
      "lockout_hours": 168,
      "worklist": "RN",
      "message": "Up 4 lb or more in a week. Call today: swelling, breathing, salt, missed pills. Ask if anyone else used the scale."
    },
    {
      "rule_id": "V4-2",
      "label": "Low systolic",
      "type": "THRESHOLD",
      "metric": "SBP",
      "operator": "LT",
      "value": 90,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Systolic under 90. Call first: dizzy, faint, any fall? Repeat seated after 5 min. Symptoms or still low: call doctor."
    },
    {
      "rule_id": "V4-3",
      "label": "Slow pulse",
      "type": "THRESHOLD",
      "metric": "HR",
      "operator": "LT",
      "value": 50,
      "consecutive": 1,
      "lockout_hours": 72,
      "worklist": "RN",
      "message": "Pulse under 50. Call first: faint, very tired? Count pulse by hand. Check digoxin and beta blocker. Call the doctor."
    },
    {
      "rule_id": "V4-4",
      "label": "Low oxygen, no COPD tag",
      "type": "THRESHOLD",
      "metric": "SPO2",
      "operator": "LT",
      "value": 92,
      "consecutive": 1,
      "lockout_hours": 72,
      "exclude_tag": "COPD",
      "worklist": "RN",
      "message": "Oxygen under 92, no COPD. Call: short of breath? Warm hands and repeat. Still under 92 or symptoms: call the doctor."
    },
    {
      "rule_id": "V4-5",
      "label": "Very low oxygen, every patient",
      "type": "THRESHOLD",
      "metric": "SPO2",
      "operator": "LT",
      "value": 88,
      "consecutive": 1,
      "lockout_hours": 24,
      "worklist": "RN",
      "message": "Oxygen under 88. Call first: warm hands, check O2 tubing, repeat. Still low: doctor now. Struggling to breathe: 911."
    },
    {
      "rule_id": "V4-6",
      "label": "Nothing received for 60 hours",
      "type": "NO_DATA",
      "hours": 60,
      "respect_hold": true,
      "lockout_hours": 72,
      "worklist": "TECH",
      "message": "Nothing received for 60 hours. Call: are you all right? Check hub and scale. Symptoms or no answer: pass to RN today."
    }
  ]
}
```
