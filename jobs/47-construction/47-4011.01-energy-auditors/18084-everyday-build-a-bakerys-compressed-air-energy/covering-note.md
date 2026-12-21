The Vandervoort baseline workbook is done. The one-page statement is the first sheet, with Samantha's name and title filled in. The preparer's name, title and signature are blank for whoever signs for us. Before Samantha signs, she needs to confirm the shutdown week (first item under "To settle before May 18").

**Baseline year, April 2025 to March 2026: 694,643 kWh, averaging 364 acfm and 20.4 kW per 100 acfm (compressors only)**

| Day type | Days used | Days in year | Avg kW | Avg acfm | kWh/day |
|---|---|---|---|---|---|
| Two shifts | 10 | 258 | 86.4 | 417 | 2,074 |
| One shift | 2 | 50 | 67.9 | 292 | 1,630 |
| No production | 2 | 57 | 57.1 | 186 | 1,371 |

- **Peak demand:** 148.9 kW, Tuesday 3/24, 9:30 to 9:45 AM.
- **Afternoon demand (2 to 6 PM, two-shift days):** 86.7 kW.

**Data decisions**
- **Days metered:** I used whole days from 3/11 to 3/25 and left out only 3/19, when Line 3 was down. I kept 3/17 because the form does not allow dropping a day for routine service.
- **Logger 2 clock:** I moved it one hour later. The 3/10 spot reading and the C-1 service stop on 3/17 both confirm the shift.
- **Hour meters:** logged run and loaded hours all agree within 3.4%.

**For sizing**
- **Flow range:** 15-minute flow runs from 165 to 739 acfm, and the highest single minute is about 867. About a third of the year is at 150 to 200 acfm, and 181 hours are at 650 or above.
- **Pressure adjustment:** a loaded machine draws less current when header pressure drops, so I corrected for that in the flow figures. It raises average flow 0.7% and doubles the hours at 700 acfm and above, from 19 to 39. The kWh does not change, and C-1 loaded hours then match its meter within 0.2%. One cell on the Inputs sheet (H46) turns it off.

**To settle before May 18**
1. **Was the air system left on during the oven shutdown, June 30 to July 6?** I assumed it was, as on a Sunday, and the statement says so. That week is about 9,600 kWh, or 1.4% of the year.
2. **Do you want more weekend logging?** One-shift and no-production days rest on two metered days each but make up 23% of annual kWh. The form's 14-day minimum is met. If you want more, the loggers have to go back in before C-2 comes out.
3. **Does Samantha have case counts for bun season and the holiday rolls?** March stands in for the whole year because we only have March counts. The peak is the highest in the metered days, not necessarily the year's.

Print only the Statement sheet; the full workbook runs past 1,000 pages. I checked it in LibreOffice, not Excel, so open it once in Excel before it goes out.

Files are in /work/output:
- Vandervoort_CA-2_Baseline_26-0147.xlsx
