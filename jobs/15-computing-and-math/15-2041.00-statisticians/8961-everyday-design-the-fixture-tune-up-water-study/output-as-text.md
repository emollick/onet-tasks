# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fixture\_TuneUp\_Evaluation\_Plan.docx

[Open the file](output/Fixture_TuneUp_Evaluation_Plan.docx) · Word document, 146 KB

| **Application**  | WMF-2026-037 (Form EV-02)                                                                               | **Plan date**       | June 26, 2026                                |
|------------------|---------------------------------------------------------------------------------------------------------|---------------------|----------------------------------------------|
| **Grantee**      | Punahele Property Management                                                                            | **Program officer** | Helen Nunez, Wai Mālama Fund                 |
| **Program lead** | Alan Murphy, Director of Operations                                                                     | **Evaluator**       | Linh Dixon, Kewalo Energy & Water Evaluation |
| **Attachment**   | Punahele_Property_Groups_and_Sample_Size.xlsx (site list, groups, random draw, sample size, past bills) |                     |                                              |

#### Summary

Punahele wants to know whether a fixture tune-up (new toilet flappers, new aerators and drip repairs in every unit) cuts a property’s water use by at least 5%. If it does, Punahele will keep doing it.

- **Who takes part.** 52 properties. A random draw picked 26 to be tuned up in August and September 2026. The other 26 wait until June 2027.

- **How long.** We compare the two groups’ water bills for October 2026 through March 2027, allowing for what each property used from June 2025 through May 2026.

- **Is it big enough?** Yes. Past bills show we need 48 properties. With 52, there is an 84% chance of detecting a true 5% saving. The Fund asks for at least 80%.

- **Budget.** The first group has 2,020 units and costs \$92,920 of the \$110,400 service budget.

- **What the answer will look like.** One percentage, with a margin of about 3 points either way. A saving of 8% or more, or none at all, should give a clear answer. A saving close to 5% may not, and Section 6 says what happens then.

The report is due to the Fund and Punahele’s board on May 28, 2027.

#### 1. Question and main measure (EV-02 item 3.1)

**Question.** Over the six months after the crews finish, how much less water do tuned-up properties use than they would have used without the tune-up?

**Main measure.** Metered water use in gallons per unit per day, October 2026 through March 2027. For each property:

> total Kgal on all its meters × 1,000 ÷ days covered by the bills ÷ number of units

Dividing by days matters because bills run from 26 to 33 days. The measure covers everything on the meter, including irrigation, laundry and cooling towers, since Punahele’s 5% is a share of the whole property’s water. It also counts units the crews cannot get into. In the trial run that was 7 of 90.

**Secondary measures.** These add context and do not decide the result.

- Gallons saved per unit per day, from the same comparison done in gallons. This gives the total water saved.

- Toilet, faucet and leak work orders per 100 units per month, from the work order log.

#### 2. Sites (item 3.2)

Punahele’s list has 62 entries. Hokulele Towers I and II share one meter, so they count as one property and get the tune-up together. Nine others are left out, which leaves 52.

Table 1. Properties left out

| **Property**                                 | **Why it is left out**                                                                         |
|----------------------------------------------|------------------------------------------------------------------------------------------------|
| Auhea Lane Apts, Lantana Court, Puuhonu Apts | New accounts with 5 to 9 months of bills. The study needs a full year of past use.             |
| Iwalani Apts, Mokihana Manor                 | Already tuned up in the March and April 2026 trial run.                                        |
| Kalaunu Heights                              | A full repipe from September 2026 to about February 2027 would change its water use by itself. |
| Kilihune Plaza                               | Shops and offices. It has no dwelling units.                                                   |
| Kulaiwi Homes                                | Residents have their own water accounts, so there are no bills to measure.                     |
| Olomea Apts                                  | Leaves Punahele’s management on December 31, 2026, halfway through the measurement.            |

Some properties have odd bills but stay in. Laulima Apts had a broken lateral, so its November and December 2025 bills are left out of its past use. Maile Circle’s one 62-day bill is spread over its 62 days. Kolohala Terrace and Nehe Gardens joined in 2024 and have the full year we need. The meter swap at Kamani Point and the pool leak at Wailele Court came before the past-use year. The attached list covers each one.

#### 3. Comparison group (item 3.3)

Water use goes up and down for many reasons, so a simple before-and-after look would mislead. Figure 1 shows what happened at the 52 properties over a recent period with no tune-ups. Twenty of them moved by 5% or more on their own.

Figure 1. Change in water use with no tune-up: October 2025–March 2026 against June 2024–May 2025

(picture: Bar chart of the change in water use at 52 properties with no tune-up, from about minus 15 percent to plus 12 percent. Dashed lines mark plus and minus 5 percent.)

We therefore compare the tuned-up properties with similar ones that wait. Chance decides which is which. Whole properties are drawn, not units, because the crews and the water meters both work building by building.

##### How the draw was done

1.  Sort the 52 properties by size band (up to 62 units, 63 to 100, over 100). Within each band, sort by past use per unit, June 2025 through May 2026, from low to high.

2.  Take them four at a time. This makes 13 blocks of four properties that are alike in size and water use.

3.  Give each property a random number, in that order, from the Park-Miller generator: new number = remainder of (16807 × previous number) ÷ 2147483647. The seed is **2026037**, the application number.

4.  In each block, the two lowest numbers go now and the other two wait.

With these blocks, no possible draw puts more than 2,319 units in the first group, so the 2,400-unit budget holds. The “Random draw” sheet repeats every step with live formulas. Two earlier trial draws, made while the blocks were being worked out, were not used, and that sheet says why. The rule was then fixed and this draw was run once.

Table 2. The two groups before the program

|                                            | **Go now** | **Wait** |
|--------------------------------------------|------------|----------|
| Properties                                 | 26         | 26       |
| Units                                      | 2,020      | 2,104    |
| Average past use, gallons per unit per day | 184.5      | 185.7    |
| Rental properties                          | 10         | 10       |
| Irrigation on the meter                    | 13         | 9        |
| Cooling tower on the meter                 | 4          | 5        |
| Common laundry                             | 14         | 8        |

#### 4. Number of sites (item 3.4)

The number needed depends on how much a property’s water use shifts on its own. We measured that with a dry run on Punahele’s bills, set up like the real study but one year earlier: past use from June 2024 through May 2025, result from October 2025 through March 2026.

Table 3. Figures used

| **Figure**                                                         | **Value** | **Where it comes from**       |
|--------------------------------------------------------------------|-----------|-------------------------------|
| Smallest saving that matters                                       | 5%        | Punahele’s board              |
| Significance level, two-sided                                      | 5%        | Fund requirement              |
| Spread after allowing for past use (standard deviation, log scale) | 0.0585    | Dry run, 52 properties        |
| Same, also allowing for block                                      | 0.0604    | Dry run, 52 properties        |
| **Spread used for planning**                                       | **0.061** | The larger figure, rounded up |
| Properties needed for 80% power                                    | 48        | 24 in each group              |
| Power with 52 properties                                           | 84%       | 26 in each group              |

Figure 2. Chance of detecting a true 5% saving, by number of properties

(picture: Line chart. Power rises with the number of properties, reaching 81 percent at 48 and 84 percent at 52. A dashed line marks the required 80 percent.)

We use all 52 so that the study can lose up to four and still reach 80%. Two checks on these figures:

- We repeated the draw 20,000 times on the dry-run bills with a 5% saving written in. The analysis in Section 6 found it 84% of the time. With no saving written in, it gave a false alarm 5% of the time, as it should.

- Over eight past periods the spread ran from 0.050 to 0.060 with blocks. If it rose to 0.065, or if the saving itself varied widely between properties (standard deviation of 3 points), power would be about 79%.

#### 5. Period (item 3.5)

| **Period**          | **Months**                    | **Why**                                                                              |
|---------------------|-------------------------------|--------------------------------------------------------------------------------------|
| Past use (baseline) | June 2025 – May 2026          | The latest full year. The bills are already in hand, so these figures cannot change. |
| Tune-ups            | August 3 – September 25, 2026 | Not measured.                                                                        |
| Result              | October 2026 – March 2027     | The six full months after the crews finish.                                          |

March is the last month that fits. Bills arrive about three weeks after the month ends, so April’s would come around May 21, a week before the report is due. A longer period would also add little. In past bills, the spread was the same for six, seven and eight months, because properties differ from year to year more than from month to month.

The result covers October through March only. It will not show summer savings or how long the parts last.

#### 6. Main analysis (item 3.6)

We use one regression, with each property counting once and equally:

> ln(result) = block + b × ln(past use) + d × (1 if go now, 0 if wait) + error

“Result” and “past use” are gallons per unit per day. The model is fitted by ordinary least squares with a separate term for each of the 13 blocks. **The saving is 100 × (1 − e^d) percent.** Its 95% confidence interval comes from the t distribution (37 degrees of freedom if all 52 properties remain), converted to a percentage the same way. The test is two-sided at 5%.

Every property is counted in the group it was drawn into, whatever happens later. The report will give the result in this form (the numbers are invented): “Tune-ups cut water use by 6.5% (95% confidence interval 3.2% to 9.7%).”

Three checks will be reported next to the main result and will not replace it: leaving every leak month in; adding irrigation and laundry type, where the draw left the groups uneven; and a test that repeats the random draw many times instead of using the t distribution.

##### How the result leads to a decision

Finding that the tune-up saves something is not the same as showing it saves 5%. Punahele’s rule is to continue at 5% or more, so we apply it to the best estimate and say how sure we are.

Table 4. Reading the result

| **Result**                                                  | **What the report will say**                                                                                       |
|-------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Best estimate is 5% or more, and the interval is above zero | **Keep.** The tune-up meets Punahele’s mark.                                                                       |
| Anything else where the interval includes 5%                | **Not settled.** Punahele’s default is to stop, but the report will state that a 5% saving has not been ruled out. |
| Whole interval is below 5%                                  | **Clear stop.** The saving is smaller than 5%.                                                                     |

Table 5. How likely each reading is

| **If the true saving is** | **Keep** | **Not settled** | **Clear stop** |
|---------------------------|----------|-----------------|----------------|
| 0%                        | under 1% | 16%             | 84%            |
| 3%                        | 11%      | 68%             | 21%            |
| 5%                        | 50%      | 48%             | 2%             |
| 7%                        | 90%      | 10%             | under 1%       |
| 8%                        | 97%      | 3%              | under 1%       |

If the true saving is exactly 5%, the best estimate is as likely to land below 5% as above it. More properties would narrow the margin, but all the suitable ones are already in.

#### 7. Things that may go wrong (item 3.7)

| **If this happens**                                    | **We do this**                                                                                                                                                                                                                                                                    |
|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A reading is estimated                                 | In the middle of a period, nothing, because the next actual reading corrects it. At the start or end, we count only the time between actual readings. Of 1,745 past bills, 28 were estimated.                                                                                     |
| A bill is missing or covers two months                 | We divide total use by the total days covered.                                                                                                                                                                                                                                    |
| A supply line, pool or irrigation system breaks        | The months affected are left out if a written repair record shows the break. The same rule applies to both groups, and the list of months is closed before the groups are compared. Toilet, faucet and in-unit leaks are never left out, because they are what the program fixes. |
| Crews cannot get into a unit                           | They make two passes and log it. The unit still counts. The report gives the share of units entered.                                                                                                                                                                              |
| A property is served late or not at all                | It stays in the go-now group and the result months do not move. No property is swapped in for it.                                                                                                                                                                                 |
| A waiting property gets new flappers or aerators early | It stays in the waiting group and is reported. Normal repairs go on everywhere, but there should be no building-wide replacement at waiting properties before April 1, 2027.                                                                                                      |
| A property starts other major water work               | It stays in, and the report names it.                                                                                                                                                                                                                                             |
| A property leaves, or bills stop                       | It is used if at least four of the six result months are usable. If not, it is dropped and reported.                                                                                                                                                                              |
| Unit counts change                                     | We use the June 2026 counts throughout.                                                                                                                                                                                                                                           |

#### 8. Early results and changes to the plan (sections 4 and 5)

There will be no early look. Vincent Harper collects the bills as usual, but nobody compares the groups until the March 2027 bills are in. Any change to this plan goes to Helen Nunez in writing, with the date and reason, before results are analyzed. The final report will list every change.

#### 9. Timetable and responsibilities (item 3.8)

| **Date**                         | **What happens**                                                                                                                                                      | **Who**                       |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| July 1, 2026                     | Plan and site list go to the Fund                                                                                                                                     | Alan Murphy                   |
| July 22, 2026                    | Fund confirms the award. Property list goes to the crews and site managers                                                                                            | Alan Murphy, Layla Williamson |
| August 3 – September 25, 2026    | Tune-ups at the 26 go-now properties, in any order. 2,020 units is about 32 of the 38 crew days, which leaves 6 for second passes. Log the date and the units entered | Layla Williamson              |
| October 1, 2026 – March 31, 2027 | Result months. No building-wide fixture work at waiting properties                                                                                                    | Layla Williamson              |
| By April 16, 2027                | Work order log and repair records sent. List of break months closed                                                                                                   | Layla Williamson, Linh Dixon  |
| About April 21, 2027             | All bills from June 2026 through March 2027 sent, in the same layout as before                                                                                        | Vincent Harper                |
| By May 14, 2027                  | Analysis done and draft report sent to Punahele                                                                                                                       | Linh Dixon                    |
| May 28, 2027                     | Report to the Fund and the board                                                                                                                                      | Alan Murphy, Linh Dixon       |
| June 2027                        | Waiting properties start                                                                                                                                              | Layla Williamson              |

## Punahele\_Property\_Groups\_and\_Sample\_Size.xlsx

[Open the file](output/Punahele_Property_Groups_and_Sample_Size.xlsx) · Excel workbook, 103 KB

**Sheet: Property list**

| Fixture tune-ups: which properties go now and which wait |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Application WMF-2026-037. Groups were set by a random draw (see the Random draw sheet). Please do not swap properties between groups. |   |   |   |   |   |   |   |   |   |   |   |
| Group |   | Study properties | Units | Cost at \$46 a unit | Crew days at 65 units a day |   |   |   |   |   |   |
| Go now (Aug 3 - Sept 25, 2026) |   | 26 | 2020 | 92920 | 31.0769 |   |   |   |   |   |   |
| Wait (June 2027) |   | 26 | 2104 |   |   |   |   |   |   |   |   |
| Not in study |   | 9 | 427 |   |   |   |   |   |   |   |   |
| Budget and crew limit |   |   | 2400 | 110400 | 38 |   |   |   |   |   |   |
| Hokulele Towers I and II count as one study property. Units for "Not in study" include the 18 commercial units at Kilihune Plaza. |   |   |   |   |   |   |   |   |   |   |   |
| Size band: 1 = up to 62 units, 2 = 63 to 100, 3 = over 100. Past use = June 2025 to May 2026. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Property | Area | Type | Units | Group | Tune-up date | Size band | Block | Past use (gal per unit per day) | Why left out, or how it is handled | Note on your property list |
| PH-101 | Aalii Court | Kalihi | Condo (AOAO) | 109 | Go now | Aug 3 - Sept 25, 2026 | 3 | 13 | 192.158 |   |   |
| PH-102 | Ainahau Gardens | Waipahu | Condo (AOAO) | 45 | Go now | Aug 3 - Sept 25, 2026 | 1 | 3 | 180.349 |   |   |
| PH-104 | Alaula Place | Pearl City | Condo (AOAO) | 107 | Go now | Aug 3 - Sept 25, 2026 | 3 | 11 | 136.515 |   |   |
| PH-108 | Hala Tree Apts | Kailua | Condo (AOAO) | 45 | Go now | Aug 3 - Sept 25, 2026 | 1 | 3 | 180.024 |   |   |
| PH-111 | Hale Makamae | Kalihi | Condo (AOAO) | 43 | Go now | Aug 3 - Sept 25, 2026 | 1 | 4 | 217.984 |   |   |
| PH-112 | Hale Olona | Pearl City | Condo (AOAO) | 30 | Go now | Aug 3 - Sept 25, 2026 | 1 | 5 | 263.927 |   |   |
| PH-116 | Hokulele Towers I | Salt Lake | Condo (AOAO) | 72 | Go now | Aug 3 - Sept 25, 2026 | 3 | 12 | 172.531 | Counted with Towers II as one property of 136 units, because they share a meter. | Towers I and II share one water meter. Bills come under PH-116. |
| PH-117 | Hokulele Towers II | Salt Lake | Condo (AOAO) | 64 | Go now | Aug 3 - Sept 25, 2026 | 3 | 12 | 172.531 | Counted with Towers I (PH-116). Both towers must be tuned up together. | No separate meter, see Towers I (PH-116). |
| PH-118 | Hoomaha Gardens | Kalihi | Condo (AOAO) | 80 | Go now | Aug 3 - Sept 25, 2026 | 2 | 6 | 142.157 |   |   |
| PH-119 | Ilima Ridge | Hawaii Kai | Condo (AOAO) | 65 | Go now | Aug 3 - Sept 25, 2026 | 2 | 8 | 178.318 |   |   |
| PH-122 | Kakalina Place | Liliha | Rental | 190 | Go now | Aug 3 - Sept 25, 2026 | 3 | 13 | 275.443 |   |   |
| PH-125 | Kaulana Court | Hawaii Kai | Rental | 53 | Go now | Aug 3 - Sept 25, 2026 | 1 | 1 | 157.645 |   |   |
| PH-126 | Kiawe Grove | Moiliili | Condo (AOAO) | 103 | Go now | Aug 3 - Sept 25, 2026 | 3 | 11 | 162.888 |   |   |
| PH-132 | Kumulani Apts | Waipahu | Condo (AOAO) | 60 | Go now | Aug 3 - Sept 25, 2026 | 1 | 2 | 165.473 |   |   |
| PH-137 | Liko Place | Makiki | Rental | 51 | Go now | Aug 3 - Sept 25, 2026 | 1 | 4 | 202.561 |   |   |
| PH-138 | Lokelani Arms | Makiki | Rental | 79 | Go now | Aug 3 - Sept 25, 2026 | 2 | 8 | 178.498 |   |   |
| PH-139 | Maile Circle | Kaneohe | Condo (AOAO) | 84 | Go now | Aug 3 - Sept 25, 2026 | 2 | 7 | 170.853 | The 62-day Jul-Aug 2025 bill is spread over its 62 days. | Meter couldn't be read Jul 2025 (car parked on box), so one long bill in Aug. |
| PH-140 | Makani Vista | Makiki | Condo (AOAO) | 96 | Go now | Aug 3 - Sept 25, 2026 | 2 | 6 | 109.475 |   |   |
| PH-141 | Manu Kai Apts | Aiea | Condo (AOAO) | 63 | Go now | Aug 3 - Sept 25, 2026 | 2 | 10 | 238.269 |   |   |
| PH-142 | Melia Court | Liliha | Condo (AOAO) | 22 | Go now | Aug 3 - Sept 25, 2026 | 1 | 1 | 146.256 |   |   |
| PH-145 | Naupaka Shores | Moiliili | Rental | 61 | Go now | Aug 3 - Sept 25, 2026 | 1 | 5 | 236.988 |   |   |
| PH-146 | Nehe Gardens | Salt Lake | Condo (AOAO) | 82 | Go now | Aug 3 - Sept 25, 2026 | 2 | 10 | 218.679 | Has a full past-use year. | Bills start 9/2024 when we took over. |
| PH-147 | Nohea Terrace | McCully | Rental | 60 | Go now | Aug 3 - Sept 25, 2026 | 1 | 2 | 169.635 |   |   |
| PH-151 | Pikake Terrace | Moiliili | Rental | 67 | Go now | Aug 3 - Sept 25, 2026 | 2 | 9 | 192.639 |   |   |
| PH-154 | Pua Kenikeni Court | Aiea | Rental | 64 | Go now | Aug 3 - Sept 25, 2026 | 2 | 7 | 153.859 |   |   |
| PH-157 | Royal Poinciana Apts | Wahiawa | Rental | 129 | Go now | Aug 3 - Sept 25, 2026 | 3 | 12 | 166.667 | No effect on the study. | Roof redone 2025. |
| PH-159 | Uluwehi Village | Kalihi | Rental | 96 | Go now | Aug 3 - Sept 25, 2026 | 2 | 9 | 188.069 |   | Two meters (mauka and makai). |
| PH-103 | Akulikuli Terrace | Kalihi | Condo (AOAO) | 153 | Wait | June 2027 | 3 | 13 | 229.424 |   |   |
| PH-105 | Anuenue Villas | Kalihi | Rental | 26 | Wait | June 2027 | 1 | 3 | 186.738 |   |   |
| PH-107 | Awapuhi Manor | Makiki | Condo (AOAO) | 63 | Wait | June 2027 | 2 | 9 | 191.824 |   |   |
| PH-109 | Hale Iiwi | Aiea | Condo (AOAO) | 72 | Wait | June 2027 | 2 | 7 | 146.978 |   |   |
| PH-110 | Hale Kahiko | Liliha | Rental | 53 | Wait | June 2027 | 1 | 1 | 136.406 |   |   |
| PH-113 | Hau Street Apts | Hawaii Kai | Condo (AOAO) | 181 | Wait | June 2027 | 3 | 13 | 251.351 |   |   |
| PH-114 | Hibiscus Arms | Makiki | Rental | 68 | Wait | June 2027 | 2 | 9 | 210.141 | Jun 2025 left out of past use: the May 2025 reading was estimated, so June includes a catch-up. |   |
| PH-115 | Hinahina Court | McCully | Condo (AOAO) | 52 | Wait | June 2027 | 1 | 5 | 334.234 | No effect on the study. | Elevator work summer 2026, no water impact. |
| PH-121 | Kahiau Villas | Pearl City | Rental | 47 | Wait | June 2027 | 1 | 4 | 187.982 |   |   |
| PH-124 | Kamani Point | Salt Lake | Condo (AOAO) | 136 | Wait | June 2027 | 3 | 12 | 177.861 | Meter swap was before the past-use year, so it has no effect. | Meter swapped out by the utility Oct 2024. |
| PH-128 | Koa Bluff | Aiea | Rental | 67 | Wait | June 2027 | 2 | 8 | 185.272 |   |   |
| PH-129 | Kolohala Terrace | McCully | Rental | 96 | Wait | June 2027 | 2 | 10 | 221.198 | Has a full past-use year. | Bills start 8/2024 when we took over. |
| PH-130 | Kukui Landing | Liliha | Condo (AOAO) | 98 | Wait | June 2027 | 2 | 7 | 157.434 | Stays in. Monthly use fell 28% from early 2024 to early 2026 with no note. Worth asking the site manager why. |   |
| PH-134 | Laukahi Gardens | Moiliili | Condo (AOAO) | 26 | Wait | June 2027 | 1 | 3 | 173.444 |   |   |
| PH-135 | Laulima Apts | Waipahu | Condo (AOAO) | 56 | Wait | June 2027 | 1 | 2 | 160.949 | Nov and Dec 2025 left out of past use because of the broken lateral. | Broken lateral Nov-Dec 2025, repaired 12/19/25. |
| PH-136 | Lehua Crest | Pearl City | Condo (AOAO) | 51 | Wait | June 2027 | 1 | 5 | 249.438 |   |   |
| PH-143 | Milo Grove | Kaneohe | Condo (AOAO) | 67 | Wait | June 2027 | 2 | 6 | 142.078 |   |   |
| PH-148 | Ohai Place | Salt Lake | Condo (AOAO) | 28 | Wait | June 2027 | 1 | 1 | 122.547 |   |   |
| PH-150 | Palapalai Court | Liliha | Condo (AOAO) | 107 | Wait | June 2027 | 3 | 11 | 164.296 |   |   |
| PH-152 | Pohinahina Apts | Kailua | Condo (AOAO) | 99 | Wait | June 2027 | 2 | 10 | 244.694 |   |   |
| PH-153 | Pomaikai Villas | Makiki | Rental | 47 | Wait | June 2027 | 1 | 4 | 195.337 |   |   |
| PH-155 | Puakea Heights | Kailua | Rental | 152 | Wait | June 2027 | 3 | 12 | 165.862 |   |   |
| PH-158 | Tiare Garden Apts | Moiliili | Condo (AOAO) | 82 | Wait | June 2027 | 2 | 6 | 145.642 |   |   |

… (12 more rows in the original file)

**Sheet: Sample size**

| How many properties are needed |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. Everything else recalculates. |   |   |   |   |
| Inputs |   |   |   |   |
| Smallest saving that matters | 0.05 | From Punahele |   |   |
| Significance level, two-sided | 0.05 | Fund requirement |   |   |
| Power needed | 0.8 | Fund requirement |   |   |
| Spread used for planning (standard deviation, log scale) | 0.061 | The larger of the two measured figures below, rounded up |   |   |
| measured, adjusting for past use only | 0.0585 | From your bills, see Past-use figures |   |   |
| measured, adjusting for past use and block | 0.0604 | From your bills, see Past-use figures |   |   |
| Study properties available | 52 |   |   |   |
| Results |   |   |   |   |
| Properties needed, both groups together | 48 | First row in the table below that reaches the power needed. Half go now, half wait. |   |   |
| Power with all available properties | 0.8427 |   |   |   |
| Standard error of the result (log scale) | 0.0169 |   |   |   |
| 95% range if the result is 5.0%: low end | 0.0169 | The margin is about 3 points either way. |   |   |
| 95% range if the result is 5.0%: high end | 0.082 |   |   |   |
| Method: two equal groups compared on the log of water use, adjusting for past use and block. Power = NORMSDIST( -LN(1 - saving) / SE - t ), |   |   |   |   |
| where SE = spread x SQRT(4 / properties) and t has (properties - blocks - 2) degrees of freedom. The exact noncentral-t figures are within 1 point of these. |   |   |   |   |
| Power by number of properties and spread |   |   |   |   |
| Properties, both groups | Go now | Power at planning spread | Power if spread is 0.053 (a steadier year) | Power if spread is 0.065 |
| 16 | 8 | 0.2924 | 0.3849 | 0.2579 |
| 20 | 10 | 0.3897 | 0.5015 | 0.3461 |
| 24 | 12 | 0.476 | 0.599 | 0.4259 |
| 28 | 14 | 0.5524 | 0.6799 | 0.4979 |
| 32 | 16 | 0.6196 | 0.7465 | 0.5628 |
| 36 | 18 | 0.6783 | 0.8006 | 0.6209 |
| 40 | 20 | 0.7293 | 0.8442 | 0.6726 |
| 44 | 22 | 0.7732 | 0.8791 | 0.7183 |
| 48 | 24 | 0.8107 | 0.9066 | 0.7585 |
| 52 | 26 | 0.8427 | 0.9283 | 0.7936 |
| 56 | 28 | 0.8697 | 0.9452 | 0.8242 |
| 60 | 30 | 0.8925 | 0.9583 | 0.8507 |
| 64 | 32 | 0.9116 | 0.9684 | 0.8736 |
| What the study is likely to say, by true saving (all available properties) |   |   |   |   |
| If the true saving is | Chance we detect a saving at all | Best estimate 5% or more: KEEP | Below 5%, range still includes 5%: NOT SETTLED | Whole range below 5%: CLEAR STOP |
| 0 | n/a | 0.0012 | 0.1561 | 0.8427 |
| 0.02 | 0.2027 | 0.0331 | 0.5417 | 0.4252 |
| 0.03 | 0.4107 | 0.1091 | 0.6775 | 0.2134 |
| 0.04 | 0.6505 | 0.268 | 0.6523 | 0.0797 |
| 0.05 | 0.8427 | 0.5 | 0.4786 | 0.0214 |
| 0.06 | 0.9486 | 0.7342 | 0.2618 | 0.004 |
| 0.07 | 0.9882 | 0.8957 | 0.1037 | 0.0005 |
| 0.08 | 0.9981 | 0.9711 | 0.0289 | 0 |
| 0.1 | 1 | 0.9993 | 0.0007 | 0 |

**Sheet: Past-use figures**

| How much water use shifts on its own, from past bills |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A dry run of the study one year earlier: past use = June 2024 to May 2025, result = October 2025 to March 2026. No study property had a tune-up in these months. |   |   |   |   |   |   |   |   |   |   |   |
| Average change (log scale) |   |   | -0.0218 |   |   |   |   |   |   |   |   |
| Properties |   |   | 52 |   |   |   |   |   |   |   |   |
| Standard deviation of the change |   |   | 0.0583 |   |   |   |   |   |   |   |   |
| Spread after adjusting for past use |   |   | 0.0585 |   |   |   |   |   |   |   |   |
| Spread after adjusting for past use and block |   |   | 0.0604 |   |   |   |   |   |   |   |   |
| Properties that moved 5% or more either way |   |   | 20 |   |   |   |   |   |   |   |   |
| Blocks here are rebuilt with the same rule on the earlier year, so they differ from the blocks used in the real draw. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Property | Units | Past use, log | Result, log | Change, log | Change, % | Block (dry run) | Past use minus block average | Result minus block average | Past use (gal per unit per day) | Result (gal per unit per day) |
| PH-101 | Aalii Court | 109 | 5.2929 | 5.2045 | -0.0884 | -0.0846 | 13 | -0.1488 | -0.2311 | 198.911 | 182.083 |
| PH-102 | Ainahau Gardens | 45 | 5.137 | 5.1595 | 0.0225 | 0.0227 | 2 | 0.0155 | 0.0715 | 170.209 | 174.074 |
| PH-103 | Akulikuli Terrace | 153 | 5.4595 | 5.4161 | -0.0434 | -0.0425 | 13 | 0.0179 | -0.0195 | 234.99 | 225.003 |
| PH-104 | Alaula Place | 107 | 4.9446 | 4.8955 | -0.0492 | -0.048 | 11 | -0.013 | -0.0421 | 140.417 | 133.681 |
| PH-105 | Anuenue Villas | 26 | 5.2163 | 5.2034 | -0.0129 | -0.0128 | 3 | 0.0327 | 0.059 | 184.255 | 181.895 |
| PH-107 | Awapuhi Manor | 63 | 5.2221 | 5.2662 | 0.0441 | 0.0451 | 9 | -0.0724 | -0.0014 | 185.331 | 193.685 |
| PH-108 | Hala Tree Apts | 45 | 5.1908 | 5.1583 | -0.0324 | -0.0319 | 3 | 0.0071 | 0.0139 | 179.604 | 173.871 |
| PH-109 | Hale Iiwi | 72 | 4.9451 | 4.9835 | 0.0384 | 0.0391 | 6 | 0.037 | 0.1156 | 140.487 | 145.986 |
| PH-110 | Hale Kahiko | 53 | 4.9274 | 4.8802 | -0.0472 | -0.0461 | 1 | 0.0122 | -0.0488 | 138.02 | 131.663 |
| PH-111 | Hale Makamae | 43 | 5.3389 | 5.3682 | 0.0293 | 0.0298 | 4 | 0.051 | 0.0854 | 208.283 | 214.484 |
| PH-112 | Hale Olona | 30 | 5.5407 | 5.5496 | 0.0089 | 0.009 | 5 | -0.01 | -0.0329 | 254.853 | 257.143 |
| PH-113 | Hau Street Apts | 181 | 5.4397 | 5.5082 | 0.0685 | 0.0709 | 13 | -0.0019 | 0.0726 | 230.379 | 246.706 |
| PH-114 | Hibiscus Arms | 68 | 5.4505 | 5.3371 | -0.1134 | -0.1072 | 10 | -0.0214 | -0.0787 | 232.873 | 207.914 |
| PH-115 | Hinahina Court | 52 | 5.8179 | 5.801 | -0.017 | -0.0168 | 5 | 0.2672 | 0.2184 | 336.276 | 330.621 |
| PH-116 | Hokulele Towers I and II | 136 | 5.1751 | 5.1032 | -0.0719 | -0.0693 | 12 | 0.0301 | 0.0129 | 176.811 | 164.552 |
| PH-118 | Hoomaha Gardens | 80 | 4.9677 | 4.8922 | -0.0756 | -0.0728 | 6 | 0.0596 | 0.0243 | 143.699 | 133.242 |
| PH-119 | Ilima Ridge | 65 | 5.1991 | 5.1702 | -0.0289 | -0.0285 | 8 | -0.0041 | -0.0278 | 181.115 | 175.956 |
| PH-121 | Kahiau Villas | 47 | 5.2457 | 5.2148 | -0.0309 | -0.0304 | 4 | -0.0422 | -0.0681 | 189.745 | 183.973 |
| PH-122 | Kakalina Place | 190 | 5.5746 | 5.6135 | 0.039 | 0.0398 | 13 | 0.1329 | 0.178 | 263.634 | 274.116 |
| PH-124 | Kamani Point | 136 | 5.1078 | 5.1678 | 0.0601 | 0.0619 | 11 | 0.1501 | 0.2303 | 165.3 | 175.536 |
| PH-125 | Kaulana Court | 53 | 4.9689 | 5.0326 | 0.0637 | 0.0658 | 1 | 0.0536 | 0.1035 | 143.862 | 153.328 |
| PH-126 | Kiawe Grove | 103 | 5.139 | 5.0736 | -0.0654 | -0.0633 | 12 | -0.006 | -0.0167 | 170.54 | 159.743 |
| PH-128 | Koa Bluff | 67 | 5.2016 | 5.256 | 0.0545 | 0.056 | 8 | -0.0016 | 0.058 | 181.558 | 191.721 |
| PH-129 | Kolohala Terrace | 96 | 5.4505 | 5.3574 | -0.0931 | -0.0889 | 10 | -0.0214 | -0.0584 | 232.88 | 212.183 |
| PH-130 | Kukui Landing | 98 | 5.1855 | 5.0249 | -0.1605 | -0.1483 | 7 | 0.1055 | -0.0132 | 178.655 | 152.159 |
| PH-132 | Kumulani Apts | 60 | 5.1424 | 5.0693 | -0.0731 | -0.0705 | 2 | 0.0209 | -0.0187 | 171.129 | 159.066 |
| PH-134 | Laukahi Gardens | 26 | 5.1782 | 5.1044 | -0.0738 | -0.0712 | 3 | -0.0054 | -0.04 | 177.368 | 164.744 |
| PH-135 | Laulima Apts | 56 | 5.1158 | 5.0656 | -0.0502 | -0.0489 | 2 | -0.0057 | -0.0224 | 166.634 | 158.482 |
| PH-136 | Lehua Crest | 51 | 5.4774 | 5.495 | 0.0176 | 0.0178 | 5 | -0.0733 | -0.0876 | 239.216 | 243.464 |
| PH-137 | Liko Place | 51 | 5.34 | 5.2906 | -0.0494 | -0.0482 | 4 | 0.0522 | 0.0077 | 208.522 | 198.462 |
| PH-138 | Lokelani Arms | 79 | 5.2054 | 5.1542 | -0.0512 | -0.0499 | 8 | 0.0022 | -0.0439 | 182.258 | 173.159 |
| PH-139 | Maile Circle | 84 | 5.0701 | 5.1191 | 0.049 | 0.0502 | 7 | -0.0098 | 0.081 | 159.198 | 167.187 |
| PH-140 | Makani Vista | 96 | 4.7809 | 4.6421 | -0.1387 | -0.1296 | 6 | -0.1272 | -0.2258 | 119.21 | 103.766 |
| PH-141 | Manu Kai Apts | 63 | 5.4503 | 5.4828 | 0.0325 | 0.033 | 10 | -0.0216 | 0.067 | 232.833 | 240.524 |
| PH-142 | Melia Court | 22 | 4.9493 | 5.0096 | 0.0604 | 0.0622 | 1 | 0.0341 | 0.0806 | 141.07 | 149.85 |
| PH-143 | Milo Grove | 67 | 4.9386 | 4.9538 | 0.0152 | 0.0153 | 6 | 0.0305 | 0.0859 | 139.577 | 141.709 |
| PH-145 | Naupaka Shores | 61 | 5.3669 | 5.4846 | 0.1177 | 0.1249 | 5 | -0.1838 | -0.098 | 214.193 | 240.948 |
| PH-146 | Nehe Gardens | 82 | 5.342 | 5.3777 | 0.0357 | 0.0363 | 9 | 0.0474 | 0.11 | 208.925 | 216.513 |
| PH-147 | Nohea Terrace | 60 | 5.1491 | 5.1116 | -0.0376 | -0.0369 | 3 | -0.0345 | -0.0329 | 172.283 | 165.93 |
| PH-148 | Ohai Place | 28 | 4.8153 | 4.7938 | -0.0215 | -0.0213 | 1 | -0.0999 | -0.1353 | 123.385 | 120.758 |
| PH-150 | Palapalai Court | 107 | 5.1175 | 5.0817 | -0.0358 | -0.0352 | 12 | -0.0275 | -0.0086 | 166.922 | 161.047 |
| PH-151 | Pikake Terrace | 67 | 5.2814 | 5.2075 | -0.0739 | -0.0713 | 9 | -0.0132 | -0.0601 | 196.647 | 182.631 |
| PH-152 | Pohinahina Apts | 99 | 5.5362 | 5.4859 | -0.0503 | -0.0491 | 10 | 0.0643 | 0.0701 | 253.715 | 241.259 |
| PH-153 | Pomaikai Villas | 47 | 5.2268 | 5.2579 | 0.0311 | 0.0316 | 4 | -0.061 | -0.025 | 186.199 | 192.074 |
| PH-154 | Pua Kenikeni Court | 64 | 5.0654 | 5.0179 | -0.0474 | -0.0463 | 7 | -0.0146 | -0.0202 | 158.439 | 151.099 |
| PH-155 | Puakea Heights | 152 | 5.1056 | 5.0801 | -0.0255 | -0.0252 | 11 | 0.148 | 0.1425 | 164.942 | 160.787 |
| PH-157 | Royal Poinciana Apts | 129 | 5.1484 | 5.1028 | -0.0456 | -0.0446 | 12 | 0.0034 | 0.0124 | 172.157 | 164.476 |
| PH-158 | Tiare Garden Apts | 82 | 4.9989 | 4.9906 | -0.0084 | -0.0083 | 7 | -0.081 | -0.0476 | 148.256 | 147.019 |
| PH-159 | Uluwehi Village | 96 | 5.3328 | 5.2191 | -0.1137 | -0.1075 | 9 | 0.0382 | -0.0485 | 207.024 | 184.768 |
| PH-160 | Wailele Court | 147 | 4.6725 | 4.6069 | -0.0657 | -0.0636 | 11 | -0.2851 | -0.3307 | 106.97 | 100.172 |

… (22 more rows in the original file)

**Sheet: Random draw**

| The random draw, step by step |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Start with the 52 study properties. Past use = gallons per unit per day, June 2025 to May 2026, from the Monthly use sheet. |   |   |   |   |   |   |   |   |   |   |
| 2. Sort by size band (up to 62 units, 63 to 100, over 100), then by past use from low to high. Every four in a row form a block, giving 13 blocks. |   |   |   |   |   |   |   |   |   |   |
| 3. Make one random number per property in that order: new = remainder of (16807 x previous) / 2147483647, starting from the seed. This is the published Park-Miller generator. |   |   |   |   |   |   |   |   |   |   |
| 4. In each block, the two lowest random numbers go now. The other two wait. |   |   |   |   |   |   |   |   |   |   |
| The seed is the application number, so nobody picked it. This rule can never go over 2,319 units, so the budget of 2,400 is safe whatever the draw. |   |   |   |   |   |   |   |   |   |   |
| Two trial draws were run while the method was being set up and were not used. The first grouped by size only and left the groups 17% apart on past use. The second had size bands that did not divide into blocks of four. The rule above was then fixed, and this draw was run once. |   |   |   |   |   |   |   |   |   |   |
| Seed | 2026037 |   |   |   |   |   |   |   |   |   |
| Draw matches the Property list |   |   | Yes, all 52 |   |   |   |   |   |   |   |
| Draw order | ID | Property | Units | Size band | Past use (gal per unit per day) | Block | Random number | Rank in block | Group | Check against Property list |
| 1 | PH-148 | Ohai Place | 28 | 1 | 122.547 | 1 | 1839349154 | 4 | Wait | OK |
| 2 | PH-110 | Hale Kahiko | 53 | 1 | 136.406 | 1 | 914132713 | 3 | Wait | OK |
| 3 | PH-142 | Melia Court | 22 | 1 | 146.256 | 1 | 730496753 | 2 | Go now | OK |
| 4 | PH-125 | Kaulana Court | 53 | 1 | 157.645 | 1 | 294917772 | 1 | Go now | OK |
| 5 | PH-135 | Laulima Apts | 56 | 1 | 160.949 | 2 | 290736728 | 3 | Wait | OK |
| 6 | PH-161 | Wiliwili Arms | 49 | 1 | 161.364 | 2 | 886890571 | 4 | Wait | OK |
| 7 | PH-132 | Kumulani Apts | 60 | 1 | 165.473 | 2 | 285832970 | 2 | Go now | OK |
| 8 | PH-147 | Nohea Terrace | 60 | 1 | 169.635 | 2 | 73808451 | 1 | Go now | OK |
| 9 | PH-134 | Laukahi Gardens | 26 | 1 | 173.444 | 3 | 1400571638 | 3 | Wait | OK |
| 10 | PH-108 | Hala Tree Apts | 45 | 1 | 180.024 | 3 | 839265099 | 1 | Go now | OK |
| 11 | PH-102 | Ainahau Gardens | 45 | 1 | 180.349 | 3 | 855925397 | 2 | Go now | OK |
| 12 | PH-105 | Anuenue Villas | 26 | 1 | 186.738 | 3 | 1692679773 | 4 | Wait | OK |
| 13 | PH-121 | Kahiau Villas | 47 | 1 | 187.982 | 4 | 1153073002 | 4 | Wait | OK |
| 14 | PH-153 | Pomaikai Villas | 47 | 1 | 195.337 | 4 | 805514086 | 3 | Wait | OK |
| 15 | PH-137 | Liko Place | 51 | 1 | 202.561 | 4 | 538332714 | 2 | Go now | OK |
| 16 | PH-111 | Hale Makamae | 43 | 1 | 217.984 | 4 | 409319387 | 1 | Go now | OK |
| 17 | PH-145 | Naupaka Shores | 61 | 1 | 236.988 | 5 | 1040815968 | 2 | Go now | OK |
| 18 | PH-136 | Lehua Crest | 51 | 1 | 249.438 | 5 | 1739669361 | 3 | Wait | OK |
| 19 | PH-112 | Hale Olona | 30 | 1 | 263.927 | 5 | 633096422 | 1 | Go now | OK |
| 20 | PH-115 | Hinahina Court | 52 | 1 | 334.234 | 5 | 1817577316 | 4 | Wait | OK |
| 21 | PH-140 | Makani Vista | 96 | 2 | 109.475 | 6 | 67071437 | 1 | Go now | OK |
| 22 | PH-143 | Milo Grove | 67 | 2 | 142.078 | 6 | 1988210631 | 4 | Wait | OK |
| 23 | PH-118 | Hoomaha Gardens | 80 | 2 | 142.157 | 6 | 1010527897 | 2 | Go now | OK |
| 24 | PH-158 | Tiare Garden Apts | 82 | 2 | 145.642 | 6 | 1641684403 | 3 | Wait | OK |
| 25 | PH-109 | Hale Iiwi | 72 | 2 | 146.978 | 7 | 919864565 | 4 | Wait | OK |
| 26 | PH-154 | Pua Kenikeni Court | 64 | 2 | 153.859 | 7 | 428969202 | 2 | Go now | OK |
| 27 | PH-130 | Kukui Landing | 98 | 2 | 157.434 | 7 | 582775035 | 3 | Wait | OK |
| 28 | PH-139 | Maile Circle | 84 | 2 | 170.853 | 7 | 27099278 | 1 | Go now | OK |
| 29 | PH-119 | Ilima Ridge | 65 | 2 | 178.318 | 8 | 191032182 | 2 | Go now | OK |
| 30 | PH-138 | Lokelani Arms | 79 | 2 | 178.498 | 8 | 189830609 | 1 | Go now | OK |
| 31 | PH-128 | Koa Bluff | 67 | 2 | 185.272 | 8 | 1469829668 | 4 | Wait | OK |
| 32 | PH-162 | Ylang Ylang Manor | 81 | 2 | 186.062 | 8 | 922838635 | 3 | Wait | OK |
| 33 | PH-159 | Uluwehi Village | 96 | 2 | 188.069 | 9 | 1022039811 | 2 | Go now | OK |
| 34 | PH-107 | Awapuhi Manor | 63 | 2 | 191.824 | 9 | 1848894771 | 4 | Wait | OK |
| 35 | PH-151 | Pikake Terrace | 67 | 2 | 192.639 | 9 | 286044107 | 1 | Go now | OK |
| 36 | PH-114 | Hibiscus Arms | 68 | 2 | 210.141 | 9 | 1474904363 | 3 | Wait | OK |
| 37 | PH-146 | Nehe Gardens | 82 | 2 | 218.679 | 10 | 313891620 | 1 | Go now | OK |
| 38 | PH-129 | Kolohala Terrace | 96 | 2 | 221.198 | 10 | 1356620308 | 3 | Wait | OK |
| 39 | PH-141 | Manu Kai Apts | 63 | 2 | 238.269 | 10 | 883636357 | 2 | Go now | OK |
| 40 | PH-152 | Pohinahina Apts | 99 | 2 | 244.694 | 10 | 1426833094 | 4 | Wait | OK |
| 41 | PH-160 | Wailele Court | 147 | 3 | 100.48 | 11 | 1981408456 | 4 | Wait | OK |
| 42 | PH-104 | Alaula Place | 107 | 3 | 136.515 | 11 | 503005963 | 1 | Go now | OK |
| 43 | PH-126 | Kiawe Grove | 103 | 3 | 162.888 | 11 | 1525585549 | 2 | Go now | OK |
| 44 | PH-150 | Palapalai Court | 107 | 3 | 164.296 | 11 | 1709060510 | 3 | Wait | OK |
| 45 | PH-155 | Puakea Heights | 152 | 3 | 165.862 | 12 | 1586212945 | 4 | Wait | OK |
| 46 | PH-157 | Royal Poinciana Apts | 129 | 3 | 166.667 | 12 | 618972757 | 1 | Go now | OK |
| 47 | PH-116 | Hokulele Towers I and II | 136 | 3 | 172.531 | 12 | 664340831 | 2 | Go now | OK |
| 48 | PH-124 | Kamani Point | 136 | 3 | 177.861 | 12 | 808865864 | 3 | Wait | OK |
| 49 | PH-101 | Aalii Court | 109 | 3 | 192.158 | 13 | 1037090738 | 2 | Go now | OK |
| 50 | PH-103 | Akulikuli Terrace | 153 | 3 | 229.424 | 13 | 1406754514 | 3 | Wait | OK |

… (11 more rows in the original file)

**Sheet: Monthly use**

| Monthly water use for the 52 study properties |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the water bills file, with meters added together. 1 = month used in that period, 0 = not used. |   |   |   |   |   |   |   |   |   |   |
| ID | Property | Bill month | Meters | Kgal | Days | Estimated reading | Used as past use for the study (Jun 2025 - May 2026) | Used as past use in the dry run (Jun 2024 - May 2025) | Used as result in the dry run (Oct 2025 - Mar 2026) | Note |
| PH-101 | Aalii Court | 2024-01 | 1 | 657 | 33 |   | 0 | 0 | 0 |   |
| PH-101 | Aalii Court | 2024-02 | 1 | 526 | 27 |   | 0 | 0 | 0 |   |
| PH-101 | Aalii Court | 2024-03 | 1 | 605 | 32 |   | 0 | 0 | 0 |   |
| PH-101 | Aalii Court | 2024-04 | 1 | 589 | 29 |   | 0 | 0 | 0 |   |
| PH-101 | Aalii Court | 2024-05 | 1 | 712 | 32 |   | 0 | 0 | 0 |   |
| PH-101 | Aalii Court | 2024-06 | 1 | 670 | 30 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2024-07 | 1 | 730 | 32 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2024-08 | 1 | 676 | 31 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2024-09 | 1 | 636 | 28 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2024-10 | 1 | 698 | 31 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2024-11 | 1 | 711 | 32 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2024-12 | 1 | 620 | 29 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2025-01 | 1 | 625 | 31 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2025-02 | 1 | 565 | 28 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2025-03 | 1 | 630 | 33 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2025-04 | 1 | 641 | 28 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2025-05 | 1 | 690 | 31 |   | 0 | 1 | 0 |   |
| PH-101 | Aalii Court | 2025-06 | 1 | 755 | 32 |   | 1 | 0 | 0 |   |
| PH-101 | Aalii Court | 2025-07 | 1 | 683 | 31 |   | 1 | 0 | 0 |   |
| PH-101 | Aalii Court | 2025-08 | 1 | 713 | 31 |   | 1 | 0 | 0 |   |
| PH-101 | Aalii Court | 2025-09 | 1 | 658 | 28 |   | 1 | 0 | 0 |   |
| PH-101 | Aalii Court | 2025-10 | 1 | 672 | 32 |   | 1 | 0 | 1 |   |
| PH-101 | Aalii Court | 2025-11 | 1 | 612 | 30 |   | 1 | 0 | 1 |   |
| PH-101 | Aalii Court | 2025-12 | 1 | 583 | 30 |   | 1 | 0 | 1 |   |
| PH-101 | Aalii Court | 2026-01 | 1 | 599 | 32 |   | 1 | 0 | 1 |   |
| PH-101 | Aalii Court | 2026-02 | 1 | 494 | 27 |   | 1 | 0 | 1 |   |
| PH-101 | Aalii Court | 2026-03 | 1 | 672 | 32 |   | 1 | 0 | 1 |   |
| PH-101 | Aalii Court | 2026-04 | 1 | 565 | 29 |   | 1 | 0 | 0 |   |
| PH-101 | Aalii Court | 2026-05 | 1 | 639 | 31 |   | 1 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-01 | 1 | 208 | 30 |   | 0 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-02 | 1 | 213 | 29 |   | 0 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-03 | 1 | 241 | 33 |   | 0 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-04 | 1 | 215 | 29 |   | 0 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-05 | 1 | 225 | 30 |   | 0 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-06 | 1 | 245 | 32 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-07 | 1 | 232 | 29 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-08 | 1 | 271 | 33 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-09 | 1 | 214 | 28 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-10 | 1 | 281 | 33 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-11 | 1 | 220 | 29 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2024-12 | 1 | 225 | 31 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-01 | 1 | 224 | 30 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-02 | 1 | 206 | 28 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-03 | 1 | 228 | 32 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-04 | 1 | 227 | 30 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-05 | 1 | 238 | 32 |   | 0 | 1 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-06 | 1 | 222 | 29 |   | 1 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-07 | 1 | 275 | 30 |   | 1 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-08 | 1 | 265 | 31 |   | 1 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-09 | 1 | 292 | 32 |   | 1 | 0 | 0 |   |
| PH-102 | Ainahau Gardens | 2025-10 | 1 | 267 | 30 |   | 1 | 0 | 1 |   |
| PH-102 | Ainahau Gardens | 2025-11 | 1 | 237 | 29 |   | 1 | 0 | 1 |   |
| PH-102 | Ainahau Gardens | 2025-12 | 1 | 259 | 32 |   | 1 | 0 | 1 |   |
| PH-102 | Ainahau Gardens | 2026-01 | 1 | 228 | 31 |   | 1 | 0 | 1 |   |
| PH-102 | Ainahau Gardens | 2026-02 | 1 | 218 | 29 |   | 1 | 0 | 1 |   |
| PH-102 | Ainahau Gardens | 2026-03 | 1 | 201 | 29 |   | 1 | 0 | 1 |   |
| PH-102 | Ainahau Gardens | 2026-04 | 1 | 246 | 31 |   | 1 | 0 | 0 |   |

… (1,435 more rows in the original file)
