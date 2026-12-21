Hi Linh,

**9.25 ft fixed does not hold up.** It goes over one Board limit or the other in 13 of the 30 years: low tides in 2032-2034 (up to 22 closures against 16), and high tides every year from 2051 to 2060 (up to 17 against 8). No other fixed height on William's list passes either.

- **What to build:** open at 9.00 ft with lift seats, then raise the deck 0.75 ft effective 1 January 2046. The lift has to be ordered by 1 January 2044. On the sea level curve the District adopted, the worst years are about 6 high-water and 12 low-water closures.
- **Is the lift worth paying for?** Yes, if the Board keeps its limits. Against 9.25 ft fixed it adds $555,000 at construction and $1,350,000 at the lift, in 2026 dollars. Without a lift, the Board would have to accept about 18 high-water and 22 low-water closures in the worst years.
- **Cheryl's point:** the drop in closures is real, but it comes from an 18.6-year moon cycle that makes tides larger and smaller. Tides were near their smallest in 2021-2025, the years William used, and will be largest again around 2034. His pass also used Fort Merrow levels, and tides at the wharf are about 5% larger.
- **How sure I am:** the model expects 250 tide closures at the old wharf for 2008-2025, and your log has 249. The main uncertainty is sea level. On the High curve, no option in the memo meets the limits, so the report asks for a sea level check at the end of 2034.
- **Switchgear floor:** the 1% still-water levels are **10.8 ft in 2031 and 12.2 ft in 2060** (NAVD88), give or take about a foot. Both are above the deck. They include the January 2024 storm, which the Fort Merrow gauge missed, using Roy's surveyed stain line. Waves and freeboard are not included.

**Before 15 May:** please ask William to price a bridge about 6 ft longer. The model shows that with a 9.75 ft fixed deck it could meet both limits with no lift. It isn't one of the memo's options and I have no cost for it, so I haven't recommended it.

**Closure log:** there are no tide entries for 7 November or 5 December 2025, when the water was a foot or more over the trigger. Terminal Operations should check those two days.

The main assumptions are that future weather resembles 1996-2025, that clock changes continue, and that the ferry stays as it is now. The full list is in section 9 of the report.

I ran the model on Python 3.13, and two runs gave identical results. On 3.11 I could only check that the code is valid, so William should do a test run on his machines first.

Files are in output/:
- Merrows_Wharf_tide_model_report.docx (6 pages, page 1 for the Board)
- Merrows_Wharf_expected_closures_2031-2060.xlsx
- merrow_tide_model.zip
