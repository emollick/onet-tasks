# Revise the reactor startup and shutdown procedure: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/51-production/51-8011.00-nuclear-power-reactor-operators/20681-demanding-revise-the-reactor-startup-and-shutdown/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/51-production/51-8011.00-nuclear-power-reactor-operators/20681-demanding-revise-the-reactor-startup-and-shutdown/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [OP-02\_Rev12\_Change\_Package.docx](output/OP-02_Rev12_Change_Package.docx) · Word document, 60 KB
- [OP-02\_Rev12\_Startup\_Operation\_Shutdown.docx](output/OP-02_Rev12_Startup_Operation_Shutdown.docx) · Word document, 59 KB

## The covering note the AI wrote with it

Denise,

OP-02 Rev. 12 and the change package are ready, but please read this before tomorrow's run.

**Don't start up until the fuel temperature scram is reset. If you're running now, shut down.**
- **The problem:** FT-1 is set at 480 °C. The January shuffle put the instrumented element in C-7, and TS 2.2 allows at most 440 °C in the C ring.
- **How long:** The log shows 480 °C at all 14 prestarts from January 27 to February 13. The highest fuel temperature logged was 356 °C.
- **Before you run again:**
  - Brandon resets and tests FT-1 (I suggest 420 °C) and confirms HV-2 is operable. The February 6 trip was never explained. He also checks that turning the key OFF removes rod magnet power, because that is the last resort for a stuck rod and the closeout doesn't say.
  - You issue the temporary change I drafted in section g) 4, after a second person checks its numbers.
  - The laminated card and console page HP-12 come down. Both show wrong limits.
  - Debra authorizes operation in writing.
- **NRC:** I read this as reportable under TS 6.7.2(1)(c). That means a phone call by the next working day (Wednesday, February 18, if you and Debra see this Tuesday) and a written report within 14 days. The records already show the problem, so don't hold the call for more checking.

**It can't go as a minor change.** It follows a license amendment and changes limits, so TS 6.4 and AP-01 require review at an ROC meeting. March 26 is too late: two temporary changes expire March 4, and Amendment 22 must be implemented by March 18. Debra would need to ask David in writing for two special meetings:
- **Monday, March 2, for OP-02.** Members need the package by Wednesday, February 25. Rev. 12 could then be in effect March 3, ahead of Hiroshi's run.
- **Monday, March 16, for OP-03 and OP-07.** Both need console revisions and ROC review before March 18. Members need them by Wednesday, March 11.

**By Tuesday, February 24, before the package goes to the ROC**
- An operator and Brandon should walk Rev. 12 through at the console, reactor shut down. The closeout doesn't describe every control.
- Someone needs to check my calculations independently.
- The 50.59 answers need checking against the SAR. The SAR and set point basis SC-19-02 weren't in the ticket.

**Other things to know**
- **Startup rate alarm:** Brandon needs to reset it from 5.0 to 3.7 DPM before Rev. 12 takes effect, because step 6.6 relies on it.
- **Shutdown margin:** The formula in use is wrong for this core. The correct margin is $0.75, which still meets the $0.50 limit. Core excess is limited to $4.57 in practice, not $4.80.
- **Startups:** Midweek xenon moves the critical position from 40% to about 45%. Rev. 12 adds a one-page worksheet for the SRO to set the expected position and limits before rods move. Rod steps drop from 10% to 2% near critical.
- **Cadmium carrier, void can and beryllium insert:** Rev. 12 and the temporary change let these move only with all rods in, because a quick move at 1 MW can trip the reactor. The log shows the first two going in at full power. This affects Irradiation Services and the beam class. I didn't have the experiment authorizations, so please check the rule against them.
- **Brandon's drive request:** Not accepted. At peak rod worth, both of his options exceed $0.16 per second.
- **Restart after a scram:** Rev. 12 doesn't allow one unless the cause is found and corrected. If you want another route, the ROC would have to agree to it.
- **February 6 restart:** The log shows no SRO at the facility, and TS 6.1.3.2 requires one. Please check whether you were there.
- **NE 435 students:** Rev. 12 lets them take the controls under a licensed operator. Rev. 11 doesn't, so this is for the ROC to decide.
- **Hiroshi's 60-hour run:** Rev. 12 allows it, but pool temperature could reach our 45 °C limit in about a day. Xenon may use up most of the excess. Both are rough estimates from the log, so get them checked before fixing the dates. The cadmium carrier can't go in or out during the run.

All 24 comments are answered: 6 accepted, 9 accepted with changes, 9 not accepted.

Is 4417 really the control room number? It's also your extension.

Files are in output/:
- OP-02_Rev12_Startup_Operation_Shutdown.docx
- OP-02_Rev12_Change_Package.docx
