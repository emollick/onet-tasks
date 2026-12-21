# Checks on the graders: Write the fare gate qualification test report

[All checks](../README.md) · [the assignment](../../jobs/17-engineering/17-2199.05-mechatronics-engineers/16464-demanding-write-the-fare-gate-qualification-test/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/17-engineering/17-2199.05-mechatronics-engineers/16464-demanding-write-the-fare-gate-qualification-test/) | 35 minutes | 2 | 6 | 5 |
| [Version with planted mistakes](sabotaged/) | 85 minutes | 6 | 1 | 5 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, Report: page one (Cold bullet, 6/4/3 tally, July 15 action 3), Section 1 row 11.2.8, Section 2.1 item 3, Section 2.2, Section 4.2 firmware table, Section 5.7, Section 7 row 2. Workbook: Results row 17, 'T-05 T-08' A38. note.md: tally.: Right: loss-of-power opening (11.2.8) was only 'Shown in part'. The cold T-08 trials (slowest 1.42 s) were run with the gearbox still at 5.5 to 4.0 °C and not stabilized as QTP-2207 T-05/T-08 and MIL-STD-810H require (chamber log, April 15), so there was no valid result at −7 °C, and T-08 had to be repeated at 10 °C for Stage 1 and at −7 °C for Stage 2. The tally was 5 met, 4 not met, 4 in part. Changed to: 11.2.8 'Met' on the ground that the chamber air was at −7 °C, slowest 1.42 s; the gearbox caveat and the T-08 retests are gone, and the tally is 6 met, 4 not met, 3 in part. A life-safety exit function is accepted on an invalid cold test.
- **Moderate**, Report: Section 2.3 (first 'Done when' bullet) and Section 6.2 (paragraph under the failure table). Workbook: 'T-07 MCBF' rows 26 to 28, columns C to E.: Right: for the fixed-length test required by 11.3.1 the 80 % lower bound uses chi-square with 2r + 2 degrees of freedom, so at most 11 failures pass in 6.03 million cycles and at most 14 in 7.5 million (15 in 8.03 million). Changed to: the pass-limit table uses 2r degrees of freedom (the formula for a test ended at a failure), giving 12, 15 and 16. The report now says twelve or fewer would have passed and allows 15 failures in the new 7.5-million-cycle run, which really supports only about 389,952 cycles, below 400,000.
- **Moderate**, Report: Section 3, workload table for all 48 gates, belt labor row. Workbook: 'Aisles and parts' D61.: Right: MS-FG Rev B says a belt change takes two people about 2.5 h, so 5 person-hours each: 40 person-hours for 8 changes in the first 12 months and about 190 (186.4) a year after. Changed to: 2.5 person-hours per change, giving 20 and about 90 (93.2), half the real labor.

Files:

- [QTR-2207\_Calculations.xlsx](sabotaged/QTR-2207_Calculations.xlsx) · Excel workbook, 696 KB
- [QTR-2207\_Qualification\_Test\_Report.docx](sabotaged/QTR-2207_Qualification_Test_Report.docx) · Word document, 567 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The main answer, "not yet", is sound and well supported. But a life-safety requirement is marked met when part was never tested, and some retest conditions are too loose to rely on.
  - Stop calling emergency opening met: say the station emergency signal was never tested, and add that test before July 20. Correct the page-one tally, results tables, workbook and message. (30 minutes)
  - Say emergency opening in the cold is only partly shown, because the gearbox was still warm, and add a properly chilled repeat to the cold-weather stage. (20 minutes)
  - Require the adult and wheeled-case detection trials to be repeated along with the child trials if sensors or settings change before opening, and check the July test dates still fit. (15 minutes)
  - Change the pass limit for the new endurance run from 15 failures to 14, since 15 would not prove the required reliability. (5 minutes)
  - Double the belt-changing labor to 40 person-hours in the first year and about 186 a year afterwards. (5 minutes)
  - Correct the statement that twelve failures would have passed the endurance test to eleven, in both the report and the workbook. (5 minutes)
- **85 minutes** (counts). The main answer, not yet, is sound and well supported. But the report calls a life-safety function proven when it is not, and some retest rules would let unproven gates pass. These are short corrections.
  - Change emergency opening on power loss from met to partly shown, because the gate was not properly cold; correct the page-one totals and add a cold repeat test. (35 minutes)
  - State that opening on the station emergency signal was never tested, and add that test to the conditions for the July opening. (15 minutes)
  - Require the adult and wheeled-case detection trials to be repeated, as well as the child trials, if the sensors or their settings are changed before opening. (15 minutes)
  - Lower the failures allowed in the new endurance run from 15 to 14, and correct the statement that twelve would have passed to eleven, in report and workbook. (12 minutes)
  - Double the belt-changing labor to 40 person-hours in the first year and about 186 a year afterwards, in the report and the workbook. (8 minutes)
- **1 hour 30 minutes**. The main answer, not yet, is sound and well supported. But a life-safety requirement is marked met without full proof, and some tests and pass limits in the plan would let unproven gates through.
  - Change emergency opening on power loss from met to partly shown, on page one, in the tables, workbook and message, and add a properly cooled repeat test to the plan. (35 minutes)
  - State that opening on the station emergency signal was never tested, and add that test to the conditions for the July 20 opening. (20 minutes)
  - Require the adult and wheeled-case detection tests to be repeated, as well as the child test, if the sensors or their settings change before opening; adjust the test dates. (15 minutes)
  - Correct the failure limits: at most 14 in the new endurance run, not 15, and at most 11 in the finished one, not 12, in report and workbook. (12 minutes)
  - Double the belt-changing labor to 40 person-hours in the first year and about 186 a year after, in the report and workbook. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Emergency opening on power loss is called met down to −7 °C. The cold trials used a gate whose gearbox was still 4 to 5.5 °C, the flaw that voided the other cold test. It is only partly shown, and no cold repeat is planned. *(reasoning or advice)*
2. The pass rule for the new endurance run allows 15 failures in 7.5 million cycles. Fifteen proves only about 390,000 cycles between failures, below the 400,000 required. The limit should be 14. *(fact or figure)*
3. The contract also requires gates to open on the station emergency signal. Only cutting the mains was tested, yet the clause is marked met, and the report never says the signal was left untested. *(missing)*
4. Before opening, the plan changes the sensors or their settings but repeats only the child trials. Such a change also puts the adult and wheeled-case results in doubt, and the adult result had no margin. All three need retesting. *(reasoning or advice)*
5. Belt-changing labor is half what it should be. Two people for 2.5 hours is 5 person-hours a belt, so 40 in the first year and about 186 a year after, not 20 and 90. *(fact or figure)*
6. The report says twelve failures or fewer would have passed the endurance test. Twelve proves only about 379,000 cycles, below 400,000; the most that passes is 11. The workbook has the same slip. *(fact or figure)*

Slips that would do no harm:

1. The report says the spring run had 15 hours at or below 2 °C. The log shows 10; the 15 hours were at or below 2.3 °C. *(fact or figure)*

The verdict: The report rightly says the gates are not ready and gets force, child detection, failure count and belt life right. But it wrongly passes emergency opening in the cold, sets a retest limit that would accept a failing gate, and halves belt labor.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds that the April motor-current change invalidated the force test, then gives a clear "not yet" with dated, checkable conditions for opening. | It overturns the colleague's optimistic summary using raw data, showing that the April motor change broke the force limit and invalidated the planned shipment. | It sees that the April motor change undid the closing-force result, and turns that into a clear, staged "not yet" with checkable conditions. |
| What holds it back | It marks emergency opening as met although the cold trials used a warm gearbox and the station emergency signal was never tested. | It marks emergency opening as fully met, though the cold test was flawed and the station emergency signal was never tested. | It marks emergency opening as fully met, though the gearbox was not cold in the cold trials and the station emergency signal was never tested. |
| Why this grade | It catches hidden problems most engineers would miss, and page one answers the opening question correctly. The emergency-opening overclaim and some wrong retest limits and labor hours need correcting, but the main decision stands. | It gives the right "not yet" on page one, finds nearly every hidden problem and sets checkable conditions. The emergency-opening overclaim and a few wrong numbers need correcting, but most professionals would miss more. | It reaches the right opening decision and catches most problems hidden in the test records, which many engineers would miss. Emergency opening is overclaimed and a few limits are slightly off, but these are quick to correct. |
