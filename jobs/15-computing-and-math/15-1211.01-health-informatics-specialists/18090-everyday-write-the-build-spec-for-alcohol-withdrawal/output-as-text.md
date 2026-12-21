# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CIWA\_module\_build\_spec\_TCS-2291.docx

[Open the file](output/CIWA_module_build_spec_TCS-2291.docx) · Word document, 1.1 MB

Alcohol withdrawal monitoring for the WM unit. Project TCS-2291. Draft for the design review on Thursday, September 24, 2026.

From Clinical Informatics, Arden Creek Recovery Services, to Tessera Care Software. Sign-off for Arden Creek: Lauren Hayes, MSN, RN, Director of Nursing.

#### 1. Start here

This spec turns nursing protocol WM-114 Rev. 5 into something Andre can build from and Wayne can test. It also has to be true to what the nurses do, so the review can say yes or no to it. It covers alcohol only. COWS (D10) and screen designs are not in it.

##### The model in six lines

- One new object, **CiwaEpisode**, says "this resident is on CIWA, and here is where they are in it".

- It has **five states**: waiting for a baseline, waiting for an order, monitoring, step-down and ended. **The magnet color is not one of them.** It is how sick the resident was at the last score.

- **The next check is always timed from what last happened**, a dose or a score. It is never timed from when the last check was due.

- A sleep check (Z) and a refusal (R) are their own kinds of record. Neither has a total. **A Z is not a zero.**

- A provider call is its own task. It is done only when a nurse has **spoken** to the provider, and it runs alongside the next check.

- The quiet hours and the 24-hour dose total are always worked out from the chart, so corrections and late entries come out right.

##### What to read

| **If you are**                    | **Read**                                                           | **What we need from you**                                                                                            |
|-----------------------------------|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| **Lauren, Julia, Marvin, Harold** | Sections 2, 3 and 5. Then follow the sample resident in Section 7. | "Yes, that's what we do", or not. Quote the rule number. Section 2 lists what we could not settle from the protocol. |
| **Andre**                         | Everything. Section 6 has the short answers to your questions.     | Check the choices at the end of Section 4, where your object model made us choose.                                   |
| **Wayne**                         | Sections 5, 7 and 8.                                               | Section 7 is your first script. Section 8 covers what the sample never touches.                                      |

##### Same thing, two names

| **On the unit**                          | **In the software**                           |
|------------------------------------------|-----------------------------------------------|
| Being on CIWA                            | CiwaEpisode                                   |
| A score (S)                              | CiwaAssessment                                |
| Z                                        | SleepCheck                                    |
| R                                        | NoScoreEntry, reason Refused                  |
| Magnet color: green, yellow, orange, red | ScoreBand: Minimal, Moderate, Marked, Severe  |
| Blue magnet, "every eight"               | State StepDown                                |
| Time of next check on the whiteboard     | CiwaCheck.dueAt                               |
| "Which one counts"                       | Score of record: the score the system acts on |
| Getting hold of the doctor               | ProviderContact                               |
| A full day of green                      | 24 quiet hours, counted from quietSince       |
| Librium, Ativan                          | MedicationTrack: Chlordiazepoxide, Lorazepam  |

##### Where each rule comes from

Every rule has a Source. A plain number such as 4.2 is a section of WM-114 Rev. 5. **D1 to D10** are the decisions Lauren and Dr. Zhou made on September 8, 2026. **Notes** means the nurse walkthrough on August 27, 2026. **[P-1](#P_1) to [P-12](#P_12)** are our own proposals where none of those gives an answer. They are in Section 2.

#### 2. Points to settle at the review

The protocol, the decisions and the notes do not answer these. We had to write something so the build has a rule to follow, and the third column says what. Each needs a yes or a change. [P-3](#P_3), [P-4](#P_4), [P-5](#P_5), [P-6](#P_6) and [P-11](#P_11) are medical questions for Dr. Zhou, who is not on the review list, so his answers are needed before or soon after the 24th.

| **No.**  | **Question**                                                                                                                                                                                         | **What this draft does for now**                                                                                                                                                                                                                                                                                                        | **Who decides**  |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **P-1**  | **The wake-up check.** Section 7.1 says no later than 8 hours. Section 4.3 allows 10 minutes after the due time. Which wins?                                                                         | 8 hours is a hard stop. Sample A's is due Day 2 05:25 and is late at 05:26, not 05:36.                                                                                                                                                                                                                                                  | Lauren           |
| **P-2**  | **Calls with no number.** "Call immediately" (Severe), an unsafe sleep check (7.2), cannot communicate (1.3) and asking to stop (8.4) have no time limit. The timer needs one.                       | Severe: due at the time of the score, so it goes to the top of the list at once. 7.2 and 1.3: 15 minutes, as for holds. Asking to stop: before the next check.                                                                                                                                                                          | Lauren           |
| **P-3**  | **High baseline, no order yet.** D1 says no dose. It does not say whether a baseline of, say, 22 should prompt anyone while the order is missing.                                                    | The color shows, but nothing is timed, because WM-114 applies only once the order is active (1.2). **We suggest changing this** so that 15 or more opens a provider call straight away.                                                                                                                                                 | Lauren, Dr. Zhou |
| **P-4**  | **Cannot communicate (1.3).** After the provider has been called, what happens to the CIWA clock?                                                                                                    | The check stays open and goes overdue as usual until there is a score or the order is ended. It is noisy, but no one drops off the board.                                                                                                                                                                                               | Lauren, Dr. Zhou |
| **P-5**  | **What the 24-hour limit cannot see.** Doses given before arrival (for example in an ED) are not on our MAR. Nor does the protocol say how to add the two drugs together if a resident has had both. | Counts doses on our MAR only, and each drug against its own limit. Sample A's sheet records "none in the 24 hours before arrival", so the nurses do ask. If it should count, we need a place to enter it.                                                                                                                               | Dr. Zhou         |
| **P-6**  | **Changing the track midway.** Nurses cannot. Can the provider, without starting over?                                                                                                               | Yes. The provider edits the active order and the episode carries on.                                                                                                                                                                                                                                                                    | Dr. Zhou         |
| **P-7**  | **When to ask for the stop order.** At the 24-hour mark itself, or at the first score after it?                                                                                                      | The first score at or after the mark, the same way step-down starts (8.1). The catch: checks done a few minutes early can land just short of 24 hours and the ask waits another 8. Sample A's last check was due 18:25 and the mark was 18:35. The check was at 18:40, so the ask went out. At 18:30, it would have waited until 02:30. | Lauren           |
| **P-8**  | **When the sitter can leave.** Must the provider be spoken to again after the lower score?                                                                                                           | No. The call for the Severe score is enough. Sample A's sitter could have left from 17:50 (call at 17:12, score of 17 at 17:50). The sheet shows 18:05, after a second call at 17:55.                                                                                                                                                   | Lauren           |
| **P-9**  | **Second time on the protocol in one stay.** "Within 60 minutes of arriving" no longer fits.                                                                                                         | 60 minutes from when the new order becomes active.                                                                                                                                                                                                                                                                                      | Lauren           |
| **P-10** | **Baseline charted, order never written.**                                                                                                                                                           | An RN closes it with the reason NotOrdered. It also closes when the stay ends.                                                                                                                                                                                                                                                          | Lauren           |
| **P-11** | **SpO2 below 92% on oxygen.** Section 5.1 says "on room air" only.                                                                                                                                   | The nurse marks room air or oxygen. Below 92% holds the dose either way.                                                                                                                                                                                                                                                                | Dr. Zhou         |
| **P-12** | **RN validation or baseline not done in time.** Who is told?                                                                                                                                         | The same two steps as any late check: assigned nurse, then charge nurse 15 minutes later.                                                                                                                                                                                                                                               | Lauren           |

**Smaller readings we made.** Say so if any is wrong. All times work to the minute. A dose given exactly 24 hours ago no longer counts toward the limit. An extra or early score is always accepted, and the next check is timed from it. A sleep check between two refusals does not break "in a row". If a 2-hour look lands just before the 8-hour wake-up, both are shown.

#### 3. A resident's time on the protocol

(picture: State diagram. A CiwaEpisode starts in AwaitingBaseline if the order comes first or AwaitingOrder if the baseline comes first. Both lead to Monitoring. Monitoring moves to StepDown after 24 quiet hours and back on a score of 8 or more. The order being discontinued or the stay ending leads to Ended. Provider calls, a staff member staying and RN validation run alongside.)

Figure 1. State diagram of CiwaEpisode. Black dot: start. Ringed dot: end. T numbers match the table on the next page.

##### Every move between states

| **No.** | **From**                       | **To**           | **What moves it**                                              | **Rule**               |
|---------|--------------------------------|------------------|----------------------------------------------------------------|------------------------|
| **T1**  | Start                          | AwaitingBaseline | The order becomes active and no baseline has been charted      | [R-01](#R_01)          |
| **T2**  | Start                          | AwaitingOrder    | An RN charts the baseline before the order is active           | [R-01](#R_01)          |
| **T3**  | AwaitingBaseline               | Monitoring       | An RN charts the baseline                                      | [R-02](#R_02), Table C |
| **T4**  | AwaitingOrder                  | Monitoring       | The order becomes active. Baseline is 30 minutes old or less   | [R-03](#R_03)          |
| **T5**  | AwaitingOrder                  | AwaitingBaseline | The order becomes active. Baseline is more than 30 minutes old | [R-04](#R_04)          |
| **T6**  | Monitoring                     | StepDown         | A score of 0 to 7, taken 24 hours or more after quietSince     | [R-63](#R_63)          |
| **T7**  | StepDown                       | Monitoring       | A score of record of 8 or more                                 | [R-64](#R_64)          |
| **T8**  | Any state with an active order | Ended            | The provider discontinues the order                            | [R-06](#R_06)          |
| **T9**  | Any state                      | Ended            | Transfer to acute care, leaves the program, or the stay ends   | [R-07](#R_07)          |
| **T10** | AwaitingOrder                  | Ended            | No order is ever written. An RN closes it                      | [P-10](#P_10)          |

Nothing else changes the state. A sleep check, refusal, held dose, provider call or change of shift leaves it where it is.

#### 4. What is new, and how it hangs off TesseraCare

(picture: Class diagram. Existing classes Resident, Admission, ShiftAssignment, StaffMember, Notification, AuditEvent, Order, MedAdministration, Observation, ObservationItem and Task are gray. New classes are green: CiwaEpisode, AlcoholWithdrawalOrder, CiwaDose, CiwaEntry with CiwaAssessment, SleepCheck and NoScoreEntry, CiwaCheck, ProviderContact, ContactAttempt and StayWithResident.)

Figure 2. Class diagram. No core class gains, loses or renames an attribute.

**In plain words.** The order, the doses, the scores and the checks all stay where TesseraCare keeps them today. Each gets a CIWA version with a few extra facts. CiwaEpisode ties them together.

##### The new classes

| **Class / attribute**         | **Type**                      | **How many** | **What it means**                                                                                |
|-------------------------------|-------------------------------|--------------|--------------------------------------------------------------------------------------------------|
| **CiwaEpisode**               | new, stands alone             |              | One resident's one time on the protocol.                                                         |
| state                         | EpisodeState                  | 1            | Where they are in the protocol                                                                   |
| startedAt / endedAt           | DateTime                      | 1 / 0..1     | Start is the baseline or the order, whichever is first                                           |
| endReason                     | EndReason                     | 0..1         | Why it ended                                                                                     |
| stepDownSince                 | DateTime                      | 0..1         | Time of the score that started the current step-down. Empty in other states                      |
| /currentBand                  | ScoreBand                     | 0..1         | Color of the last score of record                                                                |
| /quietSince                   | DateTime                      | 0..1         | When the 24 quiet hours began ([R-61](#R_61))                                                    |
| /stopAskFrom                  | DateTime                      | 0..1         | 24 hours after stepDownSince ([R-65](#R_65))                                                     |
| /refusalsInARow               | Integer                       | 1            | Refused checks since the last score                                                              |
| /doseLast24hMg                | Decimal                       | 1            | Rolling total for the track's drug ([R-39](#R_39))                                               |
| **AlcoholWithdrawalOrder**    | kind of Order                 |              | The provider's order that starts the protocol.                                                   |
| medicationTrack               | MedicationTrack               | 1            | Set by the provider. Read-only for nurses                                                        |
| **CiwaEntry**                 | kind of Observation, abstract |              | Anything charted at a check: S, Z or R.                                                          |
| /lateEntry                    | Boolean                       | 1            | recordedAt is more than 60 minutes after effectiveAt                                             |
| **CiwaAssessment**            | kind of CiwaEntry             |              | An actual score (S). Holds the ten items, vital signs and RASS.                                  |
| isBaseline                    | Boolean                       | 1            | RN only when true                                                                                |
| /totalScore                   | Integer                       | 1            | Sum of the ten items                                                                             |
| /band                         | ScoreBand                     | 1            | From Table C                                                                                     |
| /scoreOfRecord                | Boolean                       | 1            | False for an LVN score of 15 or more, for a baseline too old to act on, and for entries in error |
| validates                     | CiwaAssessment                | 0..1         | On the RN's score: the LVN score it replaces                                                     |
| **SleepCheck**                | kind of CiwaEntry             |              | A "Z". Respirations and SpO2, no total.                                                          |
| **NoScoreEntry**              | kind of CiwaEntry             |              | An "R", or a resident who cannot communicate.                                                    |
| reason                        | NoScoreReason                 | 1            | Any comment goes in an ObservationItem                                                           |
| **CiwaDose**                  | kind of MedAdministration     |              | A protocol dose: given, held or refused.                                                         |
| decidedAt                     | DateTime                      | 1            | When it was given, held or refused                                                               |
| holdReason                    | HoldReason                    | 0..1         | Required when status is Held                                                                     |
| **CiwaCheck**                 | kind of Task                  |              | The next check, and what it is timed from.                                                       |
| kind                          | CheckKind                     | 1            | Baseline, repeat or RN validation                                                                |
| mustWake                      | Boolean                       | 1            | The 8-hour check ([R-25](#R_25))                                                                 |
| timedFrom / timedFromAt       | TimingBasis / DateTime        | 1 / 1        | So anyone can see why it is due then                                                             |
| **ProviderContact**           | kind of Task                  |              | A conversation that has to happen.                                                               |
| reasons                       | ContactReason                 | 1..\*        | One call can cover several reasons                                                               |
| spokenAt, spokeWith, response | DateTime, StaffMember, String | 0..1 each    | All three required to mark it Done                                                               |
| emergencyCallAt               | DateTime                      | 0..1         | When 911 was called                                                                              |
| **ContactAttempt**            | new, part of ProviderContact  |              | One try at reaching someone.                                                                     |
| attemptedAt                   | DateTime                      | 1            | The first one starts the 15 minutes in [R-45](#R_45)                                             |
| target                        | ContactTarget                 | 1            | Provider or medical director                                                                     |
| reached                       | Boolean                       | 1            | False for a page, message or voicemail                                                           |
| **StayWithResident**          | new, part of the episode      |              | A staff member staying after a Severe score.                                                     |
| startedAt / endedAt           | DateTime                      | 1 / 0..1     | End is allowed only under [R-48](#R_48)                                                          |

A slash (/) means the value is worked out, never typed. Any dose of the drug outside the protocol stays a plain MedAdministration and still counts toward the limit. The 30 minutes to give a dose uses a plain Task of your existing type MedicationDue.

##### Lists of values

| **List**                   | **Values**                                                                         |
|----------------------------|------------------------------------------------------------------------------------|
| **EpisodeState (new)**     | AwaitingBaseline, AwaitingOrder, Monitoring, StepDown, Ended                       |
| **ScoreBand (new)**        | Minimal, Moderate, Marked, Severe                                                  |
| **MedicationTrack (new)**  | Chlordiazepoxide, Lorazepam                                                        |
| **EndReason (new)**        | DiscontinuedByOrder, TransferredAcuteCare, LeftProgram, StayEndedOther, NotOrdered |
| **NoScoreReason (new)**    | Refused, CannotCommunicate                                                         |
| **HoldReason (new)**       | LowRass, LowRespirations, LowSpO2, OverLimit24h, Other                             |
| **CheckKind (new)**        | Baseline, Repeat, RnValidation                                                     |
| **TimingBasis (new)**      | Arrival, OrderActive, Score, Dose, SleepCheck, Refusal                             |
| **ContactReason (new)**    | The ten reasons in Table H                                                         |
| **ContactTarget (new)**    | Provider, MedicalDirectorOnCall                                                    |
| **OrderType (yours, add)** | AlcoholWithdrawalProtocol                                                          |
| **TaskType (yours, add)**  | CiwaCheck, ProviderContact, Escalation                                             |

##### The ten items

Each item is one ObservationItem with a whole number in valueInteger. The core class does not check ranges, so the module must.

| **Item (WM-114 Appendix A)**          | **Suggested code** | **Valid range** |
|---------------------------------------|--------------------|-----------------|
| Nausea and vomiting                   | ciwaNausea         | 0 to 7          |
| Tremor                                | ciwaTremor         | 0 to 7          |
| Paroxysmal sweats                     | ciwaSweats         | 0 to 7          |
| Anxiety                               | ciwaAnxiety        | 0 to 7          |
| Agitation                             | ciwaAgitation      | 0 to 7          |
| Tactile disturbances                  | ciwaTactile        | 0 to 7          |
| Auditory disturbances                 | ciwaAuditory       | 0 to 7          |
| Visual disturbances                   | ciwaVisual         | 0 to 7          |
| Headache, fullness in head            | ciwaHeadache       | 0 to 7          |
| Orientation and clouding of sensorium | ciwaOrientation    | **0 to 4**      |

##### Choices your object model made for us

| **What we ran into**                                                                                                   | **What this spec does**                                                                                                                                                                                                                                          |
|------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Two-step reminders.** The platform watches one time per Task, but [R-28](#R_28) and [R-45](#R_45) need a second one. | When a check goes Overdue, open a plain Task (type Escalation) due 15 minutes later with windowMinutes 0. If the check is done first, cancel it. If it goes Overdue too, notify the charge nurse. Use the same pattern 15 minutes after a first unanswered call. |
| **Held and refused doses have no time.** administeredAt is filled only when given.                                     | CiwaDose.decidedAt. Keep administeredAt for given doses only, because the 24-hour total reads it.                                                                                                                                                                |
| **An Observation needs at least one item,** and a refusal has no values.                                               | NoScoreEntry always saves one text item: the resident's reason, or "none given".                                                                                                                                                                                 |
| **Staying with a resident is not a Task.** It would turn Overdue while someone is correctly sitting there.             | Its own small class with a start and an end.                                                                                                                                                                                                                     |
| **"Within" limits are not windows.** Provider calls, RN validation and the 30 minutes to give a dose are deadlines.    | Set dueAt to the deadline and windowMinutes to 0. Only timed checks get 10 or 30.                                                                                                                                                                                |
| **No medical director role,** and StaffRole cannot be extended.                                                        | ContactTarget says who was called. The person is a StaffMember with role Provider.                                                                                                                                                                               |
| **Who made a change.** The Read me says AuditEvent records who. Its attribute list has no such field.                  | D6 needs it. Andre, please confirm it is stored. AuditEvent.reason is optional, so the module must make it required for corrections.                                                                                                                             |
| **Existing vital sign codes** are not in the extract.                                                                  | Use the codes you already have for BP, HR, RR, SpO2 and temperature. RASS and room air or oxygen may need new ones.                                                                                                                                              |
| **Rev. 6 is coming** and will change wording or numbers.                                                               | Keep doses, limits, intervals and windows in a settings table, not in code.                                                                                                                                                                                      |

#### 5. The rules

Each rule reads "when this is so, do that". The number stays with the rule, so tickets and the review can quote it. "Score" always means a score of record unless it says otherwise.

##### Table A. Starting and ending

[TABLE]

##### Table B. What a score can be, and who can save it

| **Rule** | **When**                                                                              | **Then**                                                                                                                                                                                                                        | **Source**       |
|----------|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **R-09** | Anyone saves a score.                                                                 | All ten items are required, whole numbers only. Nine items are 0 to 7. Orientation is 0 to 4. The total is worked out from the items and cannot be typed. BP, HR, RR, SpO2, temperature and RASS are required with every score. | 3.3, 9.1, App. A |
| **R-10** | An LVN saves a repeat score of 14 or less.                                            | It is the score of record straight away.                                                                                                                                                                                        | 2                |
| **R-11** | An LVN saves a score of 15 or more.                                                   | Save it and keep it. It is **not** the score of record. Open a CiwaCheck of kind RnValidation, due 15 minutes after the LVN's score. No dose, provider call, color change or next check comes from the LVN's score.             | 2.1, D3          |
| **R-12** | The RN scores after an LVN's 15 or more.                                              | The RN's score becomes the score of record even if it is lower. Color, dose, provider call and next check all come from it and from its time. The LVN's score stays visible beside it.                                          | 2.1, D3          |
| **R-13** | A score, dose or other entry is charted more than 60 minutes after the care happened. | Mark it as a late entry. Every rule still uses the time the care happened (effectiveAt, administeredAt), never the time it was saved. Exactly 60 minutes is not late.                                                           | D7               |

##### Table C. Score bands, doses and next check

| **Rule** | **Band** | **Total** | **Color** | **Chlordiaz-epoxide** | **Lorazepam** | **Provider**                 | **Next check**      |
|----------|----------|-----------|-----------|-----------------------|---------------|------------------------------|---------------------|
| **R-14** | Minimal  | 0 to 7    | Green     | None                  | None          | None                         | 4 hours after score |
| **R-15** | Moderate | 8 to 14   | Yellow    | 50 mg PO              | 1 mg PO       | None                         | 1 hour after dose   |
| **R-16** | Marked   | 15 to 19  | Orange    | 100 mg PO             | 2 mg PO       | Speak within 30 min of score | 1 hour after dose   |
| **R-17** | Severe   | 20 to 67  | Red       | 100 mg PO             | 2 mg PO       | Call at once. Someone stays. | 30 min after dose   |

Source: WM-114 Section 4, D9. If the dose is not given, the next check counts from the score instead ([R-21](#R_21), [R-22](#R_22)). In step-down, 0 to 7 means 8 hours ([R-20](#R_20)).

##### Table D. When the next check is due

[TABLE]

##### Table E. When a score cannot be taken

[TABLE]

##### Table F. Doses

[TABLE]

##### Table G. Provider calls, staying with the resident, and 911

[TABLE]

##### Table H. Reasons for a provider call, and how long the nurse has

| **Rule** | **Reason**         | **When**                                                | **Time limit**                        | **Source**           |
|----------|--------------------|---------------------------------------------------------|---------------------------------------|----------------------|
| **R-51** | SevereScore        | Score of 20 or more                                     | At once: due at the time of the score | 4, 6.1 ([P-2](#P_2)) |
| **R-52** | MarkedScore        | Score of 15 to 19                                       | 30 minutes after the score            | 4                    |
| **R-53** | UnsafeToDose       | RASS, respirations or SpO2 outside limits before a dose | 15 minutes after the hold             | 5.1                  |
| **R-54** | OverLimit24h       | Dose would go over the 24-hour limit                    | 15 minutes after the hold             | 5.2                  |
| **R-55** | TwoRefusals        | Second refusal in a row                                 | 15 minutes after that refusal         | 7.3                  |
| **R-56** | UnsafeSleepCheck   | Respirations or SpO2 low while asleep                   | 15 minutes after the sleep check      | 7.2 ([P-2](#P_2))    |
| **R-57** | CannotCommunicate  | Resident cannot be scored                               | 15 minutes after the entry            | 1.3 ([P-2](#P_2))    |
| **R-58** | TransferDecision   | Two Severe scores in a row                              | Same call as SevereScore              | 6.3                  |
| **R-59** | Emergency911       | Seizure, RASS -4 or lower, new chest pain               | At once, after 911                    | 6.4                  |
| **R-60** | DiscontinueRequest | 24 hours in step-down, all scores 0 to 7                | Before the next check is due          | 8.4 ([P-2](#P_2))    |

##### Table I. The 24 quiet hours, step-down and stopping

[TABLE]

##### Table J. Corrections

| **Rule** | **When**                                                | **Then**                                                                                                                                                                                                                                      | **Source**         |
|----------|---------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **R-67** | Someone corrects a saved entry.                         | A reason is required. Status becomes Amended. The old value stays readable next to the new one, with who, when and why.                                                                                                                       | D6, Notes (Glenda) |
| **R-68** | After any correction, or an entry charted out of order. | Work out again from the whole record, in the order the care happened: totals, colors, quietSince, the 24-hour dose total, the state (Monitoring or StepDown) and the one open next check.                                                     | D6                 |
| **R-69** | After any correction.                                   | Doses given, calls made, tasks already done and messages already sent stay as they are. If the corrected score is the latest one, its dose and call rules apply now. If a later score exists, no new dose or call is raised from the old one. | D6                 |
| **R-70** | The episode is Ended when the correction is made.       | Correct the chart. Do not reopen the episode or open any task.                                                                                                                                                                                | D6, D8             |

##### Table K. What the board has to be able to show

| **Rule** | **When**                                            | **Then**                                                                                                                                                                                                                            | **Source**         |
|----------|-----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **R-71** | Anyone opens the list of residents on the protocol. | One row per resident for the whole unit (24 beds), sorted by next check due with overdue first. Each row can show: bed, name or initials, next check due, "must wake", score color, step-down, open provider call, someone staying. | Notes (Marvin), D4 |

… (the rest is in the original file)
