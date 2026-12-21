Debra,

I've scored Round 2 and laid out the January retest. The scorecard workbook has the retest run sheet as its third sheet, and the Navigator layer is a separate file. The Summary prints on one landscape page for Stephanie.

**Result:** Round 2 scored 58.6%, up 21.6 points from 36.9% in September. On the 36 cases run in both rounds, it went from 36.1% to 58.3%, up 22.2 points.

| | Blocked | Alerted | Logged | None | Not run |
|---|---|---|---|---|---|
| Round 2 | 8 | 17 | 7 | 5 | 1 |
| Round 1 | 4 | 10 | 9 | 14 | 1 |

**Where you slipped from September**
- **PB-19, LSASS memory (Blocked to Alerted):** EDR saw the read but didn't stop it. The later quarantine was cleanup after the case ended, so it isn't a block.
- **PB-17, Rundll32 (Logged to None):** The simulator was the same as in September, but this time it left no record.
- **Triage on PB-10, PB-12 and PB-27:** All three met the target in September and missed it this time. PB-10 and PB-12 were acknowledged late. PB-27 was closed as a vendor scan, but it came from our test workstation.

PB-25 also alerted, but no ticket was opened.

**Retest:** 14 cases fit your approved windows, finishing Wednesday, January 13 at 15:25.
- **WS-T02:** Seven of the 14 cases use it. Please have someone confirm its EDR sensor, policy and log forwarding after the reimage, before 13:00 Tuesday.
- **PB-18 and PB-36:** Both alerts come from hourly jobs, at 47 and 62 minutes. They are unlikely to meet the 30-minute limit in January unless those rules run more often.

**Additions to the September layout:** I added two columns to the right of the notes with the Round 1 results, which feed the change figures. For Logged cases, the Alert ID column now holds the record behind the score, so Jesse has something to tune from.

**Question for you**
- Do you want to keep strict case-number order in the retest? I did, as the plan says, so Tuesday morning is unused: PB-03 goes first and needs WS-T02, which isn't back until 13:00. The catch is little room for re-runs, and Round 2 needed two. Moving PB-06, PB-17 and PB-18 to Tuesday morning would free up time, but it departs from the plan's order, so it's your call.

Files are in output/:
- R2_scorecard_Dec2026.xlsx
- R2_navigator_layer.json
