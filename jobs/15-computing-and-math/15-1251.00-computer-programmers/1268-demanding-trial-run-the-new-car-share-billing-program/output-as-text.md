# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## billing\_trial\_report.docx

[Open the file](output/billing_trial_report.docx) · Word document, 44 KB

For Delia Clark. Copies to Kevin Abebe, Tunde Delgado and Opal Reid. Trial run on the November 2026 files, 12 December 2026.

#### Can we use it on 4 January?

**Not as it is. Yes, if Kevin puts right the 11 faults below on Wednesday 16 December and November comes out right when we run it again that afternoon.** Please hold your agreement until that second run has passed. Kevin is then away until 11 January, which is too late to mend anything for December.

If Opal followed the run sheet on 4 January with today's program:

- It would not start on her PC. Once started, it would bill December 2027.

- Given the right month, it would charge December at the 2027 rates. On November's trips that is \$3,401 too much, spread over 327 accounts.

- Granite would send the whole file back, because the charge date would be Saturday 9 January.

- If she ran it again, as the run sheet invites her to, every card would be in the file twice.

| **November**                                                             | **Invoices** | **Total**   |
|--------------------------------------------------------------------------|--------------|-------------|
| Old database, sent 1 December                                            | 340          | \$56,804.74 |
| New program                                                              | 339          | \$52,932.39 |
| Billing rules, from the same files                                       | 339          | \$52,755.50 |
| Billing rules, once the miles for six trips are added from the paper log | 339          | \$52,934.09 |

The new program is only \$177 above the rules, but that hides \$426 too much on 36 accounts and \$249 too little on 115. Of 339 invoices, 188 are right, 98 are out by rounding alone (10 cents at most) and 53 are wrong for other reasons.

**Kevin's explanation is only partly right.** The new day rate accounts for \$3,577.87 of the \$3,872.35 gap. Another \$400.83 is six trips that were never billed. Of the 76 accounts a few cents out, 11 are wrong by more than cents: both programs make the same mistake on them, so comparing the two does not show it.

#### Dates

| **Program run and invoices sent**          | **Earliest charge date** | **Money in our account**                     |
|--------------------------------------------|--------------------------|----------------------------------------------|
| Mon 4, Tue 5 or Wed 6 January              | Mon 11 January           | Wed 13 January                               |
| Thu 7 January                              | Tue 12 January           | Thu 14 January                               |
| **Fri 8 January: the last day that works** | Wed 13 January           | Fri 15 January, the day the premium goes out |
| Mon 11 January, when Kevin is back         | Tue 19 January           | Thu 21 January: too late                     |

**If the second run fails on the 16th,** there is a way round. Tunde is right that Granite will refuse the old files, but the old database can still work out the bills, and those can be put into Granite's new format. I checked this with November: all 327 charges meet Granite's rules. It needs a small conversion written and tested before 4 January, so please decide on Wednesday evening. Members would have one more month on the old day rate. Either way, keep the old database running until December's money is in.

#### What Kevin has to put right on 16 December, in this order

Start each check with no out folder. Line numbers are for billrun.py unless it says otherwise.

**Run N** (November): python billrun.py --period 2026-11 --run-date 2026-12-04

**Run J** (November as if on 4 January): python billrun.py --period 2026-11 --run-date 2027-01-04

[TABLE]

**If the day runs out,** there is no way round 1, 8, 9 and 10, so those must be done. Number 11 can be left until the 1 February run, and Opal's total at step 8 would then be a few cents out. The rest have stand-ins that will do for December only:

- 2: type --period 2026-12 every time. 5: change the number in billrun.json; that is the whole fix.

- 3 and 4: in billrun.json, start the 2027 rates from 2027-02-01 and set notice_days to 7. This suits a run on 4, 5 or 6 January. Put both back before 1 February.

- 6: Opal deletes register.csv and the charges file from out before running again.

- 7: put the right credit file in C:\Billing. The dropped credits must still be cured before 1 February.

#### What can wait

|     | **What is wrong**                                                                                                                                                         | **See it happen**                                                                                                    | **Wait until**                                                                     |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| A   | **Trips through a clock change are an hour out** (rating.py line 71). In November, 13 accounts paid \$83.43 too little. In March, members would pay for an hour too many. | Run N: trip T884174, from 10:15 pm on 31 October to 3:04 am, is billed as 5 hours, \$46.25. It was 6 hours, \$55.50. | The 1 April run, which bills March. Clocks go forward on 14 March.                 |
| B   | **Granite refuses charges under 50 cents.** The program would still send one. Only that row is refused, not the file.                                                     | Add a \$11.70 credit for account 3019 and do run N: a row for 30 cents. November's smallest charge was \$3.00.       | The 1 February run. Delia to say whether to carry small amounts over or drop them. |
| C   | **A driver added from 1 to 4 January is charged for December.** The rules do not say whether they should be.                                                              | Add a driver to account 3019 in members.csv, joined 2027-01-02, and bill 2026-12: a \$4.00 fee.                      | The 1 February run. Delia to decide.                                               |

#### The second run, Wednesday afternoon

Do it on Opal's PC, with Opal following the corrected run sheet. It passes if all of these are true:

- Run N gives 1,110 trips billed, 8 exceptions, 339 invoices, 326 cards and **\$52,672.07**, or **\$52,755.50** if A is done too. The charges file adds up to the same.

- Every account matches the "Billing rules say" column in the workbook. If A is not done, the 13 accounts with an amount in column N stay short by the clock change.

- A second run N changes nothing.

- python billrun.py --run-date 2027-01-04 says "billing 2026-12", finds the credit file and gives charge date 20270111.

I put all these faults right in a private copy, and it then matched the rules on every invoice, so I believe the list is complete. Afterwards, empty out except for December's credit file.

#### Run sheet: what to change

| **Step** | **What is wrong**                                                                                                                                                                         | **What it should say**                                                                                                                                                                                                                                                                                                                  |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Top      | More has to be installed (fault 1).                                                                                                                                                       | "Kevin has installed Python and tzdata and has run the program on this PC."                                                                                                                                                                                                                                                             |
| 1 and 2  | The steps are right, but need a warning. Saving trips.csv in Excel turns car 01 into 1, and 382 of November's trips could not then be billed. Saving accounts.csv ruins the card numbers. | Add: "Do not open these files in Excel. If you need to look or make a change, use Notepad."                                                                                                                                                                                                                                             |
| 3        | An ordinary CSV stops the program if a reason has a long dash or an accent. Nothing mentions the credit file.                                                                             | Add: "Choose the type CSV UTF-8. Check that carry_forward_2026-11.csv is where Kevin left it."                                                                                                                                                                                                                                          |
| 4        | --month gives an error. The word is --period.                                                                                                                                             | "Type cd C:\Billing, then python billrun.py --period 2026-12. The first line must say billing 2026-12, invoices dated 2027-01-04. If it does not, stop and ring."                                                                                                                                                                       |
| 5        | Not true today: six November trips were in neither place. True once fault 8 is fixed.                                                                                                     | Add: "If it does not say Done, or trips billed is 0, stop and ring. November had 339 invoices and about \$53,000."                                                                                                                                                                                                                      |
| 6        | Trips with no end odometer need miles, not Christina.                                                                                                                                     | "**No end odometer:** find the miles in the paper log. In Notepad, find the trip in trips.csv, add the miles to odo_start and type the answer between the two commas after it. Save, and do step 4 again. **Member or car not on file:** not billed. Send these to Christina. Finish this before step 7."                               |
| 7        | "Save it" ruins the file. Excel cuts the 19-digit card numbers short and drops the 0 from the ZIPs, so Granite would refuse every row.                                                    | "Open it in Excel only to look. Close it and choose **Don't Save**. If you saved it by mistake, do step 4 again."                                                                                                                                                                                                                       |
| 8        | It does not say what to do if the total is wrong, or that Confirm is final for the program.                                                                                               | "Rows must equal cards to charge, with none refused. The total must be the one you wrote down (Granite may show it in cents). If not, do not click Confirm; ring. Once you have clicked Confirm, never run that month again. Granite can withdraw the batch until 5:00 pm on Friday 8 January if the charge date is Monday 11 January." |
| 9        | Right once fault 6 is fixed; until then a second run lists everyone twice.                                                                                                                | Add: "Send it after Confirm, the same day. The five days' notice runs from the invoice date."                                                                                                                                                                                                                                           |
| End      | You cannot run it as often as you like, and the files are not made fresh (fault 6). run.log does not keep error messages.                                                                 | "**Before Confirm:** put it right, do step 4 again and write down the new numbers. **After Confirm:** do not run it; ring. Photograph any error on the screen. If you cannot finish today, any day up to Friday 8 January will do."                                                                                                     |

#### For Delia to decide

- **By Wednesday: who Opal rings on 4 January.** Kevin has no laptop, and the run sheet gives no name.

- **By Wednesday: the charge date.** Rules section 9 says invoice date plus five days. I have taken it as at least five days, then the next banking day.

- **By Wednesday: the usage discount.** Sections 1 and 5 say one for each account, so I have used that. Section 10 says only the day rate changes, but the old database did it by driver, so some accounts with two or more drivers will pay less than they are used to.

- **No hurry: the bills sent on 1 December.** Leaving the day rate aside, the old database charged 47 accounts \$395.49 more than the rules and 13 accounts \$102.70 less.

- **No hurry: member 29907.** Trips T885019 and T886082 were made on a number we have no member for. Neither program billed them.

#### What I could not test

I did not have Opal's PC, Excel (I used LibreOffice) or Granite's website, and December's files do not exist yet. Ask Granite whether a file can be uploaded as a trial and thrown away; the first real upload should not be the first one Opal sees.

## november\_trial\_workbook.xlsx

[Open the file](output/november_trial_workbook.xlsx) · Excel workbook, 72 KB

**Sheet: Accounts**

| November 2026: every account, three ways |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amounts are what the member pays after credit, in dollars. Blank means no invoice. Columns L to U split each difference by cause and add up to columns H and I. Filter column J to see only the accounts the program got wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Why the new program differs from the rules |   |   |   |   |
|   | Total |   |   | 52932.4 | 56804.7 | 52755.5 | 176.89 | 4049.24 |   |   | 170.54 | -222.25 | -83.43 | 315.8 | -3.77 |
| Account | Name | Plan on<br>1 Nov | Drivers | New program billed | Old database billed | Billing rules say | New program less rules | Old database less rules | New program is | Reason for any difference | Corrected trip missed | No end odometer | Clock change | Discount per driver | Rounding |
| 3002 | Victor Choudhury | Regular | 1 | 36.91 | 63.85 | 36.91 | 0 | 26.94 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$26.94). |   |   |   |   |   |
| 3006 | Mia Mohamed | Frequent | 1 | 0 | 0 | 0 | 0 | 0 | Right | All three agree: nothing to pay after credit. The program leaves 2 cents more credit than it should, because of rounding. |   |   |   |   |   |
| 3007 | Lucas Rai | Casual | 1 | 170.25 | 191.67 | 170.25 | 0 | 21.42 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$21.42). |   |   |   |   |   |
| 3011 | Martin Zhao | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3014 | Oliver Pelletier | Casual | 2 | 212.38 | 212.39 | 213.87 | -1.49 | -1.48 | Wrong | New program: trip T884174 ran through the clock change on 1 November and lost an hour (−\$8.58); usage discount worked out for each driver instead of the whole account (+\$7.10); half cents not rounded up (−\$0.01). Old database: trip T884174 lost an hour at the clock change (−\$8.58); usage discount … |   |   | -8.58 | 7.1 | -0.01 |
| 3017 | Jason Mayer | Casual | 1 | 92.6 | 105.2 | 92.6 | 0 | 12.6 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$12.60). |   |   |   |   |   |
| 3019 | Jenna Magnan | Regular | 1 | 12 | 12 | 12 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3022 | Henry Mitchell | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3026 | Kiran Gauthier | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3029 | Quinn Dufresne | Regular | 2 | 261.69 | 261.71 | 255.07 | 6.62 | 6.64 | Wrong | New program: usage discount worked out for each driver instead of the whole account (+\$6.64); half cents not rounded up (−\$0.02). Old database: usage discount worked out for each driver (+\$6.64). |   |   |   | 6.64 | -0.02 |
| 3031 | Emma Brooks | Casual | 1 | 144.2 | 150.71 | 144.2 | 0 | 6.51 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$6.51). |   |   |   |   |   |
| 3036 | Daniel Cote | Frequent | 1 | 46.69 | 46.7 | 46.7 | -0.01 | 0 | Cents out | New program: half cents not rounded up (−\$0.01). |   |   |   |   | -0.01 |
| 3038 | Elise Gagnon | Regular | 2 | 240.8 | 240.81 | 238.95 | 1.85 | 1.86 | Wrong | New program: usage discount worked out for each driver instead of the whole account (+\$1.86); half cents not rounded up (−\$0.01). Old database: usage discount worked out for each driver (+\$1.86). |   |   |   | 1.86 | -0.01 |
| 3040 | Corinne Lafayette | Regular | 1 | 600.07 | 706.97 | 600.07 | 0 | 106.9 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$106.90). |   |   |   |   |   |
| 3044 | Maya Young | Regular | 1 | 12 | 12 | 12 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3047 | Beth Dubois | Regular | 2 | 640.61 | 682.37 | 645.37 | -4.76 | 37 | Wrong | New program: trip T884172 ran through the clock change on 1 November and lost an hour (−\$6.02); usage discount worked out for each driver instead of the whole account (+\$1.33); half cents not rounded up (−\$0.07). Old database: a day rate for each calendar date, as before the new rule (+\$35.67); … |   |   | -6.02 | 1.33 | -0.07 |
| 3049 | Henry Mayer | Regular | 1 | 22.01 | 22.01 | 22.01 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3052 | Linh Walsh | Regular | 1 | 240.42 | 254.6 | 240.42 | 0 | 14.18 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$14.18). |   |   |   |   |   |
| 3057 | Jenna Webster | Frequent | 1 | 28 | 28 | 28 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3059 | Amir Allard | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. The program drops this account's \$6.15 credit. |   |   |   |   |   |
| 3061 | Abby Bhattarai | Regular | 2 | 219.25 | 219.27 | 216.47 | 2.78 | 2.8 | Wrong | New program: usage discount worked out for each driver instead of the whole account (+\$2.80); half cents not rounded up (−\$0.02). Old database: usage discount worked out for each driver (+\$2.80). |   |   |   | 2.8 | -0.02 |
| 3065 | Elise Hassan | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3067 | Margot Wright | Regular | 2 | 216.23 | 216.27 | 213.87 | 2.36 | 2.4 | Wrong | New program: usage discount worked out for each driver instead of the whole account (+\$2.40); half cents not rounded up (−\$0.04). Old database: usage discount worked out for each driver (+\$2.40). |   |   |   | 2.4 | -0.04 |
| 3070 | Alice Barrows | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3073 | Sarah Farrell | Casual | 2 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3078 | Camille Poirier | Casual | 1 | 58.49 | 58.51 | 58.51 | -0.02 | 0 | Cents out | New program: half cents not rounded up (−\$0.02). |   |   |   |   | -0.02 |
| 3079 | Beth Mohamed | Casual | 2 | 9.16 | 9.16 | 9.16 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3083 | Aaron Goodrich | Frequent | 2 | 264.6 | 284.37 | 264.63 | -0.03 | 19.74 | Cents out | New program: half cents not rounded up (−\$0.03). Old database: a day rate for each calendar date, as before the new rule (+\$19.74). |   |   |   |   | -0.03 |
| 3085 | Quinn Hoang | Frequent | 1 | 548.66 | 559.76 | 548.75 | -0.09 | 11.01 | Cents out | New program: half cents not rounded up (−\$0.09). Old database: a day rate for each calendar date, as before the new rule (+\$11.01). |   |   |   |   | -0.09 |
| 3089 | Gail Garrow | Casual | 2 | 121.63 | 194.46 | 131.73 | -10.1 | 62.73 | Wrong | New program: trip T884130 ran through the clock change on 1 November and lost an hour (−\$10.09); half cents not rounded up (−\$0.01). Old database: a day rate for each calendar date, as before the new rule (+\$62.73). |   |   | -10.09 |   | -0.01 |
| 3091 | Derek Griswold | Regular | 1 | 177.88 | 247.73 | 177.88 | 0 | 69.85 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$69.85). |   |   |   |   |   |
| 3096 | Mia Shea | Frequent | 1 | 219.09 | 242.28 | 219.12 | -0.03 | 23.16 | Cents out | New program: half cents not rounded up (−\$0.03). Old database: a day rate for each calendar date, as before the new rule (+\$23.16). |   |   |   |   | -0.03 |
| 3097 | Emma Choudhury | Casual | 3 | 36.19 | 36.2 | 36.2 | -0.01 | 0 | Cents out | New program: half cents not rounded up (−\$0.01). |   |   |   |   | -0.01 |
| 3101 | Walter Ghimire | Regular | 2 | 131.57 | 131.59 | 131.59 | -0.02 | 0 | Cents out | New program: half cents not rounded up (−\$0.02). |   |   |   |   | -0.02 |
| 3103 | Aaron Sherpa | Casual | 2 | 13.27 | 13.27 | 13.27 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3106 | Alice Young | Regular | 1 | 12 | 12 | 12 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3109 | Hugo Kaplan | Frequent | 1 | 234.64 | 234.65 | 234.65 | -0.01 | 0 | Cents out | New program: half cents not rounded up (−\$0.01). |   |   |   |   | -0.01 |
| 3112 | Ivy Baker | Regular | 2 | 1199.65 | 1254.4 | 1162.56 | 37.09 | 91.84 | Wrong | New program: corrected trip T885046 billed on the first version, not the one received last (+\$37.18); half cents not rounded up (−\$0.09). Old database: a day rate for each calendar date, as before the new rule (+\$91.84). | 37.18 |   |   |   | -0.09 |
| 3116 | Thérèse Khadka | Frequent | 1 | 40.91 | 40.93 | 40.93 | -0.02 | 0 | Cents out | New program: half cents not rounded up (−\$0.02). |   |   |   |   | -0.02 |
| 3120 | Harold Clement | Frequent | 2 | 217.73 | 217.75 | 217.75 | -0.02 | 0 | Cents out | New program: half cents not rounded up (−\$0.02). |   |   |   |   | -0.02 |
| 3121 | Old North End Food Shelf | Frequent | 4 | 484.42 | 484.52 | 469.52 | 14.9 | 15 | Wrong | New program: usage discount worked out for each driver instead of the whole account (+\$15.00); half cents not rounded up (−\$0.10). Old database: usage discount worked out for each driver (+\$15.00). |   |   |   | 15 | -0.1 |
| 3124 | Isaac Levesque | Frequent | 1 | 113.73 | 113.73 | 113.73 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3129 | Isaac Dao | Regular | 1 | 127.44 | 148.7 | 127.44 | 0 | 21.26 | Right | Old database: a day rate for each calendar date, as before the new rule (+\$21.26). |   |   |   |   |   |
| 3132 | Maeve Tuttle | Regular | 1 | 19.88 | 19.88 | 19.88 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3135 | Meera Webster | Regular | 1 | 125.95 | 125.95 | 125.95 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3138 | Jason Nguyen | Frequent | 2 | 61.19 | 61.2 | 61.2 | -0.01 | 0 | Cents out | New program: half cents not rounded up (−\$0.01). |   |   |   |   | -0.01 |
| 3140 | Margot Ellis | Regular | 1 | 98.72 | 98.73 | 98.73 | -0.01 | 0 | Cents out | New program: half cents not rounded up (−\$0.01). |   |   |   |   | -0.01 |
| 3142 | Renée Kimball | Regular | 1 | 159.1 | 159.1 | 159.1 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3147 | Rafael Ransom | Frequent | 1 | 132.86 | 132.86 | 132.86 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3148 | Jason Clement | Regular | 1 | 12 | 12 | 12 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3151 | Ines Greene | Frequent | 1 | 3 | 3 | 3 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3155 | Eric Nguyen | Regular | 1 | 56.52 | 56.52 | 56.52 | 0 | 0 | Right | All three agree. |   |   |   |   |   |
| 3157 | Asha Osman | Casual | 1 | 101.08 | 101.09 | 101.09 | -0.01 | 0 | Cents out | New program: half cents not rounded up (−\$0.01). |   |   |   |   | -0.01 |
| 3160 | Thérèse Sawyer | Casual | 1 |   |   |   | 0 | 0 | No invoice due | No trips and no monthly fee, so no invoice on any of the three. |   |   |   |   |   |
| 3165 | Thérèse Lachance | Casual | 1 | 524.65 | 567.52 | 524.67 | -0.02 | 42.85 | Cents out | New program: half cents not rounded up (−\$0.02). Old database: a day rate for each calendar date, as before the new rule (+\$42.85). |   |   |   |   | -0.02 |

… (376 more rows and more columns in the original file)

**Sheet: Tests**

| Tests run on the new program |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| "November run" (run N in the report) = python billrun.py --period 2026-11 --run-date 2026-12-04, starting with no out folder. "Made-up" rows were added to copies of the files. The program itself was not changed. |   |   |   |   |   |   |   |
| Tests were run on Linux with Python 3.13. Not tried: Opal's Windows PC, Microsoft Excel, Granite's website. |   |   |   | Passed | 18 of 44; failed 25 |   |   |
| No. | What was tested | Rule or source | What I did | Expected | Got | Result | Report item |
| 1 | Kevin's November figures can be repeated | Kevin's message | November run | 339 invoices, \$52,932.39 | 339 invoices, \$52,932.39, 326 cards | Pass |   |
| 2 | Every November invoice against the rules | Rules 1 to 8 | Worked out all 431 accounts separately from the rules document and compared each one (Accounts sheet) | 339 invoices, \$52,755.50, every account the same | 339 invoices, \$52,932.39. 188 right, 98 out by rounding only, 53 wrong for another reason | Fail | 8 to 11, A |
| 3 | The old database can be explained | Old export | Worked out the old bills from the same files, using the ways it differs from the rules | 340 invoices, \$56,804.74, every account and all 1,110 trips the same | All the same, to the cent | Pass |   |
| 4 | Starts on a PC with no time-zone data | Run sheet, introduction | Ran it with time-zone data removed, which is how Python from python.org comes on Windows | Runs | Stops at once: ZoneInfoNotFoundError: 'No time zone found with key America/New\_York' | Fail | 1 |
| 5 | Picks last month when run on 4 January | Run sheet step 4 | python billrun.py --run-date 2027-01-04 | billing 2026-12 | billing 2027-12. 0 trips billed, 308 invoices, \$5,898.50, then "Done." | Fail | 2 |
| 6 | Picks last month in other months | Run sheet step 4 | Same, with run dates 4 December 2026, 1 February, 1 March and 1 December 2027 | 2026-11, 2027-01, 2027-02, 2027-11 | 2026-11, 2027-01, 2027-02, 2027-11 | Pass |   |
| 7 | Old rates used for trips before 1 January | Rules 2 | November files with --period 2026-11 --run-date 2027-01-04 | \$52,932.39, the same as the November run | \$56,333.61. 327 accounts pay more, \$3,401.22 in all. Monthly and driver fees alone go from \$5,812 to \$6,339 | Fail | 3 |
| 8 | A December trip is priced at December rates | Rules 2 | Made-up trip, 10 December, 2 hours, 20 miles, Casual, car 01; --period 2026-12 --run-date 2027-01-04 | Time \$18.50, mileage \$7.30 | Time \$19.50, mileage \$7.70 | Fail | 3 |
| 9 | A trip over New Year is priced at the rates on the day it started | Rules 2 | Made-up trip, 31 December 9 pm to 1 January 1 am, 20 miles, Casual, car 01; --period 2027-01 --run-date 2027-02-01 | Time \$37.00, mileage \$7.30 | Time \$39.00, mileage \$7.70 | Fail | 3 |
| 10 | Both rate tables match the rules document | Rules 2 | Compared all 48 rates and fees and both extra driver fees in billrun.json with the Word tables | No differences | No differences | Pass |   |
| 11 | Charge date is a banking day | Granite 1 and 6; Rules 9 | Looked at charge\_date after a run dated 4 January 2027 | 20270111 (Monday) | 20270109 (Saturday) on all 327 rows, so the whole file would be returned | Fail | 4 |
| 12 | First invoice number is free | Granite 3; old export | Compared first\_invoice\_no with the last old invoice | 61205 or higher | 61204, which the old database used on 1 December for account 4292 | Fail | 5 |
| 13 | Running it twice changes nothing | Run sheet, last section | November run twice without clearing out | 339 register rows, 326 charges, \$52,932.26 | 678 register rows, 652 charges, \$105,864.52. Every card is there twice under two different invoice numbers | Fail | 6 |
| 14 | Running it again after a crash | Run sheet, last section | Blocked the charges file, as if it were open in Excel, then ran again normally | 339 register rows | The first run stops with an error after writing the register. The second run leaves 678 register rows | Fail | 6 |
| 15 | Credit left over is brought into the next month | Rules 7 | November run, then --period 2026-12 --run-date 2027-01-04 | November's credit is read | "no carry\_forward\_2026-11.csv". The file is written to out but looked for one folder up | Fail | 7 |
| 16 | Credit is kept for accounts with no invoice | Rules 7 and 9 | Compared out\\carry\_forward\_2026-11.csv with the balances worked out by hand | 22 accounts, \$809.24 | 13 accounts, \$526.97. Nine Casual accounts with no trips lose \$282.27 | Fail | 7 |
| 17 | Credit never takes an invoice below zero | Rules 7 | Looked at every November total | None below zero | None below zero; 13 invoices at zero, none of them in the charges file | Pass |   |
| 18 | Trips with no end odometer are billed and listed | Rules 4 and 9 | Looked for the six trips with a blank odo\_end in the November output | Time billed; six exceptions saying why | None billed and none listed. \$222.25 of time and tax missing, about \$401 with the miles | Fail | 8 |
| 19 | The last version received of a corrected trip is billed | Rules 1 | Compared the 12 trips that appear twice with received\_utc | 12 right | 7 right. Wrong: T884422, T884650, T885046, T885131, T885157. Five members overcharged \$170.54 | Fail | 9 |
| 20 | Usage discount is worked out for the account | Rules 1 and 5 | Compared the discount on every account with the rules | Account 4007: \$21.75 | Account 4007: \$0.00. 41 accounts overcharged, \$315.80 in all | Fail | 10 |
| 21 | Half a cent goes up | Rules 8 | Trip T885183: 1.5 hours at \$4.75 is \$7.125 | \$7.13 | \$7.12. Rounding changes 147 bills; net \$3.77 too little, 15 cents at most on one account | Fail | 11 |
| 22 | Charges file adds up to the total on screen | Rules 9; run sheet step 8 | Added up the amount column after the November run | \$52,932.39 | \$52,932.26. 13 rows are a cent short; invoice 61204 is \$36.91 but is charged 3690 | Fail | 11 |
| 23 | Trips through the autumn clock change | Rules 3 | Trip T884174, car unlocked 10:15 pm on 31 October, locked 3:04 am on 1 November | 6 hours, \$55.50 | 5 hours, \$46.25. 16 trips lose an hour; 13 accounts undercharged \$83.43 | Fail | A |
| 24 | Trips through the spring clock change | Rules 3 | Made-up trip, 13 March 2027 11 pm to 14 March 4 am, Regular, car 01 | 4 hours, \$27.60 | 5 hours, \$34.50 | Fail | A |
| 25 | Charges under 50 cents | Granite 1 | Made-up credit that leaves account 3019 owing \$0.30 | Not in the file, or held over | A row for 30 cents, which Granite would refuse. November's smallest real charge was \$3.00 | Fail | B |
| 26 | A driver who joins after the month ends | Rules 2 (does not say) | Made-up driver on account 3019, joined 2 January 2027; --period 2026-12 --run-date 2026-12-31 | No rule to test against | A \$4.00 December fee is charged for the new driver | For Delia | C |
| 27 | The other Granite rules | Granite 1 | Checked all 326 rows of the November charges file for reference, token, ZIP, amount, date and descriptor | No row refused | No row refused | Pass |   |
| 28 | Charges file after saving in a spreadsheet | Run sheet step 7 | Opened and saved the charges file in LibreOffice | Unchanged | All 326 card tokens cut to 15 digits and all 326 ZIPs lose their first 0. Every row would be refused | Fail | Run sheet 7 |
| 29 | Trips file after saving in a spreadsheet | Run sheet step 1 | Opened and saved trips.csv in LibreOffice, then ran November | \$52,932.39 | Car 01 becomes 1. 382 trips go to exceptions and the total drops to \$37,024.57 | Fail | Run sheet 1 |
| 30 | The command for another month | Run sheet step 4 | python billrun.py --month 2026-11 | Bills November | error: unrecognized arguments: --month 2026-11. The right word is --period | Fail | Run sheet 4 |
| 31 | Credits sheet saved as an ordinary Windows CSV | Run sheet step 3 | Made-up credit with a long dash in the reason, saved in Windows encoding | Runs | Stops with UnicodeDecodeError. Works if saved as CSV UTF-8 | Fail | Run sheet 3 |
| 32 | Errors are kept in run.log | Run sheet, last section | Read run.log after the failed run above | The error is there | The error is only on the screen. run.log just stops | Fail | Run sheet, end |
| 33 | Trips belong to the month they end, Burlington time | Rules 1 | 15 trips that end in one month in UTC and another in Burlington; 13 that start in October | All in the right month | All in the right month | Pass |   |
| 34 | Plan on the day the trip started | Rules 2 | 22 trips made on a plan the account has since left | Earlier plan's rates | Earlier plan's rates on all 22 | Pass |   |
| 35 | Monthly and extra driver fees | Rules 2 | Compared both fees on every account, including 14 that opened or changed plan in November | No differences | No differences | Pass |   |
| 36 | 24-hour day rate | Rules 3 | Made-up Regular trips, car 01: 26 hours; exactly 24 hours | \$71.00; \$58.00 | \$71.00; \$58.00 | Pass |   |
| 37 | Quarter hours and the half-hour minimum | Rules 3 | Made-up Regular trips, car 01: 5 minutes; 45 minutes; 45 minutes and 1 second | 0.50, 0.75 and 1.00 hours | 0.50, 0.75 and 1.00 hours | Pass |   |
| 38 | Tax-exempt accounts | Rules 6 | Looked at the seven accounts marked Y or y | No tax | No tax | Pass |   |
| 39 | Accounts with nothing to bill | Rules 9 | 92 accounts with no trips and no monthly fee | No invoice | No invoice | Pass |   |
| 40 | Members and cars not on file | Rules 9 | Member 29907 (trips T885019 and T886082); made-up trip in car 26 | On the exceptions list with the reason | On the list with the reason. The old database did not bill member 29907 either | Pass |   |
| 41 | Trip lines add up to the register | Rules 9 | Compared time and mileage on every invoice | No differences | No differences | Pass |   |
| 42 | This list of faults is complete | All | Put every fault right in a private copy (not handed over), then repeated the November run | Same as the rules on all 339 invoices and all 22 credit balances | All the same: \$52,755.50. Leaving out the clock change only: \$52,672.07. With the paper-log miles typed into trips.csv: \$52,934.09 | Pass | Retest |
| 43 | Old bills could be charged through Granite's new format | Granite 1 | Matched the old November invoices to card token and ZIP in accounts.csv and checked each row | Every row acceptable | 327 rows, \$56,804.74, every row acceptable | Pass | Fallback |
| 44 | Settings that could stand in for items 3, 4, 5 and 7 | Kevin's files | In a copy: 2027 rates from 2027-02-01, notice\_days 7, first\_invoice\_no 61205, right credit file beside the program; --period 2026-12 --run-date 2027-01-04 | December rates, charge date 20270111, first number 61205, credit used | All four right | Pass | If time runs out |

**Sheet: Why totals differ**

| Why the November totals differ |   |   |   |
|---|---|---|---|
| 1. From the rules to the new program | Dollars | Accounts | Note |
| Billing rules say | 52755.5 | 339 | From the files as they stand, before paper-log miles |
| Corrected trips billed on the first version | 170.54 | 5 | 5 trips |
| Trips with no end odometer left off | -222.25 | 6 | 6 trips; time only, before miles |
| Hour lost at the clock change on 1 November | -83.43 | 13 | 16 trips; 13 of them on accounts whose bill changed. Next clock change: 14 March 2027 |
| Usage discount per driver instead of per account | 315.8 | 41 | Accounts with two or more drivers |
| Half cents not rounded up | -3.77 | 147 | Never more than 15 cents on an account |
| New program billed | 52932.4 | 339 | Agrees with Kevin's run |
| 2. From the rules to the old database | Dollars | Accounts | Note |
| Billing rules say | 52755.5 | 339 |   |
| Day rate for each calendar date (the old rule) | 3577.87 | 90 | Not a mistake: the new day rate starts with the new program |
| Plan held on 30 November used for the whole month | 2.07 | 12 | Accounts that opened or changed plan in November |
| Hour lost at the clock change on 1 November | -47.98 | 8 | Five more accounts had such a trip, but the old day rate hid the lost hour |
| Usage discount per driver instead of per account | 338.7 | 43 | Same mistake as the new program |
| Miles from the paper log | 178.58 | 6 | Correctly added by hand; see columns V and W of Accounts |
| Old database billed | 56804.7 | 340 | Agrees with the export of 1 December |
| 3. Kevin's gap: from the old database to the new program | Dollars | Accounts | Note |
| Old database billed | 56804.7 |   |   |
| New day rate | -3577.87 |   | The part that was meant |
| Six trips with no end odometer, with their miles | -400.83 |   | Not meant: these trips were never billed |
| Five corrected trips | 170.54 |   | Not meant: members overcharged |
| Plan change dates | -2.07 |   | New program is right |
| Discount and clock change | -58.35 |   | Both programs have these two faults; the effect varies with the other charges on the bill |
| Rounding | -3.77 |   | Not meant |
| New program billed | 52932.4 |   | Agrees with line 10 |
| Where one account has several causes, they were worked out in the order listed, so each figure is the extra effect of that cause. |   |   |   |
| 4. How close the new program is | Dollars | Accounts | Note |
| Right to the cent | 0 | 188 |   |
| Out by rounding only | -1.95 | 98 |   |
| Wrong for another reason | 178.84 | 53 |   |
| No invoice due | 0 | 92 |   |

**Sheet: Credit for December**

| Credit to bring into December |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| October balance plus November credits, less what the old database used on 1 December. These are the figures carry\_forward\_2026-11.csv should hold (columns A and B of this table). |   |   |   |   |   |   |
| Kevin should check them against the balances in the old database before he loads them. |   |   |   |   |   |   |
| Account | Credit to bring in | Name | Opening + November credits | Used on 1 December | What the new program carried | Note |
| 3006 | 73.68 | Mia Mohamed | 131.83 | 58.15 | 73.7 | Rounding |
| 3059 | 6.15 | Amir Allard | 6.15 | 0 | 0 | Dropped: the account had no November invoice |
| 3242 | 13 | Camille Wilder | 25 | 12 | 13 |   |
| 3337 | 3 | Ian Hale | 15 | 12 | 3 |   |
| 3375 | 25 | Priya Silver | 25 | 0 | 0 | Dropped: the account had no November invoice |
| 3469 | 25 | Maeve Magnan | 25 | 0 | 0 | Dropped: the account had no November invoice |
| 3482 | 86.47 | Phoebe Stone | 114.47 | 28 | 86.47 |   |
| 3497 | 130.06 | Corinne Davies | 142.06 | 12 | 130.06 |   |
| 3586 | 13 | Margot Simard | 25 | 12 | 13 |   |
| 3594 | 13 | Rosa Bhattarai | 25 | 12 | 13 |   |
| 3685 | 2.05 | Walter Chamberlain | 39.78 | 37.73 | 2.05 |   |
| 3709 | 48.75 | Noah Choudhury | 48.75 | 0 | 0 | Dropped: the account had no November invoice |
| 3715 | 40 | Dana Bouchard | 40 | 0 | 0 | Dropped: the account had no November invoice |
| 3723 | 8 | Thérèse Choudhury | 20 | 12 | 8 |   |
| 3852 | 127.18 | Chloe Dubois | 139.18 | 12 | 127.18 |   |
| 4094 | 48.67 | Rachel Benoit | 76.67 | 28 | 48.67 |   |
| 4144 | 25 | Owen Stearns | 25 | 0 | 0 | Dropped: the account had no November invoice |
| 4182 | 4.88 | Marcel Mitchell | 25.98 | 21.1 | 4.89 | Rounding |
| 4216 | 50 | Abby McAllister | 50 | 0 | 0 | Dropped: the account had no November invoice |
| 4228 | 25 | Henry Zhao | 25 | 0 | 0 | Dropped: the account had no November invoice |
| 4256 | 3.95 | Zoe Ibrahim | 19.95 | 16 | 3.95 |   |
| 4277 | 37.4 | Yusuf Zhao | 37.4 | 0 | 0 | Dropped: the account had no November invoice |
| Total | 809.24 |   | 1082.22 | 272.98 | 526.97 |   |
