# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Shawmut\_technology\_assessment\_report.docx

[Open the file](output/Shawmut_technology_assessment_report.docx) · Word document, 225 KB

Shawmut Regional Food Bank, Information Systems. April 23, 2026. For the grants committee of The Thaxter Foundation, meeting June 12, 2026.

#### The short version

**We are asking for \$197,840.** It would pay for dependable wireless and new scanners on the warehouse floor, and 15 laptops. We would put in **\$145,825** of our own for desktops and for the next release of Harvestline, the system that runs our orders and stock.

- **The slow mornings are our biggest technology problem, and we expect to fix them for nothing.** A setting keeps our main database on half of its processors. We will change it on April 27 and send you the result by May 15. New servers are not the answer, so please do not fund the \$164,380 server package.

- **The second problem does need money.** In four parts of the warehouse, 27 to 44 percent of scanner sessions end because the scanner loses its connection. The scanners are 11 to 14 years old and cannot run the next release of Harvestline.

- **AI demand forecasting: not now.** It needs data links and order history we do not have yet. The earliest sensible time to look again is autumn 2028.

- **Everything you pay for would be in daily use by September 21,** ahead of your December 31 deadline. Our yearly running costs would end up about \$2,200 lower than today.

#### What we have

We move 31.6 million pounds of food a year to 538 partner agencies, from a warehouse in Boston and a leased annex in Lynn that closes in January 2027. Four people run the technology.

| **Equipment**          | **Today**   | **What we found**                                                                                                      | **After the plan** |
|------------------------|-------------|------------------------------------------------------------------------------------------------------------------------|--------------------|
| PCs                    | 180         | 52 are on current Windows and 41 more can move to it free. 76 are too old, but only 37 of those are in real daily use. | 144                |
| Warehouse scanners     | 46          | Nine were not used once in March. The rest work, with faults.                                                          | 42, all new        |
| Wireless access points | 19          | Good in the offices. Weak in the freezer, cooler, Dry B and Dock South.                                                | 26: 19 new, 7 kept |
| Network switches       | 5           | Sound, but the two in the warehouse cannot power more access points.                                                   | 4: 2 new, 2 kept   |
| Servers and storage    | 3 and 1     | Bought in 2020. The busiest server uses 17 percent of its processors. Support can be renewed to August 2028.           | No change          |
| Harvestline            | Release 7.2 | Fixes for this release end June 30, 2027. Release 8.1 is out.                                                          | Release 8.1        |

#### How people really use it

We checked what people told us against the records. The two did not always match.

- **Scanners.** Operations asked for 60. In March the most in use at one moment was 26, with 30 positions scheduled. The fall needs more, but not 60.

- **Computers.** Of 69 older PCs we were about to replace, 10 sit under the desks of people who already have a laptop, 6 belonged to people who have left, and 8 are in a training room used twice a month.

- **Office software.** Seventy-six warehouse staff and drivers did not open a desktop Office program in 90 days. They read email on their phones. We pay for the full license for all of them.

- **Agency orders.** About six orders in ten come by email, fax or phone. We type in about 260 a week at seven minutes each, or 30 hours of typing. Since 2023 we have paid \$6,400 a year for a web ordering module in Harvestline that no agency has been set up to use.

- **Help desk.** Of 714 requests in six months, 162 were about scanners and 117 about Harvestline being slow or stuck. Of those 117, 104 were logged between 6 and 10 in the morning.

#### What is holding us back

##### 1. Slow mornings

Releasing the day's picking work should take about ten minutes. It takes forty or more, and trucks due out at 7:30 leave at 8:15. Until about 9:30, scanners everywhere in the building take about four seconds to respond. Later in the day it is less than one.

The database server hits a ceiling at half power from 6:00 to 9:30 every working morning

(picture: Line chart of processor use by time of day, averaged over ten working days. It jumps to 51 percent at 6 am, stays flat until about 9:30, then drops to about 24 percent for the rest of the day.)

The flat top is the clue. A server that was simply overworked would climb toward 100 percent. This one stops at half while about 16 jobs wait in line. Storage and memory are as quick then as at any other time.

The server has eight processors but presents them as eight separate chips, and our edition of the database software will use only four chips. It is like a kitchen with eight cooks and four stoves. Presenting the same processors as two chips of four lets it use them all. The change takes ten minutes one evening, and we already own the licenses.

We are confident but it is not yet proven. If the mornings do not improve, we will tell you before June 12.

##### 2. Scanners that cut out

This is a separate problem. The morning wait affects everyone everywhere. Cut-outs happen all day, but 92 percent of them are in four areas. In the freezer, people take their gloves off to sign back in.

Share of scanner sessions that ended in a lost connection, March 2026

(picture: Bar chart. Freezer 44 percent, Dock South 31, Dry B 29, Cooler 27, Dock North 6, Dry A 4, Receiving 2.)

A March survey found weak signal in the same four areas. New scanners alone would not cure that, and neither would new wireless alone, because the scanners are failing too: 63 repair requests in six months.

##### 3. An old release of Harvestline

Release 8.1 needs every scanner and computer to be on a current system first. So the old scanners and PCs are what stand between us and 8.1. Without it we lose vendor fixes after June 30, 2027.

##### 4. Orders typed by hand

Typing takes 30 hours a week, and mistakes turn into short deliveries. We already own the fix and only need to switch it on.

##### What is not holding us back

The servers, the storage, the office wireless and most of our PCs are fine. They should not take grant money.

#### What we would upgrade, in order

[TABLE]

Grant-funded work finishes before the holiday freeze; Harvestline 8.1 follows it

(picture: Timeline from April 2026 to March 2027. Free work runs April to September. Computers, wireless and scanners run July to September 21. The holiday freeze runs September 28 to January 8. Harvestline 8.1 is built and tested from September 14 and goes live February 16.)

**Why this order.** The free fixes come first because they cost nothing and help at once. Wireless goes in just ahead of the scanners that depend on it. The scanners must be done before September 28, when we stop all change on the warehouse floor until January 8. A scanner change in October 2022 went badly and we will not repeat it.

**Why 8.1 is not live before the holidays.** The vendor needs 22 weeks and three days in a row with the warehouse stopped. The July start would finish on December 14, in the middle of the freeze. The September 14 start finishes at Presidents Day weekend, when we are closed for three days. That is after your December 31 deadline, so we are paying for it ourselves. We would sign with the vendor in July, once we know your decision, because 8.1 cannot run without the new scanners.

##### We are buying less than we were quoted

| **Item**            | **Quoted** | **We would buy** | **Why**                                                                                                                         |
|---------------------|------------|------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Scanners            | 60         | 42               | 38 needed at the fall peak, plus 4 spares. Ten are cold storage models.                                                         |
| Access points       | 30         | 19               | Not the offices, which work, or the annex, which closes.                                                                        |
| Switches            | 5          | 2                | Only the warehouse ones. We need a stronger model (\$5,960, not \$4,180): the one quoted could not power the new access points. |
| Computers           | 69         | 32               | 37 are in daily use. Good spares cover 5 of them.                                                                               |
| Servers and storage | 3 and 1    | None             | They have plenty of room, including for Harvestline 8.1.                                                                        |

#### What we would turn down or leave alone

- **Northgate's server package, \$164,380: no.** It replaces equipment that is not the cause. It would also need at least \$3,120 a year in extra licenses. Signing this month would not help: anything ordered before June 15 cannot be charged to your grant.

- **AI demand forecasting (PantryIQ), \$58,000 a year for three years: not now.** The idea is reasonable but we are not ready for it. It needs to swap data with Harvestline twice a day in both directions, which our present release cannot do. It needs 24 months of clean order history for each agency, and most of our orders are still typed in by hand, with errors. It would cost \$174,000, of which a grant could cover only the first year. If web ordering starts this fall, we will have the history by autumn 2028.

- **A separate web ordering product (OrderPantry), \$24,000 plus \$9,000 a year: no.** We already pay for one. We will start with about 20 agencies in June and widen it before the freeze.

- **Left as they are:** six scale and label stations (they need new scale hardware to change, so we will put them on their own network), two refrigeration consoles, two lobby kiosks and four Macs.

- **Training room PCs: retired, not replaced.** Two sessions a month can borrow shared laptops. If that does not work, eight desktops would cost \$7,240.

#### What could go wrong

- **The September window is tight.** Scanners take nine weeks to arrive, and the plan has four working days to spare before the freeze. Old and new scanners can run side by side, so if delivery slips we change over the areas that are ready and stop. Money for any item not in use by December 31 would come back to you.

- **The stronger switches take ten weeks and arrive five days before we need them.** If they are late, we borrow two suitable ones from the offices.

- **The wireless quote ends May 29,** before your award date. We will ask the vendor to hold the price to June 30.

- **Harvestline 8.1 testing overlaps the holidays.** If a rehearsal fails, we would move to Memorial Day weekend 2027, still before fixes for our present release end. We would need to agree that with the vendor.

- **Our reserve is small:** \$4,175 of our own money, and no more until July 2027.

#### Running costs

Our Chief Financial Officer set a rule that yearly costs may not rise. They will not. No staff time is counted as a saving.

| **Added each year**     | **Amount**   | **From** | **Stopped each year**    | **Amount**   | **From** |
|-------------------------|--------------|----------|--------------------------|--------------|----------|
| Harvestline maintenance | \$7,700      | Mar 2027 | Microsoft 365 licenses   | \$11,748     | Sep 2026 |
| Scanner licenses        | \$2,230      | Jun 2027 | Adobe licenses, 19 of 38 | \$3,010      | Sep 2026 |
| Scanner management      | \$2,268      | Aug 2027 | Old wireless support     | \$1,480      | May 2027 |
| Wireless management     | \$1,862      | Jul 2027 |                          |              |          |
| **Total added**         | **\$14,060** |          | **Total stopped**        | **\$16,238** |          |

In a full year we go from \$106,511 to \$104,334. One bill is still to come: the office wireless and office switches lose maker support during 2027. Replacing them would cost about \$19,000, which we will put in a later budget.

#### What we are asking for

|                                       | **Thaxter**   | **Food bank** | **Total**     |
|---------------------------------------|---------------|---------------|---------------|
| Warehouse wireless                    | \$47,782      |               | \$47,782      |
| Scanners                              | \$131,458     |               | \$131,458     |
| Laptops (15)                          | \$18,600      |               | \$18,600      |
| Desktops (17)                         |               | \$15,385      | \$15,385      |
| Harvestline 8.1 and database licenses |               | \$130,440     | \$130,440     |
| **Total**                             | **\$197,840** | **\$145,825** | **\$343,665** |

**We ask the Foundation for \$197,840.** Labor is \$15,980 of that, or 8 percent, against your limit of 15. Our \$145,825 comes from \$150,000 our board has set aside, available from July 1, 2026. The other \$4,175 is our reserve. The plan depends on no other money.

If the award is smaller, please keep the wireless and scanners together: \$179,240. Each depends on the other. We would then have to find the laptop money before February, because Harvestline 8.1 needs it.

The workbook that goes with this report lists every item we have, every price, and how we worked out each quantity.

## Shawmut\_technology\_plan\_workbook.xlsx

[Open the file](output/Shawmut_technology_plan_workbook.xlsx) · Excel workbook, 68 KB

**Sheet: Overview**

| Technology plan workbook |   |   |   |   |
|---|---|---|---|---|
| Shawmut Regional Food Bank. Supports the report of April 23, 2026 to the Thaxter Foundation. |   |   |   |   |
| The money | Thaxter | Food bank | Total | Where to look |
| Warehouse wireless | 47782 | 0 | 47782 | Buy list |
| Scanners | 131458 | 0 | 131458 | Buy list |
| Computers: laptops | 18600 | 0 | 18600 | Buy list |
| Computers: desktops | 0 | 15385 | 15385 | Buy list |
| Harvestline 8.1 and database licenses | 0 | 130440 | 130440 | Buy list |
| Total | 197840 | 145825 | 343665 | Who pays |
| Our reserve, from the \$150,000 our board set aside |   | 4175 |   | Who pays |
| The equipment | Today | Buy | After | Where to look |
| PCs | 180 | 32 | 144 | PCs |
| Scanners | 46 | 42 | 42 | Scanners |
| Access points | 19 | 19 | 26 | Network |
| Switches in use | 5 | 2 | 4 | Network |
| Physical servers and storage unit | 4 | 0 | 4 | Servers |
| Yearly running costs | Today | After | Change | Where to look |
| Full year, once everything is in place | 106511 | 104334 | -2177.4 | Running costs |
| Sheet | What it shows |   |   |   |
| Buy list | Each item, quantity, price, who pays, order and in-use dates |   |   |   |
| Who pays | Totals by payer, and checks against your terms |   |   |   |
| How many | How each quantity was worked out |   |   |   |
| Schedule | Month by month |   |   |   |
| Date checks | Lead times against the freeze and your deadline |   |   |   |
| Running costs | Before and after, and when each change starts |   |   |   |
| PCs, Scanners, Servers, Network | Everything we have and what happens to it |   |   |   |
| Turned down | What we are not buying, and why |   |   |   |
| Evidence | The measurements behind the findings |   |   |   |
| Assumptions | What we assumed, and our sources |   |   |   |

**Sheet: Buy list**

| What we would buy |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices are from vendor quotes dated March and April 2026. Quantities link to the How many sheet. No tax, no contingency. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Quote | Quantity | Unit price | Amount | Who pays | Type | Grant term it falls under | Order by | Arrives | In daily use by |
| Warehouse wireless |   |   |   |   |   |   |   |   |   |   |   |
| W1 | Access point, with mount | Tidewater TW-2609, Mar 18 | 19 | 1140 | 21660 | Thaxter | Equipment | 3.1 | 2026-06-15 | 2026-07-20 | 2026-09-11 |
| W2 | Heated enclosure with antennas, freezer | Tidewater TW-2609, Mar 18 | 4 | 790 | 3160 | Thaxter | Equipment | 3.1 | 2026-06-15 | 2026-07-20 | 2026-09-11 |
| W3 | Access point management, first 12 months | Tidewater TW-2609, Mar 18 | 19 | 98 | 1862 | Thaxter | Subscription | 3.4 | 2026-06-15 | 2026-07-20 | 2026-09-11 |
| W4 | Switch, 48 ports, 740 watts, 3-year cover | Tidewater TW-2609, Mar 18 (alternative model) | 2 | 5960 | 11920 | Thaxter | Equipment | 3.1, 3.2 | 2026-06-15 | 2026-08-24 | 2026-08-30 |
| W5 | Access point installation and tuning | Tidewater TW-2609, Mar 18 | 19 | 215 | 4085 | Thaxter | Labor | 3.5 | 2026-06-15 |   | 2026-09-11 |
| W6 | New cable runs (counted as labor) | Tidewater TW-2609, Mar 18 | 11 | 345 | 3795 | Thaxter | Labor | 3.5 | 2026-06-15 |   | 2026-08-14 |
| W7 | Switch installation | Tidewater TW-2609, Mar 18 | 2 | 650 | 1300 | Thaxter | Labor | 3.5 | 2026-06-15 |   | 2026-08-30 |
| Scanners |   |   |   |   |   |   |   |   |   |   |   |
| S1 | Zebra MC9400 scanner | Pierpoint PM-11873, Mar 30 | 32 | 1985 | 63520 | Thaxter | Equipment | 3.1 | 2026-06-15 | 2026-08-17 | 2026-09-21 |
| S2 | Zebra MC9400 scanner, cold storage model | Pierpoint PM-11873, Mar 30 | 10 | 2560 | 25600 | Thaxter | Equipment | 3.1 | 2026-06-15 | 2026-08-17 | 2026-09-21 |
| S3 | Repair cover, 3 years | Pierpoint PM-11873, Mar 30 | 42 | 265 | 11130 | Thaxter | Equipment | 3.2 | 2026-06-15 |   | 2026-09-21 |
| S4 | Charging cradle, 5 slots | Pierpoint PM-11873, Mar 30 | 9 | 640 | 5760 | Thaxter | Equipment | 3.1 | 2026-06-15 | 2026-08-17 | 2026-09-21 |
| S5 | Spare battery | Pierpoint PM-11873, Mar 30 | 42 | 95 | 3990 | Thaxter | Equipment | 3.1 | 2026-06-15 | 2026-08-17 | 2026-09-21 |
| S6 | Harvestline scanner license, perpetual | Harvestline HS-SOW-5517 rev B, Mar 26 | 42 | 295 | 12390 | Thaxter | License | 3.3 | 2026-06-15 |   | 2026-09-21 |
| S7 | Scanner management, first 12 months | Pierpoint PM-11873, Mar 30 | 42 | 54 | 2268 | Thaxter | Subscription | 3.4 | 2026-06-15 | 2026-08-17 | 2026-09-21 |
| S8 | Set-up, pilot support and floor training | Pierpoint PM-11873, Mar 30 | 1 | 6800 | 6800 | Thaxter | Labor | 3.5 | 2026-06-15 |   | 2026-09-21 |
| Computers |   |   |   |   |   |   |   |   |   |   |   |
| C1 | Laptop with dock, 3-year on-site cover | Longwharf LW-40772, Apr 7 | 15 | 1240 | 18600 | Thaxter | Equipment | 3.1, 3.2 | 2026-06-15 | 2026-07-06 | 2026-07-17 |
| C2 | Desktop, 3-year on-site cover | Longwharf LW-40772, Apr 7 | 17 | 905 | 15385 | Food bank | Equipment |   | 2026-07-06 | 2026-07-20 | 2026-08-07 |
| Harvestline 8.1 |   |   |   |   |   |   |   |   |   |   |   |
| H1 | Database license, two-core pack, perpetual | Longwharf LW-40772, Apr 7 | 4 | 3210 | 12840 | Food bank | License |   | 2026-07-31 |   | 2027-02-16 |
| H2 | 8.1 license uplift, one time | Harvestline HS-SOW-5517 rev B, Mar 26 | 1 | 21600 | 21600 | Food bank | License |   | 2026-07-10 |   | 2027-02-16 |
| H3 | Conversion, configuration, reports and links | Harvestline HS-SOW-5517 rev B, Mar 26 | 1 | 67400 | 67400 | Food bank | Labor |   | 2026-07-10 |   | 2027-02-16 |
| H4 | Training and on-site go-live support | Harvestline HS-SOW-5517 rev B, Mar 26 | 1 | 28600 | 28600 | Food bank | Labor |   | 2026-07-10 |   | 2027-02-16 |
|   | Total |   |   |   | 343665 |   |   |   |   |   |   |
| W4: the quote says the customer must confirm power in each closet. The quoted switch is \$4,180 with 370 watts and falls short in both closets, so we priced the \$5,960 alternative. We assume the same \$650 to install it. |   |   |   |   |   |   |   |   |   |   |   |
| Tidewater's quote runs out on May 29, before the award date. We will ask them in May to hold it to June 30. The other prices hold past the order dates shown: Pierpoint to June 28, Longwharf to July 31, Harvestline to September 30. |   |   |   |   |   |   |   |   |   |   |   |
| H2 to H4: a 10 percent deposit (\$11,760) holds the September 14 start and is paid after July 1, when our money is released. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Who pays**

| Who pays for what |   |   |   |   |
|---|---|---|---|---|
| All amounts link to the Buy list. |   |   |   |   |
| Part of the plan | Thaxter | Food bank | Total | Note |
| Warehouse wireless | 47782 | 0 | 47782 | In daily use by September 11 |
| Scanners | 131458 | 0 | 131458 | In daily use by September 21 |
| Computers: 15 laptops | 18600 | 0 | 18600 | In daily use by July 17 |
| Computers: 17 desktops | 0 | 15385 | 15385 | Ours, to keep the request inside the \$200,000 limit |
| Harvestline 8.1 and its database licenses | 0 | 130440 | 130440 | Ours. Live in February 2027, after your December 31 date |
| Total | 197840 | 145825 | 343665 |   |
| Amount requested from Thaxter | 197840 |   |   |   |
| Checks against the grant terms |   |   |   |   |
| Test | Our figure | Limit | Passes? | Term |
| Award size | 197840 | 200000 | Yes | 2 |
| Labor of every kind, including cable runs | 15980 | 29676 | Yes | 3.5: 15 percent of the award |
| Labor as a share of the award | 0.0808 | 0.15 | Yes | 3.5 |
| Last funded item in daily use | 2026-09-21 | 2026-12-31 | Yes | 5 and 5.1 |
| Earliest order for a funded item | 2026-06-15 | 2026-06-15 | Yes | 4.2 and 5 |
| Lines that add to the total | 343665 | 343665 | Yes | Nothing missed or counted twice |
| Our own money |   |   |   |   |
| Set aside by our board, available from July 1, 2026 | 150000 |   |   |   |
| Committed in this plan | 145825 |   |   |   |
| Held back for surprises | 4175 |   |   |   |
| There is no more board money before the year starting July 1, 2027. The reserve is thin, so prices are fixed in the quotes and we buy nothing the plan does not need. Staff time for testing Harvestline 8.1 (250 to 350 hours on the vendor's estimate) comes from existing staff and is not charged to … |   |   |   |   |
| If the award is smaller |   |   |   |   |
| The wireless and scanner work belongs together. Scanners on weak wireless still cut out, and wireless alone leaves us with scanners that cannot run the next release. |   |   |   |   |
| We could work with | Amount |   |   | What gives |
| Wireless and scanners only | 179240 |   |   | We would have to find the laptop money elsewhere before February, because Harvestline 8.1 needs current Windows |
| Wireless only | 47782 |   |   | Fewer cut-outs with the old scanners. Harvestline 8.1 could not go live until the scanners were funded |

**Sheet: How many**

| How we set the quantities |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue numbers are inputs from our records or a quote. Black numbers are calculated. |   |   |   |   |   |   |
| 1. Scanners: Pierpoint quoted 60 |   |   |   |   |   |   |
| Positions that carry a scanner | Day, Mar 2026 | Evening, Mar 2026 | Day, fall peak | Evening, fall peak |   |   |
| Receiving | 5 | 2 | 6 | 3 |   |   |
| Putaway and replenishment | 5 | 3 | 6 | 4 |   |   |
| Dry pick | 9 | 5 | 17 | 9 |   |   |
| Freezer and cooler pick | 6 | 2 | 9 | 4 |   |   |
| Shipping and loading | 5 | 2 | 6 | 3 |   |   |
| Total positions | 30 | 14 | 44 | 23 |   |   |
| Working | Cold room | Everywhere else | Total |   |   | Where it comes from |
| Day positions scheduled, March | 6 | 24 | 30 |   |   | Table above |
| Most in use at one moment, any day in March | 6 | 20 | 26 |   |   | Scanner log, 20 working days. Counted to the last scan, because about 5 sessions a day are left signed in for nine hours |
| Share of positions really using a scanner | 1 | 0.8333 | 0.8667 |   |   | Best day, not the average |
| Day positions scheduled, fall peak | 9 | 35 | 44 |   |   | Table above. Day is the larger shift and the two shifts do not overlap |
| Scanners needed at the fall peak | 9 | 29 | 38 |   |   | Positions x share in use |
| Spares at 10 percent | 1 | 3 | 4 |   |   | Our judgment. Each scanner also has three-year repair cover |
| Scanners to buy | 10 | 32 | 42 |   |   | Unit prices hold from 30 upward |
| Charging cradles (5 slots each) |   |   | 9 |   |   | A slot for every scanner |
| Spare batteries |   |   | 42 |   |   | One each, so one charges while the other works across two shifts |
| If all 44 fall positions ever used a scanner at the same moment we would be two short. The log shows no day like that. Five of the best old scanners stay on the shelf through this holiday season as cover. |   |   |   |   |   |   |
| 2. Access points and cable runs: Tidewater quoted 30 and 13 |   |   |   |   |   |   |
| Area | Today | Proposed by survey | New cable runs | We buy | Cable runs we buy | Why |
| 1st floor office | 3 | 3 | 0 | 0 | 0 | Leave. Signal and retries are good and staff say it is fine |
| 2nd floor office | 4 | 4 | 0 | 0 | 0 | Leave. Same |
| Receiving | 1 | 1 | 0 | 1 | 0 | Scanners roam across the floor, so it must be one system |
| Dry A (aisles 1-18) | 2 | 4 | 2 | 4 | 2 | Signal just meets the target. Same system, and two access points heard everywhere |
| Dry B (aisles 19-34) | 2 | 4 | 3 | 4 | 3 | Weak signal |
| Dock North | 1 | 2 | 1 | 2 | 1 | Same system, and two heard everywhere |
| Cooler | 1 | 2 | 1 | 2 | 1 | Weak signal |
| Freezer | 2 | 4 | 3 | 4 | 3 | Weakest signal in the building |
| Dock South | 1 | 2 | 1 | 2 | 1 | Weak signal |
| Lynn annex | 2 | 4 | 2 | 0 | 0 | Lease ends January 31, 2027. Nothing bought for it |
| Total | 19 | 30 | 13 | 19 | 11 |   |
| 3. Switches: Tidewater quoted five with 370 watts of power |   |   |   |   |   |   |
| The switches feed power to the access points, cameras and phones. The quoted model runs out of power in both warehouse closets, so we need the 740-watt version, and only there. |   |   |   |   |   |   |
| Power check, watts | Dry side closet (IDF-B) | Cold side closet (IDF-C) |   |   |   | Where it comes from |
| Power in use today | 263.2 | 253.1 |   |   |   | Switch readings, April 9 |
| Old access points that come out | 6 | 4 |   |   |   | Areas fed by each closet |
| Power each old one uses | 15.4 | 15.4 |   |   |   | Switch readings |
| New access points going in | 11 | 8 |   |   |   | Table above |
| Power to allow for each new one | 30 | 30 |   |   |   | Class 4 device: the switch reserves 30 watts a port |
| Power needed after the change | 500.8 | 431.5 |   |   |   |   |
| Enough with the quoted 370-watt switch? | No | No |   |   |   |   |
| Enough with the 740-watt switch? | Yes | Yes |   |   |   |   |
| Switches to buy | 1 | 1 | 2 |   |   | Office closets have 740-watt switches and few demands. Annex closes |
| 4. Computers: Longwharf was asked to price 69 |   |   |   |   |   |   |
| Computers with processors too old for current Windows | Count |   |   |   |   | What happens |
| Reporting to our management system | 69 |   |   |   |   | This is the 69 |
| In daily use | 37 |   |   |   |   | Replace |
| Second PC, hardly used (13 hours or less in 90 days) | 10 |   |   |   |   | Collect. The person already has a newer laptop |
| Assigned to someone who has left | 6 |   |   |   |   | Collect |
| Training room, two sessions a month | 8 |   |   |   |   | Retire, not replaced |
| Scale and label stations | 6 |   |   |   |   | Keep. The scale hardware has no driver for current Windows |
| Lobby check-in kiosks | 2 |   |   |   |   | Keep. Special version, still supported |
| Laptops to buy | 15 |   |   |   |   | One for one |
| Desktops in daily use to replace | 22 |   |   |   |   |   |
| Less: good spares already in storage | 5 |   |   |   |   | Wiped and ready |
| Desktops to buy | 17 |   |   |   |   |   |
| 5. Database licenses for the new Harvestline release |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Schedule**

| Month-by-month schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded months are when work happens. The red band is the holiday freeze: no change to Harvestline, scanners or the warehouse network from September 28 to January 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work | Dates | Apr 26 | May 26 | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 | Nov 26 | Dec 26 | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 |
| Free fixes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change the database setting | Apr 27, results by May 15 | ■ | ■ |   |   |   |   |   |   |   |   |   |   |   |   |
| Install Harvestline service pack 4 (free) | Test May 11-22, live May 30 |   | ■ |   |   |   |   |   |   |   |   |   |   |   |   |
| Free Windows upgrade: 41 PCs, and set up 5 spares | May 4 to Jun 12 |   | ■ | ■ |   |   |   |   |   |   |   |   |   |   |   |
| Collect 31 unused or unneeded PCs | Jun 15 to Jul 31 |   |   | ■ | ■ |   |   |   |   |   |   |   |   |   |   |
| Web ordering: pilot with about 20 agencies, then widen | Jun to Sep 25, sign-ups continue |   |   | ■ | ■ | ■ | ■ | ■ | ■ | ■ |   |   |   |   |   |
| Free server software updates | Jul to Sep, rest Oct to Dec |   |   |   | ■ | ■ | ■ | ■ | ■ | ■ |   |   |   |   |   |
| Cut unused licenses | Notice by Jul 31, effective Sep 1 |   |   |   | ■ | ■ | ■ |   |   |   |   |   |   |   |   |
| Computers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 laptops | Order Jun 15, in use Jul 6-17 |   |   | ■ | ■ |   |   |   |   |   |   |   |   |   |   |
| 17 desktops | Order Jul 6, in use Jul 20 to Aug 7 |   |   |   | ■ | ■ |   |   |   |   |   |   |   |   |   |
| Warehouse wireless |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order, then run 11 new cables | Order Jun 15, cables Jul 27 to Aug 14 |   |   | ■ | ■ | ■ |   |   |   |   |   |   |   |   |   |
| Change two switches in one weekend | Arrive Aug 24, weekend Aug 29-30 |   |   |   |   | ■ |   |   |   |   |   |   |   |   |   |
| Put up 19 access points, at night | Aug 31 to Sep 11 |   |   |   |   | ■ | ■ |   |   |   |   |   |   |   |   |
| Scanners |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order and set up | Order Jun 15, arrive Aug 17, ready Aug 28 |   |   | ■ | ■ | ■ |   |   |   |   |   |   |   |   |   |
| One-week pilot, then change over shift by shift | Aug 31 to Sep 4, then Sep 8-21 |   |   |   |   | ■ | ■ |   |   |   |   |   |   |   |   |
| Harvestline 8.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sign and pay deposit; buy database licenses | By Jul 10; licenses by Jul 31 |   |   |   | ■ |   |   |   |   |   |   |   |   |   |   |
| Build and configure on separate servers | Sep 14 to Dec 18 |   |   |   |   |   | ■ | ■ | ■ | ■ |   |   |   |   |   |
| User testing and two rehearsals | Dec 21 to Feb 12 |   |   |   |   |   |   |   |   | ■ | ■ | ■ |   |   |   |
| Go live, Presidents Day weekend | Feb 13-15, open Feb 16 |   |   |   |   |   |   |   |   |   |   | ■ |   |   |   |
| Fallback weekend if a rehearsal fails | May 29-31, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   | ■ |
| Other dates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thaxter: committee, award, closing report | Jun 12, Jun 15, report by Jan 29 |   |   | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |   |   |   |   |
| Leave the Lynn annex | Jan 11-31, 2027 |   |   |   |   |   |   |   |   |   | ■ |   |   |   |   |
| The same plan, month by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | What gets done |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| April 2026 | Change the database setting on the evening of the 27th, after the late shift. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| May | Compare two weeks of mornings before and after, and send you the result by the 15th. Ask Tidewater to hold its price. Test and install service pack 4. Start the free Windows upgrades (8 a week). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| June | Finish the Windows upgrades by the 12th. Committee on the 12th. On the 15th, if awarded, order wireless, scanners, scanner licenses and laptops. Start the web ordering pilot. Begin collecting unused PCs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| July | Our money is released on the 1st. No system work July 1 to 3 (stock count). Sign Harvestline 8.1 and pay the deposit by the 10th. Order desktops and database licenses. Laptops in use by the 17th. Give notice on unused licenses. Cabling starts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August | Desktops in use by the 7th. Cabling done by the 14th. Scanners arrive on the 17th and are set up. Switches arrive on the 24th and go in over the 29th and 30th. Access points and the scanner pilot start on the 31st. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September | License savings start on the 1st. Wireless done by the 11th. Harvestline 8.1 work starts on the 14th. Scanner change-over done by the 21st. Four working days in hand before the freeze on the 28th. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| October to December | Freeze on the warehouse floor. Harvestline builds 8.1 on separate servers. We update the remaining office servers. User testing starts December 21. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| January 2027 | Freeze ends on the 8th. Annex emptied from the 11th and its two PCs and network gear come back. Main block of user testing. Closing report to you by the 29th. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| February | Second rehearsal. Warehouse stopped February 13 to 15. Harvestline 8.1 in use on the 16th. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| March to June | Harvestline annual fee rises on March 1. Old scanners and old servers switched off. Wireless controller support ends April 30 and is not renewed. May 29 to 31 is the fallback go-live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Date checks**

| Do the dates work? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Lead times are from the quotes. Dates are calculated from the order date. |   |   |   |   |   |   |
| Step | Starts | Weeks | Ends or arrives | Must be done by | Days to spare | Why that limit |
| Access points: order to delivery | 2026-06-15 | 5 | 2026-07-20 | 2026-08-31 | 42 | Night work starts August 31 |
| Switches (740 watts): order to delivery | 2026-06-15 | 10 | 2026-08-24 | 2026-08-29 | 5 | Goes in over the weekend of August 29. If late, see the note below |
| Access point installation | 2026-08-31 | 2 | 2026-09-14 | 2026-09-28 | 14 | Holiday freeze starts September 28 |
| Scanners: order to delivery | 2026-06-15 | 9 | 2026-08-17 | 2026-08-17 | 0 | Set-up starts on arrival |
| Scanner set-up | 2026-08-17 | 2 | 2026-08-31 | 2026-08-31 | 0 | Pilot starts August 31 |
| Scanner pilot | 2026-08-31 | 1 | 2026-09-07 | 2026-09-08 | 1 | Change-over starts after Labor Day |
| Scanner change-over | 2026-09-08 | 2 | 2026-09-22 | 2026-09-28 | 6 | Holiday freeze starts September 28 |
| Laptops: order to delivery | 2026-06-15 | 3 | 2026-07-06 | 2026-12-11 | 158 | Office equipment can change until December 11 |
| Desktops: order to delivery | 2026-07-06 | 2 | 2026-07-20 | 2026-12-11 | 144 | Office equipment can change until December 11 |
| If the new switches are late, we swap in the two office switches, which already have 740 watts. The office can run on the 370-watt ones for a while (it uses 205 and 288 watts). That keeps the wireless work inside the September window. |   |   |   |   |   |   |
| Technicians: 46 free upgrades and spares, then 32 new computers, at 8 a week is about 10 weeks of work. The plan gives it 6 weeks from May 4 and 5 weeks from July 6, and finishes before the scanners arrive. |   |   |   |   |   |   |
| When could Harvestline 8.1 go live? |   |   |   |   |   |   |
| Start date offered | Starts | Weeks | Ready on | In the freeze? | Closed 3 days? | Result |
| July 13 | 2026-07-13 | 22 | 2026-12-14 | Yes | No | Lands in the holiday freeze, with no three-day stop. Not possible |
| September 14 | 2026-09-14 | 22 | 2027-02-15 | No | Yes | Ready as the warehouse closes for Presidents Day weekend, February 13 to 15. This is the one |
| January 11 | 2027-01-11 | 22 | 2027-06-14 | No | No | Two weeks after Memorial Day weekend, so the next stop is too late |
| March 8 | 2027-03-08 | 22 | 2027-08-09 | No | No | After fixes for our present release end on June 30, 2027 |
| Go-live needs three days in a row with the warehouse stopped, and all scanners and computers on current systems first. Even the July start would finish in mid-December, so "live before the holidays" is not on offer from the vendor. |   |   |   |   |   |   |

**Sheet: Running costs**

| Yearly running costs, before and after |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Software, support and subscriptions only. Last year's recovery project is left out, as you asked. |   |   |   |   |   |   |   |   |   |   |
| Item | Quantity today | Unit price | Per | Yearly today | Quantity after | Unit price after | Yearly after | Change | Change starts | Why |
| Microsoft 365, full license (E3) | 240 | 12.4 | user, month | 35712 | 147 | 12.4 | 21873.6 | -13838.4 | 2026-09-01 | See the working below. Annual term ends August 31 |
| Microsoft 365, frontline license (F3) | 0 | 2.6 | user, month | 0 | 67 | 2.6 | 2090.4 | 2090.4 | 2026-09-01 | Email and Teams on a phone or in a browser |
| Adobe Acrobat Pro | 38 | 13.2 | user, month | 6019.2 | 19 | 13.2 | 3009.6 | -3009.6 | 2026-09-01 | 19 of 38 people opened it in the last 90 days. The rest use the free reader |
| Harvestline maintenance | 1 | 31200 | year | 31200 | 1 | 38900 | 38900 | 7700 | 2027-03-01 | Rises the month after 8.1 goes live |
| Harvestline web ordering module | 1 | 6400 | year | 6400 | 1 | 6400 | 6400 | 0 | No change | Already paid for since July 2023. Now we use it |
| Harvestline scanner license maintenance | 0 | 0 | scanner, year | 0 | 42 | 53.1 | 2230.2 | 2230.2 | 2027-06-15 | 18 percent of \$295, from 12 months after purchase |
| Scanner management | 0 | 0 | scanner, year | 0 | 42 | 54 | 2268 | 2268 | 2027-08-17 | First 12 months are in the grant |
| Access point management | 0 | 0 | access point, year | 0 | 19 | 98 | 1862 | 1862 | 2027-07-20 | First 12 months are in the grant |
| Support for old wireless controller | 1 | 1480 | year | 1480 | 0 | 1480 | 0 | -1480 | 2027-05-01 | Maker support ends April 30, 2027, so there is nothing left to renew |
| Server support, three servers | 3 | 1390 | server, year | 4170 | 3 | 1390 | 4170 | 0 | No change | Renewable yearly to August 2028 |
| Storage support | 1 | 2150 | year | 2150 | 1 | 2150 | 2150 | 0 | No change | Renewable yearly to August 2028 |
| Virtual server software | 96 | 65 | core, year | 6240 | 96 | 65 | 6240 | 0 | No change | Paid through March 2028. Includes the current version |
| Scale station software | 6 | 210 | station, year | 1260 | 6 | 210 | 1260 | 0 | No change |   |
| Donor records system | 22 | 540 | user, year | 11880 | 22 | 540 | 11880 | 0 | No change |   |
| Total |   |   |   | 106511 |   |   | 104334 | -2177.4 |   |   |
| What goes up and what comes down, in a full year |   |   |   |   |   |   |   |   |   |   |
| Added | Yearly |   | Stopped | Yearly |   |   |   |   |   |   |
| Harvestline maintenance | 7700 |   | Microsoft 365 | 11748 |   |   |   |   |   |   |
| Scanner license maintenance | 2230.2 |   | Adobe Acrobat Pro | 3009.6 |   |   |   |   |   |   |
| Scanner management | 2268 |   | Old wireless support | 1480 |   |   |   |   |   |   |
| Access point management | 1862 |   |   |   |   |   |   |   |   |   |
| Total added | 14060.2 |   | Total stopped | 16237.6 |   |   |   |   |   |   |
| Net change in a full year (minus means lower) | -2177.4 |   |   |   |   |   |   |   |   |   |
| No staff time saved is counted here. We also turned down the optional upgrade cover on the database licenses (\$805 x 4 = \$3,220 a year). It would have pushed running costs above today's. |   |   |   |   |   |   |   |   |   |   |
| Microsoft 365 working |   |   |   |   |   |   |   |   |   |   |
| Group |   | Count | What happens |   |   |   |   |   |   |   |
| Paid for today |   | 240 | Annual term, ends August 31, 2026 |   |   |   |   |   |   |   |
| of which: office staff, supervisors and warehouse leads |   | 135 | Keep the full license |   |   |   |   |   |   |   |
| of which: kept as they are at HR's request |   | 4 | Keep the full license |   |   |   |   |   |   |   |
| of which: warehouse and drivers with mail over the frontline limit |   | 8 | Keep for now. Moving them later would save a further \$940.80 a year |   |   |   |   |   |   |   |
| Full licenses kept |   | 147 |   |   |   |   |   |   |   |   |
| Full licenses dropped or swapped |   | 93 |   |   |   |   |   |   |   |   |
| Not assigned to anyone |   | 3 | Drop |   |   |   |   |   |   |   |
| People who have left |   | 14 | Drop. Mail is kept as a shared mailbox |   |   |   |   |   |   |   |
| Shared mailboxes |   | 9 | Drop. They work without a license at their present size |   |   |   |   |   |   |   |
| Warehouse staff and drivers who never opened a desktop Office program in 90 days |   | 67 | Swap to the frontline license. They use email and Teams on their phones |   |   |   |   |   |   |   |
| Check: kept plus dropped equals paid for |   | Agrees |   |   |   |   |   |   |   |   |
| When each change reaches our budget |   |   |   |   |   |   |   |   |   |   |
| Budget year | Added |   | Stopped | Net |   |   |   |   |   |   |
| July 2026 to June 2027 | 2752.52 |   | 12544.7 | -9792.15 |   |   |   |   |   |   |
| July 2027 to June 2028 | 13871.2 |   | 16237.6 | -2366.4 |   |   |   |   |   |   |
| A change is counted from the month it starts. The first year looks better than a normal year because the grant pays the first 12 months of the new subscriptions. |   |   |   |   |   |   |   |   |   |   |

**Sheet: PCs**

| Every PC: 180 on our register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| By asset tag. Hours used are over the 90 days to April 10, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Type | Model | Bought | Where | How it is used | Hours used, 90 days | Runs current Windows? | What happens | Replaced with | When and why | What happens | PCs |
| SFB-2483 | Desktop | Dell OptiPlex 3050 Micro | 2018-05-16 | Agency Relations | Daily | 231 | No | Replace | New desktop | By August 7. Too old for current Windows | Replace | 37 |
| SFB-2800 | Desktop | Dell OptiPlex 3050 Micro | 2018-06-04 | Agency Relations | Daily | 318 | No | Replace | New desktop | By August 7. Too old for current Windows | Put back to work | 5 |
| SFB-2984 | Desktop | Dell OptiPlex 7040 SFF | 2017-11-06 | Agency Relations | Daily | 234 | No | Replace | New desktop | By August 7. Too old for current Windows | Upgrade free | 41 |
| SFB-2261 | Desktop | Dell OptiPlex 3050 Micro | 2017-07-06 | Development | Daily | 312 | No | Replace | New desktop | By August 7. Too old for current Windows | Keep as is | 60 |
| SFB-2340 | Desktop | Dell OptiPlex 7040 SFF | 2016-04-06 | Development | Daily | 364 | No | Replace | New desktop | By August 7. Too old for current Windows | Keep, on its own network | 6 |
| SFB-2758 | Desktop | Dell OptiPlex 3050 Micro | 2018-08-07 | Development | Daily | 184 | No | Replace | Spare from storage | By June 12. Light use, so a spare will do | Retire | 31 |
| SFB-2165 | Desktop | Dell OptiPlex 3050 Micro | 2017-07-25 | Executive | Daily | 207 | No | Replace | Spare from storage | By June 12. Light use, so a spare will do | Total on register | 180 |
| SFB-2198 | Desktop | Dell OptiPlex 3050 Micro | 2018-06-28 | Facilities | Daily | 155 | No | Replace | Spare from storage | By June 12. Light use, so a spare will do |   |   |
| SFB-2736 | Desktop | Dell OptiPlex 3050 Micro | 2017-03-06 | Facilities | Daily | 214 | No | Replace | New desktop | By August 7. Too old for current Windows | Less retired | -31 |
| SFB-2927 | Desktop | Dell OptiPlex 3050 Micro | 2017-11-01 | Facilities | Daily | 236 | No | Replace | New desktop | By August 7. Too old for current Windows | Less replaced | -37 |
| SFB-2138 | Desktop | Dell OptiPlex 3050 Micro | 2018-05-28 | Finance | Daily | 465 | No | Replace | New desktop | By August 7. Too old for current Windows | Plus bought | 32 |
| SFB-2822 | Desktop | Dell OptiPlex 3050 Micro | 2017-10-20 | Human Resources | Daily | 334 | No | Replace | New desktop | By August 7. Too old for current Windows | PCs after the plan | 144 |
| SFB-2259 | Desktop | Dell OptiPlex 3050 Micro | 2018-04-09 | Nutrition &amp; Programs | Daily | 463 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2506 | Desktop | Dell OptiPlex 7040 SFF | 2016-02-18 | Nutrition &amp; Programs | Daily | 191 | No | Replace | Spare from storage | By June 12. Light use, so a spare will do |   |   |
| SFB-2593 | Desktop | Dell OptiPlex 7040 SFF | 2016-12-02 | Nutrition &amp; Programs | Daily | 420 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2650 | Desktop | Dell OptiPlex 3050 Micro | 2018-08-12 | Nutrition &amp; Programs | Daily | 291 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2375 | Desktop | Dell OptiPlex 3050 Micro | 2017-09-03 | Operations | Daily | 219 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2399 | Desktop | Dell OptiPlex 3050 Micro | 2018-05-03 | Operations | Daily | 333 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2567 | Desktop | Dell OptiPlex 3050 Micro | 2018-09-07 | Operations | Daily | 244 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2649 | Desktop | Dell OptiPlex 7040 SFF | 2017-11-24 | Operations | Daily | 255 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2971 | Desktop | Dell OptiPlex 3050 Micro | 2017-05-10 | Operations | Daily | 317 | No | Replace | New desktop | By August 7. Too old for current Windows |   |   |
| SFB-2589 | Desktop | Dell OptiPlex 3050 Micro | 2018-10-14 | Volunteer Engagement | Daily | 179 | No | Replace | Spare from storage | By June 12. Light use, so a spare will do |   |   |
| SFB-2482 | Laptop | Dell Latitude 5480 | 2017-12-05 | Agency Relations | Daily | 440 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2297 | Laptop | Dell Latitude 5480 | 2017-08-19 | Development | Daily | 248 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2950 | Laptop | Dell Latitude 5480 | 2017-02-26 | Development | Daily | 258 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2342 | Laptop | Dell Latitude 5480 | 2017-05-12 | Facilities | Daily | 298 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2141 | Laptop | Dell Latitude 5480 | 2018-07-14 | Food Sourcing | Daily | 243 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2717 | Laptop | Dell Latitude 5480 | 2017-02-15 | Food Sourcing | Daily | 184 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2948 | Laptop | Dell Latitude 5480 | 2017-07-17 | Food Sourcing | Daily | 389 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2190 | Laptop | Dell Latitude 5480 | 2018-03-20 | Information Systems | Daily | 340 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2462 | Laptop | Dell Latitude 5480 | 2017-02-10 | Nutrition &amp; Programs | Daily | 273 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2885 | Laptop | Dell Latitude 5480 | 2017-07-24 | Nutrition &amp; Programs | Daily | 447 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2952 | Laptop | Dell Latitude 5480 | 2018-01-14 | Nutrition &amp; Programs | Daily | 421 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2679 | Laptop | Dell Latitude 5480 | 2017-08-07 | Operations | Daily | 361 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2803 | Laptop | Dell Latitude 5480 | 2018-05-07 | Operations | Daily | 309 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2824 | Laptop | Dell Latitude 5480 | 2018-04-23 | Operations | Daily | 349 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2924 | Laptop | Dell Latitude 5480 | 2017-10-05 | Operations | Daily | 220 | No | Replace | New laptop | By July 17. Too old for current Windows |   |   |
| SFB-2156 | Desktop | Dell OptiPlex 3060 Micro | 2018-06-25 | IT cage | In storage |   | Yes, when set up | Put back to work |   | By June 12. Replaces one of the five lighter-used desktops |   |   |
| SFB-2314 | Desktop | Dell OptiPlex 3060 Micro | 2019-04-17 | IT cage | In storage |   | Yes, when set up | Put back to work |   | By June 12. Replaces one of the five lighter-used desktops |   |   |
| SFB-2691 | Desktop | Dell OptiPlex 3060 Micro | 2019-10-23 | IT cage | In storage |   | Yes, when set up | Put back to work |   | By June 12. Replaces one of the five lighter-used desktops |   |   |
| SFB-2745 | Desktop | Dell OptiPlex 3060 Micro | 2018-03-13 | IT cage | In storage |   | Yes, when set up | Put back to work |   | By June 12. Replaces one of the five lighter-used desktops |   |   |
| SFB-2987 | Desktop | Dell OptiPlex 3060 Micro | 2019-08-17 | IT cage | In storage |   | Yes, when set up | Put back to work |   | By June 12. Replaces one of the five lighter-used desktops |   |   |
| SFB-2479 | Desktop | Dell OptiPlex 3080 Micro | 2021-09-14 | Agency Relations | Daily | 338 | Yes | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2878 | Desktop | Dell OptiPlex 3060 Micro | 2019-02-27 | Agency Relations | Daily | 491 | Yes | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2960 | Desktop | Dell OptiPlex 3060 Micro | 2018-06-13 | Agency Relations | Daily | 274 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2280 | Desktop | Dell OptiPlex 3080 Micro | 2020-05-20 | Development | Daily | 334 | Yes | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2856 | Desktop | Dell OptiPlex 3060 Micro | 2018-11-11 | Development | Daily | 217 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2270 | Desktop | Lenovo ThinkCentre M720q | 2019-08-19 | Executive | Daily | 256 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2475 | Desktop | Dell OptiPlex 3060 Micro | 2018-10-01 | Executive | Daily | 501 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2753 | Desktop | Dell OptiPlex 3080 Micro | 2020-03-14 | Executive | Daily | 466 | Yes | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2865 | Desktop | Dell OptiPlex 3060 Micro | 2018-09-26 | Executive | Daily | 468 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2401 | Desktop | Lenovo ThinkCentre M720q | 2019-06-07 | Finance | Daily | 336 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2155 | Desktop | Dell OptiPlex 3060 Micro | 2019-03-16 | Food Sourcing | Daily | 446 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2350 | Desktop | Lenovo ThinkCentre M720q | 2019-12-13 | Food Sourcing | Daily | 453 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2933 | Desktop | Dell OptiPlex 3060 Micro | 2018-06-22 | Information Systems | Daily | 458 | Yes, after a settings change | Upgrade free |   | By June 12. No purchase needed |   |   |
| SFB-2366 | Desktop | Dell OptiPlex 3080 Micro | 2020-04-11 | Lynn Annex | Lynn annex, daily | 463 | Yes | Upgrade free |   | By June 12. Stays on site at the annex, returns January 2027 |   |   |
| SFB-2702 | Desktop | Dell OptiPlex 3080 Micro | 2021-01-02 | Nutrition &amp; Programs | Daily | 233 | Yes | Upgrade free |   | By June 12. No purchase needed |   |   |

… (123 more rows in the original file)

**Sheet: Scanners**

| Every scanner: 46 on our register |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All are Zebra MC9190 units on a discontinued Windows system. None can run Harvestline 8.1. |   |   |   |   |   |   |   |
| Unit | Bought | Model type | Condition noted | Sessions, March | Ended in a lost connection | What happens | When and why |
| RF-01 | 2012-05-09 | Standard | Screen cracked, in drawer | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-02 | 2012-11-22 | Standard | Will not charge | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-03 | 2012-03-20 | Standard |   | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-04 | 2012-04-13 | Cold storage | Trigger sticks | 85 | 34 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-05 | 2012-09-11 | Cold storage |   | 88 | 33 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-06 | 2012-06-26 | Standard | Will not charge | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-07 | 2012-02-28 | Cold storage | Screen scratched | 62 | 27 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-08 | 2012-02-11 | Cold storage | Trigger sticks | 99 | 45 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-09 | 2012-02-22 | Standard | Screen cracked, in drawer | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-10 | 2012-09-10 | Cold storage |   | 87 | 42 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-11 | 2012-04-15 | Cold storage | Screen scratched | 87 | 31 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-12 | 2012-05-03 | Cold storage | Screen scratched | 82 | 29 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-13 | 2012-07-08 | Standard |   | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-14 | 2012-06-07 | Cold storage |   | 81 | 29 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-15 | 2012-03-15 | Standard |   | 61 | 3 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-16 | 2012-05-08 | Standard | Trigger sticks | 62 | 10 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-17 | 2012-06-22 | Standard |   | 64 | 15 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-18 | 2012-05-25 | Standard |   | 75 | 9 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-19 | 2012-03-03 | Standard |   | 95 | 15 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-20 | 2012-03-04 | Standard |   | 54 | 10 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-21 | 2012-07-18 | Standard |   | 63 | 7 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-22 | 2012-06-09 | Standard |   | 77 | 15 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-23 | 2012-07-04 | Standard |   | 70 | 7 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-24 | 2012-08-13 | Standard |   | 74 | 14 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-25 | 2012-04-09 | Standard |   | 73 | 13 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-26 | 2012-02-11 | Standard |   | 50 | 2 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-27 | 2012-06-17 | Standard |   | 64 | 9 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-28 | 2014-05-10 | Standard |   | 55 | 4 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-29 | 2014-07-25 | Standard | Trigger sticks | 66 | 12 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-30 | 2014-05-24 | Standard |   | 65 | 5 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-31 | 2014-07-25 | Standard | Screen scratched | 82 | 20 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-32 | 2014-04-19 | Standard | No longer boots | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-33 | 2014-05-27 | Standard |   | 87 | 10 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-34 | 2014-09-22 | Standard |   | 75 | 9 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-35 | 2014-08-25 | Standard | Trigger sticks | 61 | 5 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-36 | 2014-09-23 | Standard |   | 90 | 15 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-37 | 2014-08-06 | Standard | Screen cracked, in drawer | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-38 | 2014-10-02 | Standard | Screen scratched | 64 | 7 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-39 | 2014-12-09 | Standard | Screen scratched | 53 | 3 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-40 | 2014-01-26 | Standard |   | 56 | 13 | Retire in March 2027 | Newest with no noted fault. On the shelf as cover through the holidays |
| RF-41 | 2014-06-04 | Standard | No longer boots | 0 | 0 | Retire now | Not used once in March. Wipe and recycle |
| RF-42 | 2014-11-22 | Standard | Battery door taped | 81 | 19 | Retire in September | Replaced in the change-over, September 8 to 21. Wipe and recycle |
| RF-43 | 2014-12-18 | Standard |   | 39 | 4 | Retire in March 2027 | Newest with no noted fault. On the shelf as cover through the holidays |
| RF-44 | 2014-11-23 | Standard |   | 71 | 9 | Retire in March 2027 | Newest with no noted fault. On the shelf as cover through the holidays |
| RF-45 | 2014-12-12 | Standard |   | 91 | 19 | Retire in March 2027 | Newest with no noted fault. On the shelf as cover through the holidays |
| RF-46 | 2014-03-08 | Standard |   | 87 | 15 | Retire in March 2027 | Newest with no noted fault. On the shelf as cover through the holidays |
| Total |   |   |   | 2676 | 568 |   |   |
| Units used at least once in March |   |   |   | 37 |   |   |   |
| Units never used in March |   |   |   | 9 |   |   |   |
| New scanners bought |   |   |   | 42 |   |   |   |

**Sheet: Servers**

| Servers and storage |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Physical equipment first, then the virtual servers that run on it. Backup equipment and its server are left out because last year's grant covered them. |   |   |   |   |   |   |
| Equipment | Model | Bought | Processor used | Memory used | What happens | Why |
| Server 1 | Dell PowerEdge R640 | 2020-08-14 | 0.17 | 0.63 | Keep | Plenty of room. Support renewable yearly to August 2028 |
| Server 2 | Dell PowerEdge R640 | 2020-08-14 | 0.11 | 0.52 | Keep | Plenty of room. Support renewable yearly to August 2028 |
| Server 3 | Dell PowerEdge R640 | 2020-08-14 | 0.14 | 0.49 | Keep | Plenty of room. Support renewable yearly to August 2028 |
| Storage | Dell ME4024, all solid-state | 2020-08-14 |   |   | Keep | 43 to 47 percent free. Answers in about 1.2 thousandths of a second. Support renewable yearly to August 2028 |
| Virtual servers |   |   |   |   |   |   |
| Virtual server | Power | Processors | Memory, GB |   | What happens | When and why |
| Harvestline database | On | 8 | 64 |   | Fix now, replace with 8.1 | April 27: change how its 8 processors are presented, from 8 groups of 1 to 2 groups of 4. New server built for 8.1, then this one is switched off in March 2027 |
| Harvestline application | On | 4 | 32 |   | Replace with 8.1 | New server built on the equipment we have. Windows Server license already owned |
| Links the old scanners | On | 2 | 8 |   | Retire | March 2027. Not needed once all scanners are new |
| Harvestline testing | Off | 4 | 32 |   | Rebuild and use | May 2026 for service pack 4, then again for 8.1 rehearsals |
| Sign-in | On | 2 | 8 |   | Update free | October to December 2026 |
| Sign-in | On | 2 | 8 |   | Update free | October to December 2026 |
| Department files | On | 4 | 16 |   | Update free | October to December 2026 |
| Printing and labels | On | 2 | 8 |   | Update free | July 2026, before the freeze |
| Agency order fax line | On | 2 | 4 |   | Update free, then review | July 2026. Review in mid-2027 as agencies move to web ordering |
| Windows updates | On | 2 | 8 |   | Update free | October to December 2026 |
| Scale software | On | 2 | 8 |   | Update free | August 2026, before the freeze |
| Reporting | On | 4 | 32 |   | Keep |   |
| Camera recorder | On | 8 | 32 |   | Keep |   |
| Donor system link | On | 2 | 16 |   | Keep |   |
| IS tools | On | 4 | 16 |   | Keep |   |
| Old wireless controller | On | 2 | 8 |   | Keep for the offices | Runs the 7 office access points. Support is not renewed on May 1, 2027 |
| Manages the virtual servers | On | 4 | 21 |   | Update free | July 2026. The current version is already in our subscription |
| We already own the Windows Server licenses these updates need. All of this is staff time, with nothing to buy. The new Harvestline servers fit on the present equipment. For a few months we run old and new side by side, and the test server is switched off if a physical server fails. |   |   |   |   |   |   |

**Sheet: Network**

| Switches and access points |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Switch | Model | Bought | Power used, watts | Power limit, watts | What happens | Why |
| MDF, 1st floor and servers | Cisco 2960X-48FPS | 2019-05-02 | 204.9 | 740 | Keep | Maker support to October 2027. Not a problem today |
| IDF-A, 2nd floor office | Cisco 2960X-48FPS | 2019-05-02 | 288.4 | 740 | Keep | Same |
| IDF-B, dry side of warehouse | Cisco 2960X-48LPS | 2018-11-19 | 263.2 | 370 | Replace August 29-30 | Not enough power for 11 new access points. Old one kept as a spare for the office |
| IDF-C, cold side of warehouse | Cisco 2960X-48LPS | 2018-11-19 | 253.1 | 370 | Replace August 29-30 | Not enough power for 8 new access points. Old one kept as a spare for the office |
| Annex | Cisco 2960X-24PS | 2019-08-08 | 81.8 | 370 | Keep, then retire | Until the annex closes in January 2027 |
| Access points: 19 today |   |   |   |   |   |   |
| Access point | Area | Bought | Weakest signal, dBm | Retries, busy hour | What happens | Why |
| AP 01 | 1st floor office, 1 of 3 | 2018-11-19 | -61 | 0.06 | Keep | Office wireless works well |
| AP 02 | 1st floor office, 2 of 3 | 2018-11-19 | -61 | 0.06 | Keep | Office wireless works well |
| AP 03 | 1st floor office, 3 of 3 | 2018-11-19 | -61 | 0.06 | Keep | Office wireless works well |
| AP 04 | 2nd floor office, 1 of 4 | 2018-11-19 | -58 | 0.05 | Keep | Office wireless works well |
| AP 05 | 2nd floor office, 2 of 4 | 2018-11-19 | -58 | 0.05 | Keep | Office wireless works well |
| AP 06 | 2nd floor office, 3 of 4 | 2018-11-19 | -58 | 0.05 | Keep | Office wireless works well |
| AP 07 | 2nd floor office, 4 of 4 | 2018-11-19 | -58 | 0.05 | Keep | Office wireless works well |
| AP 08 | Receiving, 1 of 1 | 2018-11-19 | -66 | 0.09 | Replace by September 11 | All warehouse access points must be one system |
| AP 09 | Dry A (aisles 1-18), 1 of 2 | 2018-11-19 | -67 | 0.11 | Replace by September 11 | All warehouse access points must be one system |
| AP 10 | Dry A (aisles 1-18), 2 of 2 | 2018-11-19 | -67 | 0.11 | Replace by September 11 | All warehouse access points must be one system |
| AP 11 | Dry B (aisles 19-34), 1 of 2 | 2018-11-19 | -81 | 0.34 | Replace by September 11 | All warehouse access points must be one system |
| AP 12 | Dry B (aisles 19-34), 2 of 2 | 2018-11-19 | -81 | 0.34 | Replace by September 11 | All warehouse access points must be one system |
| AP 13 | Dock North, 1 of 1 | 2018-11-19 | -67 | 0.1 | Replace by September 11 | All warehouse access points must be one system |
| AP 14 | Cooler, 1 of 1 | 2018-11-19 | -79 | 0.31 | Replace by September 11 | All warehouse access points must be one system |
| AP 15 | Freezer, 1 of 2 | 2018-11-19 | -86 | 0.47 | Replace by September 11 | All warehouse access points must be one system |
| AP 16 | Freezer, 2 of 2 | 2018-11-19 | -86 | 0.47 | Replace by September 11 | All warehouse access points must be one system |
| AP 17 | Dock South, 1 of 1 | 2018-11-19 | -80 | 0.36 | Replace by September 11 | All warehouse access points must be one system |
| AP 18 | Lynn annex, 1 of 2 | 2018-11-19 | -69 | 0.12 | Keep, then retire | Until the annex closes in January 2027 |
| AP 19 | Lynn annex, 2 of 2 | 2018-11-19 | -69 | 0.12 | Keep, then retire | Until the annex closes in January 2027 |
| Our register lists access points as one lot, so the AP numbers here are only for counting. Target signal is -67 dBm or better (closer to zero is stronger). After the plan: 19 new in the warehouse and 7 existing in the offices. |   |   |   |   |   |   |

**Sheet: Turned down**

| What we would turn down or leave alone |   |   |   |
|---|---|---|---|
| Item | Price offered | Decision | Why |
| Northgate: three servers, storage, two switches | 164380 | Turn down | The slow mornings come from a setting, not from worn-out equipment. Servers run at 11 to 17 percent and storage answers in about a thousandth of a second. The offer also leaves extra licenses to us: 144 cores against the 96 we hold is at least 48 x \$65 = \$3,120 a year. It expires April 30, and … |
| PantryIQ: AI demand forecasting | \$58,000 a year, three years | Not now | Needs a two-way link twice a day, which our present release cannot do, and 24 months of clean order history by agency, which we do not have. \$174,000 over the term, and a grant pays for the first year at most. Look again from autumn 2028 |
| OrderPantry: web ordering | \$24,000 plus \$9,000 a year | Turn down | We already pay \$6,400 a year for a web ordering module in Harvestline. No agency has been switched on to it yet |
| Harvestline 8.1 from this grant | 117600 | Pay for it ourselves | Cannot be in daily use by December 31. See Date checks |
| Harvestline 8.1 starting July 13 |   | Turn down | Would finish on December 14, inside the holiday freeze |
| 18 of the 60 scanners quoted |   | Not needed | See How many |
| 11 of the 30 access points quoted |   | Not needed | 7 are for offices where wireless works and 4 are for the annex, which closes in January |
| Three of the five switches quoted |   | Not needed | Two office closets have power to spare and the annex closes |
| 37 of the 69 computers priced |   | Not needed | 10 second PCs, 6 of people who left, 8 training room, 8 special stations, and 5 covered from storage |
| Training room PCs (8) | 7240 | Retire, do not replace | Used for two sessions a month. Orientation needs one screen. Certificate sessions can borrow the three shared Operations laptops until the two annex PCs arrive in February. If that does not work, this is the price to replace all eight |
| Scale and label stations (6) |   | Leave alone | They need new scale hardware to move on. We will put them on their own network with no web or email. Harvestline 8.1 does not change them |
| Refrigeration consoles (2), lobby kiosks (2), Macs (4) |   | Leave alone | Each does its job and is still supported |
| Upgrade cover on database licenses | 3220 | Turn down | A yearly cost that would push running costs above today's |
| Office wireless and office switches |   | Leave alone for now | Four wireless tickets in six months. Maker support ends in April 2027 (wireless) and October 2027 (switches). Replacing them would cost about \$19,000 at today's prices. We will put that in a later budget |

… (2 more sheets in the original file: Evidence, Assumptions)
