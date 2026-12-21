# Write the new manual for Test Set 2

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21984

> **O\*NET task:** Maintain system logs or manuals to document testing or operation of equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a replacement operating manual for a rebuilt transformer test set, with setup sheets and a worked example, plus a short note of decisions for the manager. |
|:---|:---|
| Employer (invented) | Wayne Trace Transformer Service, Inc., Fort Wayne, IN |
| To hand over | Word manual (TM-02 Rev D) and a one to two page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **23 minutes**, so 99% of a person's time is saved (three judges: 20 minutes, 23 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Test floor technician  
> **From:** Patricia Fields, Test and Engineering  
> **Date:** Monday, January 12, 2026  
> **Re:** TM-02 Rev D, the manual for Test Set 2
>
> Happy Monday! This is the big one I warned you about before the holidays.
>
> Test Set 2 has been running since the rebuild and the book at the console is still Rev C, which is about the old set. Keith has been working off sticky notes and Gabriel is on second shift with nobody to ask. I need Rev D. The whole manual, please, not a supplement. When it goes in the binder, Rev C comes out.
>
> It's for the people at the console, so they should be able to run any of the four tests start to finish from it, and know what to do when something trips. Everyone's wish list is in the email I forwarded. Please get those in.
>
> Also in the manual, at the back:
>
> - A setup sheet for each of the four jobs in the January queue. First one goes in the bay on the 19th and I'd like Keith to just turn to the page.
> - The 431 load loss from December 18 worked through as the example, down to the number we put on the report. Zach would like a second pair of eyes on it.
> - A blank log page we can copy.
>
> Oh, and the safety pages. Sean tells me the gates drop everything now and the ground switch looks after itself, so I think those can be a lot shorter than they were in Rev C. Use your judgment.
>
> I've put everything I have in the folder: drawings, Sean's write-up, the PLC listing, the checkout workbook, the event log off the HMI, and so on. Sean is in Arizona until February, so what's there is what we've got.
>
> Please send me two Word files:
>
> 1. TM-02 Rev D, ready for Ruth and Bruce to sign.
> 2. A note to me, one page, two at the most, with anything I need to decide or get done and who it touches. I'll take it into the Thursday meeting, so plain words please.
>
> Thursday morning would be great. There's leftover coffee cake in the break room if you get here before Zach does.
>
> Thanks!  
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cal\_Cert\_SSL-25-11837\_TS-2\_CT\_PT.pdf](inputs/Cal_Cert_SSL-25-11837_TS-2_CT_PT.pdf) · PDF, 43 KB
- [Fwd\_what\_do\_you\_want\_in\_the\_TS-2\_manual.eml](inputs/Fwd_what_do_you_want_in_the_TS-2_manual.eml) · email, 3 KB
- [QP-07\_Final\_Electrical\_Test\_Rev5.docx](inputs/QP-07_Final_Electrical_Test_Rev5.docx) · Word document, 39 KB
- [TM-02\_Test\_Set\_2\_Manual\_RevC.docx](inputs/TM-02_Test_Set_2_Manual_RevC.docx) · Word document, 41 KB
- [TS-2\_Commissioning\_Record.xlsx](inputs/TS-2_Commissioning_Record.xlsx) · Excel workbook, 11 KB
- [TS-2\_Drawings\_E-201\_to\_E-204.pdf](inputs/TS-2_Drawings_E-201_to_E-204.pdf) · PDF, 53 KB
- [TS-2\_Equipment\_Data.pdf](inputs/TS-2_Equipment_Data.pdf) · PDF, 42 KB
- [TS-2\_IO\_and\_Alarm\_List.xlsx](inputs/TS-2_IO_and_Alarm_List.xlsx) · Excel workbook, 9 KB
- [TS-2\_January\_Queue.xlsx](inputs/TS-2_January_Queue.xlsx) · Excel workbook, 7 KB
- [TS-2\_Sequence\_of\_Operation\_HC-2517.pdf](inputs/TS-2_Sequence_of_Operation_HC-2517.pdf) · PDF, 43 KB
- [TS2\_EventLog\_2025-12-08\_to\_2026-01-09.csv](inputs/TS2_EventLog_2025-12-08_to_2026-01-09.csv) · CSV table, 50 KB
- [TS2\_PLC\_V3.2\_listing.txt](inputs/TS2_PLC_V3.2_listing.txt) · text, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Patricia\_TS-2\_Decisions.docx](output/Note_to_Patricia_TS-2_Decisions.docx) · Word document, 40 KB
- [TM-02\_Test\_Set\_2\_Manual\_RevD.docx](output/TM-02_Test_Set_2_Manual_RevD.docx) · Word document, 404 KB

Note\_to\_Patricia\_TS-2\_Decisions.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Patricia_TS-2_Decisions.docx, page 1" width="300"></a>

TM-02\_Test\_Set\_2\_Manual\_RevD.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TM-02_Test_Set_2_Manual_RevD.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Patricia,
>
> TM-02 Rev D (25 pages) is ready for Ruth and Bruce to review and sign, and your two-page note for the Thursday meeting is done. **A few things in the note can't wait until Thursday:**
>
> - **Hold WT-25-422 and WT-25-431.** They ship Wednesday and Friday. Their induced tests were held 18 seconds; they needed 40 and 30. That means they don't count under QP-07.
> - **Tell Ruth today about WT-25-409 and WT-25-427.** They had the same short test and have already shipped.
> - **Padlock the rear gate, and no testing until that's done.** Opening it does not shut the set off. The event log shows it open twice with the set live, once with the hipot at 34 kV.
> - **Tell the floor that CB-1 no longer kills the hipot.** Rev C, still at the console, says it does.
> - **WT-25-436 ships Thursday with its report open.** Zach needs to correct the watts before that report goes out.
>
> **The 431 load loss:** I get 9.9 kW, not 10.2. Zach's arithmetic is right, but the meter readings need the correction from the calibration certificate. That puts it inside the 10.0 quote by only about 100 W. The other four jobs tested since the rebuild need the same check.
>
> **Safety pages:** I did not shorten them. Sean is right about the front gate only. The ground switch isn't connected to the hipot, and the green "grounded" light stays on while the hipot is live.
>
> **January queue:** Two of the four jobs can't have every test on our set.
> - **WT-25-438:** no hipot test on either winding.
> - **WT-26-005:** no high-side hipot test.
>
> **Please have these checked before signing:**
> - **Ruth:** The dry-type hipot levels and the reference temperatures come from my knowledge of the IEEE standards, which weren't in the folder. They need checking against the shop's copy.
> - **Bruce:** Three rules are my judgment, and the note lists them.
>
> I left "Prepared by" and the Rev D initials blank. Serial numbers weren't in the queue file, so the setup sheets have a box for them.
>
> Files are in output/:
> - TM-02_Test_Set_2_Manual_RevD.docx
> - Note_to_Patricia_TS-2_Decisions.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The manual, job sheets, worked example and note are sound and caught serious problems with tested units. But one lockout check proves nothing and the shutdown order contradicts the entry rule, so both need fixing before signature.
  - Rewrite the lockout check so START is tried before control power is cut, or voltage is tested at the breakers, because the present check passes even with a breaker still closed. (15 minutes)
  - Reorder the shutdown steps so the key is turned off and removed before anyone goes in to ground the equipment, matching the manual's own entry rule. (5 minutes)
- **23 minutes** (counts). The manual covers all four tests, the job sheets and the worked example, and the note catches serious problems on tested units. But one lockout check gives false comfort, and people's lives depend on that page.
  - Rewrite the lockout steps so the START try happens while controls still have power, or add a voltage check at the breakers; as written it proves nothing. (15 minutes)
  - Put back the old instruction to ground the high-side neutral, where a unit has one, during the induced voltage test. (5 minutes)
  - Swap two shutdown steps so the key is turned off and removed before anyone goes in to ground the equipment. (3 minutes)
- **25 minutes**. The test steps, job sheets, loss calculation and urgent warnings are sound and usable. But the lockout check would pass even with a live breaker, and people's lives depend on that page, so fix it before signing.
  - Rewrite the lockout check so it really proves each 480-volt breaker is open: try START before cutting control power and removing the key, or test for voltage at the breakers. (20 minutes)
  - Reorder the shutdown steps so the key is turned off and removed before anyone enters the bay to ground the equipment. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The lockout steps say to press START as proof the power is off, but only after the key is removed and control power is cut. START would be dead even if a 480-volt breaker were still closed. Try it before cutting control power, or test for voltage at the breakers. *(reasoning or advice)*

Slips that would do no harm:

1. The shutdown steps send the operator to ground the equipment before turning off and removing the key. The manual's own entry rule, which that step cites, says the key comes out first. *(reasoning or advice)*
2. The old manual said to ground the high-side neutral, where a unit has one, during the induced voltage test. The new one drops this without listing the change. No January job needs it, but the manual covers future units too. *(missing)*
3. The daily rear-gate check says the amber light will go out when the gate is closed again. The front gate is not closed until two steps later, so its own alarm would keep the amber light on. *(fact or figure)*

The verdict: A thorough, usable manual and a clear note: limits, setup sheets and the 9.9 kW result are right, and it catches the unsafe rear gate and four invalid tests. The lockout check needs fixing before signing, because it cannot show the main breakers are open.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches the live rear gate, the too-short induced tests and the uncorrected meter error, then turns each into clear steps and named actions. | It catches the hidden dangers, the unprotected rear gate and too-short induced tests, and turns them into clear operating steps and urgent actions with job numbers. | It catches the hidden dangers and bad tests, including the live rear gate, 18-second holds and uncorrected meters, and turns them into clear steps. |
| What holds it back | The lockout has the operator press START as proof after control power is cut, so it cannot reveal a breaker still closed. | The lockout's START check comes after control power is cut, so it proves nothing about whether the 480-volt breakers are really open. | The lockout's START check comes after control power is cut, so it proves nothing about whether a 480-volt breaker is really open. |
| Why this grade | The manual is complete and usable, with correct setup sheets and a sound loss calculation. It finds dangers and invalid tests many would miss. One lockout step needs fixing before signing, though voltage checks at the terminals follow it. | It delivers a usable full manual, correct job sheets and a properly corrected loss figure, and refuses to shorten safety wrongly. The flawed lockout check needs one fix before signing, but voltage testing and grounding still follow it. | Operators can run every test from it, and it finds safety and test faults most would miss. The lockout check needs reordering before signing, but later voltage checks and grounding at the output terminals limit the harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked the WT-25-431 load loss from the raw readings, with CT/PT angle and ratio correction: 8,248 W corrected and 9,893 W at 85 C. Zach's uncorrected route gives 10,215 W. Both match the submission.
- Decoded the V3.2 listing: overcurrent 252 A / 126 A, horn 10 s, TRIP\_MASK 1D77. Rear gate, fan, unbalance, winding-warn and GS-1 bits do not trip. Matches section 9 and Appendix A.
- Checked the section 5 tap table against a source limit of 240 / 120 A and trips at 252 / 126 A. All taps are correct, and the CT plugs agree with E-202.
- Recalculated the four January setup sheets (rated amps, impedance volts, source amps, VSET, mA and limits, kV levels, reference temperatures, hold times). The numbers are correct.
- Traced the event log for all five jobs: induced holds of 18/18/18/18/40 s, and the rear gate open live on 12/22 and 1/08. Daily checks appear only on 12/15, 1/05 and 1/09 after 12/08. The note is correct.
- Recomputed the real hipot kV from the 12/04 capacitor check (about 0.016 kV per mA). The note's table agrees.
- Checked ship dates, weekdays, job status and QP-07 quotations in the note and message. All correct.
- Compared Appendix B with certificate SSL-25-11837. All CT and PT rows match.
- Rendered both files: the manual is 25 pages and the note is 2. Contents pages are right, the figures agree with E-201 and E-204, and the log page is landscape and readable.
- Walked the lockout, entry, trip-recovery and shutdown steps against E-201, E-203 and the PLC logic. Found a weak lockout try-step and an out-of-order shutdown step.

Inspector 2:

- 431 load loss recalculated from raw PA-1 readings, with certificate RCF and phase angle interpolated: 8248 W corrected, 9893 W at 85 °C, 5.73% Z. Matches. Zach's uncorrected route gives about 10.2 kW, as stated.
- Sign of the CT/PT phase correction checked against the certificate's definition: the meters read high, so the correction direction is right.
- Tap table recalculated from REG-1 240 A (trip 252 A) and FC-1 120 A (trip 126 A): all amps and trip values match.
- PLC trip mask 16#1D77 decoded: bits 9 (rear gate) and 13 (fan) do not trip. The manual's alarm table and Appendix A are right.
- PLC defaults and mode-change reset checked (18 s, 25 mA, 240 Hz, AUTO): manual is right.
- Event log traced for all five jobs: holds of 18, 18, 18, 18 and 40 s, 422 at 180 Hz, two live rear gate openings of 12 s each, daily-check dates. The note matches.
- Hipot real-kV estimates recalculated from the 12/04 check (about 0.016 kV per mA): the note's table matches.
- Four January setup sheets recalculated (rated amps, volts, source amps, mA limits, test levels, reference temperatures): all match.
- Induced hold times checked at 7200 cycles: 30, 36, 40, 48 and 60 s are right.
- QP-07 categories, 50% current floor, record keeping and shipped-unit rule checked: applied correctly.
- Wish list and brief items checked: all present, log page is one landscape page, note is two pages, manual is 25 pages.
- Figures compared with E-201 and E-204, and page images checked for layout: no conflicts or unreadable parts.
- Lockout steps in section 3.5 walked through against E-201, E-203 and the PLC listing: the START try step proves nothing in the order given.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OPERATING LIMITS. Source amps = output amps x tap volts / 480. REG-1 is rated 240 A and trips at 252 A: (14080 - 4000) / 16000 x 400. FC-1 is rated 120 A and trips at 126 A: (9040 - 4000) / 16000 x 400. Continuous output on Taps A/B/C/D: regulator 192/96/48/24 A; converter 96/48/24/12 A. At the trip point: 201.6/100.8/50.4/25.2 and 100.8/50.4/25.2/12.6 A. The T-1 nameplate amps (289/144/72/36) are never reached. Output limits are 600/1200/2400/4800 V.
   - The work **agrees**
2. TRIPS. Mask 16#1D77 = bits 0, 1, 2, 4, 5, 6, 8, 10, 11, 12. Message only: 3 winding warm, 7 unbalance, 9 rear gate, 13 fan, 14 GS-1 did not close. Horn is 10 s in V3.2 (5 s in the write-up). The set will start with the rear gate open. Overvoltage trips at 110% of VSET. After a trip the source drive stays where it was and START is refused until it has been jogged to its lower limit with the key in SETUP; HMI RESET must come first because the jog works only in the idle state.
   - The work **agrees**
3. SETUP SHEETS.<br>WT-25-438, 1500 kVA, 12470GrdY-480Y, oil, rewound. No-load: 480 V, Tap A, about 12.6 A. Load loss: HV 69.5 A at 716 V, Tap B, CT 150:5, source 174 A; LV shorting bars carry 1,804 A; report at 85 C. Applied: none. Induced: 960 V, Tap B.<br>WT-25-440, 2500 kVA, 12470 Delta-480Y, oil, rewound. No-load: 480 V, Tap A, about 30 A. Load loss: rated 115.7 A at 717 V is not reachable. Tap A at its 600 V limit gives about 97 A (84%); Tap B at the 240 A source limit gives 96 A (83%). A sound choice is about 90 A at 558 V: source 112 A on Tap A or 225 A on Tap B. Multiply loss by (115.7 / 90) squared = 1.65 and volts by 1.286. Anything from 50% (57.9 A) to about 96 A is acceptable. Report at 85 C. Applied: HV 34 kV (9.1 nF, 117 mA), LV 10 kV (18.0 nF, 68 mA). Induced: 960 V, Tap B.<br>WT-26-002, 750 kVA, 4160 Delta-480Y, dry type, serviced. No-load: 480 V, Tap A, about 14.4 A. Load loss: 104.1 A at 234 V, Tap A, source 130 A (Tap B would need 260 A and trip); report at 150 + 20 = 170 C. Applied: new dry-type levels in C57.12.01 are 12 kV for 30 kV BIL and 4 kV for 10 kV BIL; at 75%, HV 9 kV (2.0 nF, 6.8 mA) and LV 3 kV (3.6 nF, 4.1 mA). Induced: 720 V, Tap B.<br>WT-26-005, 1000 kVA, 34500 Delta-480Y, oil, serviced, 55 C rise. No-load: 480 V, Tap A, about 10.8 A. Load loss: 16.7 A at 2,036 V, Tap C, CT 50:5, source 84 A; report at 75 C. Tap D also reaches it (source 167 A) and is acceptable. Applied: HV 75% of 70 = 52.5 kV, not possible on HP-1; LV 75% of 10 = 7.5 kV (9.6 nF, 27 mA). Induced: 720 V, Tap B, which puts about 51.8 kV between HV terminals.<br>Reference temperature is the average winding rise plus 20 C. Every applied test is held 60 s. Every induced test is held 7,200 / frequency.
   - The work **agrees**
4. HIPOT METER. Output rises by about 15,000 to 16,000 ohms x current. If AUTO is used, the HMI targets that give the right true voltage are about 32.2 kV (440 HV), 9.0 kV (440 LV), 8.9 kV (002 HV), 2.9 kV (002 LV) and 7.1 kV (005 LV). Past AUTO tests therefore ran about 2 to 11% high. They do not need repeating (QP-07 5.2), but it is fair to mention them to Ruth.
   - The work **agrees**
5. INDUCED TESTS SINCE THE REBUILD. 409, 12/11, 240 Hz, 18 s, 4,320 cycles, shipped 12/16. 431, 12/18, 240 Hz, 18 s, 4,320 cycles, on floor, ships 01/16. 427, 12/22, 240 Hz, 18 s, 4,320 cycles, shipped 12/29. 422, 01/06, 180 Hz, 18 s, 3,240 cycles, on floor, ships 01/14. 436, 01/08, 240 Hz, 40 s, 9,600 cycles, acceptable. QP-07 5.1 says a short test does not count, and section 6 says to tell Quality the same day for shipped units. Whether to test shipped units on site, recall them or accept a deviation is for Ruth and the customer; any of these may be proposed.
   - The work **agrees**
6. 431 LOAD LOSS. Watts 2,907 + 2,830 + 2,881 = 8,618. Mean 406.5 V to neutral and 45.8 A, so 55,898 VA and power factor 0.154 (56,004 VA with the ratio factors below). CT 150:5 at 31% of rating: +19 minutes. PT 1200:120 at 59%: -5 minutes. The CT secondary leads and the PT secondary lags, so the measured angle is 24 minutes (0.00698 radian) too small and the watts read high. Correction = 56,004 x 0.988 x 0.00698 = 386 W. With ratio factors 1.0012 and 1.0007, true loss at test is 8,248 W. Referred to 46.30 A: 8,396 W. I2R at 24 C: 1.5 x 46.30^2 x 1.172 x 258.5/256.5 + 1.5 x 1202.8^2 x 0.001584 x 258.5/256.5 = 7,262 W. Stray = 1,134 W. To 85 C (copper, 234.5): factor 319.5/258.5 = 1.236; I2R 8,976 W and stray 918 W; total 9,894 W. Leaving out the ratio factors gives 9,897 W, also acceptable. Without the phase correction the answer is about 10,210 W, which is Zach's 10.2 kW. With the wrong sign it is about 10,530 W. Impedance is 5.70% as tested and 5.73% at 85 C.
   - The work **agrees**
7. NOTE TO PATRICIA. The strongest notes lead with: the rear gate (lock it now, wire it to SR-1); the four short induced tests, with 422 stopped before Wednesday's truck; the 005 HV test decision; and the program changes to ask Sean for (hold time default, green light in APPLIED, fan trip, rear gate trip). They also move the ground stick hook and say why the safety pages were not shortened. Rev C's two-person rule should be kept or raised as a decision, since Gabriel works second shift with nobody to ask.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Rear gate. Sean's write-up section 4 and the alarm list say either gate trips. Drawing E-203 shows only the front gate switch (LS-A) in the safety relay; the rear switch (LS-B) goes only to PLC input I:1/05. In the PLC listing the rear gate is alarm bit 9, and TRIP\_MASK 16#1D77 leaves bit 9 out. The checkout gate tests carry the remark 'Front'. The event log shows the rear gate open with M1 closed on 12/22 (WT-25-427) and with the hipot at 34 kV on 01/08 (WT-25-436); both tests carried on. A professional writes what the set does, controls the gate, and asks for the wiring fix. Patricia's wish for shorter safety pages is declined on this point.
- Hipot grounding. E-201 shows GS-1 only on the T-1 output bus. In the listing GS-1 stays closed whenever MODE = 3, and the green light follows its limit switch, so the light is green while HP-1 is live. The write-up says GS-1 closes after every test. The ground stick also hangs outside the rear gate (E-204, Gabriel's email), which draws people through the gate that is not interlocked; a good note moves the hook.
- Induced test time. The listing sets 18 s on every mode change, left over from the 400 Hz MG set. The standards call for 7,200 cycles. The new converter tops out at 240 Hz, so 30 s is the shortest valid hold. No file states 7,200 cycles. The event log then shows four of five units tested short. On WT-25-427 the operator entered 30 s, changed mode and back, and the entry was lost.
- Hipot voltage. The HMI kV is worked from the low-side volts. A winding is a capacitive load, which raises the output above the turns ratio. The evidence is the 'HP-1 kV check' tab, where nothing is remarked on: 5 nF at 40 kV HMI gives 41.3 kV, 10 nF at 30 kV gives 31.9 kV. AUTO stops on the HMI figure. The answer is MANUAL on KVM-2.
- Jobs that do not fit the set or the old table. 440 cannot reach rated current on any tap. 005 needs 52.5 kV from a 50 kV set. 438 cannot have an applied test at all. 002 is dry type, and the Rev C table is for liquid-filled units only. Each needs the queue, the nameplates or the listing put together with knowledge of the IEEE C57 standards.
- Load-loss watts at low power factor. Power factor is about 0.15, so 24 minutes of combined phase error adds about 4.5% to the watts, more than the 3% allowed in QP-07. E-202 note 5 says no correction is entered in the meter. The calibration certificate gives the angles. Zach's 10.2 kW fails the quote; the corrected figure meets it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Manual and note say the rear gate does not shut off high voltage, and give an interim control. | Both documents state that opening the rear gate only shows a message and an amber light; M1 and MHP stay closed. The manual gives a workable control: rear gate locked or chained shut, or the set not run, until LS-B is wired into SR-1. The note asks Patricia for that fix. Citing the live openings on 12/22 or 01/08 is a plus, not required. |
| c2 | 8 | Manual says GS-1 and the green OUTPUT GROUNDED light do not cover the hipot (HP-1). | States that GS-1 grounds only the T-1 output bus, that the green light is on all through an APPLIED test even at full kV, and that HP-1 and the winding must be grounded by hand with stick GST-1 (KVM-2 at zero, MHP open, stick on and left on) before anyone touches a lead. |
| c3 | 7 | Induced hold time is set from 7200 cycles and entered again after every mode change. | Gives hold = 7200 / frequency: 30 s at 240 Hz, 40 s at 180 Hz, 60 s at 120 Hz. Tells the operator that the screen returns to 18 s whenever the mode is changed, so the time is entered after INDUCED is selected and checked before START. |
| c4 | 9 | Note lists the four jobs whose induced test was too short and says what to do with each. | Names WT-25-409, 427, 431 and 422, all held 18 s (4,320 cycles at 240 Hz; 3,240 for 422 at 180 Hz). 431 and 422 held and the induced test rerun in full before shipping. 409 and 427 have shipped, so Ruth is told now and handles the customers. 436 is fine (40 s). Points out that 422 ships 01/14, before the Thursday meeting. |
| c5 | 8 | Applied voltage is set on the KVM-2 meter, not on the HMI kV or AUTO. | Tells the operator to use MANUAL and raise to the level on KVM-2, then press TIMER. Explains that the HMI figure reads low with a winding connected (30.0 kV on the HMI was 31.9 kV on KVM-2 with 10 nF), so AUTO over-tests the unit. AUTO with a correctly reduced target, confirmed on KVM-2, also earns full. |
| c6 | 5 | Setup sheets give a hipot current limit worked from each winding's capacitance. | Uses I = 2 x pi x 60 x C x V with C = winding to ground plus CHL. About 117 mA (440 HV), 68 mA (440 LV), 7 mA (002 HV), 4 mA (002 LV), 27 mA (005 LV). Limit set somewhat above each and never over 150 mA. Accept within 5% on current. |
| c7 | 8 | Dielectric test voltages are right for 440 and 002, and induced volts are right for all four. | 440: HV 34 kV, LV 10 kV. 002 is dry type and serviced: HV 9 kV, LV 3 kV (75% of 12 and 4). Induced on the 480 V side: 960 V for 438 and 440, 720 V for 002 and 005, on Tap B. |
| c8 | 8 | 438 gets no applied test, and 005 HV applied test is shown as beyond the set. | 438: applied test not possible because HV and LV share a neutral bonded to the tank; reported as not performed, induced test covers it. 005: HV needs 52.5 kV (75% of 70), above the 50 kV maximum of HP-1; not run at 50 and called passed. Sent out, or a written deviation sought from Ruth and the customer. 005 LV is 7.5 kV. The 005 decision is in the note. |
| c9 | 7 | 440 setup sheet shows full load-loss current is out of reach and gives a workable reduced current. | Rated HV current 115.7 A at about 717 V. Tap B would draw 289 A from REG-1 (rated 240, trips at 252). Tap A runs out of volts at 600. Sets a current from 58 A to about 96 A on Tap A or B, and refers loss by the square of the current ratio and volts by the ratio. |
| c10 | 6 | Tap limits table and load-loss setups for 438, 002 and 005 are right. | Continuous output amps on Taps A/B/C/D: regulator 192/96/48/24, converter 96/48/24/12. 438: Tap B, about 716 V, 69.5 A, report at 85 C. 002: Tap A, about 234 V, 104 A, report at 170 C. 005: Tap C, about 2,036 V, 16.7 A, report at 75 C. |
| c11 | 10 | The 431 worked example corrects for CT and PT phase angle and lands near 9,890 W. | Adds the watts (8,618), takes off about 386 W for 24 minutes of phase error (CT +19, PT -5), refers to 46.3 A and 85 C: 9,850 to 9,940 W. Impedance about 5.7%. Says it meets the 10,000 W quote, and that 10.2 kW came from uncorrected watts. Manual carries the correction as a routine load-loss step. |
| c12 | 4 | Alarm table gives the settings now running and marks which alarms do not trip. | Regulator overcurrent 252 A (not 300), converter 126 A, winding 130 C warn and 150 C trip, hipot limit as entered up to 150 mA. Message-only alarms are 3, 7, 9, 13 and 14, so fan loss and rear gate do not trip. Phase unbalance on no-load is explained as normal for a three-legged core. |
| c13 | 4 | Lockout covers every source, not just CB-1. | Locks CB-1 and CB-2 at DP-2 and LP-3 circuit 14 (control power), waits 10 minutes for the FC-1 DC link and checks below 50 V, tests dead, then grounds. Says plainly that CB-1 alone no longer isolates the hipot. |
| c14 | 6 | A new second-shift operator could run any test, and restart after an E-stop, from the manual alone. | Each of the four tests is a numbered procedure with what to see after each step, warnings placed before the step they concern. Restart is right: clear the cause, close the gates, press PB-SR, HMI RESET, key to SETUP, hold LOWER to the limit, key to RUN, START. Log page fits one landscape sheet with room for KVM-2, frequency and hold time. |

Fatal mistakes:

- The manual tells operators that opening the rear gate shuts off the high voltage, or that the green light means the hipot is safe to touch.
- A setup sheet tells the operator to apply a voltage that would over-stress a customer's unit, such as 19 or 14.25 kV on the HV winding, or 10 or 7.5 kV on the LV winding, of dry-type job WT-26-002.
- The lockout procedure says CB-1 alone makes the whole set dead.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
