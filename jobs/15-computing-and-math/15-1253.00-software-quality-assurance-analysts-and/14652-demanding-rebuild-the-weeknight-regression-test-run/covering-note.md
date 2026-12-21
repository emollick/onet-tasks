Folake,

The weeknight run now fits the new window, with the last bench finishing at 21:33 on typical timings. The timings come from the history, so nothing has been run on the benches yet.

- **Coverage:** All 81 legal-for-trade tests stay on weeknights. Nine scrap-yard print tests (PRN-340 to PRN-348) move to Saturday, because only B3 has printers and it can't fit them all. They aren't legal for trade, and they found no defects in 12 months.
- **False reds:** I estimate 2.1% of nights, about one in 47. Forty-four nights is a short record, so the true rate could be as high as about 6%. The figure depends on quarantining SIT-816 and INV-956, which still run and report.

**Expect a red run every night from 2 November until Benjamin Wang fixes the ticket date.** Tickets appear to be dated in UTC, so once the clocks change, anything after 19:00 carries tomorrow's date. I left those three tests counting because they are legal for trade.

I disagree with Hassan's note on several points; these matter most:
- **WGH-115 and WGH-145** are not timing problems. They show duplicate ticket numbers and weights recorded while the truck is moving. Reruns were hiding both, so each now turns the run red on its first failure.
- **The axle tests** have checked nothing since 22 September, because their case folder is empty. I pointed them back to the earlier files.
- **The "random" failures** he listed for quarantine all come from test order, which the new plan fixes.

Questions for you:
1. May I load the setup on Monday 26 October for five trial nights at 19:15? Tests for different devices now share a database for the first time, and I need that week to find any clashes.
2. If the date fix is late, will you accept a red run each night? I recommend yes. Quarantining those tests would need Nancy's written release, and a green run would then clear builds for customers with a wrong ticket date.

Before the first trial night, Larry needs to confirm two things: every bench can read the `2026R1` share, and nobody uses PayTerm between 19:15 and 21:45. The memo lists everyone's actions and dates.

Files are in output/:
- lane_plan.csv
- saturday_plan.csv
- benchrun.ini
- quarantine.csv
- memo.docx
