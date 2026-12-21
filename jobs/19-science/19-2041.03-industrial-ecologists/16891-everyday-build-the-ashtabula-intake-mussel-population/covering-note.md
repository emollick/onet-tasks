Dear Ms. Oliver,

The mussel population model is attached as one Excel workbook, with no macros.

**Schedule 3 meets both limits with the fewest treatments.** It is three 12-hour treatments a year, on 22 June, 10 August and 5 October. It passes in 2027 and 2028, in average and warm water. These are the worst values over the two years and both water conditions:

| Schedule | Highest 9.5 mm and longer, per m² (limit 400) | Largest kill by one treatment, kg (limit 800) | Both limits met |
|---|---|---|---|
| No treatment | 4,546 | – | No |
| 1 | 1,418 | 4,278 | No |
| 2 | 299 | 1,900 | No |
| **3** | **141** | **383** | **Yes** |
| 4 | 119 | 258 | Yes |

Schedule 2 stays under the density limit. It fails because its October treatment would kill 1.5 to 1.9 tonnes at once. Results for each run and year, with dates, are on the Results sheet.

**How well the model reproduces your records**
- **Biobox plates, 2025–2026:** the model averages 8% below the 13 counts, with a typical error of 14% on any one date. These plates were not used to set the rates.
- **October dive:** the model gives 1,195 live mussels per m². The dive gives 1,219 when weighted by wall area; the report's 1,230 is a plain average.
- **Margin:** Schedule 3's largest kill is less than half the limit, so an error of this size does not change the answer. Settlement would have to be a little over twice the recorded level to break the limit. Higher settlement, weaker kill and faster growth together bring it to about 800 kg. The Sensitivity sheet shows these cases.

**A two-treatment option worth checking.** Two 24-hour treatments, about 13 July and 7 September, also pass in the model. The highest values are 224 per m² and 563 kg. This is fewer treatments than Schedule 3 but more dosing hours (48 a year against 36), and it has less margin. It fails if the kill is weaker than in the trial or if settlement doubles. I left it on the Own_Schedule sheet as the starting example.

**Trying other dates.** Your engineers can enter dates, hours and water conditions on Own_Schedule. It also checks the entries against your discharge approval. The four candidate schedules can be edited on Inputs.

**Choices I made that you may wish to confirm**
- The biobox stands for the tunnel walls, as your laboratory treats it. Forebay plates collect about three times the settlement, so they were used only to set rates.
- The 14 July 2026 treatment is entered at the 9 hours dosed, not the 12 planned.
- Weight killed is the live weight on the walls on the treatment date. The model does not predict how quickly shells reach the strainers.

The Method sheet gives the equations, the parameter values and their sources. I checked the workbook in LibreOffice rather than Excel. Excel may take a few moments to recalculate when it first opens.

Yours sincerely,

Applied Ecology Group
Kestner Water Technologies, Inc.

Attachment: `output/Ashtabula_Intake_Mussel_Model.xlsx`
