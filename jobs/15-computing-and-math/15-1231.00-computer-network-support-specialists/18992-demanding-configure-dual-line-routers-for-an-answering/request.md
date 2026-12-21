**WHITE ROCK MEDICAL EXCHANGE: NETWORK MEETING NOTES**
Thursday 15 January 2026, 2:00 pm, Garland Road
Present: Jessica King, Arjun OBrien, Peggy Perry, Zachary Sorensen
Notes: Victoria Okafor

**Background**
- In November the Elmwood line died for two hours with its link light still on. No backup. Jessica does not want that again.
- Fiber and cable are both in at Dallas. Richardson is on the building internet. The new routers are on Zachary's bench.
- Elmwood shuts off both sites on 31 January.

**What people asked for**
- Jessica: fiber is the main line, cable takes over by itself, and goes back by itself. Nobody should have to drive in.
- Arjun: the floor runs 24 hours, 34 seats with Richardson. On the cable he wants every seat working and calls sounding the same.
- Peggy: the Cedar Elm feed and the on-call portal stay up whichever line we are on.
- Zachary: anything the old routers do that we still need keeps working. Leave the dead stuff behind.
- Jessica suggested Sunday 25 January, 6:00 am for the change. Zachary to confirm once he has seen the plan.

**ACTION: you. Due to Zachary by end of day Tuesday 20 January**

Configure the two new routers and the Dallas switch. Hand over four files:

1. `DAL-R1.txt`: complete config for the new Dallas router
2. `RCH-R1.txt`: complete config for the new Richardson router
3. `DAL-SW1-changes.txt`: only the lines that change on the Dallas switch
4. `cutover-plan.docx`: four pages at most. Start with half a page for Jessica in plain English: what happens when the fiber fails, what will be different on the cable, and anything she has to decide. Then the plan for the change: date and time, what has to be done beforehand and by when, the steps in order, how we know each one worked, and how we go back.

Zachary will paste the three configs from the console as they are, so they need to be final. Use angle-bracket placeholders for passwords and keys (`<CEDARELM-PSK>` and so on); he will fill those in. Put a short comment in the config wherever a choice isn't obvious.

Zachary will be at Garland Road for the change and Arjun at Richardson. Arjun will place the test calls.

No new spending before the change. If something can't be done the way it was asked for, say so in the plan and tell us what you did instead.

Everything we have is in the folder.
