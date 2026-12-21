# Write a generator set factory test procedure: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/17-engineering/17-2121.00-marine-engineers-and-naval-architects/21911-everyday-write-a-generator-set-factory-test-procedure/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/17-engineering/17-2121.00-marine-engineers-and-naval-architects/21911-everyday-write-a-generator-set-factory-test-procedure/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [TP-0431\_Rev0\_Hull247\_factory\_acceptance\_test\_procedure.docx](output/TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx) · Word document, 78 KB

## The covering note the AI wrote with it

Lucas, TP-0431 Rev 0 is written: one Word file, 30 pages, in the TP-0388 layout. The last 19 pages are the blank record sheets. You and Albert are in as checker and quality, with signatures blank. The "Prepared" line is empty and needs a name before it goes out Friday.

**Carmen**
- Christian's tests run Thursday 09:20 to 13:40, and he signs by 14:20. That leaves 70 minutes before 15:30 for a repeat.
- Leilani flies home Friday morning, so she needs to sign the release Thursday afternoon. The test fittings come off and the sets are drained and capped after that, so Albert signs a close-out sheet by 09:30 Friday and Leilani gets a copy.
- Friday is rig-out only, with no room for repeat tests.

**Matthew**
- **Load settings:** the LB-1 and LB-2 dial settings are in 3.2 and 3.3 and printed on the load sheets.
- **Night before:** the checklist is in 5.6, one short table per evening. Keep both 120 V heater switches off from rig-in. DG1's goes on Tuesday evening and DG2's Wednesday evening, each after its last stop. Both go off at 07:00 Thursday before you start, because the space heater must be off when running.
- **Raw water:** leave the pump off and the valves shut overnight, because 85 deg F water could spoil the cold start. Turn it on right after start 1, at 75 gpm.
- **Day tank:** fill it Monday 15:45, Tuesday 15:35 and Wednesday 16:00. The two load runs use about 242 gal and the tank gives 240, so DG2 can't run on what DG1 leaves.
- **Instruments:** use PA-3 and OT-2. PA-2 and OT-1 are out. You also need a continuity tester, which isn't on the cell list.
- **Long days:** Tuesday and Wednesday can each take one extra hour at 100 percent, no more. If Wednesday runs long, the DG2 alarms move to Thursday 14:20. If Christian also needs a repeat, Thursday runs to 17:30 and draining moves to Friday 07:00. The order is in section 7.

**Lucas, please check these before it goes out. Most are listed in section 9 for Leilani and Christian to accept.**
1. The spec and SP-1187 give no tolerance on alarm setpoints, droop or raw water flow, so I set them.
2. The low power factor load is 85 kW / 212.5 kVAR. The exact 60 percent load comes out at 0.3999 pf, which leaves no margin under the 0.4 limit.
3. The "trip one set" test opens that set's breaker and leaves its engine running. The cell sheet shows no reverse power relay.
4. Overspeed is stopped by hand at 2,070 rpm, the spec limit, not the data sheet's 2,160.
5. Leilani sees most DG2 alarms after Wednesday's load run, because they don't fit before it. The crew checks them Tuesday, all but the start failure alarm.
6. Spec 4.4 asks for insulation readings on the exciter windings. We measure the exciter field only, not the rotating circuits, and section 9 asks them to accept that.
7. The spec's sharing band lets one set reach 345 kW at full combined load. I cap it at 330 kW, the 110 percent rating.

**Matthew, please confirm four things I assumed:**
- Each position's 120 V switch feeds both the jacket water heater and the space heater.
- The oil and raw water pressure sensors can be valved off for the hand pump, or fitted with a test tee.
- Test switches can be wired into the load share line and the remote stop jumper.
- 40 minutes is enough for the shutdown proof in 6.3 (five runs), and 30 minutes a set on Thursday. Both are tight. An overrun Tuesday or Wednesday eats into the extra hour, and one on Thursday eats into Christian's 70 minutes.

I checked the page layout in LibreOffice, not Word, so page through it once in Word before sending.

The file is `output/TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx`.
