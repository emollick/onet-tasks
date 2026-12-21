# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Tessera\_Applicability\_Report.docx

[Open the file](output/Tessera_Applicability_Report.docx) · Word document, 167 KB

Report to the Nursing Technology Council, Ballast Point Rehabilitation Hospital, for the vote on April 2, 2026 (Action 4.1)

**To:** Leticia OBrien, DNP, RN, Chair **From:** Nursing Informatics Specialist **Cost:** not covered; coming to the Council separately

#### 1. The answer

**Yes, for two jobs.** Tessera is applicable to watching heart rate, respiratory rate and oxygen saturation overnight on **3 West**, and to timing turns on **3 East**. It is not applicable here as a risk score, a bed alarm or a staffing tool.

It could reasonably have helped with **11 of last year’s 88 events**, 9 of them on 3 West. The vendor’s letter suggests about 33. In another **16 events the last routine set already met a NUR-214 call limit**, and the event call came 4.5 hours later on average. No purchase fixes those. I ask the Council to have them reviewed whatever it decides about Tessera.

| **Area**         | **Applicable?**          | **On what conditions**                                                                                                                         |
|------------------|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Nursing practice | **Yes, in part**         | 3 West: overnight vital-sign notifications. 3 East: posture timeline and turn reminder. Both only after the conditions in section 5 are met.   |
| Education        | **Yes, with conditions** | Replay for orientation and for supervised students, opened by an educator. The Learning Library may supplement our own module, not replace it. |
| Administration   | **No**                   | Not for acuity, assignments, staffing or CNA hours. The only administrative use is checking how the program itself performs.                   |
| Research         | **In part**              | Can supply 5-minute heart rate and night position changes. Cannot supply respiratory rate during therapy or heart rate variability.            |

#### 2. Nursing practice

| **Function**                                        | **Use?**          | **Where, for whom, when and how**                                                                                                                                                                                    |
|-----------------------------------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Heart rate, respiratory rate and SpO2 notifications | **Use** on 3 West | Adult patients who accept the sensors, except those listed below. On from **2200 to 0600**, the Quiet Nights hours when no routine set is due. Patch and Finger Sensor both on.                                      |
| Posture timeline and turn reminder                  | **Use** on 3 East | Patients who cannot change position without help (78% of the unit). Timeline whenever they are in bed. Reminder at **2 hours**, 2200 to 0600, on the **turn team’s tablet only**. Patch only; all notifications off. |
| Vital-sign notifications elsewhere                  | **Do not use**    | 3 East: no settings give a real benefit (see below). 2 West: the signal drops, and the count is already at the limit. 2 East: quiet enough, but one event last year would have gained.                               |
| Daytime notifications                               | **Do not use**    | Patients are moving, the Finger Sensor is usually off, and the first floor and courtyard have no signal.                                                                                                             |
| Tessera Index                                       | **Do not use**    | Any unit. See Request 1.                                                                                                                                                                                             |
| Bed Exit Watch                                      | **Do not use**    | Any unit. See Request 2.                                                                                                                                                                                             |
| Workload View                                       | **Do not use**    | Any unit. See Request 4.                                                                                                                                                                                             |
| Vital-sign feed to the flowsheet                    | **Not now**       | CNAs still take all three routine sets by hand. Blood pressure and oral temperature are needed, and the platform measures neither.                                                                                   |

##### Settings for 3 West

Site-defined limits: **heart rate below 50 or above 120; respiratory rate below 10 or above 24; SpO2 below 90; persistence 15 minutes.** Index and Bed Exit Watch off. Notices go to the patient’s RN, then to the second RN phone after 5 minutes. These are the NUR-214 call limits, so nurses keep one set of numbers.

**Do not enroll** patients who: have a pacemaker or ICD (11% of the unit; heart rate is untested in them) or an LVAD; have physician-ordered limits that differ from these, such as a lower SpO2 target in COPD (the platform cannot set limits for one patient until release 5.0, and 31% of the unit has COPD or home oxygen); or have broken, irradiated or infected skin at the site. Remove the patch for MRI and diathermy.

Notifications per RN per 12-hour night on 3 West, average census (Council limit: 2)

| **Limits**                          | **5 min** | **10 min** | **15 min** | **30 min** | **What it means**                                                                                            |
|-------------------------------------|-----------|------------|------------|------------|--------------------------------------------------------------------------------------------------------------|
| Vendor Standard (used in the trial) | 10.8      | 7.1        | 3.8        | 2.6        | Over the limit at every persistence                                                                          |
| **NUR-214 limits (recommended)**    | 4.0       | 2.6        | **1.2**    | 0.6        | **Shortest wait that meets the limit**                                                                       |
| Vendor Reduced                      | 1.0       | 0.6        | 0.4        | 0.3        | Quiet, but ignores rates that NUR-214 says to call for; T-07 below would have been found about 2 hours later |

I replayed the trial data through the vendor’s notification rules. The replay matched all 1,234 vital-sign and Index notifications the platform actually sent, so it can be trusted for other settings. With all 20 beds full the figure is 1.3. At the same settings 2 East would have 0.5, 2 West 2.2 and 3 East 4.9. All counts cover 1900 to 0700. **The 3 West figure rests on nine patients, and the true rate could be between 0.5 and 2.2.** It must be counted again after 30 days.

##### A notification helps only if the nurse wakes the patient

Two 3 West trial patients were transferred out. The platform notified the nurse hours earlier in both cases. Both times the patient was asleep, the evening set had been normal, and no further assessment was recorded. The platform does not notify again while the first notice is open.

(picture: Two line charts. Patient T-07 respiratory rate rises from 18 to 30 overnight; the recommended setting would notify at 0255 and rapid response was called at 0540. Patient T-15 heart rate jumps from 75 to about 145 at 0120; the recommended setting would notify at 0135 and rapid response was called at 0604.)

Platform readings for the two transferred patients. At the recommended settings the notice comes 2.8 and 4.5 hours before the rapid response call.

NUR-214 therefore needs a response rule before the first patient is enrolled. The 10-minute and 1-hour times are my proposal:

> 1\. Go to the bedside within 10 minutes and **wake the patient**. Ask how they feel.
>
> 2\. Take a full set by hand, including blood pressure and a 60-second respiratory count.
>
> 3\. If any finding meets a NUR-214 limit, call rapid response or the on-call physician within 15 minutes.
>
> 4\. If the set is normal, chart it and repeat it in 1 hour. “Asleep” and “normal at 2200” do not close a notification.

**A silent phone does not mean the patient is well.** SpO2 was missing 15% of the time overnight on 3 West, including for T-07, whose Finger Sensor was found in the bed linen. Charge sensors before 2200 and check they are on at each round. Any clinical concern calls for a hand reading. In the trial, all nine times the charted SpO2 was 92 or lower the platform read higher, and neither the trial nor the vendor study settles accuracy in darker skin at low saturation.

##### 3 East

**Turning is where the platform helps.** On 29 of 42 trial nights the patch recorded one trunk position for more than 2½ hours, the longest 5 hours 40 minutes, although turns were charted about every 2 hours. The patch sees the trunk only, so a small tilt or a heel lift does not show. Use the timeline to prompt turns, not to judge staff. Skin checks at every turn continue. If reminders went to RN phones, each RN would get about nine a night.

**Vital-sign notifications would not help.** All 34 night notices at the NUR-214 limits were low heart rate, which staff recorded as baseline for three of these patients. Lowering the limit to 45 would quiet the phones, but none of last year’s 15 events on this unit was of the kind the platform catches. Four were blood pressure problems, three of them autonomic dysreflexia. The platform does not measure blood pressure. When trial patient T-19 reached 198/106, the nurse’s phone stayed silent and the tablet stayed green. NUR-231 remains the safeguard.

#### 3. Last year’s events

I classified each of the 88 events from its last three routine sets, the values at the call and the narrative.

| **What happened**                                    | **Events** | **3 West** | **Could the platform reasonably have helped?**                                        |
|------------------------------------------------------|------------|------------|---------------------------------------------------------------------------------------|
| Normal at the evening set, worsened unseen overnight | 11         | 9          | **Yes.** Pneumonia, sepsis, heart failure, COPD, opioid sedation, atrial fibrillation |
| Last routine set already met a NUR-214 limit         | 16         | 7          | No. The finding was already on the chart                                              |
| Worsened by day, already noticed by patient or staff | 3          | 0          | Not at the recommended hours. Counting these would make 14                            |
| Sudden: embolism, choking, cardiac arrest            | 4          | 2          | No. Minutes or less of warning                                                        |
| Blood pressure, including dysreflexia                | 6          | 1          | No. Not measured                                                                      |
| Falls and injuries                                   | 9          | 2          | No. See Request 2                                                                     |
| Neurological change                                  | 12         | 1          | No. Found by examination                                                              |
| Laboratory, imaging, wound, device                   | 25         | 13         | No. Vital signs were within limits                                                    |
| Family request, behavioral health                    | 2          | 1          | No                                                                                    |
| **Total**                                            | **88**     | **36**     | **11 of 88 (12.5%)**                                                                  |

**Eleven is a ceiling.** It assumes sensors on, limits crossed in time and a nurse who acts. With 3 West only, the ceiling is 9. The vendor’s 38% comes from two units in one hospital that began critical-care nurse rounding in the same quarter, with no comparison unit, and the letter applies it to every event, including falls and laboratory results.

**The 16 events.** In several, acetaminophen, oxygen or a nebulizer was given and the call came later; NUR-214 says treatment does not replace the call. In three, an order or note suggests a physician was contacted, so the review needs the full charts.

#### 4. Answers to the five requests

##### Request 1. Dr. Gonzalez: the Index on all units, with a call at 60

**No to the Index, on any unit.** The vendor has made no FDA submission for it. It depends on laboratory results that our EHR cannot send before January 2027; without them the vendor’s own study found 52% of deteriorations, not 78%. Even with all inputs, three in four patients it flagged had no event. With the feed, results from our Monday and Thursday draws would still be too old for it about three days a week. It fills missing values with typical ones and does not say so. The study left out spinal cord injury with deficit, tracheostomy and stays over 30 days. In our trial it notified 20 times, 18 of them during or just after therapy and never at night. The two patients who were transferred peaked at 49 and 45 that night, which shows as green.

**What you would get at 0300 instead** is a call from an RN who has just taken a full set by hand, against limits you approved. **For the spinal cord unit:** posture timing yes, vital-sign watching no, for the reasons in section 2. Continuous watching that cannot see blood pressure could falsely reassure.

##### Request 2. Mr. Mendez: Bed Exit Watch for the pads, and quieter phones

**No to Bed Exit Watch.** The phone rings on average 98 seconds after the patient gets up (range 66 to 130). That delay is built in and cannot be shortened. When T-12 fell at 0141, the notice reached the phone after the nurse was in the room. The vendor’s 94% counts exits recorded, not falls prevented. In 27 of 64 notices the patient was already back in bed. One watched patient per RN would bring three notices a night, over the limit. **Keep the pads, plugged in**; T-12’s had been unplugged to make way for the watch. Replacing the old pads is a separate request worth making.

**Yes to quieter phones.** Your staff were right: the trial settings would mean about 11 notices per RN per night across 3 West. The recommended settings bring that to about 1.

##### Request 3. Ms. Harper: Replay, the October meeting and the Learning Library

**Replay for new graduates and BSN students: yes. HIPAA allows it.** Supervised training of staff and students is part of health care operations (45 CFR 164.501) and needs no patient authorization. Minimum necessary still applies. Because the patient’s name cannot be hidden, an educator opens the replay under their own login, in a private room, for learners assigned here, showing only what the lesson needs. Confirm that the college agreement and IM-017 agree. Replay reaches back 30 days only.

**Trial replays at the October meeting: no.** An outside audience is not our training program, names show, and replays cannot be exported. They also delete 30 days after the patient comes off the platform, so they will be gone. You can draw graphs from our saved trial file, de-identified and cleared by the privacy officer, or use signed patient authorizations. T-07 and T-15 would teach well.

**Learning Library in place of our module: no.** Its 14 cases are synthetic acute-care patients, none from rehabilitation. Keep our module and strengthen one part: CNAs spent 8 seconds on average counting respirations, where NUR-214 asks for 60. When respiratory therapists counted for 60 seconds at rest, the platform agreed within 3 breaths in 50 of 50 counts.

##### Request 4. Ms. Patel: Workload View for staffing, and 22 minutes in CNA hours

**No to both.** Workload View adds points for steps, so it tends to rank independent patients as heavier. In the trial its score fell as direct care time rose (correlation −0.34). T-10 needed 301 minutes of care a day and T-11 needed 121; both scored 4.8. Keep the acuity tool.

The 22 minutes came from RNs who took 4-hourly sets and cut them to one a shift. Here CNAs take 8-hourly sets and all of them stay. The sensors **add** about 6 minutes per patient per day: roughly 1.8 hours a day across 3 West, and up to 0.8 on 3 East. Do not reduce CNA hours; plan for this time.

##### Request 5. Dr. Robinson: the 60-patient study

**It can supply two of your four measures.** Write the protocol with research-grade sensors for the other two.

| **Measure**                 | **Available?** | **Why**                                                                                                                                    |
|-----------------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Heart rate in therapy       | **Yes**        | 5-minute medians, present for all 402 trial sessions; arrives late from the gym but complete. Stated accuracy covers walking up to 2.5 mph |
| Respiratory rate in therapy | **No**         | Blank when the patient moves: present for 14% of session time                                                                              |
| Overnight RMSSD             | **No**         | Beat-to-beat intervals are discarded on the patch                                                                                          |
| Position changes at night   | **Yes**        | Trunk position only. With 60 patients, treat the pressure injury question as exploratory                                                   |

Over 9 months you would also need the Enterprise export, a download within 30 days of each patient coming off the platform, and a log of software releases (three to five are likely, cannot be declined, and are not marked in the data). IRB approval and research consent are required; the trial consent does not cover research. Participants outside 3 West and 3 East would need their units covered.

#### 5. Conditions before the first patient

| **Condition**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | **Proposed owner**     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| **Patient data stays in the United States.** The standard setup copies patient identifiers to Dublin, Ireland. Florida law (s. 408.051(3), Florida Statutes) requires offsite patient information to stay in the US, its territories or Canada. The Iowa region must be chosen on form HB-ORD-11 **before** the account is created; it cannot be changed later. The IT review closed without raising this. Legal should confirm, and IT should find out where the trial data went and that the trial account will not be reused. | J. Pena, with Legal    |
| **NUR-214 amended** with the response rule in section 2, approved by the CNO and Medical Director.                                                                                                                                                                                                                                                                                                                                                                                                                               | L. OBrien, D. Gonzalez |
| **Index off.** The manual says it is always displayed; the proposal says modules can be switched off by unit. Get written confirmation that it can be hidden. If not, train staff to disregard its number and its color.                                                                                                                                                                                                                                                                                                         | J. Pena                |
| **ADT feed live and settings tested**, including switch-on at 2200 for a patient already outside limits. Retest after every vendor release.                                                                                                                                                                                                                                                                                                                                                                                      | Nursing Informatics    |
| **Downtime procedure.** If the network or platform fails, no one is notified. Proposed: hourly visual checks and a hand-taken set at 0200 for patients on the platform.                                                                                                                                                                                                                                                                                                                                                          | R. Mendez, J. Pena     |
| **Staff trained**: RNs on the response rule; CNAs and LPNs on sensor care, skin checks and the 60-second count.                                                                                                                                                                                                                                                                                                                                                                                                                  | M. Harper              |

**Ordering.** By-unit purchase is for 12 months with a minimum of 16 beds in whole units. As I read it, 3 West (20) and 3 East (14) qualify together; 3 East alone does not. The proposal expires April 30.

**Limits of this report.** The trial had 24 patients, nine on 3 West. I classified events from the event list, not full charts; a second reviewer should check the 11 and the 16. No study of the platform has been done in inpatient rehabilitation.

#### 6. Motion

[TABLE]

## Tessera\_Supporting\_Workbook.xlsx

[Open the file](output/Tessera_Supporting_Workbook.xlsx) · Excel workbook, 291 KB

**Sheet: Read\_Me**

| Tessera applicability report: supporting workbook |   |
|---|---|
| Supports the report to the Nursing Technology Council for the vote of April 2, 2026 (Action 4.1). Figures in the report are collected on the Summary sheet, with the sheet each one comes from. |   |
| Sheet | What it holds |
| Summary | Every calculated figure quoted in the report, linked to its source sheet |
| Events\_2025 | All 88 events with class, reason and live tests against NUR-214 |
| Events\_Summary | Count by class and unit, class definitions, checks |
| Settings | NUR-214 limits, notification profiles, Council limit |
| Units | Census, night RNs, patient-nights in the trial |
| Notification\_Settings | Night notifications per RN: three profiles, four persistence times, four units |
| Recommended\_List | Each night notification that remains at the recommended setting |
| Replay\_List | Every notification under every setting, from which the counts are made |
| Replay\_Check | Proof that the replay reproduces the vendor log, and the rules used |
| Trial\_Deteriorations | 5-minute data for T-07, T-15 and T-19 |
| Index | Study A and the 20 Index notifications in the trial |
| Bed\_Exit | 64 bed exit notices with delay and what the nurse found |
| Posture\_3East | Time in one position on 42 nights |
| Accuracy | Respiratory counts, routine sets, SpO2 by skin tone |
| Therapy\_Data | What was recorded in 402 therapy sessions |
| Workload\_View | Workload score against direct care minutes |
| Nursing\_Time | Sensor upkeep against time saved |
| Choices and assumptions |   |
| • The night shift is 1900 to 0700, as the Council defined it. A notification is counted at the end of the epoch that opened it. |   |
| • Per-RN figures scale the trial rate to average census (2025 patient days / 365) and the core night RN count. LPNs and CNAs are not counted: they do not carry the phones. |   |
| • The trial rate for each unit comes from few patients (3 to 9 per unit). The 3 West range on Notification\_Settings shows how uncertain that makes it. |   |
| • Event classes were assigned from the last three routine sets, the at-call values and the narrative. Full charts were not available. A second reviewer should check class A and class B. |   |
| • Class B does not prove that no call was made in between. In three events (038, 073, 081) an order or note suggests that a physician was contacted. |   |
| • No patient-written physician limits were available for the 2025 events; all were tested against the standard NUR-214 limits. |   |
| • Cost is not included. It is coming to the Council separately. |   |
| • Blue figures on the Settings and Index sheets are limits or study results typed in from the source documents. |   |

**Sheet: Summary**

| Figures used in the report |   |   |
|---|---|---|
| Every value below is a live link to the sheet named beside it. |   |   |
| Figure | Value | Sheet |
| Events in 2025 | 88 | Events\_Summary |
| Events the platform could reasonably have helped with (class A) | 11 | Events\_Summary |
| share of all events | 0.125 | Events\_Summary |
| on 3 West | 9 | Events\_Summary |
| Events already outside NUR-214 limits at the last set (class B) | 16 | Events\_Summary |
| average hours from that set to the call | 4.4542 | Events\_Summary |
| Events with blood pressure as the problem (class E) | 6 | Events\_Summary |
| Vendor estimate of events avoided | 33.44 | Events\_Summary |
| Notifications per RN per night, 3 West, trial setting | 10.7577 | Notification\_Settings |
| Notifications per RN per night, 3 West, recommended setting | 1.1665 | Notification\_Settings |
| with every bed full | 1.3256 | Notification\_Settings |
| 95% range, low | 0.5334 | Notification\_Settings |
| 95% range, high | 2.2144 | Notification\_Settings |
| Same limits and persistence, 2 East | 0.478 | Notification\_Settings |
| Same limits and persistence, 2 West (before Bed Exit Watch) | 2.1957 | Notification\_Settings |
| Same limits and persistence, 3 East | 4.8971 | Notification\_Settings |
| 3 East at 30 minutes persistence | 3.0247 | Notification\_Settings |
| 3 East if its low heart rate limit were 45 | 0.2881 | Notification\_Settings |
| 3 East night notifications at NUR-214 limits, 15 minutes | 34 | Recommended\_List |
| of which low heart rate | 34 | Recommended\_List |
| T-07: hours of warning, recommended setting | 2.75 | Trial\_Deteriorations |
| T-15: hours of warning, recommended setting | 4.4833 | Trial\_Deteriorations |
| Highest Index on the night: T-07 | 49 | Trial\_Deteriorations |
| Highest Index on the night: T-15 | 45 | Trial\_Deteriorations |
| Index notifications in the trial | 20 | Index |
| during or just after therapy | 18 | Index |
| Study A: flagged patients who had the outcome | 0.2601 | Index |
| Bed Exit Watch: average delay, seconds | 98.2812 | Bed\_Exit |
| Bed Exit Watch: notices per RN per night, one patient per RN | 3.0476 | Bed\_Exit |
| Bed Exit Watch: notices per RN per night, all of 2 West | 15.6138 | Bed\_Exit |
| 3 East nights with a position held over 2 h 30 min | 29 | Posture\_3East |
| of patient-nights | 42 | Posture\_3East |
| 2-hour reminders per night on the 3 East tablet | 18.7241 | Posture\_3East |
| per RN if sent to phones | 9.362 | Posture\_3East |
| Resting respiratory counts within 3 of the platform | 50 | Accuracy |
| of resting counts | 50 | Accuracy |
| Active respiratory counts within 3 | 14 | Accuracy |
| of active counts | 24 | Accuracy |
| CNA seconds on respiratory count, average | 8 | Accuracy |
| Therapy epochs with HR | 1 | Therapy\_Data |
| Therapy epochs with RR | 0.1375 | Therapy\_Data |
| Workload score with direct care minutes, r | -0.3368 | Workload\_View |
| Upkeep, seconds per patient per day | 368 | Nursing\_Time |
| most that could be saved | 83.7692 | Nursing\_Time |
| 3 West upkeep, hours per day | 1.7991 | Nursing\_Time |
| 3 East upkeep, hours per day | 0.8066 | Nursing\_Time |

**Sheet: Events\_Summary**

| Events of 2025 by class and unit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counted from Events\_2025. Only class A is counted as events the platform could reasonably have helped with. It is a ceiling: it assumes the sensors were on, the limits were crossed early enough and the nurse acted. |   |   |   |   |   |   |   |
| Class | 2 East | 2 West | 3 East | 3 West | Total | % of 88 | Definition |
| A. Overnight, not seen | 1 | 1 | 0 | 9 | 11 | 0.125 | Last routine set (about 2200) inside NUR-214 limits; HR, RR or SpO2 outside limits when found; change developed over hours during Quiet Nights; nobody acted on it before. This is the gap the platform fills. |
| B. Already outside limits at last set | 4 | 2 | 3 | 7 | 16 | 0.1818 | The last routine set already met a NUR-214 call limit. The platform would have repeated what was on the chart. These are for an escalation review, not a purchase. |
| C. Daytime, gradual, already noticed | 1 | 1 | 1 | 0 | 3 | 0.0341 | Developed between sets in the daytime, but patient or staff had already noticed. Notifications are not recommended by day (movement, no signal on the first floor). Adding these would raise A from 11 to 14. |
| D. Sudden, no warning period | 1 | 0 | 1 | 2 | 4 | 0.0455 | Minutes or less between well and collapse. |
| E. Blood pressure | 1 | 0 | 4 | 1 | 6 | 0.0682 | High or low blood pressure with HR, RR and SpO2 inside limits. The platform does not measure blood pressure. Includes three autonomic dysreflexia events. |
| F. Fall or injury | 3 | 3 | 1 | 2 | 9 | 0.1023 | Falls and transfer injuries. See Bed\_Exit for why Bed Exit Watch is not counted. |
| G. Neurological | 6 | 4 | 1 | 1 | 12 | 0.1364 | Stroke, seizure, shunt, spinal and other neurological change found by examination. |
| H. Lab, imaging, wound or device | 5 | 3 | 4 | 13 | 25 | 0.2841 | Found by laboratory, imaging, wound or device check; vital signs inside limits. |
| I. Not clinical | 0 | 1 | 0 | 1 | 2 | 0.0227 | Family request or behavioral health. |
| Total | 22 | 15 | 15 | 36 | 88 | 1 |   |
| Checks |   |   |   |   |   |   |   |
| Class A events whose last set met a NUR-214 limit (should be 0) | 0 |   |   |   |   |   |   |
| Class A events with HR, RR or SpO2 outside limits at the call (should equal class A) | 11 |   |   |   |   |   |   |
| All events whose last set met a NUR-214 limit (should equal class B) | 16 |   |   |   |   |   |   |
| Class B: shortest time from last set to call, hours | 2.85 |   |   |   |   |   |   |
| Class B: average time from last set to call, hours | 4.4542 |   |   |   |   |   |   |
| Vendor: 38% fewer of all events | 33.44 |   |   |   |   |   |   |
| Events per 1,000 patient days, this hospital | 4.049 |   |   |   |   |   |   |

**Sheet: Events\_2025**

| Each of the 88 events of 2025, classified |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: item 07. Columns A to AD and AJ are copied from the event list. AE to AG test the last routine set and the at-call values against NUR-214 section 4 (change the limits on the Settings sheet and they recalculate). AH and AI are the classification, made by reading the record; the classes are … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event no. | Call date/time | Unit | IRF day | Event type | Destination | Reason code | 3rd last time | 3rd last HR | 3rd last RR | 3rd last SpO2 | 3rd last Temp F | 3rd last SBP | 2nd last time | 2nd last HR | 2nd last RR |
| RR25-001 | 2025-01-03 12:40 | 3W | 3 | Transfer | Acute cardiology | Change in condition | 2025-01-02 13:43 | 82 | 16 | 93 | 98.2 | 131 | 2025-01-02 21:52 | 85 | 18 |
| RR25-002 | 2025-01-07 18:30 | 3W | 11 | RRT then transfer | Acute cardiology | Cardiac | 2025-01-06 22:07 | 83 | 20 | 94 | 97.7 | 132 | 2025-01-07 05:57 | 87 | 18 |
| RR25-003 | 2025-01-08 12:10 | 3E | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-01-07 13:47 | 61 | 18 | 96 | 97.7 | 116 | 2025-01-07 21:51 | 65 | 18 |
| RR25-004 | 2025-01-09 15:40 | 3E | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-01-08 22:00 | 63 | 20 | 97 | 97.9 | 104 | 2025-01-09 06:13 | 60 | 20 |
| RR25-005 | 2025-01-11 18:35 | 2E | 17 | Transfer | Acute ED | Surgical/ortho | 2025-01-10 21:56 | 80 | 18 | 98 | 98 | 150 | 2025-01-11 06:00 | 84 | 20 |
| RR25-006 | 2025-01-13 14:20 | 3W | 9 | Transfer | Acute med | Other | 2025-01-12 14:07 | 70 | 18 | 95 | 98.1 | 113 | 2025-01-12 22:11 | 76 | 20 |
| RR25-007 | 2025-01-20 09:50 | 3W | 3 | RRT then transfer | Acute ICU | Change in condition | 2025-01-19 13:56 | 91 | 18 | 95 | 97.8 | 129 | 2025-01-19 22:09 | 122 | 20 |
| RR25-008 | 2025-01-25 08:40 | 2W | 8 | Transfer | Acute neuro | Infection/sepsis | 2025-01-24 14:00 | 88 | 18 | 98 | 98.5 | 128 | 2025-01-24 22:06 | 86 | 20 |
| RR25-009 | 2025-01-29 15:10 | 3W | 6 | Transfer | Acute cardiology | Cardiac | 2025-01-28 14:12 | 78 | 16 | 95 | 97.8 | 126 | 2025-01-28 22:05 | 75 | 20 |
| RR25-010 | 2025-01-30 12:25 | 2E | 5 | RRT then transfer | Acute ED | Respiratory | 2025-01-29 14:01 | 78 | 18 | 97 | 98 | 138 | 2025-01-29 21:58 | 70 | 16 |
| RR25-011 | 2025-01-31 05:05 | 3E | 11 | RRT then transfer | Acute ED | Neuro | 2025-01-30 05:55 | 59 | 18 | 95 | 97.8 | 95 | 2025-01-30 13:51 | 58 | 20 |
| RR25-012 | 2025-02-04 13:50 | 2E | 3 | RRT then transfer | Acute ED | Cardiac | 2025-02-03 13:43 | 68 | 20 | 98 | 98.1 | 142 | 2025-02-03 21:43 | 76 | 20 |
| RR25-013 | 2025-02-06 10:30 | 3W | 5 | RRT then transfer | Acute ICU | Change in condition | 2025-02-05 14:10 | 75 | 18 | 94 | 98.4 | 133 | 2025-02-05 21:50 | 69 | 18 |
| RR25-014 | 2025-02-08 10:50 | 3E | 5 | Transfer | Acute med | Lab/imaging | 2025-02-07 14:11 | 72 | 18 | 97 | 98.5 | 101 | 2025-02-07 22:02 | 71 | 18 |
| RR25-015 | 2025-02-10 13:25 | 3E | 5 | Transfer | Acute spine | Surgical/ortho | 2025-02-09 13:52 | 63 | 16 | 97 | 97.9 | 99 | 2025-02-09 21:50 | 63 | 20 |
| RR25-016 | 2025-02-10 15:55 | 2W | 16 | Transfer | Behavioral health | Other | 2025-02-09 21:56 | 93 | 20 | 97 | 98.3 | 125 | 2025-02-10 05:52 | 84 | 20 |
| RR25-017 | 2025-02-11 05:20 | 3W | 7 | RRT then transfer | Acute ICU | Respiratory | 2025-02-10 06:12 | 91 | 18 | 93 | 98.4 | 133 | 2025-02-10 14:12 | 86 | 18 |
| RR25-018 | 2025-02-15 14:35 | 3E | 7 | Transfer | Acute vascular | Lab/imaging | 2025-02-14 13:56 | 65 | 16 | 97 | 98.3 | 117 | 2025-02-14 21:44 | 67 | 18 |
| RR25-019 | 2025-02-19 03:20 | 2E | 6 | RRT then transfer | Acute ED | Fall | 2025-02-18 05:47 | 68 | 18 | 97 | 98.3 | 137 | 2025-02-18 14:07 | 70 | 16 |
| RR25-020 | 2025-02-22 19:40 | 3W | 3 | RRT then transfer | Acute ICU | Cardiac | 2025-02-21 21:47 | 77 | 18 | 96 | 97.6 | 137 | 2025-02-22 05:57 | 72 | 20 |
| RR25-021 | 2025-03-09 11:45 | 3W | 7 | Transfer | Acute surgery | Lab/imaging | 2025-03-08 13:57 | 85 | 18 | 95 | 98 | 139 | 2025-03-08 22:01 | 91 | 16 |
| RR25-022 | 2025-03-15 11:30 | 2E | 9 | Transfer | Acute neuro | Change in condition | 2025-03-14 13:44 | 90 | 20 | 98 | 97.8 | 136 | 2025-03-14 22:08 | 90 | 16 |
| RR25-023 | 2025-03-17 10:05 | 3W | 7 | Transfer | Acute surgery | Change in condition | 2025-03-16 13:57 | 95 | 20 | 94 | 98.3 | 135 | 2025-03-16 22:05 | 91 | 16 |
| RR25-024 | 2025-03-19 00:40 | 2W | 9 | RRT then transfer | Acute ICU | Infection/sepsis | 2025-03-18 06:15 | 90 | 18 | 95 | 97.9 | 141 | 2025-03-18 14:15 | 85 | 20 |
| RR25-025 | 2025-03-24 11:20 | 2E | 3 | RRT then transfer | Acute cardiology | Change in condition | 2025-03-23 13:51 | 70 | 18 | 95 | 98.5 | 128 | 2025-03-23 21:48 | 74 | 18 |
| RR25-026 | 2025-03-29 13:15 | 2E | 11 | Transfer | Acute med | Change in condition | 2025-03-28 13:53 | 80 | 18 | 98 | 98.2 | 149 | 2025-03-28 21:46 | 76 | 16 |
| RR25-027 | 2025-03-31 09:35 | 2E | 21 | RRT then transfer | Acute stroke unit | Neuro | 2025-03-30 13:49 | 86 | 16 | 96 | 98.1 | 136 | 2025-03-30 22:01 | 96 | 18 |
| RR25-028 | 2025-04-08 21:50 | 3E | 15 | RRT then transfer | Acute ED | Change in condition | 2025-04-07 21:44 | 75 | 20 | 95 | 98.6 | 95 | 2025-04-08 05:53 | 70 | 18 |
| RR25-029 | 2025-04-17 10:40 | 2E | 9 | RRT then transfer | Acute ICU | Infection/sepsis | 2025-04-16 14:12 | 85 | 18 | 96 | 97.7 | 139 | 2025-04-16 21:43 | 87 | 18 |
| RR25-030 | 2025-04-18 05:58 | 3W | 6 | RRT then transfer | Acute ICU | Change in condition | 2025-04-17 06:12 | 75 | 20 | 93 | 98.5 | 110 | 2025-04-17 14:08 | 74 | 18 |
| RR25-031 | 2025-04-19 08:20 | 3W | 12 | RRT then transfer | Acute ED | Cardiac | 2025-04-18 13:57 | 85 | 20 | 93 | 98.3 | 137 | 2025-04-18 21:57 | 85 | 16 |
| RR25-032 | 2025-04-21 07:25 | 2W | 2 | RRT then transfer | Acute ED | Change in condition | 2025-04-20 13:55 | 76 | 20 | 98 | 98 | 127 | 2025-04-20 22:05 | 76 | 16 |
| RR25-033 | 2025-04-24 11:15 | 3E | 3 | RRT then transfer | Acute ICU | Respiratory | 2025-04-23 14:01 | 64 | 20 | 97 | 97.5 | 100 | 2025-04-23 21:54 | 56 | 18 |
| RR25-034 | 2025-04-26 13:40 | 2W | 6 | Transfer | Acute neuro | Neuro | 2025-04-25 14:10 | 75 | 18 | 95 | 97.9 | 124 | 2025-04-25 21:58 | 73 | 18 |
| RR25-035 | 2025-04-30 06:10 | 3W | 3 | RRT then transfer | Acute med | Change in condition | 2025-04-29 05:50 | 70 | 18 | 93 | 97.9 | 130 | 2025-04-29 14:08 | 76 | 16 |
| RR25-036 | 2025-05-07 01:30 | 2E | 11 | RRT then transfer | Acute ICU | Respiratory | 2025-05-06 06:03 | 81 | 16 | 95 | 98.7 | 141 | 2025-05-06 14:05 | 77 | 16 |
| RR25-037 | 2025-05-15 12:20 | 3W | 2 | Transfer | Acute med | Lab/imaging | 2025-05-14 13:48 | 96 | 16 | 95 | 98 | 120 | 2025-05-14 22:07 | 88 | 16 |
| RR25-038 | 2025-05-19 03:10 | 3W | 9 | RRT then transfer | Acute ICU | Infection/sepsis | 2025-05-18 06:05 | 70 | 18 | 93 | 97.9 | 130 | 2025-05-18 13:58 | 80 | 18 |
| RR25-039 | 2025-05-22 16:55 | 3W | 7 | Transfer | Acute vascular | Surgical/ortho | 2025-05-21 21:53 | 77 | 18 | 93 | 98.1 | 135 | 2025-05-22 06:03 | 86 | 18 |
| RR25-040 | 2025-06-03 11:20 | 3W | 11 | Transfer | Acute ortho | Infection/sepsis | 2025-06-02 13:48 | 79 | 20 | 93 | 98 | 126 | 2025-06-02 21:54 | 71 | 18 |
| RR25-041 | 2025-06-15 00:55 | 3W | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-06-14 05:54 | 69 | 18 | 95 | 98.5 | 126 | 2025-06-14 13:46 | 77 | 18 |
| RR25-042 | 2025-06-17 12:05 | 2W | 5 | Transfer | Acute med | Lab/imaging | 2025-06-16 13:45 | 84 | 18 | 96 | 97.9 | 147 | 2025-06-16 21:48 | 87 | 16 |
| RR25-043 | 2025-06-19 20:10 | 3W | 10 | Transfer | Acute ED | Fall | 2025-06-18 21:53 | 77 | 16 | 95 | 98.3 | 133 | 2025-06-19 06:03 | 78 | 18 |
| RR25-044 | 2025-06-23 11:05 | 2E | 4 | Transfer | Acute med | Lab/imaging | 2025-06-22 14:07 | 76 | 16 | 98 | 98.5 | 146 | 2025-06-22 21:55 | 73 | 18 |
| RR25-045 | 2025-06-25 10:20 | 2W | 8 | Transfer | Acute neuro | Neuro | 2025-06-24 14:00 | 94 | 16 | 97 | 97.8 | 131 | 2025-06-24 22:14 | 86 | 18 |
| RR25-046 | 2025-06-27 18:05 | 2W | 7 | RRT then transfer | Acute ED | Change in condition | 2025-06-26 22:09 | 84 | 16 | 97 | 98.3 | 128 | 2025-06-27 06:11 | 85 | 18 |
| RR25-047 | 2025-06-30 01:58 | 2W | 7 | RRT then transfer | Acute ED | Fall | 2025-06-29 06:04 | 93 | 18 | 95 | 98.3 | 120 | 2025-06-29 14:08 | 93 | 16 |
| RR25-048 | 2025-07-06 06:05 | 3W | 4 | RRT then transfer | Acute ICU | Respiratory | 2025-07-05 05:45 | 88 | 18 | 95 | 98.6 | 133 | 2025-07-05 13:42 | 82 | 20 |
| RR25-049 | 2025-07-27 05:35 | 2E | 3 | RRT then transfer | Acute ICU | Respiratory | 2025-07-26 06:14 | 79 | 20 | 97 | 98.3 | 127 | 2025-07-26 13:58 | 78 | 18 |
| RR25-050 | 2025-07-27 13:05 | 3W | 8 | Transfer | Acute med | Lab/imaging | 2025-07-26 13:49 | 92 | 18 | 96 | 98.1 | 138 | 2025-07-26 22:02 | 92 | 20 |
| RR25-051 | 2025-08-04 09:25 | 3E | 5 | RRT | Stayed in house | Cardiac | 2025-08-03 13:57 | 59 | 20 | 98 | 98.2 | 108 | 2025-08-03 21:47 | 59 | 16 |
| RR25-052 | 2025-08-05 07:50 | 2E | 12 | Transfer | Acute ED | Neuro | 2025-08-04 13:53 | 85 | 20 | 98 | 98.7 | 124 | 2025-08-04 21:43 | 78 | 18 |
| RR25-053 | 2025-08-12 16:50 | 3W | 7 | RRT then transfer | Acute med | Infection/sepsis | 2025-08-11 22:08 | 74 | 18 | 93 | 98.4 | 126 | 2025-08-12 05:54 | 109 | 18 |
| RR25-054 | 2025-08-17 16:30 | 2W | 7 | Transfer | Acute ED | Fall | 2025-08-16 21:58 | 85 | 18 | 98 | 98.1 | 123 | 2025-08-17 06:05 | 80 | 18 |
| RR25-055 | 2025-08-23 05:48 | 3W | 3 | RRT then transfer | Acute ICU | Change in condition | 2025-08-22 05:55 | 80 | 20 | 93 | 98.6 | 138 | 2025-08-22 13:58 | 83 | 16 |
| RR25-056 | 2025-08-25 09:15 | 2W | 6 | RRT then transfer | Acute ICU | Respiratory | 2025-08-24 14:15 | 82 | 20 | 95 | 98.3 | 126 | 2025-08-24 21:59 | 81 | 26 |
| RR25-057 | 2025-08-28 09:40 | 3W | 10 | Transfer | Acute ortho | Surgical/ortho | 2025-08-27 13:53 | 83 | 18 | 95 | 98.9 | 120 | 2025-08-27 21:55 | 86 | 20 |

… (31 more rows and more columns in the original file)

**Sheet: Notification\_Settings**

| Night notifications per RN under each setting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Count = notifications 1900 to 0700 in the trial (from Replay\_List). Per RN per night = count / trial patient-nights x patients per RN. Green meets the Council limit of 2; red does not. Bed Exit Watch is not included here (see Bed\_Exit). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Count in the trial, nights |   |   |   | Per RN per night, average census |   |   |   | Per RN per night, every bed full |   |   |   | Event time of first notice, trial patients later transferred |
| Profile | Persistence, min | Notifications on | 2 East | 2 West | 3 East | 3 West | 2 East | 2 West | 3 East | 3 West | 2 East | 2 West | 3 East | 3 West | T-07, night of Feb 12 |
| Standard | 5 | All hours | 41 | 54 | 64 | 83 | 6.5333 | 13.1742 | 9.218 | 10.7577 | 7.3333 | 15.4286 | 10.6667 | 12.2246 | 0145 (RR) |
| Standard | 10 | All hours | 24 | 36 | 49 | 55 | 3.8244 | 8.7828 | 7.0575 | 7.1286 | 4.2927 | 10.2857 | 8.1667 | 8.1006 | 0150 (RR) |
| Standard | 15 | All hours | 13 | 19 | 35 | 29 | 2.0715 | 4.6354 | 5.0411 | 3.7587 | 2.3252 | 5.4286 | 5.8333 | 4.2712 | 0155 (RR) |
| Standard | 30 | All hours | 6 | 8 | 21 | 20 | 0.9561 | 1.9517 | 3.0247 | 2.5922 | 1.0732 | 2.2857 | 3.5 | 2.9457 | 0210 (RR) |
| Reduced | 5 | All hours | 2 | 5 | 3 | 8 | 0.3187 | 1.2198 | 0.4321 | 1.0369 | 0.3577 | 1.4286 | 0.5 | 1.1783 | 0435 (RR) |
| Reduced | 10 | All hours | 1 | 2 | 3 | 5 | 0.1593 | 0.4879 | 0.4321 | 0.6481 | 0.1789 | 0.5714 | 0.5 | 0.7364 | 0450 (RR) |
| Reduced | 15 | All hours | 0 | 1 | 2 | 3 | 0 | 0.244 | 0.2881 | 0.3888 | 0 | 0.2857 | 0.3333 | 0.4419 | 0455 (RR) |
| Reduced | 30 | All hours | 0 | 0 | 1 | 2 | 0 | 0 | 0.144 | 0.2592 | 0 | 0 | 0.1667 | 0.2946 | 0510 (RR) |
| NUR-214 | 5 | All hours | 14 | 26 | 55 | 31 | 2.2309 | 6.3431 | 7.9217 | 4.0179 | 2.5041 | 7.4286 | 9.1667 | 4.5658 | 0245 (RR) |
| NUR-214 | 10 | All hours | 7 | 18 | 45 | 20 | 1.1154 | 4.3914 | 6.4814 | 2.5922 | 1.252 | 5.1429 | 7.5 | 2.9457 | 0250 (RR) |
| NUR-214 | 15 | All hours | 3 | 9 | 34 | 9 | 0.478 | 2.1957 | 4.8971 | 1.1665 | 0.5366 | 2.5714 | 5.6667 | 1.3256 | 0255 (RR) |
| NUR-214 | 30 | All hours | 1 | 3 | 21 | 5 | 0.1593 | 0.7319 | 3.0247 | 0.6481 | 0.1789 | 0.8571 | 3.5 | 0.7364 | 0310 (RR) |
| NUR-214, HR low 45 | 15 | All hours | 3 | 9 | 2 | 9 | 0.478 | 2.1957 | 0.2881 | 1.1665 | 0.5366 | 2.5714 | 0.3333 | 1.3256 | 0255 (RR) |
| NUR-214 | 5 | 2200-0600 | 12 | 20 | 45 | 27 | 1.9122 | 4.8793 | 6.4814 | 3.4995 | 2.1463 | 5.7143 | 7.5 | 3.9767 | 0245 (RR) |
| NUR-214 | 10 | 2200-0600 | 6 | 13 | 38 | 18 | 0.9561 | 3.1716 | 5.4732 | 2.333 | 1.0732 | 3.7143 | 6.3333 | 2.6511 | 0250 (RR) |
| NUR-214 | 15 | 2200-0600 | 3 | 8 | 30 | 9 | 0.478 | 1.9517 | 4.3209 | 1.1665 | 0.5366 | 2.2857 | 5 | 1.3256 | 0255 (RR) |
| NUR-214 | 30 | 2200-0600 | 1 | 3 | 18 | 5 | 0.1593 | 0.7319 | 2.5926 | 0.6481 | 0.1789 | 0.8571 | 3 | 0.7364 | 0310 (RR) |
| Recommended setting on 3 West: how firm is the figure? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Notifications in the trial, 2200 to 0600 |   |   |   |   |   |   | 9 |   |   |   |   |   |   |   |   |
| Patient-nights observed |   |   |   |   |   |   | 67.8958 |   |   |   |   |   |   |   |   |
| Per RN per night at average census |   |   |   |   |   |   | 1.1665 |   |   |   |   |   |   |   |   |
| Per RN per night at 9 patients per RN |   |   |   |   |   |   | 1.193 |   |   |   |   |   |   |   |   |
| Per RN per night at 20 patients (10 per RN) |   |   |   |   |   |   | 1.3256 |   |   |   |   |   |   |   |   |
| 95% range, low (Poisson) |   |   |   |   |   |   | 0.5334 |   |   |   |   |   |   |   |   |
| 95% range, high (Poisson) |   |   |   |   |   |   | 2.2144 |   |   |   |   |   |   |   |   |
| The range is wide because only nine patients on 3 West wore the sensors. The report asks for the count to be measured again after 30 days of use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Recommended\_List**

| Night notifications at the recommended setting (NUR-214 limits, 15 minutes) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All four units are listed, with notifications on at all hours and the night shift 1900 to 0700 selected, so that the units can be compared. On 3 West the same nine remain when notifications are on from 2200 to 0600 only. |   |   |   |   |   |   |   |
| Unit | Participant | Impairment | Parameter | Direction | Value | Event time | Comment |
| 3 West | T-02 | Medically complex, post sepsis | RR | high | 27 | 2026-02-01 23:20 |   |
| 3 West | T-04 | Cardiac, post CABG | HR | high | 126 | 2026-01-29 05:05 |   |
| 3 West | T-07 | Debility, post pneumonia | SpO2 | low | 88 | 2026-02-07 |   |
| 3 West | T-07 | Debility, post pneumonia | HR | high | 123 | 2026-02-09 00:50 |   |
| 3 West | T-07 | Debility, post pneumonia | RR | high | 25 | 2026-02-13 02:55 | Deterioration: pneumonia, rapid response 0540, transferred |
| 3 West | T-07 | Debility, post pneumonia | HR | high | 123 | 2026-02-13 05:05 | Deterioration: pneumonia, rapid response 0540, transferred |
| 3 West | T-15 | Hip fracture, AFib hx | HR | high | 146 | 2026-02-21 01:35 | Deterioration: atrial fibrillation, rapid response 0604, transferred |
| 3 West | T-20 | Debility, post abd surgery | RR | high | 30 | 2026-02-27 22:25 |   |
| 3 West | T-20 | Debility, post abd surgery | HR | high | 128 | 2026-03-01 05:05 |   |
| 3 East | T-03 | SCI, T4 AIS A | HR | low | 48 | 2026-01-28 22:15 | Low heart rate in spinal cord injury |
| 3 East | T-03 | SCI, T4 AIS A | HR | low | 49 | 2026-01-30 22:50 | Low heart rate in spinal cord injury |
| 3 East | T-03 | SCI, T4 AIS A | HR | low | 49 | 2026-01-31 23:30 | Low heart rate in spinal cord injury |
| 3 East | T-03 | SCI, T4 AIS A | HR | low | 48 | 2026-02-01 02:45 | Low heart rate in spinal cord injury |
| 3 East | T-03 | SCI, T4 AIS A | HR | low | 47 | 2026-02-02 22:15 | Low heart rate in spinal cord injury |
| 3 East | T-03 | SCI, T4 AIS A | HR | low | 49 | 2026-02-03 04:00 | Low heart rate in spinal cord injury |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 46 | 2026-02-03 21:15 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 47 | 2026-02-04 00:50 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 48 | 2026-02-07 05:05 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 48 | 2026-02-08 02:20 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 46 | 2026-02-08 21:00 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 49 | 2026-02-09 03:45 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 41 | 2026-02-09 21:45 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-09 | SCI, C6 AIS C | HR | low | 46 | 2026-02-10 03:15 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-19 | SCI, T3 AIS A | HR | low | 48 | 2026-02-17 03:50 | Low heart rate in spinal cord injury |
| 3 East | T-19 | SCI, T3 AIS A | HR | low | 47 | 2026-02-19 21:00 | Low heart rate in spinal cord injury |
| 3 East | T-19 | SCI, T3 AIS A | HR | low | 47 | 2026-02-20 02:45 | Low heart rate in spinal cord injury |
| 3 East | T-19 | SCI, T3 AIS A | HR | low | 46 | 2026-02-21 02:40 | Low heart rate in spinal cord injury |
| 3 East | T-19 | SCI, T3 AIS A | HR | low | 47 | 2026-02-22 20:45 | Low heart rate in spinal cord injury |
| 3 East | T-19 | SCI, T3 AIS A | HR | low | 47 | 2026-02-22 23:45 | Low heart rate in spinal cord injury |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 47 | 2026-02-24 23:25 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 47 | 2026-02-25 20:45 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 48 | 2026-02-25 23:35 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 47 | 2026-03-01 02:55 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 46 | 2026-03-01 22:40 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 48 | 2026-03-02 04:40 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 48 | 2026-03-03 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-21 | SCI, C7 AIS B | HR | low | 44 | 2026-03-03 03:20 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-24 | SCI, C5 AIS D | HR | low | 46 | 2026-02-27 01:20 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-24 | SCI, C5 AIS D | HR | low | 47 | 2026-02-28 05:10 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-24 | SCI, C5 AIS D | HR | low | 46 | 2026-03-01 01:55 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-24 | SCI, C5 AIS D | HR | low | 47 | 2026-03-02 00:15 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-24 | SCI, C5 AIS D | HR | low | 46 | 2026-03-03 04:00 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 3 East | T-24 | SCI, C5 AIS D | HR | low | 49 | 2026-03-05 04:20 | Low heart rate in spinal cord injury; trial notes on T-09, T-21 and T-24 record this as the patient's baseline |
| 2 West | T-05 | TBI, craniectomy | HR | high | 128 | 2026-01-30 01:00 |   |
| 2 West | T-12 | TBI, diffuse axonal | SpO2 | low | 89 | 2026-02-09 21:15 |   |
| 2 West | T-12 | TBI, diffuse axonal | SpO2 | low | 83 | 2026-02-11 02:20 |   |
| 2 West | T-12 | TBI, diffuse axonal | RR | high | 25 | 2026-02-12 04:05 |   |
| 2 West | T-12 | TBI, diffuse axonal | HR | high | 128 | 2026-02-14 01:50 |   |
| 2 West | T-12 | TBI, diffuse axonal | SpO2 | low | 89 | 2026-02-16 02:15 |   |
| 2 West | T-17 | Anoxic brain injury | SpO2 | low | 89 | 2026-02-20 03:40 |   |
| 2 West | T-17 | Anoxic brain injury | RR | high | 25 | 2026-02-21 03:55 |   |
| 2 West | T-17 | Anoxic brain injury | RR | high | 27 | 2026-02-24 01:25 |   |
| 2 East | T-06 | Stroke, L MCA | HR | high | 128 | 2026-02-06 02:30 |   |
| 2 East | T-13 | Stroke, L basal ganglia | HR | high | 122 | 2026-02-13 04:10 |   |
| 2 East | T-18 | Stroke, R MCA | RR | high | 26 | 2026-02-21 04:10 |   |

**Sheet: Units**

| Census, night RNs and trial exposure |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Census and staffing from item 08. Patient-nights are counted from the epoch export: 144 five-minute epochs make one 12-hour night. |   |   |   |   |   |   |   |   |   |
| Unit | Service | Licensed beds | Admissions 2025 | Patient days 2025 | Average census | Night RNs | Patients per RN at average census | Trial night epochs 1900-0700 | Trial patient-nights |
| 2 East | Stroke | 22 | 489 | 7154 | 19.6 | 3 | 6.5333 | 5904 | 41 |
| 2 West | Brain injury | 12 | 264 | 3740 | 10.2466 | 2 | 5.1233 | 3024 | 21 |
| 3 East | Spinal cord injury | 14 | 196 | 4416 | 12.0986 | 2 | 6.0493 | 6048 | 42 |
| 3 West | Medically complex | 20 | 582 | 6424 | 17.6 | 2 | 8.8 | 9777 | 67.8958 |
| Hospital |   | 68 | 1531 | 21734 | 59.5452 | 9 |   | 24753 | 171.896 |

**Sheet: Settings**

| Limits used in this workbook |   |   |   |
|---|---|---|---|
| NUR-214 section 4 limits test the events. The three notification profiles are from HB-TR-0412 section 6.1; "NUR-214 limits" are the site-defined limits recommended in the report and fall inside the permitted range in Appendix A. |   |   |   |
| NUR-214 call limit | Below | Above | Note |
| Heart rate, per minute | 50 | 120 |   |
| Respiratory rate, per minute | 10 | 24 |   |
| SpO2, % | 90 |   |   |
| Oral temperature, °F |   | 101 | At or above. Not measured by the platform. |
| Systolic blood pressure, mmHg | 90 | 180 | Not measured by the platform. |
| Notification profile | HR | RR | SpO2 |
| Standard (used in the trial) | &lt;50 or &gt;110 | &lt;10 or &gt;22 | &lt;92 |
| Reduced | &lt;45 or &gt;130 | &lt;8 or &gt;28 | &lt;88 |
| NUR-214 limits (recommended for 3 West) | &lt;50 or &gt;120 | &lt;10 or &gt;24 | &lt;90 |
| NUR-214, HR low 45 (tested for 3 East) | &lt;45 or &gt;120 | &lt;10 or &gt;24 | &lt;90 |
| Council limit | Value |   |   |
| Notifications per RN per 12-hour night shift, average, any unit | 2 |   |   |

**Sheet: Replay\_List**

| Every notification produced by replaying the trial under each setting |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The notification rules in HB-TR-0412 section 6.2 were applied to the 48,477 trial epochs. Event time is the end of the epoch that opened the notification; phone delivery added 8 to 74 seconds in the trial. Filter by profile, persistence and unit. |   |   |   |   |   |   |   |   |   |   |
| Profile | Persistence, min | Notifications on | Participant | Unit | Parameter | Direction | Value | Opening epoch | Event time | Night 1900-0700 (1 = yes) |
| Standard | 5 | All hours | T-01 | 2 East | HR | high | 114 | 2026-01-26 21:45 | 2026-01-26 21:50 | 1 |
| Standard | 5 | All hours | T-01 | 2 East | HR | high | 117 | 2026-01-29 03:45 | 2026-01-29 03:50 | 1 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 26 | 2026-01-26 16:15 | 2026-01-26 16:20 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-26 17:30 | 2026-01-26 17:35 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 26 | 2026-01-27 07:00 | 2026-01-27 07:05 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 28 | 2026-01-27 10:00 | 2026-01-27 10:05 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 25 | 2026-01-27 10:30 | 2026-01-27 10:35 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-27 12:20 | 2026-01-27 12:25 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-27 13:05 | 2026-01-27 13:10 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-27 14:05 | 2026-01-27 14:10 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-27 17:30 | 2026-01-27 17:35 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-28 02:35 | 2026-01-28 02:40 | 1 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 26 | 2026-01-28 10:15 | 2026-01-28 10:20 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-28 10:50 | 2026-01-28 10:55 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-28 14:10 | 2026-01-28 14:15 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-28 16:55 | 2026-01-28 17:00 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 31 | 2026-01-29 08:55 | 2026-01-29 09:00 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 28 | 2026-01-29 13:00 | 2026-01-29 13:05 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-29 15:45 | 2026-01-29 15:50 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-29 16:10 | 2026-01-29 16:15 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 25 | 2026-01-29 18:15 | 2026-01-29 18:20 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-29 21:40 | 2026-01-29 21:45 | 1 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 25 | 2026-01-30 09:35 | 2026-01-30 09:40 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 26 | 2026-01-30 10:00 | 2026-01-30 10:05 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 29 | 2026-01-30 10:55 | 2026-01-30 11:00 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 25 | 2026-01-30 14:00 | 2026-01-30 14:05 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 27 | 2026-01-30 15:15 | 2026-01-30 15:20 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-30 17:40 | 2026-01-30 17:45 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-30 18:25 | 2026-01-30 18:30 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-31 12:25 | 2026-01-31 12:30 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 25 | 2026-01-31 14:10 | 2026-01-31 14:15 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-01-31 14:40 | 2026-01-31 14:45 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-01-31 17:15 | 2026-01-31 17:20 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 27 | 2026-02-01 07:35 | 2026-02-01 07:40 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 29 | 2026-02-01 11:35 | 2026-02-01 11:40 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 25 | 2026-02-01 17:05 | 2026-02-01 17:10 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-02-02 00:10 | 2026-02-02 00:15 | 1 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 24 | 2026-02-02 07:30 | 2026-02-02 07:35 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 23 | 2026-02-02 07:55 | 2026-02-02 08:00 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | RR | high | 27 | 2026-02-02 11:20 | 2026-02-02 11:25 | 0 |
| Standard | 5 | All hours | T-01 | 2 East | SpO2 | low | 91 | 2026-01-27 02:00 | 2026-01-27 02:05 | 1 |
| Standard | 5 | All hours | T-01 | 2 East | SpO2 | low | 91 | 2026-02-01 03:15 | 2026-02-01 03:20 | 1 |
| Standard | 5 | All hours | T-02 | 3 West | HR | high | 112 | 2026-01-29 13:20 | 2026-01-29 13:25 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | HR | high | 117 | 2026-01-29 23:30 | 2026-01-29 23:35 | 1 |
| Standard | 5 | All hours | T-02 | 3 West | HR | high | 124 | 2026-02-01 20:40 | 2026-02-01 20:45 | 1 |
| Standard | 5 | All hours | T-02 | 3 West | HR | high | 112 | 2026-02-02 09:15 | 2026-02-02 09:20 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 26 | 2026-01-26 16:00 | 2026-01-26 16:05 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 28 | 2026-01-26 16:30 | 2026-01-26 16:35 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-26 17:25 | 2026-01-26 17:30 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-26 17:55 | 2026-01-26 18:00 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-26 18:30 | 2026-01-26 18:35 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 27 | 2026-01-26 23:20 | 2026-01-26 23:25 | 1 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-27 01:45 | 2026-01-27 01:50 | 1 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 26 | 2026-01-27 07:30 | 2026-01-27 07:35 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-27 08:30 | 2026-01-27 08:35 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-27 11:50 | 2026-01-27 11:55 | 0 |
| Standard | 5 | All hours | T-02 | 3 West | RR | high | 23 | 2026-01-27 14:00 | 2026-01-27 14:05 | 0 |

… (3,339 more rows in the original file)

**Sheet: Replay\_Check**

| Does the replay reproduce what the platform sent? |   |   |   |   |
|---|---|---|---|---|
| The replay was first run at the trial settings (Standard, 5 minutes, Index 60) and matched to the vendor notification log on participant, type and opening epoch. All matched, with none extra, so the replay can be trusted for other settings. |   |   |   |   |
| Type | In vendor log | In replay | Matched | Night 1900-0700 in log |
| HR high | 75 | 75 | 75 | 37 |
| HR low | 55 | 55 | 55 | 55 |
| RR high | 1002 | 1002 | 1002 | 85 |
| RR low | 17 | 17 | 17 | 0 |
| SpO2 low | 65 | 65 | 65 | 65 |
| Index &gt;=60 | 20 | 20 | 20 | 0 |
| Total | 1234 | 1234 | 1234 | 242 |
| Bed exit (not replayed) | 64 |   |   | 64 |
| Replay rules used |   |   |   |   |
| • Each parameter evaluated on its own, once per 5-minute epoch. |   |   |   |   |
| • Only live epochs (link L) are evaluated. A blank or late epoch resets the opening count to zero. |   |   |   |   |
| • Opens after the set number of consecutive epochs outside limits. Nothing more is sent for that parameter until three evaluated epochs in a row are inside limits. |   |   |   |   |
| • Blank and late epochs are ignored for closing. |   |   |   |   |
| • With the 2200-0600 schedule, the count is assumed to start fresh at 2200. The vendor reference does not say what happens to a condition already present at switch-on, so this is on the acceptance-test list. |   |   |   |   |

**Sheet: Trial\_Deteriorations**

| Three trial patients who became unwell at night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Platform values every 5 minutes from the epoch export (item 05). Notes from item 04. T-07: pneumonia, rapid response 0540 Feb 13. T-15: atrial fibrillation, rapid response 0604 Feb 21. T-19: autonomic dysreflexia, BP 198/106 at 0305 Feb 19, no notification of any kind. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Participant | Epoch start | Link | HR | RR | SpO2 | Posture | Motion | Index | Participant | First notice, trial setting | First notice, recommended setting | Rapid response call | Hours of warning, recommended | Highest Index that night | What the nurse recorded at the notice |
| T-07 | 2026-02-12 22:00 | L | 85 | 17 | 95 | S | 0 | 8 | T-07 | 2026-02-13 01:45 | 2026-02-13 02:55 | 2026-02-13 05:40 | 2.75 | 49 | Pt asleep, RR 18 on last set, no action |
| T-07 | 2026-02-12 22:05 | L | 85 | 18 | 95 | S | 0 | 7 | T-15 | 2026-02-21 01:25 | 2026-02-21 01:35 | 2026-02-21 06:04 | 4.4833 | 45 | Hx AFib, asymptomatic, sleeping, no action |
| T-07 | 2026-02-12 22:10 | L | 86 | 18 | 95 | S | 0 | 9 | T-19 | None | None | Not called; treated at bedside 0305 |   | 10 | No notice on phone, tablet green all through |
| T-07 | 2026-02-12 22:15 | L | 86 | 18 | 95 | S | 0 | 8 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:20 | L | 87 | 18 | 95 | S | 0 | 9 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:25 | L | 87 | 18 | 95 | S | 0 | 10 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:30 | L | 85 | 18 | 95 | S | 0 | 11 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:35 | L | 88 | 19 | 96 | S | 0 | 12 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:40 | L | 86 | 18 | 95 | S | 0 | 11 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:45 | L | 88 | 18 | 95 | S | 0 | 11 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:50 | L | 88 | 19 | 95 | S | 0 | 10 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 22:55 | L | 87 | 19 | 95 | R | 0 | 10 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:00 | L | 88 | 19 | 95 | R | 0 | 11 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:05 | L | 91 | 19 | 95 | R | 0 | 12 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:10 | L | 90 | 19 | 95 | R | 0 | 12 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:15 | L | 90 | 19 | 95 | R | 0 | 15 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:20 | L | 91 | 19 | 95 | R | 0 | 15 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:25 | L | 92 | 19 | 95 | R | 0 | 14 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:30 | L | 90 | 19 | 95 | R | 0 | 13 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:35 | L | 91 | 19 | 94 | R | 0 | 14 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:40 | L | 92 | 19 | 95 | R | 0 | 14 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:45 | L | 92 | 19 | 95 | R | 0 | 14 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:50 | L | 93 | 20 | 95 | R | 0 | 16 |   |   |   |   |   |   |   |
| T-07 | 2026-02-12 23:55 | L | 95 | 20 | 94 | R | 0 | 17 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 | L | 91 | 19 | 95 | L | 0 | 14 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:05 | L | 93 | 19 | 95 | L | 0 | 17 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:10 | L | 95 | 20 | 94 | L | 0 | 17 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:15 | L | 95 | 20 | 94 | L | 0 | 19 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:20 | L | 94 | 20 | 95 | L | 0 | 18 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:25 | L | 95 | 20 | 94 | L | 0 | 17 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:30 | L | 97 | 20 | 94 | L | 0 | 16 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:35 | L | 96 | 21 | 94 | L | 0 | 16 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:40 | L | 97 | 21 | 94 | L | 1 | 17 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:45 | L | 97 | 21 | 94 | L | 0 | 18 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:50 | L | 98 | 21 | 94 | L | 0 | 19 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 00:55 | L | 99 | 21 | 94 | L | 0 | 19 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:00 | L | 100 | 21 | 94 | L | 0 | 20 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:05 | L | 103 | 21 | 94 | L | 1 | 23 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:10 | L | 100 | 22 | 94 | L | 0 | 25 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:15 | L | 100 | 22 | 93 | L | 0 | 28 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:20 | L | 102 | 22 | 94 | L | 0 | 27 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:25 | L | 100 | 22 | 93 | L | 0 | 28 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:30 | L | 103 | 22 | 93 | L | 0 | 28 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:35 | L | 103 | 22 | 93 | L | 0 | 29 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:40 | L | 103 | 23 |   | L | 0 | 30 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:45 | L | 102 | 23 |   | L | 0 | 31 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:50 | L | 104 | 23 |   | L | 0 | 30 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 01:55 | L | 106 | 23 |   | L | 0 | 32 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:00 | L | 106 | 23 |   | L | 1 | 33 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:05 | L | 105 | 23 |   | L | 0 | 33 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:10 | L | 106 | 24 |   | L | 0 | 32 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:15 | L | 108 | 24 |   | L | 0 | 30 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:20 | L | 110 | 24 |   | L | 0 | 32 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:25 | L | 107 | 24 |   | L | 0 | 30 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:30 | L | 109 | 24 |   | L | 1 | 31 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:35 | L | 109 | 24 |   | S | 0 | 31 |   |   |   |   |   |   |   |
| T-07 | 2026-02-13 02:40 | L | 110 | 25 |   | S | 0 | 34 |   |   |   |   |   |   |   |

… (137 more rows in the original file)

**Sheet: Index**

| Tessera Index: evidence and trial performance |   |   |   |   |
|---|---|---|---|---|
| Study A figures from HB-CE-0220. Trial notifications from item 06. No notification came from the two patients who were transferred while they were deteriorating. |   |   |   |   |
| Study A (per encounter) | Outcome | No outcome | Total |   |
| Index reached 60 | 432 | 1229 | 1661 |   |
| Stayed below 60 | 122 | 12425 | 12547 |   |
| Of patients flagged, share who had the outcome | 0.2601 |   |   |   |
| Sensitivity, all inputs | 0.7798 |   |   |   |
| Sensitivity, laboratory inputs withheld (Table A-2) | 0.52 |   |   |   |
| Days a week with no lab result under 48 h old, Mon and Thu 0500 draws | 3 |   |   |   |
| Trial notification | Participant | Event time | Value | Disposition |
| N100504 | T-03 | 2026-01-29 15:05 | 64 | Up with therapy |
| N100594 | T-03 | 2026-01-30 11:45 | 65 | Up with therapy |
| N100600 | T-04 | 2026-01-30 12:20 | 66 | Up with therapy |
| N100753 | T-04 | 2026-01-31 12:45 | 66 | Just back from gym, resting |
| N100759 | T-05 | 2026-01-31 13:55 | 69 | Up with therapy |
| N101194 | T-08 | 2026-02-03 14:20 | 68 | Just back from gym, resting |
| N101722 | T-07 | 2026-02-08 09:00 | 60 | Up with therapy |
| N101749 | T-10 | 2026-02-08 12:40 | 68 | Up with therapy |
| N101860 | T-10 | 2026-02-09 12:10 | 61 | Up with therapy |
| N101998 | T-07 | 2026-02-10 13:00 | 62 | Just back from gym, resting |
| N102148 | T-14 | 2026-02-11 14:10 | 72 | Pt seen, no change |
| N102376 | T-12 | 2026-02-13 14:10 | 68 | Just back from gym, resting |
| N102490 | T-13 | 2026-02-15 08:50 | 71 | Up with therapy |
| N102730 | T-15 | 2026-02-18 14:25 | 60 | Up with therapy |
| N102736 | T-16 | 2026-02-18 15:10 | 67 | Pt seen, no change |
| N102985 | T-15 | 2026-02-20 14:00 | 70 | Up with therapy |
| N103426 | T-18 | 2026-02-24 15:15 | 72 | Just back from gym, resting |
| N103624 | T-22 | 2026-02-27 10:40 | 67 | Just back from gym, resting |
| N103864 | T-22 | 2026-03-01 15:30 | 60 | Up with therapy |
| N103924 | T-24 | 2026-03-02 11:50 | 63 | Up with therapy |
| Total | 20 |   |   |   |
| During or just after therapy | 18 |   |   |   |
| Between 1900 and 0700 | 0 |   |   |   |

… (6 more sheets in the original file: Bed\_Exit, Posture\_3East, Accuracy, Therapy\_Data, Workload\_View, Nursing\_Time)
