Dear Marilyn,

The program, Jeanette's README and the logs for October 5 through 11 are finished. For PSW-07 on October 5, the program matches Samuel's log on every figure: the day summary, the hourly table and all 144 ten-minute rows. I also recalculated the hourly tables and day summaries for all three sites a second way, and they agree.

I could not test it on Windows. I ran it on Linux under Python 3.13 and only checked that the code compiles under 3.12. Please have Jeanette do one run on the office PC before scheduling it.

**Please look at these pages before the logs go out**

| Site and day | What the page shows |
|---|---|
| PSW-15, Oct 7 and Oct 10 | One false gust was rejected each day: 96.4 m/s at 14:38 on Oct 7, and 41.16 m/s at 11:11 on Oct 10. There was another on Oct 4, so the sensor or its wiring should be checked. |
| PSW-15, Oct 6 | The vane was stuck from 19:00 to 21:50, so direction prints M for three hours. Remarks still says "None" (see question 1). |
| PSW-12, Oct 8 | There was no temperature or humidity from 16:20 to 17:40, and Remarks also says "None". No service entry explains the gap. |
| PSW-07, Oct 7 and Oct 8 | The gaps are the power failure and the anemometer check. The drive-motor readings, up to 59 mph, are excluded. |
| PSW-12, Oct 5 | The single stop period was logged at 34.96 mph. It counts because the procedure rounds to 35.0 first. |

**How the program behaves**
- If a station's file is missing or unreadable, no page is made for that station and Jeanette is told why. A readable file with no data for the day still gets a page.
- Each run saves its messages in `last_run.txt`, because a scheduled run may leave nothing on the screen. The README tells Jeanette to read it before sending.
- The program keeps the two 01:00 to 02:00 hours on November 1 separate, marked PDT and PST. I tested this, and adding a station through the register alone.

**Questions for you**
1. Should Remarks also explain missing direction, temperature, humidity or rain? I followed the procedure, which asks only for missing gusts and the client remark.
2. Should the stuck-speed check ignore zero wind? As written, an hour of true calm logged as 0 would be rejected and print M instead of Calm. It did not happen this week.

Everything is in `output/`:
- `wind_log.py`
- `README.md`
- `logs/PSW-07_2026-10-05_2026-10-11.pdf`
- `logs/PSW-12_2026-10-05_2026-10-11.pdf`
- `logs/PSW-15_2026-10-05_2026-10-11.pdf`
- `logs/hourly_2026-10-05_2026-10-11.csv`
- `logs/exceptions_2026-10-05_2026-10-11.csv`
