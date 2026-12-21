# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Board\_Resolution\_R-2024-031.pdf

[Open the file](inputs/Board_Resolution_R-2024-031.pdf) · PDF, 4 KB

```
Resolution R-2024-031
Page 1
ANGELES BASIN TRANSIT AUTHORITY
BOARD OF DIRECTORS
RESOLUTION NO. R-2024-031
A resolution limiting what the Authority's releases may reveal about any one rider
WHEREAS, the Authority carries about 1.1 million boardings on an average weekday and holds a record of
each Arroyo card tap and each paratransit trip; and
WHEREAS, riders, researchers and public agencies benefit when the Authority shares statistics drawn from
those records; and
WHEREAS, the Board heard testimony on March 28 and May 23, 2024 that removing names and card
numbers does not by itself keep a rider's travel private; and
WHEREAS, staff recommends a mathematical limit that holds no matter what else an outside party may know;
NOW, THEREFORE, BE IT RESOLVED by the Board of Directors as follows:
1. The limit. For each service year, everything the Authority releases that is drawn from that year's travel,
whenever it is released, shall taken together satisfy (epsilon, delta)-differential privacy with epsilon no greater
than 4 and delta no greater than 10-7.
2. Who is protected. The limit in Section 1 is measured by the presence or absence of all of one rider's travel in
the service year, on every service operated by or for the Authority.
3. Meaning of terms. "Service year" means July 1 through June 30. "Rider" means a person, identified by
registered account where there is one, by paratransit customer number for paratransit service, and otherwise by
card. "Release" means giving anything computed from or copied from rider travel records to anyone outside the
Authority, in any form, whether or not it is made public.
4. Staff to carry out. The Chief Privacy Officer shall adopt and maintain a policy to carry out this resolution,
including a method of accounting, and shall certify the total for each service year to the Board in August.
5. Notice. If the Chief Privacy Officer learns that the total for any service year has passed the limit, or will pass
it on the releases then scheduled, the Chief Privacy Officer shall tell the Board in writing within 30 days, and
shall say what is being done.
6. Reserved to the Board. Only the Board may raise the limit, change who is protected, or make an exception
to this resolution.
7. Effective date. This resolution takes effect July 1, 2024 and applies to travel on and after that date.
PASSED AND ADOPTED by the Board of Directors on June 27, 2024, by the following vote: Ayes 11, Noes
1, Absent 1.
______________________________
Alexis Jones, Board Secretary
I certify that this is a true copy of Resolution No. R-2024-031.
```

## FY27\_rider\_data\_goals.docx

[Open the file](inputs/FY27_rider_data_goals.docx) · Word document, 39 KB

**FY27 rider data goals**

Adopted by the Technology and Privacy Committee, March 26, 2026, item 7. For the service year July 1, 2026 to June 30, 2027. Contact: Hannah George, Office of the Chief Data Officer.

#### What the Committee wants from rider data

The Committee wants riders, planners and the public to have good figures on how the system is used, and wants the promise made to riders in 2024 to be kept. The annual allowance stays where Resolution R-2024-031 put it. The goals below are in order of priority.

| **Goal** | **Product**                                       | **How good it has to be**                                          | **How often**     | **Where the schedule comes from**    |
|----------|---------------------------------------------------|--------------------------------------------------------------------|-------------------|--------------------------------------|
| G1       | Equity table: boardings by line and fare category | Within 5% for any cell of 40,000 or more boardings a quarter       | Quarterly         | Title VI program commitment to FTA   |
| G2       | Daily station boardings                           | Within 10% for any station with 1,500 or more boardings that day   | Daily             | Committee commitment, March 2026     |
| G3       | Monthly station report                            | Within 5% for any station with 45,000 or more boardings that month | Monthly           | Committee commitment, March 2026     |
| G4       | Station-pair table                                | Within 20% for any pair used by 300 or more cards in a month       | Monthly           | Asked for by Service Planning        |
| G5       | Hourly station profile for 2028 Games planning    | Within 15% for any station-hour with 200 or more boardings         | Every service day | Asked for by the Games planning team |
| G6       | Room for requests nobody has thought of yet       | At least a tenth of the year's allowance not assigned on July 1    | Once              | Committee direction                  |

#### How the accuracy figures are read

"Within" means at 95 percent confidence. For the station products (G2 and G3), the gap to allow for is the share of boardings lost to contribution limits plus 1.96 standard deviations of the noise, added together. For G1, G4 and G5 the target applies to the count after limits, so only the noise is measured.

Where a product covers a longer period than the one named, the percentage target stays the same and the size threshold grows in proportion to the number of months or days covered.

#### Counting rules that stay as they are

| **Goal** | **Rule**                                                                                                                        |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| G1       | Every boarding counts, up to 90 per card-quarter.                                                                               |
| G4       | One count per card per pair per month, up to 9 pairs. If months are combined, the monthly counts are added.                     |
| G5       | One count per card per station-hour, up to 4 station-hours a day. If days are combined, the daily counts are added or averaged. |

For G2, R&DS may set the limits it thinks best, using its FY25 figures.

#### Not changing

Monthly rail ridership for the National Transit Database continues as now. It is filed with the Federal Transit Administration and posted on the portal.

## IT-27\_Published\_Rider\_Statistics\_v1.2.docx

[Open the file](inputs/IT-27_Published_Rider_Statistics_v1.2.docx) · Word document, 40 KB

**Policy IT-27: Published Rider Statistics**

| **Version**    | **1.2**                                      |
|----------------|----------------------------------------------|
| In force from  | February 3, 2025 (version 1.0: July 1, 2024) |
| Owner          | Evelyn Matthews, Chief Privacy Officer       |
| Technical lead | Research and Data Science (R&DS)             |
| Adopted under  | Board Resolution R-2024-031                  |
| Next review    | Before July 1, 2026                          |

#### 1. Purpose

1.1 The Authority publishes statistics about how people use its service. This policy sets out how those statistics are made so that nobody can learn much about any one rider from them.

1.2 The Authority uses differential privacy. Every published statistic has random noise added, and the total effect of all publications on any one rider is kept within an annual allowance set by the Board.

#### 2. Authority

2.1 This policy carries out Board Resolution R-2024-031.

2.2 Desk procedures, pipeline settings and ledger notes carry out this policy.

2.3 Where two of these disagree, the higher one governs, in this order: Board resolution, this policy, desk procedures, pipeline settings. The Chief Privacy Officer corrects the lower document at its next revision.

#### 3. Scope

3.1 This policy covers statistics computed from the fare system, meaning Arroyo card taps at rail and busway stations and on buses.

3.2 It does not cover vehicle location, maintenance, payroll or survey data.

#### 4. Definitions

Allowance. The most privacy loss the Authority may incur in a year, stated as epsilon and delta.

Card-day, card-month, card-quarter. All the taps made with one card in that period.

Contribution limit. The most that one card can add to a product in its period.

Ledger. The record of releases kept by R&DS.

Publication. Posting a statistic on the open data portal or printing it in an Authority report.

Secure Analysis Environment (SAE). The locked-down environment where tap records are kept. Only cleared staff work there.

Sensitivity. The most a product's figures can change when one card's taps in the period are added or removed. The L2 sensitivity is used for Gaussian noise and the L1 sensitivity for Laplace noise.

#### 5. The allowance and how it is charged

5.1 The annual allowance is epsilon 4 at delta 10⁻⁷, as set by the Board.

5.2 A release is charged to the fiscal year in which it is released.

5.3 R&DS may track releases in zero-concentrated differential privacy (zCDP). To state a zCDP total as epsilon, use Bun and Steinke (2016), Proposition 1.3, at delta 10⁻⁷. The same conversion is used every year so that figures can be compared.

5.4 Where a product is issued for separate days, months, quarters or stations that do not overlap, the year is charged with the largest single release and not with the sum.

5.5 A release that has been withdrawn is not charged.

5.6 Anything computed only from figures already released under this policy may be published without a further charge.

#### 6. Making a product

6.1 Each product has a contribution limit, a sensitivity and a noise scale. R&DS records them in the pipeline configuration when the product is set up.

6.2 The contribution limit is applied to the tap records before anything is counted.

6.3 Noise is drawn from the discrete Gaussian or discrete Laplace distribution. The random seed is not kept.

6.4 Negative figures are left as they are in data files. Charts may show them as zero.

#### 7. Procedure

7.1 Request. The requester opens a data request (DR) that says what is wanted, why and by when.

7.2 Review. R&DS works out the charge and checks it against what is left for the year. R&DS replies within 15 working days.

7.3 Approval. The Chief Privacy Officer approves new products. R&DS approves repeat runs of an approved product.

7.4 Release. R&DS runs the product in the SAE and moves the file out.

7.5 Ledger. R&DS adds a row on the day of release.

7.6 Changes. Product owners may ask R&DS for changes to content or layout. R&DS notes the change in the pipeline changelog.

#### 8. Who does what

| **Role**                  | **Held by**     | **Duties**                                                                           |
|---------------------------|-----------------|--------------------------------------------------------------------------------------|
| Chief Privacy Officer     | Evelyn Matthews | Owns this policy. Approves new products. Signs determinations. Reports to the Board. |
| Deputy Chief Data Officer | Hannah George   | Runs the data request queue. Sponsors revisions.                                     |
| Ledger custodian          | Sanjay Ivanova  | Runs the pipeline, keeps the ledger and the configuration.                           |
| Open Data manager         | Jason Myers     | Runs the portal and answers its users.                                               |
| Research scientist (R&DS) | As assigned     | Drafts determinations and policy revisions. Sets the method.                         |

#### 9. Interpretation

9.1 When it is unclear how this policy applies, an R&DS research scientist drafts a written determination and the Chief Privacy Officer signs it.

9.2 A determination cannot raise the allowance or change who is protected. Those belong to the Board.

#### 10. Reporting

10.1 The Chief Privacy Officer reports the ledger total to the Technology and Privacy Committee twice a year.

10.2 The Chief Privacy Officer certifies the year's total to the Board each August.

#### Appendix A. Standing products

| **Product** | **What it shows**                             | **Contribution limit**             | **Noise (sigma)** |
|-------------|-----------------------------------------------|------------------------------------|-------------------|
| DSB         | Daily boardings by station, 63 stations       | 4 per card-day                     | 120               |
| OD          | Monthly cards by station pair                 | 1 per pair, 9 pairs per card-month | 45                |
| EQ          | Quarterly boardings by line and fare category | 90 boardings per card-quarter      | 1,160             |

#### Appendix B. Versions

| **Version** | **Date**         | **What changed**                                                        |
|-------------|------------------|-------------------------------------------------------------------------|
| 1.0         | July 1, 2024     | First version.                                                          |
| 1.1         | October 1, 2024  | Added EQ to Appendix A.                                                 |
| 1.2         | February 3, 2025 | Added 5.5 and 5.6. Reply time in 7.2 raised from 10 to 15 working days. |

## Re\_IT-27\_for\_FY27.eml

[Open the file](inputs/Re_IT-27_for_FY27.eml) · email, 3 KB

```
From: Evelyn Matthews <ematthews@angelesbasintransit.org>
To: Hannah George <hgeorge@angelesbasintransit.org>
Cc: Duane Okafor <dokafor@angelesbasintransit.org>, Alan Bennett <abennett@angelesbasintransit.org>, Sanjay Ivanova <sivanova@angelesbasintransit.org>, Jason Myers <jmyers@angelesbasintransit.org>
Date: Mon, 20 Apr 2026 16:47:09 -0700
Subject: Re: IT-27 for FY27, how do you all use this stuff?

Thanks all, this helps.

Hannah, the committee meets May 28 and Alexis closes the packet on May 14. I need to be able to explain every number in the new policy to six people who are not mathematicians, so please have whoever writes it put the rider's guarantee in plain words near the front. The Chair asked in January what it means for someone who rides every day and I owe her an answer.

I do not want to go back and ask for a bigger number. I told them in 2024 that 4 was the number. If something has to come out less often or not at all, I can explain that, as long as I can say why that one.

If a change to the resolution is needed for any reason, I need the wording, because that goes to the full Board on a separate item.

Evelyn

Evelyn Matthews
Chief Privacy Officer, Angeles Basin Transit Authority


> On Mon, Apr 20, 2026 at 2:15 PM, Sanjay Ivanova wrote:
>
> On the pipeline side: DSB goes out Mondays. This morning's file was
> service days April 13 to 19. Next one is the 27th. A settings change is
> a one-line edit plus an hour of tests, so anything we decide this week
> can be in next Monday's file. I can switch the metric, change a limit or
> change sigma, whatever people like. I can also turn on a cap on days per
> card per year for July 1. Can't do that one mid-year, the counter has to
> start on the first day.
>
> Sanjay
>
>> On Mon, Apr 20, 2026 at 11:32 AM, Alan Bennett wrote:
>>
>> For the 2028 Games work, the staffing model takes one typical weekday
>> per station per quarter, hour by hour. We asked for every day because
>> we figured we'd average it ourselves. Weekends we are handling from
>> event schedules.
>>
>> Alan
>>
>>> On Mon, Apr 20, 2026 at 10:58 AM, Duane Okafor wrote:
>>>
>>> Station pairs: the regional model people pull it twice a year, in
>>> January and July. I look at it when we do the service change packages
>>> in December and June. Honestly nobody opens it every month. I put
>>> monthly on the goals sheet because that's what we have now.
>>>
>>> Equity table is different, that one has to be quarterly, it's in the
>>> Title VI program we filed.
>>>
>>> Duane
>>>
>>>> On Mon, Apr 20, 2026 at 10:21 AM, Jason Myers wrote:
>>>>
>>>> Daily station file is the most downloaded thing on the portal by a
>>>> mile. About 2,100 downloads a week. News desks, two apps, the
>>>> neighborhood councils. Please keep it daily. People do want it to be
>>>> about boardings and not "riders", they got confused before, but I
>>>> can live with a footnote.
>>>>
>>>> The monthly station report is just the number per station for the
>>>> month. It's new for July.
>>>>
>>>> Jason
>>>>
>>>>> On Mon, Apr 20, 2026 at 9:40 AM, Hannah George wrote:
>>>>>
>>>>> Morning! We're redoing IT-27 for FY27 and I'd like to know how you
>>>>> really use each of these before somebody writes it into policy.
>>>>> What do you pull, how often, and what would hurt if it changed?
>>>>> Two lines each is plenty.
>>>>>
>>>>> Hannah
```

## TPC\_minutes\_2026-01-22\_excerpt.pdf

[Open the file](inputs/TPC_minutes_2026-01-22_excerpt.pdf) · PDF, 3 KB

```
TPC minutes, January 22, 2026, excerpt
Page 1
ANGELES BASIN TRANSIT AUTHORITY
Technology and Privacy Committee
Minutes, January 22, 2026 (excerpt, items 4 to 6)
Present: five of six members. Staff: A. Bennett, E. Matthews, H. George, A. Jones (Secretary). The Committee
met at 10:03 a.m. in the Board Room, Los Angeles.
Item 4. Cybersecurity training completion. Mr. Bennett reported that 91 percent of 9,640 employees had
finished the annual course by December 31. The two bus divisions with the lowest figures have make-up
sessions in February. Received and filed.
Item 5. Rider data, mid-year report under IT-27. Ms. Matthews reported that the Authority had used an
epsilon of 1.3 of the 4.0 allowed for FY26 with the year a little over half gone, and that FY25 closed at 3.3. She
said the program was "comfortably inside" the limit.
The Chair asked whether 1.3 meant the same thing for a person who rides every day as for someone who rides
once. Ms. Matthews said the limit was written for any rider and that she would have staff put the answer in
plain words in the next revision of the policy.
A member asked whether the daily station figures could be made more accurate for smaller stations. Ms.
George said staff would bring FY27 goals in March. A member asked that the Committee not be asked to raise
the limit as the price of better figures, and the Chair agreed.
Received and filed. Direction to staff: (a) bring FY27 rider data goals in March; (b) bring a revised IT-27 in
May.
Item 6. Station Wi-Fi contract. Mr. Bennett gave an update on the installation at 14 stations. Two sites wait
on power work by the city. Received and filed.
The Committee adjourned at 11:41 a.m.
Approved February 26, 2026.
Alexis Jones, Board Secretary
```

## data\_requests\_open\_2026-04-21.pdf

[Open the file](inputs/data_requests_open_2026-04-21.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
ABTA data request queue, open items
Page 1
Data requests: open items
Queue: IT-27 review. Exported April 21, 2026, 8:20 a.m. by H. George. Six open items.
DR-126: FY26 annual equity table
Requester
Duane Okafor, Senior Planner, Service Planning
Opened
March 9, 2026
Needed by
August 14, 2026
For
Title VI program update, goes to the Board in September and then to FTA
I need one table for all of FY26, boardings by line and fare category, same layout as the quarterly EQ files. It
has to be good to within 5 percent (95 percent confidence) for cells with 100,000 or more boardings in the year.
Smaller cells get grouped in the write-up, so they matter less.
I was going to have it run straight off the annual data as a new product. Same 90-a-quarter limit is fine.
Comments
Hannah George, March 10
Sounds reasonable, parking it for the IT-27 review.
Duane Okafor, April 2
No rush, but I can't slip past mid-August.
DR-129: Crowding model weights on GitHub
Requester
Sanjay Ivanova, R&DS
Opened
March 18, 2026
Needed by
May 29, 2026
For
Conference paper, code and model release
CrowdCast v1 predicts platform crowding 30 minutes out. Gradient-boosted trees plus learned embeddings for
each station and for card travel history. Trained in the SAE on tap records from July 1, 2025 to March 31, 2026,
ordinary training, no noise. I'd like to put the code and the trained weights on the Authority's public GitHub under
Apache 2.0.
There are no tap records in the repo, just weights, so I think this sits outside IT-27, but I'm asking to be safe. If it
helps, a version trained only on the published DSB files loses about 2 points of accuracy (86 percent down to
84).
Comments
Jason Myers, March 19
Would be great for the portal too.
DR-131: Repost February daily station files
Requester
Jason Myers, Open Data
Opened
February 24, 2026
Needed by
As soon as possible
For
Portal correction

--- page 2 of 3 ---
ABTA data request queue, open items
Page 2
DSB files for February 2 to 22 (W06, W07, W08) have two busway stations crossed: S053 Lakewood shows
Vermont South's figures and S057 Vermont South shows Lakewood's. Portal users spotted it. Can we rerun
those three weeks and repost?
Comments
Sanjay Ivanova, February 24
Found it. The lookup in 3.9.0 had the two IDs swapped. It's only used at export, after the noise goes on, so the
numbers are right and the names are wrong. OD and EQ have their own lookup and I checked both, they're
fine. W09 on is fine too.
Sanjay Ivanova, February 25
Rerun is easy, about an hour. We don't keep the noise so it would draw new noise for all 63 stations.
Jason Myers, April 13
Any movement? I've got a banner on the page and people keep writing in.
DR-134: Tap records for Pacific Basin University
Requester
Olga Patel, Research Partnerships
Opened
March 30, 2026
Needed by
June 1, 2026
For
Transfer behavior study, two faculty and one doctoral student
The university wants October 2025 tap records, about 27 million rows. Card numbers would be replaced with a
salted hash so they can follow a card through the month, times rounded to 15 minutes, station and line kept.
They have signed our data use agreement and will keep it on an encrypted server.
It isn't being published, so I read IT-27 as not applying. They'll share the paper with us before it goes out.
Comments
Hannah George, March 31
Adding to the pile for the review. Olga, do they need the records themselves or just results?
Olga Patel, April 1
They mostly want transfer rates by station and time of day, but they'd like to explore. They could come on site if
it came to that.
DR-137: Hourly station figures for the soccer tournament
Requester
Alan Bennett, Chief Technology Officer
Opened
April 8, 2026
Needed by
First file June 15, 2026
For
Host committee and city traffic operations
The host committee wants hourly boardings at all 63 stations for every day from June 11 to July 19, 2026, sent
to them and the city and put on the portal weekly. Each card counts once per station-hour, up to 4 station-hours
a day. They are happy with plus or minus 60 at 95 percent confidence.
Match days at the stadium are June 12, 15, 18, 21, 25 and 28, and July 2 and 10.
I told them I didn't see a problem.
Comments

--- page 3 of 3 ---
ABTA data request queue, open items
Page 3
Hannah George, April 9
Looks like there is plenty left for the year. Will fold it into the review.
Alan Bennett, April 16
Talked to them again. What they really watch is match days. The other days would be nice for comparison.
DR-140: FY25 paratransit table for a grant application
Requester
Barbara Hussain, Accessible Services
Opened
April 15, 2026
Needed by
June 5, 2026
For
State mobility grant, application is public
Paratransit customers in FY25 by community zone (12) and trip purpose (dialysis and other medical, work,
school, everything else), month by month. We'd give exact numbers and blank out anything under 11, the way
the health agencies do.
FY25 had 31,400 customers. Over the whole year most of the 48 zone and purpose cells have between 150
and 900 customers. The smallest has 38. Nearly everyone shows up in 4 cells or fewer. A yearly table would do
for the application if monthly is a headache, they only score the annual figures.
I'm guessing this isn't an IT-27 thing since it isn't Arroyo card data, but Hannah said to file it.
Comments
Hannah George, April 15
Thanks. If it does count, I guess it comes out of what's left for FY26?
```

## dsb\_contribution\_limits\_FY25.xlsx

[Open the file](inputs/dsb_contribution_limits_FY25.xlsx) · Excel workbook, 11 KB

**Sheet: Read me**

- Contribution limits for the daily station product: what we keep and what we lose
- R&amp;DS internal. Prepared by S. Ivanova, 2026-04-03. Source: FY25 service year, 63 rail and busway stations, 2.31 million active cards.
- The two grids show the percentage of all boardings still counted after limits are applied, at stations with 1,500 or more boardings a day.
- Percentages are for June, the month when a limit on days costs the most. Earlier months lose the same or less.
- Rows: the most a card can add in one day. Columns: the most days in the service year on which a card is counted at all (later days are dropped).
- Sheet "One per station": a card counts at most once at each station each day, at up to that many stations.
- Sheet "Every tap": every boarding tap counts, up to that many taps a day, at any station or stations.
- A 365-day column means no limit on days. The year counts days from July 1.
- The pipeline can enforce a day limit but has not been asked to so far.
- Sheet "Days used": how many days a year cards are used.
- Sheet "Stations": average boardings by station, FY25, rounded to the nearest 10.

**Sheet: One per station**

| Percent of boardings kept |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
|   | Most days counted per card in the service year |   |   |   |   |   |   |   |   |
| Stations per card per day | 180 | 200 | 220 | 240 | 260 | 280 | 300 | 330 | 365 |
| 1 | 55.4 | 56.4 | 57.1 | 57.6 | 57.8 | 58 | 58.1 | 58.1 | 58.2 |
| 2 | 84.4 | 85.9 | 87 | 87.7 | 88.2 | 88.3 | 88.5 | 88.6 | 88.7 |
| 3 | 92.8 | 94.5 | 95.6 | 96.4 | 96.9 | 97.1 | 97.3 | 97.4 | 97.5 |
| 4 | 94.3 | 96 | 97.2 | 98 | 98.5 | 98.7 | 98.9 | 99 | 99.1 |
| 5 | 94.6 | 96.3 | 97.5 | 98.3 | 98.8 | 99 | 99.2 | 99.3 | 99.4 |
| 6 | 94.7 | 96.4 | 97.6 | 98.4 | 98.9 | 99.1 | 99.3 | 99.4 | 99.5 |
| 8 | 94.7 | 96.4 | 97.6 | 98.4 | 98.9 | 99.1 | 99.3 | 99.4 | 99.5 |

**Sheet: Every tap**

| Percent of boardings kept |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
|   | Most days counted per card in the service year |   |   |   |   |   |   |   |   |
| Taps per card per day | 180 | 200 | 220 | 240 | 260 | 280 | 300 | 330 | 365 |
| 1 | 55.4 | 56.4 | 57.1 | 57.6 | 57.8 | 58 | 58.1 | 58.1 | 58.2 |
| 2 | 85.3 | 86.8 | 87.9 | 88.6 | 89.1 | 89.2 | 89.4 | 89.5 | 89.6 |
| 3 | 93.2 | 94.8 | 96 | 96.8 | 97.3 | 97.5 | 97.7 | 97.8 | 97.9 |
| 4 | 94.7 | 96.4 | 97.6 | 98.4 | 98.9 | 99.1 | 99.3 | 99.4 | 99.5 |
| 5 | 95 | 96.7 | 97.9 | 98.7 | 99.2 | 99.4 | 99.6 | 99.7 | 99.8 |
| 6 | 95.1 | 96.8 | 98 | 98.8 | 99.3 | 99.5 | 99.7 | 99.8 | 99.9 |
| 8 | 95.2 | 96.9 | 98.1 | 98.9 | 99.4 | 99.6 | 99.8 | 99.9 | 100 |

**Sheet: Days used**

| Days used in FY25 | Cards | Percent of cards |
|---|---|---|
| 1 to 5 | 961000 | 41.6 |
| 6 to 20 | 491000 | 21.25 |
| 21 to 60 | 384000 | 16.62 |
| 61 to 120 | 231000 | 10 |
| 121 to 180 | 138000 | 5.97 |
| 181 to 220 | 80000 | 3.46 |
| 221 to 240 | 14000 | 0.61 |
| 241 to 260 | 6900 | 0.3 |
| 261 to 280 | 2600 | 0.11 |
| 281 to 300 | 890 | 0.04 |
| 301 to 330 | 480 | 0.02 |
| 331 to 365 | 190 | 0.01 |
| Total | 2310060 | 100 |

**Sheet: Stations**

| station\_id | station | line | avg weekday boardings | avg weekend-day boardings |
|---|---|---|---|---|
| S001 | Alameda Yard | Harbor Line | 7180 | 5080 |
| S002 | Vernon Junction | Harbor Line | 7090 | 3770 |
| S003 | Slauson East | Harbor Line | 6370 | 4410 |
| S004 | Florence Plaza | Harbor Line | 4190 | 2910 |
| S005 | Firestone Blvd | Harbor Line | 4600 | 3090 |
| S006 | Century East | Harbor Line | 13030 | 8040 |
| S007 | Imperial Crossing | Harbor Line | 2150 | 1120 |
| S008 | Compton Creek | Harbor Line | 7260 | 4190 |
| S009 | Artesia Transfer | Harbor Line | 2100 | 1070 |
| S010 | Del Amo | Harbor Line | 7900 | 3720 |
| S011 | Wardlow | Harbor Line | 5710 | 4110 |
| S012 | Harbor Terminal | Harbor Line | 2880 | 1570 |
| S013 | Union Plaza | Valley Line | 11760 | 7820 |
| S014 | Civic Center South | Valley Line | 3310 | 2170 |
| S015 | Temple Street | Valley Line | 2480 | 1430 |
| S016 | Vermont North | Valley Line | 4330 | 2810 |
| S017 | Sunset Vermont | Valley Line | 4180 | 2180 |
| S018 | Highland | Valley Line | 2060 | 940 |
| S019 | Cahuenga Pass | Valley Line | 2350 | 1470 |
| S020 | Lankershim | Valley Line | 2840 | 1630 |
| S021 | Magnolia | Valley Line | 11290 | 5480 |
| S022 | Burbank Blvd | Valley Line | 8120 | 5590 |
| S023 | Van Nuys South | Valley Line | 2410 | 1080 |
| S024 | Sepulveda Dam | Valley Line | 4730 | 2640 |
| S025 | Reseda | Valley Line | 17480 | 10600 |
| S026 | Canoga | Valley Line | 2950 | 1980 |
| S027 | Chinatown Gate | Foothill Line | 3150 | 2150 |
| S028 | Avenue 26 | Foothill Line | 3280 | 1830 |
| S029 | Arroyo Park | Foothill Line | 6210 | 3720 |
| S030 | Mission Street | Foothill Line | 4170 | 2340 |
| S031 | Fillmore South | Foothill Line | 7910 | 4040 |
| S032 | Del Mar | Foothill Line | 1140 | 820 |
| S033 | Lake Avenue | Foothill Line | 1530 | 920 |
| S034 | Allen | Foothill Line | 1920 | 980 |
| S035 | Sierra Madre | Foothill Line | 2180 | 970 |
| S036 | Huntington Drive | Foothill Line | 5000 | 2130 |
| S037 | Duarte Road | Foothill Line | 5060 | 3420 |
| S038 | Citrus | Foothill Line | 4860 | 3400 |
| S039 | Seventh Street | Westside Line | 8280 | 4830 |
| S040 | Pico South | Westside Line | 6610 | 4040 |
| S041 | Grand Avenue | Westside Line | 1530 | 720 |
| S042 | Figueroa South | Westside Line | 3030 | 1930 |
| S043 | Western | Westside Line | 4090 | 2450 |
| S044 | Crenshaw | Westside Line | 5870 | 2550 |
| S045 | La Brea | Westside Line | 6070 | 4060 |
| S046 | La Cienega | Westside Line | 3590 | 1650 |
| S047 | Culver East | Westside Line | 12960 | 9080 |
| S048 | Palms | Westside Line | 9060 | 6420 |
| S049 | Sepulveda West | Westside Line | 3500 | 2510 |
| S050 | Bundy | Westside Line | 2080 | 1340 |
| S051 | Colorado Fourth | Westside Line | 2260 | 1370 |
| S052 | Norwalk East | Crosstown Busway | 3350 | 1700 |
| S053 | Lakewood | Crosstown Busway | 2330 | 1160 |
| S054 | Long Beach Blvd | Crosstown Busway | 930 | 420 |
| S055 | Avalon | Crosstown Busway | 4050 | 1770 |
| S056 | Harbor Gateway | Crosstown Busway | 6440 | 4230 |
| S057 | Vermont South | Crosstown Busway | 4790 | 2900 |
| S058 | Hawthorne | Crosstown Busway | 2440 | 1640 |
| S059 | Aviation South | Crosstown Busway | 7920 | 5620 |

… (4 more rows in the original file)

## pipeline\_CHANGELOG.md

[Open the file](inputs/pipeline_CHANGELOG.md) · text, 4 KB

# rider-stats pipeline changelog

Newest first. SI = Sanjay Ivanova, JM = Jason Myers, DO = Duane Okafor, EM = Evelyn Matthews.
Dates are deploy dates. "From service day" is the first day of travel processed under the change.

## 3.9.2 (2026-03-09)
- Station lookup pinned to `station_lookup_2026b.csv`. Export step now refuses to run if the lookup is older than the station table. (SI, DR-131)
- Docs: typo in the OD column notes.

## 3.9.1 (2026-02-24)
- Switched the export lookup back after the February mix-up. W09 onward is right. (SI, DR-131)

## 3.9.0 (2026-02-03)
- New station lookup `2026a` for the Crosstown Busway renames. Used at export only, after noise is added.
- CSV export writes UTF-8 without the byte-order mark.

## 3.8.1 (2026-01-12)
- Retry on SAE file-transfer timeouts, three attempts then page SI.
- EQ: header row now says "boardings (limited)" to match the data dictionary. No change to figures.

## 3.8.0 (2025-12-03)
- Validator retry-queue duplicates are dropped before counting. Keyed on validator serial plus transaction counter. (SI)
- W47 rerun as R1 on the corrected taps.

## 3.7.2 (2025-11-21)
- Hourly trial outputs T1 and T2 purged from SAE scratch.

## 3.7.1 (2025-10-30)
- Added an hourly grain option for trials. Not on any schedule.
- Faster limiting step, about 40 percent less memory on big event days. Same selection rule.

## 3.7.0 (2025-10-14)
- OD: transfers within 45 minutes are joined into one trip before pairs are formed. Was 30. Limit of 9 pairs, one count per pair, unchanged.

## 3.6.1 (2025-09-25)
- Fixed a rounding error in the portal charts. Files were never affected.
- DSB: axis label changed from "riders" to "boardings" to go with 3.6.0.

## 3.6.0 (2025-09-12)
- DSB reports boardings (every tap) in place of distinct cards at each station, so the daily series lines up with the NTD monthly. From service day 2025-09-15. Asked for by Open Data (JM), a lot of portal users had been confused by the two not matching.
- Daily limit stays at 4 per card. Sigma stays at 120. No change to file layout.
- Portal description updated.

## 3.5.2 (2025-08-20)
- Portal upload moved to the new API. Retries on 5xx.

## 3.5.1 (2025-07-31)
- Logging: run times to the SAE dashboard.
- Dropped the old PDF summary that nobody opened. (JM agreed)

## 3.5.0 (2025-07-08)
- Person key code tidied. Same order as before: account, paratransit customer number, card serial with replacements chained to the original.
- Back-tested on June, identical output.

## 3.4.3 (2025-06-10)
- One-off station-pair job for LA28-BASE. 25 pairs, one count per pair, sigma 15.

## 3.4.2 (2025-05-06)
- Service day now ends 02:59 for all modes. Busway used to end at 01:59.

## 3.4.1 (2025-04-02)
- One-off Laplace job template (counts one per card). First used for FCP-01.

## 3.4.0 (2025-03-04)
- Noise sampler swapped to the exact discrete version for both Gaussian and Laplace. Floating-point sampler removed. (SI)
- Regression suite run against 50,000 draws, variance within 0.4 percent of target.

## 3.3.2 (2025-01-13)
- Stations closed for smoke Jan 8 to 10 are reported like any other day, noise and all. No blank cells.

## 3.3.1 (2024-12-16)
- EQ: "Regional pass" folded into "Other" after the fare table change. Still 6 categories.

## 3.3.0 (2024-11-05)
- OD file now carries station names next to the IDs. No change to figures.

## 3.2.1 (2024-10-08)
- EQ first production run. 90 boardings per card-quarter, sigma 1160.

## 3.2.0 (2024-09-10)
- Limits are applied by uniform random selection. Previously the earliest taps of the day were kept, which undercounted evenings.

## 3.1.1 (2024-08-13)
- OD first production run. Each card counts once per station pair per month, up to 9 pairs, sigma 45.

## 3.1.0 (2024-07-22)
- Negative counts are kept in the files. Portal charts floor at zero for display only. (EM asked, JM fine with it)

## 3.0.1 (2024-07-10)
- Typo in station name, Grand Pacific.

## 3.0.0 (2024-07-01)
- First version under IT-27. DSB counts distinct cards at each station each day, up to 4 stations per card, sigma 120.
- Runs entirely inside the Secure Analysis Environment.

## pipeline\_config.json

[Open the file](inputs/pipeline_config.json) · JSON data, 3 KB

```
{
  "pipeline": "rider-stats",
  "version": "3.9.2",
  "generated": "2026-04-20T06:02:11-07:00",
  "environment": "SAE-prod",
  "person_key": {
    "order": [
      "account_id",
      "paratransit_customer_id",
      "card_serial"
    ],
    "note": "first non-null wins; replaced cards are chained to the original serial"
  },
  "calendar": {
    "service_day_start": "03:00",
    "service_day_end": "02:59",
    "timezone": "America/Los_Angeles"
  },
  "noise": {
    "sampler": "discrete_exact",
    "rng": "os_csprng",
    "seed_logging": false,
    "noise_retained_after_release": false
  },
  "products": {
    "DSB": {
      "schedule": "weekly, Monday 10:00",
      "grain": [
        "service_day",
        "station_id"
      ],
      "metric": "boarding_taps",
      "per_cell_cap": null,
      "max_per_key_per_day": 4,
      "selection": "uniform_random",
      "max_active_days": null,
      "mechanism": "discrete_gaussian",
      "sigma": 120,
      "l2_sensitivity": 2.0,
      "negative_values": "keep",
      "export_lookup": "station_lookup_2026b.csv"
    },
    "OD": {
      "schedule": "monthly",
      "grain": [
        "month",
        "origin_id",
        "destination_id"
      ],
      "metric": "distinct_person_key",
      "per_cell_cap": 1,
      "max_cells_per_key": 9,
      "selection": "uniform_random",
      "mechanism": "discrete_gaussian",
      "sigma": 45,
      "l2_sensitivity": 3.0,
      "negative_values": "keep"
    },
    "EQ": {
      "schedule": "quarterly",
      "grain": [
        "fiscal_quarter",
        "line_id",
        "fare_category"
      ],
      "metric": "boarding_taps",
      "per_cell_cap": null,
      "max_per_key_per_quarter": 90,
      "selection": "uniform_random",
      "mechanism": "discrete_gaussian",
      "sigma": 1160,
      "l2_sensitivity": 90.0,
      "negative_values": "keep"
    },
    "NTD_MR20_RAIL": {
      "schedule": "monthly",
      "grain": [
        "month",
        "mode"
      ],
      "metric": "boarding_taps",
      "mechanism": "none",
      "sigma": null
    }
  },
  "remaining_FY26_schedule": [
    {
      "product": "DSB",
      "service_days": "2026-04-20 to 2026-06-30",
      "releases": "every Monday, last one 2026-07-06"
    },
    {
      "product": "OD",
      "months": [
        "2026-04",
        "2026-05",
        "2026-06"
      ],
      "releases": [
        "2026-05-12",
        "2026-06-16",
        "2026-07-14"
      ]
    },
    {
      "product": "EQ",
      "quarters": [
        "FY26-Q4"
      ],
      "releases": [
        "2026-07-16"
      ]
    }
  ]
}
```

## release\_ledger\_2026-04-21.xlsx

[Open the file](inputs/release_ledger_2026-04-21.xlsx) · Excel workbook, 20 KB

**Sheet: Ledger**

| IT-27 release ledger, service years FY25 and FY26 to date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Export 2026-04-21 08:12, ledger custodian S. Ivanova. noise\_scale is sigma for Gaussian rows and b for Laplace rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| release\_id | product | service\_from | service\_to | released\_on | status | mechanism | noise\_scale | l1\_sensitivity | l2\_sensitivity | unit | contribution\_limit | cells | row\_epsilon | row\_delta | charged\_year |
| DSB-2024-W27 | DSB | 2024-07-01 | 2024-07-07 | 2024-07-08 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W28 | DSB | 2024-07-08 | 2024-07-14 | 2024-07-15 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W29 | DSB | 2024-07-15 | 2024-07-21 | 2024-07-22 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W30 | DSB | 2024-07-22 | 2024-07-28 | 2024-07-29 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W31 | DSB | 2024-07-29 | 2024-08-04 | 2024-08-05 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W32 | DSB | 2024-08-05 | 2024-08-11 | 2024-08-12 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-07 | OD | 2024-07-01 | 2024-07-31 | 2024-08-13 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W33 | DSB | 2024-08-12 | 2024-08-18 | 2024-08-19 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W34 | DSB | 2024-08-19 | 2024-08-25 | 2024-08-26 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-07 | NTD MR-20 rail | 2024-07-01 | 2024-07-31 | 2024-08-26 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W35 | DSB | 2024-08-26 | 2024-09-01 | 2024-09-03 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W36 | DSB | 2024-09-02 | 2024-09-08 | 2024-09-09 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W37 | DSB | 2024-09-09 | 2024-09-15 | 2024-09-16 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-08 | OD | 2024-08-01 | 2024-08-31 | 2024-09-18 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W38 | DSB | 2024-09-16 | 2024-09-22 | 2024-09-23 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-08 | NTD MR-20 rail | 2024-08-01 | 2024-08-31 | 2024-09-27 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W39 | DSB | 2024-09-23 | 2024-09-29 | 2024-09-30 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W40 | DSB | 2024-09-30 | 2024-10-06 | 2024-10-07 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W41 | DSB | 2024-10-07 | 2024-10-13 | 2024-10-14 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| EQ-FY25-Q1 | EQ | 2024-07-01 | 2024-09-30 | 2024-10-17 | Published | Discrete Gaussian | 1160 |   | 90 | card-quarter | 90 boardings per card-quarter | 738 | 0.5022 | 0 | FY25 |
| OD-2024-09 | OD | 2024-09-01 | 2024-09-30 | 2024-10-17 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W42 | DSB | 2024-10-14 | 2024-10-20 | 2024-10-21 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-09 | NTD MR-20 rail | 2024-09-01 | 2024-09-30 | 2024-10-25 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W43 | DSB | 2024-10-21 | 2024-10-27 | 2024-10-28 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W44 | DSB | 2024-10-28 | 2024-11-03 | 2024-11-04 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W45 | DSB | 2024-11-04 | 2024-11-10 | 2024-11-12 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W46 | DSB | 2024-11-11 | 2024-11-17 | 2024-11-18 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-10 | OD | 2024-10-01 | 2024-10-31 | 2024-11-18 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W47 | DSB | 2024-11-18 | 2024-11-24 | 2024-11-25 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W48 | DSB | 2024-11-25 | 2024-12-01 | 2024-12-02 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-10 | NTD MR-20 rail | 2024-10-01 | 2024-10-31 | 2024-12-02 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W49 | DSB | 2024-12-02 | 2024-12-08 | 2024-12-09 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2024-W50 | DSB | 2024-12-09 | 2024-12-15 | 2024-12-16 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-11 | OD | 2024-11-01 | 2024-11-30 | 2024-12-16 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2024-W51 | DSB | 2024-12-16 | 2024-12-22 | 2024-12-24 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-11 | NTD MR-20 rail | 2024-11-01 | 2024-11-30 | 2024-12-26 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2024-W52 | DSB | 2024-12-23 | 2024-12-29 | 2024-12-30 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W01 | DSB | 2024-12-30 | 2025-01-05 | 2025-01-06 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W02 | DSB | 2025-01-06 | 2025-01-12 | 2025-01-13 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2024-12 | OD | 2024-12-01 | 2024-12-31 | 2025-01-14 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| EQ-FY25-Q2 | EQ | 2024-10-01 | 2024-12-31 | 2025-01-16 | Published | Discrete Gaussian | 1160 |   | 90 | card-quarter | 90 boardings per card-quarter | 738 | 0.5022 | 0 | FY25 |
| DSB-2025-W03 | DSB | 2025-01-13 | 2025-01-19 | 2025-01-21 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2024-12 | NTD MR-20 rail | 2024-12-01 | 2024-12-31 | 2025-01-24 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2025-W04 | DSB | 2025-01-20 | 2025-01-26 | 2025-01-27 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W05 | DSB | 2025-01-27 | 2025-02-02 | 2025-02-03 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W06 | DSB | 2025-02-03 | 2025-02-09 | 2025-02-10 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2025-01 | OD | 2025-01-01 | 2025-01-31 | 2025-02-13 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2025-W07 | DSB | 2025-02-10 | 2025-02-16 | 2025-02-18 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W08 | DSB | 2025-02-17 | 2025-02-23 | 2025-02-24 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2025-01 | NTD MR-20 rail | 2025-01-01 | 2025-01-31 | 2025-02-27 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2025-W09 | DSB | 2025-02-24 | 2025-03-02 | 2025-03-03 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W10 | DSB | 2025-03-03 | 2025-03-09 | 2025-03-10 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| DSB-2025-W11 | DSB | 2025-03-10 | 2025-03-16 | 2025-03-17 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| OD-2025-02 | OD | 2025-02-01 | 2025-02-28 | 2025-03-18 | Published | Discrete Gaussian | 45 |   | 3 | card-month | 1 per card per station pair, up to 9 pairs | 3906 | 0.4315 | 0 | FY25 |
| DSB-2025-W12 | DSB | 2025-03-17 | 2025-03-23 | 2025-03-24 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |
| NTD-2025-02 | NTD MR-20 rail | 2025-02-01 | 2025-02-28 | 2025-03-25 | Published | None (exact) |   |   |   | n/a | none | 3 | 0 | 0 | FY25 |
| DSB-2025-W13 | DSB | 2025-03-24 | 2025-03-30 | 2025-03-31 | Published | Discrete Gaussian | 120 |   | 2 | card-day | 4 per card-day | 441 | 0.1079 | 0 | FY25 |

… (95 more rows and more columns in the original file)

**Sheet: Year summary**

| Charged to date against the annual allowance of 4.0 |   |   |   |
|---|---|---|---|
| charged\_year | product | rows | charged epsilon |
| FY25 | LA28-BASE | 1 | 2.1575 |
| FY25 | EQ | 3 | 0.5022 |
| FY25 | OD | 11 | 0.4315 |
| FY25 | DSB | 52 | 0.1079 |
| FY25 | FCP-01 | 1 | 0.1 |
| FY25 | Total |   | 3.2991 |
| FY25 | Left of 4.0 |   | 0.7009 |
| FY26 | RTM-2025 | 1 | 1.0113 |
| FY26 | EQ | 4 | 0.5022 |
| FY26 | OD | 10 | 0.4315 |
| FY26 | ANN-FY25 | 1 | 0.12 |
| FY26 | DSB | 42 | 0.1079 |
| FY26 | NITE-01 | 1 | 0.08 |
| FY26 | K14-01 | 1 | 0.08 |
| FY26 | STAD-01 | 1 | 0.06 |
| FY26 | Total |   | 2.3929 |
| FY26 | Left of 4.0 |   | 1.6071 |

**Sheet: How we charge**

- How the ledger is kept (S. Ivanova, last edited 2025-07-09)
- 1. One row per release. Rows are added the day a file leaves the Secure Analysis Environment (SAE).
- 2. row\_epsilon for Gaussian rows is sensitivity x sqrt(2 ln(1.25/delta)) / sigma at row\_delta.
- 3. charged\_year is the fiscal year of the release date (IT-27, 5.2).
- 4. Each product is charged at its largest row in the year, because the days, months and quarters do not overlap (IT-27, 5.4). One-off studies are their own product.
- 5. Withdrawn files are charged zero (IT-27, 5.5). Trials that stay in the SAE are logged with the run date in released\_on and charged zero.
- 6. l1 and l2 sensitivity are copied from the pipeline config when a product is set up.
- 7. NTD rows are logged for completeness.
- 8. cells is the number of figures in the file. DSB is 63 stations x 7 days. OD is 63 x 62 station pairs. EQ is 123 lines x 6 fare categories.
