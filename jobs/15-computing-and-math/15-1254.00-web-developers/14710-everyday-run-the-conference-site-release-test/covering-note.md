Nancy,

It's a **no-go for Wednesday** as the build stands. The test workbook is filled in, with the decision at the top of the Test run sheet. I logged 16 defects. Six are Severity 1, and any one of those blocks launch under our release rule. If Tunde clears the list below by Tuesday and it passes a retest that day, Wednesday can still go ahead.

**Severity 1, fix before launch**
- **D-01, group rate:** The 10% comes off the whole order, including labs, dinners, proceedings, students and one-day fees. Four members with four dinner tickets pay $817.20 instead of $834.00.
- **D-02, non-member one day:** The regular rate charges last year's $165, not $175.
- **D-03, early rates:** They end at 7:00 p.m. on March 19, not at the end of March 20. Anyone registering on the last day is overcharged.
- **D-04, labs:** If someone ticks a lab and then switches to student or to the other day, the lab disappears from the form but is still charged. A student pays $135 instead of $75.
- **D-05, email addresses:** Real addresses ending in .clinic or .info are refused, so those people can't register.
- **D-06, dietary needs:** The form asks but never saves the answer, so the caterer would get no count.

**Also before launch**
- **D-07, calendar file:** It saves April 2025. Once someone has saved it, we can't correct it.
- **Q-01, lab seats:** I found nothing in the build that stops a 17th person buying a seat in a 16-seat lab, and staging can't show whether the live database would. Tunde needs to answer this. If nothing stops it, you'd be refunding by hand again.

The other nine defects can be open at launch if they're fixed by Friday, February 20. They include wrong details for two Saturday sessions, a broken prospectus link and a footer phone link that dials the old number.

**What I ran**

| | Pass | Fail | Not run |
|---|---|---|---|
| Test script (41 lines) | 24 | 13 | 4, live site only |
| Added cases (24) | 10 | 13 | 1, the lab seat limit |

On pricing, I checked 30,864 order combinations against the change request. Every wrong total came from D-01 or D-02. I tested the early-rate date and the leftover lab charges separately.

- **Browser:** I tested in Chrome only, using test scripts, with the phone size emulated.
- **Dates:** Test lines are dated February 13, the day this is due.
- **Earlier copy:** A filled-in workbook with the same name was already in the output folder. I moved it out and didn't use it. These results are all from my own run.

I didn't change anything in the build.

Sean

The file is `output/DPVTA_2026_Release_Test_Workbook.xlsx`.
