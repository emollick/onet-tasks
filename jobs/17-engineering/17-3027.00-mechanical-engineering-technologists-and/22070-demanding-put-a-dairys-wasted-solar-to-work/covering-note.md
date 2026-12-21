Karen,

The workbook, the memo to Doug (three pages) and the one-page operating sheet are ready. The plan saves **$29,990 a year** on last year's data, with BAS and operating changes only. I told Doug to budget **$26,000**.

**What the analysis shows**
- **Real loss:** the import limit cost us 946 MWh, give or take 70. The rest of Fall Line's 1,364 MWh is hot modules, inverters that were down, inverter limits, and a system factor the array does not reach.
- **What we can use:** 507 MWh. C-1 and C-2 carry the milk cooler and build ice on spare solar, C-3 stops while they do, and the CIP tank heaters take what is left.
- **Where the savings show up:**

| Bill | Saving a year |
|---|---|
| Service 1 | $14,099 |
| Service 2 | $11,088 |
| Gas | $4,802 |
| Demand | none claimed |

- **Still lost:** 439 MWh, mostly Sundays, when almost nothing is running.
- **Your limits:** all of them hold in every hour of the year. They also hold in a test year with no spare solar at all.

**Checking it:** on the Trace sheet, type a date and hour to see every step from source data to result. The rebuilt bills match the EMC invoices to within $1 a year per account. The scenario values in the first two tables on the Ideas sheet are typed results, and the inputs to repeat each one are listed beside them.

**Expect pushback on these**
- **Alexis's charger move** would cost $12,100 a year. The chargers are on Service 2, so they can't use the solar.
- **Tony's 10-to-4 timer** adds more in demand charges than it saves in energy.
- **Tony's "full at 04:00"** stays Monday to Friday only.

**To settle before it goes live**
1. What is the MCC-4 feeder rated for? It isn't on E-101. Start with two heater stages instead of four until it is checked; that costs $320 a year.
2. Does one heater stage dropping off trip the array's relay (device 32)? This needs a test with Fall Line on site.
3. Is the PV limit signal a percent of 1,500 kW? I assumed so; Alexis should confirm.
4. Will Tony and Nancy sign the operating sheet? It is marked not in force until they do.

The gas saving is calculated because the tank has no gas meter. Tony's report says both builders were melted clear on May 17, but the BAS trend shows ice all day. I used the trend, so please ask him about it.

Files are in output/:
- Solar_Hourly_Analysis.xlsx
- Memo_Howell_Lost_Solar.docx
- Engine_Room_Operating_Sheet.pdf
