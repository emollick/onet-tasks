Alan,

The weather workbook and the two-page letter for the plan are ready. One set of numbers covers all three winters, base 65.

| HDD | 2023 plan | New |
|---|---|---|
| Normal, Nov–Mar | 3,679 | 3,433 |
| Cold winter, 1-in-10 | 4,131 | 3,841 |
| Warm winter, 1-in-10 | 3,227 | 3,025 |
| Peak day, 1-in-10 / 1-in-30 | 60 / 66 | 61 / 67 |
| Peak 3 days, 1-in-10 / 1-in-30 | 173 / 192 | 175 / 195 |

**What I changed**
- **Normal:** It is now the average of the last 15 winters, 2011-12 to 2025-26. Tested on past three-winter periods, the old normal missed by 224 HDD on average and the 15-winter average by 123. Averages of 10, 12 and 20 winters tested about as well; all four give a normal between 3,433 and 3,514.
- **Cold and warm winters:** The formula is the same, but the year-to-year spread now comes from all 46 winters. Fifteen are too few for that.
- **Peaks:** The method is the same, with 13 more winters added, including February 2021. Average winters have turned milder, but the coldest days have not.

**Before the workshop**
- **The new normal is not a low forecast.** Your last three winters would still have come in under it, by 95 HDD on average instead of 341.
- **February goes up**, from 702 to 742, while the other heating-season months come down. Someone will likely ask.
- **The lower cold winter means less firm supply and storage.** Two of the last 15 winters, 2018-19 and 2022-23, were colder than 3,841.

**Question for you**
- Do you want the plan to cover a repeat of February 15, 2021? That day was 69 HDD, 2 above the new 1-in-30 peak. I left the peak cells at their labeled odds. If yes, also run the model at 69.

**Please check**
- I labeled the plan GSP-2026-01, following the last one. Correct cell B3 on WX_IN if the number is different.
- The letter is dated September 25 and still needs a signature.

The WX_IN layout is unchanged, with typed values in the yellow cells. The added tabs show HDD by month and how each figure was worked out. Running the old method on your files gives back the 2023 plan's numbers, so the change in the normal comes from the weather.

Dana Martinez
Load and Weather Desk

Files are in output/:
- load_model_weather_inputs.xlsx
- weather_basis_letter_2026_plan.docx
