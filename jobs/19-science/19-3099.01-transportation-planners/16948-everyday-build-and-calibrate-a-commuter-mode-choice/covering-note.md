Cheryl,

The mode choice model workbook is done, built to Gerald's spec with no departures. It is calibrated to Julie's survey and passes the check against Albert's counts. For the board packet, print the **Comparison** sheet, which fits one landscape page. **By cluster** has the full split for each site.

| AM inbound, average weekday | Base | S1 Double Route 1 | S2 Add Route 2 | S3 Both | S4 Both plus $3 parking |
|---|---|---|---|---|---|
| Transit trips | 439 | 512 | 568 | 638 | 744 |
| Transit share | 4.1% | 4.8% | 5.3% | 6.0% | 7.0% |
| Drive-alone trips | 8,195 | 8,136 | 8,094 | 8,038 | 7,753 |
| Route 1 / Route 2 boardings | 174 / – | 247 / – | 138 / 165 | 247 / 126 | 301 / 156 |
| Vehicle trips, change from base | – | −0.7% | −1.2% | −1.9% | −4.2% |
| Shuttle buses, no spares | 1 | 2 | 3 | 4 | 4 |

- **Calibration:** modeled shares match the survey to within 0.001 percentage point; the spec allows 0.1.
- **Count check:** the model puts 174 riders on Route 1 against 159 counted, 9.5% high and inside the 15% limit. Mañana is 7.9% high and Elm Fork 10.9% high. I left out October 12 (holiday) and October 22 (missed run).

**Before the board sees it**
- **Luna Road is the least certain figure.** No survey respondent there used transit, so nothing local backs the 126 riders in S2 and S3.
- **In S2, trust the total more than the split between routes.** The two routes nearly tie for Elm Fork riders. Running Route 2 every 18 minutes instead of 20 drops Route 1 from 138 to 82 riders, but total transit only moves from 568 to 578.
- **Route 1 is already crowded.** On normal October days, 41 of 160 runs carried more than 24 riders. The model has no seat limit, so actual boardings could fall short.
- **S4 combines service and price.** Compared with S3, the $3 charge alone removes 285 drive-alone trips. That response comes from regional coefficients and has not been tested at our sites.
- **No 2027 growth is included.** Every scenario uses the October 2026 commuters.

**For Albert**
- **Inputs:** everything you change is on the **Inputs** sheet: headways, parking charges, employee counts and the constants. Enter employee changes as average-day AM commuters, not headcount. They apply to the base and all four scenarios.
- **Constants:** those three kinds of change never require redoing the constants. A new survey, or a correction to the October data or coefficients, does. A status line on Inputs turns to REDO when the constants no longer match the survey, and the steps are on **Calibration**.

I added one sheet the spec didn't ask for, **Route checks**, covering crowding and the near-tie. It doesn't feed any result.

I tested the workbook in LibreOffice, not Excel, and its results matched a separate calculation I ran outside the workbook. When you first open it in Excel, check that the four status lines at the top of Inputs say OK.

Files are in output:
- EFTMA_mode_choice_model_2027.xlsx

Dakota
