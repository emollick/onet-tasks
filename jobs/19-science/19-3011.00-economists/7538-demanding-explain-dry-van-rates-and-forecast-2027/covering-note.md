Judith, the report (six pages) and the workbook are ready for the 20th. Gerald's reading does not hold, and 2027 should come in near **$20.1 million**, with an 80 percent range of $19.0 to $22.0 million. I estimate 2026 at $15.0 million.

**1. Why cost per mile moved.** The dashboard rose 41.29 cents:

| Cause | Cents per mile |
|---|---|
| Etna's shorter hauls | +9.08 |
| Contract rates repriced in 2026 | +6.84 |
| Spot price, fuel removed | +10.97 |
| More loads on spot | +11.17 |
| Fuel inside spot invoices | +12.66 |
| Other lane mix | +0.53 |
| Broker invoices not yet approved | −9.96 |

- **Carriers:** On lanes we ran in both quarters, our contract rates rose 4.0 percent, against 9.6 percent for Lakeshore.
- **Spot share:** September was about 34 percent on spot, not 9. Most of September's broker invoices had not cleared when the data was pulled. With them in, Q3 cost about $2.44 a mile, not $2.34.

**2. The market, fuel excluded.**

| | Q3 2026 | 2027 average | 80 percent range |
|---|---|---|---|
| Spot, per mile | $2.21 | $2.40 | $2.17 to $2.65 |
| Contract, per mile | $1.99 | $2.31 | $2.24 to $2.39 |

Tested on every October since 2018, the method missed next-year spot by 6 percent on average, against 18 for Christopher's. On contract it missed by 2.1 percent, against 4.1. It missed the 2021 surge badly.

**3. The program.** Core-lane contracts still carry November 2024 prices and reset on 1 January, about 28 percent higher on my forecast. The spot share then falls from 39 percent this quarter to 19 percent for 2027. Gerald's method gives $18.4 million of linehaul, $1.0 million above mine, and leaves out $2.7 million of fuel surcharge.

**Points you may be asked about**
- **Kestrel:** I used the October baseline unchanged. Its demand forecast has run too high in 7 of the last 8 years. If that repeats, 2027 comes to $19.7 million. The report shows both.
- **Fuel:** Linehaul is on the dashboard's basis, which counts the fuel inside spot invoices. The program table also shows it with all fuel removed. The total is the same either way.
- **Assumptions:** Six new Joliet lanes have no price history, so I priced them from mileage and similar lanes. Terre Haute core lanes, whose contracts end 31 December, are priced at the January reset until the dock closes.
- **Etna:** The savings shown leave out restocking costs, which run through cost center 7140 and are not in the data.

Lisa can start at the `Report_Figures` sheet, which links the figures quoted in the text to their source cells. The spot share estimate, the rerun past forecasts and the simulated ranges came from Python. Their output and code are in the workbook, and those cells will not update if inputs change.

Files are in output/:
- dryvan_2027_forecast_report.docx
- dryvan_2027_forecast_workbook.xlsx
