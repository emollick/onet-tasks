# Design a time-of-use billing test set: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1253.00-software-quality-assurance-analysts-and/14638-demanding-design-a-time-of-use-billing-test-set/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1253.00-software-quality-assurance-analysts-and/14638-demanding-design-a-time-of-use-billing-test-set/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [CR-4417\_Test\_Note.docx](output/CR-4417_Test_Note.docx) · Word document, 39 KB
- [CR-4417\_Test\_Set.xlsx](output/CR-4417_Test_Set.xlsx) · Excel workbook, 33 KB

## The covering note the AI wrote with it

Christine,

The test set and the one-page note for February 3 are done. The test set uses all 12 slots, and I checked it against the limits in the BillRig guide. I calculated the expected bills twice by separate methods, and the two agree. Nothing has been run on the rig or through its loader.

**Act on these before Tuesday**
- **Jeremy's design note has faults that will fail the first bills.** It counts days from elapsed seconds, so cycle 2 (March 2 to 27) comes out at 24 days instead of 25. Each Customer Charge would be $18.00 instead of $22.50, or $954 across the 212 bills. On-Peak hours also shift by an hour after the March 8 clock change. The note lists the rest. Anything he fixes before 5:30 Tuesday gets tested, so please have him tell Grace which fixes are in before each load.
- **Thursday is the only chance to re-test a Night 1 fix before production on February 20.** The fix has to be in by Thursday's 5:30 load, and Thursday has to go ahead. The re-test takes the place of a later-season slot, which moves to March 10. Please have Jeremy tell Grace by midday Thursday, so she has time to change the workbook. The steps are on the "If it fails" sheet.
- **A fix that misses Thursday's load, or any fix after Tuesday if Thursday is lost, waits for March 10.** I suggest asking Clyde to hold that night now, with 12 slots. Six would not cover both a lost Night 2 and Night 1 re-tests.
- **Grace should check one format with Clyde.** The template and guide don't say how to fill in the Night column on the Events sheet. I used 1 and 2.

**How the nights are split**
- **Night 1** uses the real dates of cycles 2, 5 and 9, plus one bill for each hold code.
- **Night 2** is mostly what first matters from June. Three hold checks that apply from the first bills are also there, because Night 1 had no room. The note says what each one risks.

**For you and Gregory to decide on February 3**
- **Hold RT-1 back** if there is any Night 1 failure, or a failure on those three Night 2 hold checks, that is not fixed and re-tested. It would then wait for March 10, about two weeks before cycle 2 closes. Jeremy needs to say whether 26.1 can go in without it.
- **Let RT-1 go live** if the only failures are the other Night 2 ones. Those, and any slot given up on Thursday, run on March 10.
- **If Night 1 is clean and Night 2 is lost, RT-1 can still go live, but a clean Night 1 does not cover every first-bill risk.** Three hold checks would not have run: a register passing 99999, readings exactly at the limits, and a register above the intervals.
  - Jeremy should confirm the rollover fix is in before go-live. At 750 to 1,350 kWh a bill, I would expect one to three of the 212 cycle 2 meters to pass 99999.
  - N2-02, N2-05 and N2-06 must then pass on March 10, before cycle 2 bills on March 27.

**What I assumed**
- Pamela's January 12 answers replace version 1.3: 48 missing readings, 2 kWh, no event price on filled readings, and 4:00 p.m. exactly is on time.
- Independence Day is Friday, July 3, the observed day in the rate schedule. Appendix B has July 4.
- A Peak Event with late notice does not use up one of the ten for the year. Pamela needs to confirm this before Thursday's load. If she disagrees, only N2-04's expected bill changes. The replacement figures are at the top of the "If it fails" sheet, which also has the fault rows to use with them.
- The 750 to 1,350 kWh range comes from my March test bill and the two meters in the January sample file. It also assumes register readings are spread evenly.

I added three sheets that the loader ignores. "If it fails" is for Grace: for each slot it gives the figures each likely fault would produce and what they point to. It also has the Thursday re-test steps, and says which events to delete if both nights' slots are ever loaded together on March 10. "Workings" and "Coverage" show the basis for the expected bills.

Files are in output/:
- CR-4417_Test_Set.xlsx
- CR-4417_Test_Note.docx
