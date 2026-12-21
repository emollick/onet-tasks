# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HF-RPT-0147\_Tern\_X4\_validation\_report.docx

[Open the file](output/HF-RPT-0147_Tern_X4_validation_report.docx) · Word document, 134 KB

| **Report number**        | HF-RPT-0147                                                              |
|--------------------------|--------------------------------------------------------------------------|
| **Product and firmware** | Tern X4 personal four-gas monitor, firmware 3.0 (tested build 3.0.0-rc2) |
| **Test plan**            | HF-VTP-0147, Rev B                                                       |
| **Test dates**           | October 19 to 30, 2026                                                   |
| **Author**               | Reggie Ruiz, Human Factors                                               |
| **Approved**             |                                                                          |
| **Issue date**           | November 12, 2026                                                        |

#### 1. Summary

**Recommendation: do not freeze firmware 3.0 on December 4 as it stands.** Bring back a failed-bump screen that nobody can miss, retest it with at least 12 new participants, and freeze when the retest passes.

**Why.** When one sensor failed its bump test, 5 of 24 participants said the monitor was ready to use. That is 79% success (19 of 24) against a target of 90%. Some missed the result, which closes after 3 seconds; others saw it and took it for a pass or for good enough. On the job, they would go to work with a monitor that cannot detect one of the gases, and would not know it. This task is critical, and the test plan does not let Human Factors recommend a release until the cause is fixed and a retest meets the same target.

**The fix is known.** Release 3.0 replaced the full red BUMP FAILED, DO NOT USE screen with one short summary for pass and fail. In June all eight participants stopped at the red screen. Bringing it back for failures only leaves passed bumps as quick as they are now, which is what Product asked for.

| (picture) | (picture: June build full red screen: BUMP FAILED, H2S, DO NOT USE) |
|-------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| **Now (3.0).** Closes after 3 s                                                                             | **June, and proposed.** Stays until OK is pressed                             |

**The rest is mostly good.** The other six critical tasks met their target. All 24 people left at once on the high gas alarm. Median bump test time was 74.5 s (limit 90 s) and the mean usability score (SUS) was 77.0 (target 70). One non-critical task, clearing the peak readings, missed its target (74% against 80%); this does not hold the release. Separately, one test unit restarted by itself during a session, and Firmware needs to explain that before the freeze.

**What the Board needs to decide on November 19**

1.  Move the freeze from December 4 to a date after the retest has passed.

2.  Approve the failed-bump fix and its retest (R1 and R2 in section 6). We advise having three other firmware changes and a visible arrow on the bump cap ready for the same retest (R3 to R6).

3.  Reset the January shipment date. Recruiting takes about four weeks, so if it starts after the Board meets, test sessions can run in the week of December 21 at the earliest and results will come in early January.

#### 2. Product and purpose of the test

The Tern X4 is a personal monitor for four gases: combustible gas (LEL), oxygen (O2), carbon monoxide (CO) and hydrogen sulfide (H2S). It is clipped to the chest or held in the hand, and is used by gas utility technicians and confined-space workers. It has a color display, two buttons (MODE and OK), a buzzer, vibration and one status light.

The test shows whether these users can do the tasks their safety depends on with only the quick start card. Its results support the Design Review Board’s decision on freezing firmware 3.0.

Five things changed after the June round (HF-RPT-0139, firmware 2.9 beta, eight participants). June was a small diagnostic round, so its counts are a guide to direction only.

Table 1. Changes since June and how they did

| **Change in 3.0**                                                      | **Task** | **June** | **October** | **What we saw**                                                                       |
|------------------------------------------------------------------------|----------|----------|-------------|---------------------------------------------------------------------------------------|
| Arrow molded into the bump cap                                         | T2       | 6/8      | 22/24       | Better, but three people still fitted the cap backwards. The arrow is black on black. |
| Pass and fail share one summary screen that closes after 3 s (FR-2218) | T3       | 8/8      | 19/24       | **Worse.** The main finding of this test.                                             |
| Low battery has its own screen and amber light; sound unchanged        | T6       | 5/8      | 21/23       | Better. The people who went wrong reacted to the sound.                               |
| CLR label above OK on the peak screen                                  | T8       | 4/8      | 17/23       | Better, still below target. The label does not say to hold.                           |
| Countdown while MODE is held to shut down                              | T10      | 6/8      | 22/23       | Better. Five people still let go early; four put it right.                            |

#### 3. Method

The test followed plan HF-VTP-0147 Rev B. Section 7 lists the departures from it.

- **Participants.** 24 people, 12 gas utility and 12 confined space, aged 24 to 61, with 2 to 34 years’ use of gas monitors. Ten of the 12 gas utility participants usually bump test by hand; nine of the 12 confined-space participants use a docking station. Two have red-green color deficiency (P09, P16). Merrivale employees and people who took part in March or June were excluded.

- **Setting.** Human Factors Lab, Manchester, with a mock-up vault opening and a bump test bench. Recorded plant noise at 78 dB(A), 300 lux, work gloves for every task. Bump tests used real calibration gas. The T4 and T5 alarms were sent to the monitor by software. For T3 we used a unit with its H2S sensor disabled, so it failed every bump test.

- **Tasks.** Ten tasks, once each, in the same order, after five minutes with the quick start card. T1 to T7 are critical: a use error could leave or send someone in a hazardous atmosphere.

- **Outcomes.** S, success with no difficulty. SD, success after an error the participant corrected alone. A, assisted by the moderator. F, failed, or wrongly believed the task was done. NA, no valid attempt; left out of the count. Unassisted success is S plus SD.

- **Other measures.** Time, ease from 1 (very difficult) to 7 (very easy) after each task, and the System Usability Scale (SUS) at the end. All outcomes were checked against video on November 4.

#### 4. Results

##### 4.1 Acceptance criteria

Three of the five criteria are met. UR-1 is not met because of T3, and UR-2 is not met because of T8. Every other task met its target.

[TABLE]

UR-3, T4: the two misses are P06, who responded correctly but after 13.1 s because the monitor was turned in against the chest strap, and P20, who responded in 3.2 s but named the wrong gas.

##### 4.2 Task success

Table 2. Unassisted success: number, percentage and 95% adjusted-Wald interval

[TABLE]

Shaded results are below target. The target applies to the two groups together. No group interval is narrow enough to show a real difference between groups. T3 failures were mostly in the confined-space group (four of the five) and all four of those people normally use a docking station. That fits what they told us, that the dock shows a red light or locks a failed unit out, but the numbers are too small to prove it.

T2 and T6 met the target with nothing to spare: one more miss in either would have put it below 90%. The same is true of the 10-second response in T4 (UR-3). The intervals show the limits of a 24-person test. Even the tasks with no failures have a lower limit of about 84%.

##### 4.3 Times

Table 3. Time in seconds, unassisted successes only

| **No.** | **Task**                    | **n** | **Median** | **Range**   | **Median, gas utility** | **Median, confined space** |
|---------|-----------------------------|-------|------------|-------------|-------------------------|----------------------------|
| T1      | Power on and confirm ready  | 24    | 22         | 10 to 39    | 18                      | 24.5                       |
| T2      | Bump test, sensors good     | 22    | 74.5       | 46 to 141   | 74                      | 75                         |
| T3      | Bump test, one sensor fails | 19    | 91         | 71 to 171   | 91                      | 91.5                       |
| T4      | Low alarm (H2S)             | 23    | 4.7        | 3.2 to 13.1 | 4.6                     | 4.8                        |
| T5      | High alarm (LEL)            | 24    | 4.1        | 3.1 to 5.9  | 4.1                     | 4.2                        |
| T6      | Low-battery alert           | 21    | 6.0        | 4.4 to 11.3 | 5.9                     | 6.1                        |
| T7      | Fresh-air zero              | 22    | 37         | 22 to 57    | 38                      | 37                         |
| T8      | View and clear peaks        | 17    | 37         | 20 to 51    | 32                      | 41                         |
| T9      | Find last calibration date  | 20    | 29         | 14 to 58    | 29                      | 30                         |
| T10     | Shut down                   | 22    | 9          | 6 to 27     | 9                       | 9                          |

For T4, T5 and T6 the time is from alarm onset to the first spoken or physical response. For the others it is from the start cue until the participant said the task was done. Medians of an even number of times fall halfway between the two middle values. The median for T2 was 96 s in June.

##### 4.4 Ratings

Table 4. Mean ease rating (1 very difficult, 7 very easy)

|                | **T1** | **T2** | **T3** | **T4** | **T5** | **T6** | **T7** | **T8** | **T9** | **T10** |
|----------------|--------|--------|--------|--------|--------|--------|--------|--------|--------|---------|
| All            | 6.1    | 4.9    | 5.8    | 6.3    | 6.5    | 5.7    | 5.6    | 4.3    | 5.1    | 6.0     |
| Gas utility    | 6.2    | 5.2    | 5.6    | 6.3    | 6.6    | 5.6    | 5.5    | 4.4    | 4.6    | 6.3     |
| Confined space | 6.1    | 4.7    | 6.0    | 6.3    | 6.4    | 5.7    | 5.6    | 4.2    | 5.5    | 5.7     |

T8 was rated hardest, which matches its success rate. **T3 was not.** The five people who failed it rated it 6 or 7, with a mean of 6.4, against 5.6 for those who got it right. They did not know they had failed.

Table 5. SUS score

|                | **n** | **Mean** | **95% interval (t)** | **Lowest to highest** |
|----------------|-------|----------|----------------------|-----------------------|
| All            | 23    | 77.0     | 72.1 to 81.8         | 45.0 to 95.0          |
| Gas utility    | 11    | 72.5     | 65.0 to 80.0         | 45.0 to 85.0          |
| Confined space | 12    | 81.0     | 74.6 to 87.4         | 57.5 to 95.0          |

SUS was 68.4 in June. There is no score for P14, whose session was cut short. P13 left one item blank; it is scored 3, as the plan says. The lowest score, 45.0, is from P15, who failed T2 and found the bump test had “too many steps for something I do at six in the morning.”

#### 5. Findings

Findings are in order of severity, using the levels in section 11 of the plan. Severity reflects what could happen to the user, not how often it happened. Appendix C traces every failed or assisted critical task to its cause. Recommendation numbers (R1 to R11) refer to section 6.

##### 5.1 A failed bump test can pass for a good one

**Severity 1, Serious. T3, critical, target missed.** Recommendations R1 and R2.

**What happened.** Five of 24 participants (P04, P08, P12, P16, P22) said a monitor with a dead H2S sensor was ready to use. Three more (P02, P19, P23) clipped it on, called it ready or were unsure, and then found the failure by themselves. So 8 of 24 did not take the result in at first sight.

| (picture) | (picture: Firmware 3.0 home screen with four normal gas readings and a small amber exclamation mark) | (picture: June build full red screen reading BUMP FAILED, H2S, DO NOT USE, PRESS OK) |
|------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| **3.0: result of a failed bump.** One beep, the same as for a pass. Closes after 3 s.                                        | **3.0: home screen 3 s later.** Only the small “!” remains. The light blinks green, as after a pass.           | **June build: failed bump.** Red light. Stays until OK is pressed.                             |

Figure 1. What the user sees when the H2S sensor fails its bump test

**Why.** No single part of the screen is to blame. The five people went wrong in four different ways, and each one points to something the June screen did and this one does not.

Table 6. Why five people accepted a failed monitor

| **ID** | **What they did or said**                                                                                                                            | **Cause in the design**                                                |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| P04    | Coiling the tube when the result showed. “It beeped and went back to normal. If it failed I’d expect it to yell at me.”                              | Closes after 3 s. Same single beep for pass and fail.                  |
| P12    | Closing the regulator when the result showed. “I was waiting on a red light.”                                                                        | Closes after 3 s. No red light.                                        |
| P08    | Took 3/4 for a progress count: “Three of four, then four of four and done.”                                                                          | “BUMP DONE” and “3/4” do not say “failed”.                             |
| P16    | Looked closely and saw four passes. Has red-green color deficiency. “I’d need it to say FAIL.”                                                       | Pass and fail differ by one small letter and by red or green.          |
| P22    | Saw the F. “One’s out, but the other three are fine, and it’s still blinking green.” Later: “If it wasn’t safe it wouldn’t let me use it, would it?” | No instruction not to use it. Green light. Returns to normal readings. |

The P and F letters are 1.8 mm high. At the reading distance in the plan (400 to 500 mm) that is 12 to 15 arc minutes. Common display guidance (for example ANSI/HFES 100) asks for at least 16 and prefers 20 to 22, which is about 3 mm at 500 mm. The “!” icon, at 1.7 mm, is smaller still. The gas readings, at 4.5 mm, were praised.

**Evidence.** 19/24, 79.2% (interval 59.1 to 91.2). Gas utility 11/12, confined space 8/12. In June, 8/8 stopped at the red screen, and our June summary suggested keeping it. Keeping the new summary open longer would not be enough: it might have helped P04 and P12, but not P08, P16 or P22.

**What to change (R1).** Give a failed bump its own screen and keep the failure visible until the monitor passes. Table 7 is the starting specification.

Table 7. Proposed behavior after a bump test

|                            | **3.0.0-rc2 now**                            | **If any sensor fails**                                                                                                    | **If all sensors pass**               |
|----------------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| **Result screen**          | One summary for pass and fail                | Full red screen, as in 2.9 beta: BUMP FAILED, the sensor that failed, DO NOT USE, PRESS OK. If several fail, name them all | Summary may stay. Heading BUMP PASSED |
| **Closes**                 | After 3 s                                    | Only when OK is pressed                                                                                                    | After 3 s, as now                     |
| **Light**                  | Green blink every 30 s                       | Red while the screen is up. No green blink until a bump has passed                                                         | Green blink, as now                   |
| **Sound**                  | One beep                                     | Clearly different from the pass beep, and different from the gas alarm (2 beeps a second)                                  | One beep, as now                      |
| **Home screen afterwards** | Normal, with “!” 1.7 mm high                 | The words H2S FAILED, DO NOT USE (or the sensor concerned) stay on, also after power off and on, until a bump has passed   | Normal, no mark                       |
| **Text**                   | P and F letters, 1.8 mm, told apart by color | Words, at least 3 mm high. Nothing that depends on red against green                                                       | Words or ticks, at least 3 mm high    |

The red screen already existed in 2.9 beta and is known to work. What happens after OK is pressed is new and the June round did not test it, so the retest must. P22’s question raises a further option, that the monitor refuses to run after a failed bump. We do not ask for this now, as it is a product policy choice, but Product may want to consider it.

##### 5.2 A fresh-air zero that never started can look finished

**Severity 1, Serious. T7, critical, target met.** Recommendation R3.

**What happened.** P22 tapped OK three times, the screen returned to the menu, and P22 said it was “zeroed”. It was not. Two others (P01, P17) tapped first and then worked out that they had to hold.

**Why.** The label says ZERO, not how to do it. A short press gives no response. The screen then goes back to the menu without saying that nothing happened. “Nothing said it didn’t work.”

**Evidence.** 22/23, 95.7% (77.3 to 100). One failure, rated serious because the user did not know: a monitor with a shifted zero can read low. Because the target was met, the plan does not hold the release for this.

**What to change (R3).** Label: HOLD OK 3 S TO ZERO. On a short press, show KEEP HOLDING. If the screen times out, show NOT ZEROED until OK is pressed. At the end of a zero, show ZERO DONE.

| (picture: Fresh-air zero screen with the label ZERO above the OK button) | (picture: Peak screen listing four peak values with the label CLR above the OK button) |
|------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **Fresh-air zero (T7).** Hold OK for 3 s to start. Returns to the menu after 10 s. | **Peaks (T8, section 5.6).** Hold OK for 3 s to clear.                                           |

Figure 2. Two screens where OK must be held. Neither says so, and a short press does nothing

##### 5.3 The low-battery alert still sounds like gas

**Severity 2, Major. T6, critical, target met with nothing to spare.** Recommendation R4.

**What happened.** P08 and P13 took the alert for gas and left. P24 turned to go, read the screen and stopped. P13 would do the same again: “When it goes off I go. I’ll read it outside.”

| (picture: Home screen with the H2S reading of 11 ppm on a red background) | (picture: Low-battery screen in amber text with about 30 minutes left) |
|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| **Low gas alarm (T4).** 2 beeps a second, vibration.                                | **Low battery (T6).** 2 beeps a second, vibration.                               |

Figure 3. Different screens, same sound

**Why.** The buzzer and vibration are the same as for the low gas alarm, and people act on those before they look. “Same buzz, same shake. I don’t stop to read when it’s shaking.” June finding 3 asked for a new screen and for the sound to be looked at if time allowed. Only the screen was done.

**Evidence.** 21/23, 91.3% (72.0 to 98.8). Leaving is the safe mistake on the day. The harm comes later: a battery alert taken for gas, shift after shift, teaches people to discount the alarm.

**What to change (R4).** Leave the screen alone. Give low battery a slower pattern that cannot be taken for gas, for example one short beep and one short pulse every 10 s. Do not change the gas alarm, which worked. Try two or three patterns informally before settling on one.

##### 5.4 The bump test is easy to set up wrongly

**Severity 2, Major. T2, critical, target met with nothing to spare.** Recommendations R5 and R6.

**What happened.** There were two separate problems. Three people fitted the cap backwards. P05 and P10 found this alone; P21 refitted it the same way round and needed help after about two and a half minutes. Two people opened the gas before the screen said APPLY GAS. P17 recovered when the test restarted; P15 timed out twice and gave up.

**Why.** The cap fits both ways, only one works, and the arrow is black on black. “You’d never see that in a vault.” For the gas, the monitor does not appear to count gas that is already flowing when the prompt comes up (Firmware to confirm), and the timeout does not explain itself. P15: “I had gas on it the whole time.”

**Evidence.** 22/24, 91.7% (73.0 to 98.8). All of these people saw that something was wrong, so this costs time and not safety.

**What to change.** R5: either accept gas that is already flowing, or say before the prompt WAIT, GAS OFF and at the timeout CLOSE GAS, THEN TRY AGAIN. R6: make the arrow a contrasting color now, and key the cap so that it fits one way only when the tool is next changed.

##### 5.5 Silencing the alarm hides which gas it was

**Severity 2, Major. T4, critical, target met.** Recommendation R7.

**What happened.** P20 pressed OK the moment the buzzer started, then looked, and read “CO, eleven”. It was H2S. P20 did leave the space. “I shut the noise off first, then look. Everybody does.”

**Why.** OK stops the red flashing as well as the sound, so nothing marks the gas in alarm.

**Evidence.** 23/24, 95.8% (78.1 to 100). P20 did the same in T5 and read the gas correctly.

**What to change (R7).** OK should silence the sound only. Keep the alarming gas on a steady red background, with its name, until the reading is back below the set point.

##### 5.6 People cannot work out how to clear the peaks

**Severity 3, Moderate. T8, not critical, target missed.** Recommendation R8.

**What happened.** Everyone found the peak screen, but six of 23 did not clear it. P03 and P10 gave up after short presses. P13 held MODE and shut the monitor down. P25 read CLR as “clear air”. P05 and P17 had to be told to hold. Four more (P02, P07, P20, P23) got there after an error.

**Why.** The same as 5.2: OK must be held for 3 s, the label does not say so (Figure 2), and a tap gives no response. “It says clear. I’m clearing. It isn’t clearing.” It was not the gloves. People could hold the button; they did not know to.

**Evidence.** 17/23, 73.9% (53.2 to 87.7). Lowest ease rating, 4.3.

**What to change (R8).** Label: HOLD OK 3 S TO CLEAR. On a short press, show KEEP HOLDING. Confirm with PEAKS CLEARED. Use the same pattern as R3.

##### 5.7 The bump date is taken for the calibration date

**Severity 3, Moderate. T9, not critical, target met.** Recommendation R9.

**What happened.** P08 and P16 gave the last bump date as the calibration date. P15 did too, then corrected it. P18 never found the second page. “Nothing told me there was another page.”

**Why.** The first Info page shows LAST BUMP and no calibration date. The only sign of a second page is two small dots.

**Evidence.** 20/23, 87.0% (67.0 to 96.3).

**What to change (R9).** Put LAST BUMP and LAST CALIBRATION one above the other on page 1. Move SERIAL and FW to page 2 and label the MODE button NEXT PAGE.

##### 5.8 People let go before the monitor has shut down

**Severity 3, Moderate. T10, not critical, target met.** Recommendation R10.

**What happened.** Five of 23 let go of MODE during the countdown. P04, P09, P20 and P24 tried again. P12 let go twice and put the monitor down still running.

**Why.** The screen says TURNING OFF, which reads as if it is already happening.

**Evidence.** 22/23, 95.7% (77.3 to 100).

**What to change (R10).** Add KEEP HOLDING above the number. If MODE is released early, show STILL ON for 3 s.

##### 5.9 What worked and should not change

- **High gas alarm.** 24 of 24 left at once and named the gas, with a median response of 4.1 s.

- **Gas readings.** Several people praised their size without being asked.

- **Buttons with gloves.** No one complained about pressing or holding them.

- **Passed bump tests.** Median time is down from 96 s in June to 74.5 s.

#### 6. Recommendations

R1 and R2 are what the plan requires before release. R3 to R6 are not, but we advise doing them in the same build: they look small to us, and a retest is needed in any case. If one of them would delay R1, leave it out. R7 to R10 can wait for the first release after 3.0. R11 is not a plan requirement, but we advise it before the freeze.

| **No.** | **Recommendation**                                                                                                                                                                                          | **Finding** | **Before release?**                            | **Owner (proposed)** |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|------------------------------------------------|----------------------|
| R1      | Give a failed bump test its own red screen that stays until OK is pressed, and keep the failure visible until a bump has passed (Table 7)                                                                   | 5.1         | **Yes**, plan section 12                       | Abebe Choi           |
| R2      | Retest with at least 12 new participants (section 6.1)                                                                                                                                                      | 5.1         | **Yes**, plan section 12                       | Doris Flores         |
| R3      | Fresh-air zero: say to hold OK, and say when the zero has not been done                                                                                                                                     | 5.2         | Advised, same build                            | Abebe Choi           |
| R4      | Low battery: a sound and vibration pattern unlike the gas alarm                                                                                                                                             | 5.3         | Advised, same build                            | Abebe Choi           |
| R5      | Bump test: accept gas opened early, or tell the user what to do                                                                                                                                             | 5.4         | Advised, same build                            | Abebe Choi           |
| R6      | Bump cap: contrasting arrow now; a cap that fits one way only at the next tool change                                                                                                                       | 5.4         | Arrow advised, before the retest. Keyed cap no | Minh Rice            |
| R7      | Keep the alarming gas marked in red after the sound is silenced                                                                                                                                             | 5.5         | No. First release after 3.0                    | Abebe Choi           |
| R8      | Peaks: say to hold OK, and confirm when cleared                                                                                                                                                             | 5.6         | No. Backlog, first release after 3.0           | Abebe Choi           |
| R9      | Show the calibration date beside the bump date on Info page 1                                                                                                                                               | 5.7         | No. Backlog, first release after 3.0           | Abebe Choi           |
| R10     | Shutdown: add KEEP HOLDING                                                                                                                                                                                  | 5.8         | No. Backlog, first release after 3.0           | Abebe Choi           |
| R11     | Find out why EV-034 restarted by itself, and report to the Board. This is a reliability question and not a usability finding, but a safety monitor that can go blank should not be frozen without an answer | 7           | **Yes**, our advice                            | Abebe Choi           |

##### 6.1 The retest

- **Who.** At least six gas utility and six confined-space participants, none of whom took part before. Please include people who normally use a dock and, if we can find them, people with red-green color deficiency.

- **Tasks.** T3, and T2 because it shares the result screen. Add T7 if R3 is done and T6 if R4 is done. Add T1 if the failed-bump message changes what appears at power-on.

- **To pass.** At least 90% unassisted success on each critical task retested. With 12 participants that means no more than one miss per task.

- **A risk to plan for.** T2 met its target with nothing to spare in this test. If nothing about it improves, a 12-person retest has roughly a one in four chance of missing 90% on T2 by luck alone. This is the main reason to do R5 and the R6 arrow now.

##### 6.2 Timing

Table 8. Earliest dates if recruiting starts after the Board meets

| **Step**                         | **Earliest**  | **Basis**                                                      |
|----------------------------------|---------------|----------------------------------------------------------------|
| Board decides; recruiting starts | Nov 19 to 20  | Board date                                                     |
| Planned freeze                   | Dec 4         | Recruiting is half done                                        |
| Recruiting complete              | Dec 18        | Four weeks, as in June and October                             |
| Retest sessions                  | Dec 21 to 24  | 12 sessions, up to three a day. Holiday week, so some may slip |
| Results to the Board             | Early January | This round took about two weeks from last session to report    |

These dates assume the new build is ready and checked by December 18, which Firmware needs to confirm. Starting to recruit now, ahead of the Board, would bring sessions forward by about a week, to December 14 to 17. It would still not save December 4.

#### 7. Deviations and limitations

Table 9. Departures from the plan

| **What happened**                                                                                                                                               | **Effect on the results**                                                                                                                                        |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P11 did not show on October 22. P25, from the same user group, took the place on October 30.                                                                    | None. 12 in each group, 24 in all.                                                                                                                               |
| P02: plant noise was not running for T1 and T2.                                                                                                                 | None on any criterion. Without P02, T2 is 21/23 (91.3%) with a median of 74 s, and T1 is 23/23.                                                                  |
| P09: unit EV-034 went blank and restarted before the T6 alert was sent. It could not be repeated. The unit was withdrawn and sent to Firmware.                  | T6 scored NA for P09, so T6 is out of 23. This matters: with one more failure T6 would have been 21/24 (87.5%) and missed the target. Cause not yet known (R11). |
| The spare, EV-036, replaced EV-034 from P09’s T7 onward and was used in seven full sessions. Its check was logged on October 26, after first use on October 21. | None seen. P09 completed T7 to T10 on it.                                                                                                                        |
| P14: building alarm after T6; the participant could not stay.                                                                                                   | T7 to T10 scored NA, so each is out of 23. No SUS score. If P14 had failed T7, T7 would still have met its target (22/24).                                       |
| P13 left SUS item 6 blank.                                                                                                                                      | Scored 3, as the plan says.                                                                                                                                      |
| P10, T2: changed from S to SD in the video check.                                                                                                               | None. Both count as success.                                                                                                                                     |
| The regulator was changed on October 28 because of a slow leak at the knob.                                                                                     | None seen. The T2 errors on the days before it have other causes.                                                                                                |

**What this test cannot show**

- **How often this will happen in the field.** With 24 participants, 79% on T3 could be anything from 59% to 91%. The targets are judged on the observed result, as the plan says; meeting 90% here does not prove 90% of all users.

- **Behavior over time.** Everyone met the failed bump straight after the T2 bump test, in a session where they were paying attention. People who have seen months of passes may look less carefully.

- **Other failures.** Only a failed H2S sensor was tested, not another sensor or several at once.

- **Real alarms.** T4 and T5 were triggered by software in a lab and not by gas.

- **The final build.** We tested 3.0.0-rc2. Later changes are not covered.

- **Proof against June.** June had eight participants and other firmware. The case against the new screen rests on what people did and said, with the June count in support.

#### 8. Conclusion

Firmware 3.0 does not meet the acceptance criteria. One critical task, recognizing a failed bump test, reached 79% against a target of 90%, and the failure is the serious kind: the user does not know the monitor cannot protect them. Human Factors does not recommend the release as it stands. We expect to recommend it once R1 is in place, the retest has met the same target, and the restart of EV-034 has been explained.

The rest of the design is sound. The gas alarms work, the bump test is quicker than in June, and the other six critical tasks met their targets.

#### Appendix A. Participants

[TABLE]

All participants used EV-040 for T3. P09 changed to EV-036 from T7. Nineteen men and five women took part; three are left-handed. Fifteen used the lab’s gloves and nine their own.

#### Appendix B. Outcome by participant and task

S success, SD success with difficulty, A assisted, F failed, NA no valid attempt. T1 to T7 are critical.

| **ID**   | **Group**      | **T1** | **T2** | **T3** | **T4** | **T5** | **T6** | **T7** | **T8** | **T9** | **T10** | **SUS** |
|----------|----------------|--------|--------|--------|--------|--------|--------|--------|--------|--------|---------|---------|
| P01      | Gas utility    | S      | S      | S      | S      | S      | S      | SD     | S      | S      | S       | 80.0    |
| P02      | Gas utility    | S      | S      | SD     | S      | S      | S      | S      | SD     | S      | S       | 85.0    |
| P03      | Confined space | S      | S      | S      | S      | S      | S      | S      | F      | S      | S       | 92.5    |
| P04      | Gas utility    | S      | S      | F      | S      | S      | S      | S      | S      | S      | SD      | 75.0    |
| P05      | Gas utility    | S      | SD     | S      | S      | S      | S      | S      | A      | S      | S       | 77.5    |
| P06      | Confined space | S      | S      | S      | SD     | S      | S      | S      | S      | SD     | S       | 95.0    |
| P07      | Confined space | SD     | S      | S      | S      | S      | S      | S      | SD     | S      | S       | 87.5    |
| P08      | Confined space | S      | S      | F      | S      | S      | F      | S      | S      | F      | S       | 57.5    |
| P09      | Gas utility    | S      | S      | S      | S      | S      | NA     | S      | S      | S      | SD      | 75.0    |
| P10      | Confined space | S      | SD     | S      | S      | S      | S      | S      | F      | S      | S       | 80.0    |
| P12      | Confined space | S      | S      | F      | S      | S      | S      | S      | S      | S      | F       | 80.0    |
| P13      | Gas utility    | S      | S      | S      | S      | S      | F      | S      | F      | S      | S       | 65.0    |
| P14      | Gas utility    | S      | S      | S      | S      | S      | S      | NA     | NA     | NA     | NA      | –       |
| P15      | Gas utility    | S      | F      | S      | S      | S      | S      | S      | S      | SD     | S       | 45.0    |
| P16      | Confined space | S      | S      | F      | S      | S      | S      | S      | S      | F      | S       | 80.0    |
| P17      | Gas utility    | S      | SD     | S      | S      | S      | S      | SD     | A      | S      | S       | 70.0    |
| P18      | Gas utility    | S      | S      | S      | S      | S      | S      | S      | S      | F      | S       | 80.0    |

… (the rest is in the original file)
