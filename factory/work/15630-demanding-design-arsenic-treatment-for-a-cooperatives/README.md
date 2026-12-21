# Design arsenic treatment for a cooperative's well: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/11-management/11-9121.02-water-resource-specialists/15630-demanding-design-arsenic-treatment-for-a-cooperatives/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/11-management/11-9121.02-water-resource-specialists/15630-demanding-design-arsenic-treatment-for-a-cooperatives/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Alder\_Slough\_treatment\_calculations.xlsx](output/Alder_Slough_treatment_calculations.xlsx) · Excel workbook, 736 KB
- [Alder\_Slough\_treatment\_study.docx](output/Alder_Slough_treatment_study.docx) · Word document, 348 KB

## The covering note the AI wrote with it

Hi Laura,

The treatment study and the workbook are ready. The study runs eight pages, and page 1 is written for the board to read on its own.

**Recommendation.** Build Tamarack's process (permanganate, then ferric chloride, then filters), but larger and with more iron. That means three 30-inch filters instead of two, and up to 4 mg/L of iron instead of 2. Their pilot ran in winter, when Well 2 carries about 21 µg/L of arsenic. In September it carries 35.

**Other differences from the vendors**
- **Tamarack's run length:** The arsenic table in their report used filtered samples. Their own unfiltered data shows arsenic breaking through hours before 8 psi, so we end each filter run on turbidity.
- **Ferrolyte:** Their media lasted about 12 percent of what they claimed, so we don't recommend it.

**Holding 5 µg/L.** The plant can't hold 5 on the very hottest days, because the wash-water tank limits how much it can treat. These are the days over 5 in the water leaving the plant, and the highest arsenic in µg/L, based on last summer's water use:

| Plan | Best case | As Scott would run it |
|---|---|---|
| Wells run as last year | 40 days, 6.7 | 45 days, 6.7 |
| Well 1 run its full 20 hours | 17 days, 6.4 | 19 days, 6.5 |
| Same, plus up to 14 odd-even days, if each cut is big enough (up to 12 percent) | 4 days, 5.3 | 7 days, 6.5 |
| Same, if odd-even saves only 5 percent | 13 days, 5.8 | 16 days, 6.5 |

- **Best case** means every day's Well 2 hours are known a day ahead and the iron is matched to them exactly.
- **As Scott would run it** uses his pump setting table and a simple forecast: tomorrow's Well 2 hours equal today's. That forecast misses August 30, the hottest day. If he also sets the pump for half an hour extra to be safe, 19 days becomes 26.
- **Calling the days:** We'd call an odd-even day only when Well 2 is forecast to run more than 12.5 hours. I picked that trigger by looking back at one summer, so we test it and the forecast this August.
- **These counts could be low:** Last August most people were already following the board's voluntary watering request. Could you get its dates from Abigail?
- **Over 10:** I don't expect a day over 10 as long as Well 1 and all three filters are working. There is no spare filter. If Well 1 or a filter is out in a hot spell, outdoor watering has to stop, and page 1 asks the board to agree to that.

**What Abigail should know before June 16**
- **April votes:** Any day over 5 is an exception to the board's April motion. Holding 5 every day would take at least 17 odd-even days, and the board voted down anything over 14.
- **Second pilot:** The summer numbers are predictions from winter filter runs and September jar tests. The board needs to approve a second pilot for August 17 to September 18, with the trailer booked by July 17. It includes the low iron dose we'd use on the hottest day. If the filters hold 10 percent less in summer, the best case goes from 17 days to 34. Carol will need to give the board the cost.
- **Engineer:** An Oregon PE needs to be engaged by July 10 to make the November 30 date.

**Scott's chlorine.** Well 2's ammonia is the cause. Each spring and fall the mix reaches a point where chlorine and ammonia destroy each other, and turning the pump up makes it worse. The fix is steady monochloramine all year, with a little ammonia fed to Well 1 when it runs. From June through October that feed pauses while Well 2 is also running. Nothing should change until we've talked with Nancy.

**Still open**
- **Permanganate may need its own tank.** The jars had 5 minutes between permanganate and ferric. At full flow that is 245 gallons, and there is no space set aside for it. We need to ask Tamarack now what contact time their pilot had, and the engineer should reserve room.
- **Sludge has no confirmed home.** It needs a leaching test and a facility that accepts it in writing.
- **Nitrate in Well 1 is rising.** It's at 8.9 mg/L against a limit of 10, and the trend reaches 10 in late 2028.
- **Two things to confirm.** I assumed the state doesn't require virus treatment here. The reverse osmosis and ion exchange waste figures are typical values, not test results.

**For Carol:** The yearly quantities are in section 6 and on the Quantities tab, which also breaks ferric, permanganate and wash water down by month. I assumed the filters wash automatically, so she should allow for the valves and controls. Washing by hand would take about 127 hours a year.

**For Nancy:** The "Study numbers" tab links the main calculated numbers to the cells where they're worked out. She offered to read a draft, and the schedule has that going to her June 5.

Sean

Files are in output/:
- Alder_Slough_treatment_study.docx
- Alder_Slough_treatment_calculations.xlsx
