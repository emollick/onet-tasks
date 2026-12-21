# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Email\_Gabriel\_sizing.eml

[Open the file](inputs/Email_Gabriel_sizing.eml) · email, 3 KB

```
From: Gabriel Carlson <gcarlson@latahridgerental.com>
To: Judith Kealoha <jkealoha@latahridgerental.com>
Date: Mon, 12 Jan 2026 17:48:00 -0800
Subject: Fleet report - sizing and how I work

Hi Judith,

Good to meet everybody Thursday. As promised, hours by piece. These are honest
numbers with no cushion in them. I have not built for a rental company before,
so I'm leaning on your spec for what the words mean.

    Piece                                                     Hours
 A  Load the six RentPoint files, clean up, data model           12
 B  One row per unit per day with its status, rebuilt back
    to October 2024 from the extract                             10
 C  Month-end snapshot that keeps each month as published         4
 D  Page: Ronald's summary                                        6
 E  Page: branch                                                  6
 F  Page: bank figures                                            5
 G  List of longest-idle units                                    4
 H  Rate change against last year                                 5
 I  Page: tie-out to the general ledger                           4
 J  Each manager sees only their own branch                       3
 K  Phone layout, per page                                        3
 L  Telematics engine hours feed                                 14
 M  Page: customer profitability                                 10
 N  Alert emails when a number crosses a line                     3
 O  Testing against your numbers, handover                        6

B needs A. C through I need B. The contract is 60 hours fixed. O is not
optional for me. Anything past 60, or anything I have to come back and ask
about after I start, goes on a change order at $145 an hour.

Things about the setup that may matter to you:

- RentPoint drops six CSV files at 2:10 every morning, same tables as the
  extract you have. Each drop overwrites the last one. RentPoint itself
  shows a record as it stands today, not as it stood.
- Tool is Power BI, Pro licenses. You have eight.
- Email subscriptions go out when the refresh finishes. I can't put an
  approval step in front of them on this license. Somebody can export a
  page to PDF and send it by hand in about a minute, no build time.
- The general ledger is a monthly Excel export from Keisha. I can read it
  from the shared folder once she saves it there.

I start Monday, February 2.

Gabriel Carlson
```

## Email\_Ronald\_what\_I\_want.eml

[Open the file](inputs/Email_Ronald_what_I_want.eml) · email, 2 KB

```
From: Ronald Jenkins <rjenkins@latahridgerental.com>
To: Judith Kealoha <jkealoha@latahridgerental.com>
Date: Fri, 09 Jan 2026 06:51:00 -0800
Subject: What I want on my page

Judith,

You asked for it in writing so here it is, from the truck.

One page. Top left, utilization. The way I think about it is how many of my
dollars are out earning versus sitting in a yard. For the month, and how the
last twelve months look. By branch under that.

One utilization number. I am tired of three people walking in with three
numbers. The same one goes to me, the managers and Anna Abebe at the bank.

Dollar utilization too. Keisha takes the month times twelve and that is fine
by me.

Rates. Keisha ran it for me: own fleet rental revenue per day on rent was
$73.00 in December 2024 and $76.93 this December, up better than 5%. That is
the best news we have and I want it near the top where Anna will see it. She
asked me in the fall whether we were buying our utilization with price, and
I told her no.

I want it on the third business day. The 12th is too late to do anything
about anything. And set it up so Anna's copy goes out by itself that same
morning, every month. She likes hearing from us before she has to ask.

When I showed Dale at Silver Pines Hauling what we track (I have had a third
of that outfit since 2022, he is sharp on this stuff) he said the thing he
would want is a list of what has been sitting longest. So that, if there's
room. And it has to read on my phone.

Thanks for running with this. I know it's not the fun part.

Ronald
```

## Email\_thread\_branch\_managers.eml

[Open the file](inputs/Email_thread_branch_managers.eml) · email, 3 KB

```
From: Gary White <gwhite@latahridgerental.com>
To: Judith Kealoha <jkealoha@latahridgerental.com>, Stephen Wallace <swallace@latahridgerental.com>, Pedro Campbell <pcampbell@latahridgerental.com>, Shirley Butler <sbutler@latahridgerental.com>
Date: Mon, 12 Jan 2026 15:20:00 -0800
Subject: RE: RE: RE: Fleet report - what each branch needs

Judith,

Please don't take down units out of it. If a telehandler is dead in my shop
for five weeks waiting on a drive motor, that is still our money sitting
there, and the only time anyone asks me about it is when it shows up on a
page. I would like down shown by itself, by branch.

Other thing I would love is engine hours off the telematics next to days on
rent. Two thirds of the big iron has a box on it now.

Gary White
Fleet and Service Manager

________________________________
From: Shirley Butler
Sent: Monday, January 12, 2026 1:04 PM
To: Pedro Campbell; Stephen Wallace; Judith Kealoha
Cc: Gary White
Subject: RE: RE: Fleet report - what each branch needs

I'll say it nicely because I like you both. The old sheet has Moses Lake at
49% for December. Half the reason is that Stephen's counter writes contracts
on machines that belong to my yard. They are on my fleet list, so they count
against me, and then the rental counts for him. I make payments on that iron
(so to speak) and Valley gets the gold star.

I would also like to see the other two branches, not just mine.

Shirley

________________________________
From: Pedro Campbell
Sent: Monday, January 12, 2026 11:37 AM
To: Stephen Wallace; Judith Kealoha
Cc: Shirley Butler; Gary White
Subject: RE: Fleet report - what each branch needs

Mine is simple. I can't rent what is broken. Take out anything Gary has
tagged down before you work out my percentage, same as Keisha does now.

Daily would be nice but monthly is fine.

Pedro

________________________________
From: Stephen Wallace
Sent: Monday, January 12, 2026 9:15 AM
To: Judith Kealoha
Cc: Pedro Campbell; Shirley Butler; Gary White
Subject: Fleet report - what each branch needs

Morning Judith,

Two from me. Whoever writes the contract found the customer, did the paper
and takes the phone call when it won't start, so the contract branch should
get the utilization and the revenue. That is how the ledger has it and how
the sheet has it, and I'd leave it.

Second, customer profitability. Who is worth the discount and who isn't.

Also so it's on the table, the 2026 bonus sheets went out in December and
the utilization piece is 62% for each branch for the year, "per the monthly
fleet report." So whatever this turns into, we are all going to read it
pretty closely!

Stephen Wallace
Branch Manager, Spokane Valley
```

## Fleet\_Utilization\_2025.xlsx

[Open the file](inputs/Fleet_Utilization_2025.xlsx) · Excel workbook, 12 KB

**Sheet: Utilization**

| Latah Ridge Equipment Rental - Fleet utilization by branch |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted at month end. KL |   |   |   |   |   |   |   |   |   |   |   |
| Month end | Spokane Valley |   |   | Post Falls |   |   | Moses Lake |   |   | Company |   |
|   | Units out | Units ready | Util % | Units out | Units ready | Util % | Units out | Units ready | Util % | Util % |   |
| 2024-10-31 | 153 | 186 | 0.8226 | 77 | 107 | 0.7196 | 40 | 76 | 0.5263 | 0.6895 |   |
| 2024-11-30 | 128 | 190 | 0.6737 | 77 | 107 | 0.7196 | 37 | 76 | 0.4868 | 0.6267 |   |
| 2024-12-31 | 125 | 190 | 0.6579 | 62 | 110 | 0.5636 | 37 | 77 | 0.4805 | 0.5674 |   |
| 2025-01-31 | 106 | 189 | 0.5608 | 62 | 108 | 0.5741 | 33 | 78 | 0.4231 | 0.5193 |   |
| 2025-02-28 | 101 | 182 | 0.5549 | 52 | 107 | 0.486 | 30 | 80 | 0.375 | 0.472 |   |
| 2025-03-31 | 110 | 181 | 0.6077 | 55 | 110 | 0.5 | 33 | 81 | 0.4074 | 0.505 |   |
| 2025-04-30 | 127 | 182 | 0.6978 | 63 | 110 | 0.5727 | 37 | 86 | 0.4302 | 0.5669 |   |
| 2025-05-31 | 129 | 176 | 0.733 | 73 | 105 | 0.6952 | 51 | 82 | 0.622 | 0.6834 |   |
| 2025-06-30 | 137 | 180 | 0.7611 | 78 | 104 | 0.75 | 55 | 83 | 0.6627 | 0.7246 |   |
| 2025-07-31 | 145 | 175 | 0.8286 | 74 | 113 | 0.6549 | 55 | 82 | 0.6707 | 0.7181 |   |
| 2025-08-31 | 151 | 175 | 0.8629 | 91 | 111 | 0.8198 | 48 | 85 | 0.5647 | 0.7491 |   |
| 2025-09-30 | 146 | 175 | 0.8343 | 81 | 109 | 0.7431 | 47 | 84 | 0.5595 | 0.7123 |   |
| 2025-10-31 | 154 | 179 | 0.8603 | 63 | 106 | 0.5943 | 41 | 86 | 0.4767 | 0.6438 |   |
| 2025-11-30 | 145 | 173 | 0.8382 | 49 | 103 | 0.4757 | 39 | 87 | 0.4483 | 0.5874 |   |
| 2025-12-31 | 117 | 177 | 0.661 | 53 | 105 | 0.5048 | 44 | 90 | 0.4889 | 0.5516 |   |
| 2025 average |   |   | 0.7334 |   |   | 0.6142 |   |   | 0.5108 | 0.6195 |   |
| Bank, 12 mo. to 9/30/25 |   |   |   |   |   |   |   |   |   | 0.6279 | to Ronald for Q3 certificate 10/27 |

**Sheet: Dollar util**

| Month | Invoiced in month (\$) | Fleet cost at month end (\$) | Dollar util % |
|---|---|---|---|
| 2024-10-31 | 693833 | 17401350 | 0.4785 |
| 2024-11-30 | 684225 | 17365700 | 0.4728 |
| 2024-12-31 | 603925 | 17319030 | 0.4184 |
| 2025-01-31 | 554364 | 17258830 | 0.3854 |
| 2025-02-28 | 455269 | 17486190 | 0.3124 |
| 2025-03-31 | 513282 | 17676790 | 0.3484 |
| 2025-04-30 | 523927 | 17808600 | 0.353 |
| 2025-05-31 | 626280 | 17697230 | 0.4247 |
| 2025-06-30 | 647963 | 17622290 | 0.4412 |
| 2025-07-31 | 748385 | 17915730 | 0.5013 |
| 2025-08-31 | 758628 | 17816570 | 0.511 |
| 2025-09-30 | 713281 | 17759140 | 0.482 |
| 2025-10-31 | 755359 | 17596170 | 0.5151 |
| 2025-11-30 | 625774 | 17706620 | 0.4241 |
| 2025-12-31 | 636975 | 17947220 | 0.4259 |

**Sheet: How I do it**

- How I do it (KL, last changed Feb 2024)
- 1. Last day of month: run 'Units out' in RentPoint for each branch. It lists what is not back in a yard, by the branch on the contract.
- 2. Units ready = everything on the branch's fleet list, less what Gary has tagged down that day.
- 3. Company is the average of the three branches.
- 4. Dollar util: invoice register total for the month x 12, over fleet cost.
- 5. Email to Ronald and branch managers, usually around the 12th.

## GL\_rental\_revenue\_FY2025.xlsx

[Open the file](inputs/GL_rental_revenue_FY2025.xlsx) · Excel workbook, 17 KB

**Sheet: Rental revenue by branch**

| Latah Ridge Equipment Rental, Inc. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| General ledger - rental and related revenue by period and contract branch, FY2025 |   |   |   |   |   |   |   |
| Run 01/12/2026 16:42  KLONG   Period 12 closed 01/12/2026 |   |   |   |   |   |   |   |
| Period | Account | Account name | Branch | Invoiced in period | Reverse prior month unbilled | Unbilled at month end | Net to GL |
| 2025-01 | 4010 | Equipment rental - own and leased fleet | SPV | 275470 | -99913 | 88048.9 | 263606 |
| 2025-01 | 4010 | Equipment rental - own and leased fleet | PFL | 128397 | -51777.2 | 57666.4 | 134286 |
| 2025-01 | 4010 | Equipment rental - own and leased fleet | MSL | 90972.3 | -40895.8 | 25945 | 76021.4 |
| 2025-02 | 4010 | Equipment rental - own and leased fleet | SPV | 212632 | -88048.9 | 90116.1 | 214699 |
| 2025-02 | 4010 | Equipment rental - own and leased fleet | PFL | 113259 | -57666.4 | 48028.8 | 103622 |
| 2025-02 | 4010 | Equipment rental - own and leased fleet | MSL | 67920.5 | -25945 | 23497.7 | 65473.2 |
| 2025-03 | 4010 | Equipment rental - own and leased fleet | SPV | 255367 | -90116.1 | 105878 | 271129 |
| 2025-03 | 4010 | Equipment rental - own and leased fleet | PFL | 119917 | -48028.8 | 44408.6 | 116296 |
| 2025-03 | 4010 | Equipment rental - own and leased fleet | MSL | 79331.8 | -23497.7 | 27642.6 | 83476.7 |
| 2025-04 | 4010 | Equipment rental - own and leased fleet | SPV | 266139 | -105878 | 109936 | 270196 |
| 2025-04 | 4010 | Equipment rental - own and leased fleet | PFL | 120470 | -44408.6 | 46118 | 122180 |
| 2025-04 | 4010 | Equipment rental - own and leased fleet | MSL | 79581.3 | -27642.6 | 43441.3 | 95380 |
| 2025-05 | 4010 | Equipment rental - own and leased fleet | SPV | 289925 | -109936 | 95944.4 | 275933 |
| 2025-05 | 4010 | Equipment rental - own and leased fleet | PFL | 138240 | -46118 | 63113 | 155235 |
| 2025-05 | 4010 | Equipment rental - own and leased fleet | MSL | 118549 | -43441.3 | 62900 | 138008 |
| 2025-06 | 4010 | Equipment rental - own and leased fleet | SPV | 267173 | -95944.4 | 123870 | 295099 |
| 2025-06 | 4010 | Equipment rental - own and leased fleet | PFL | 139627 | -63113 | 55373.5 | 131887 |
| 2025-06 | 4010 | Equipment rental - own and leased fleet | MSL | 153475 | -62900 | 55477.4 | 146052 |
| 2025-07 | 4010 | Equipment rental - own and leased fleet | SPV | 351820 | -123870 | 137015 | 364965 |
| 2025-07 | 4010 | Equipment rental - own and leased fleet | PFL | 151310 | -55373.5 | 42549 | 138485 |
| 2025-07 | 4010 | Equipment rental - own and leased fleet | MSL | 147410 | -55477.4 | 48331.4 | 140264 |
| 2025-08 | 4010 | Equipment rental - own and leased fleet | SPV | 387870 | -137015 | 116185 | 367040 |
| 2025-08 | 4010 | Equipment rental - own and leased fleet | PFL | 134251 | -42549 | 66859 | 158561 |
| 2025-08 | 4010 | Equipment rental - own and leased fleet | MSL | 119747 | -48331.4 | 37831.5 | 109247 |
| 2025-09 | 4010 | Equipment rental - own and leased fleet | SPV | 318214 | -116185 | 134703 | 336732 |
| 2025-09 | 4010 | Equipment rental - own and leased fleet | PFL | 168148 | -66859 | 51400 | 152689 |
| 2025-09 | 4010 | Equipment rental - own and leased fleet | MSL | 124043 | -37831.5 | 42068.5 | 128280 |
| 2025-10 | 4010 | Equipment rental - own and leased fleet | SPV | 364950 | -134703 | 127611 | 357857 |
| 2025-10 | 4010 | Equipment rental - own and leased fleet | PFL | 158304 | -51400 | 46333.5 | 153237 |
| 2025-10 | 4010 | Equipment rental - own and leased fleet | MSL | 146127 | -42068.5 | 38129.2 | 142187 |
| 2025-11 | 4010 | Equipment rental - own and leased fleet | SPV | 313968 | -127611 | 136036 | 322393 |
| 2025-11 | 4010 | Equipment rental - own and leased fleet | PFL | 112402 | -46333.5 | 33597.8 | 99666.3 |
| 2025-11 | 4010 | Equipment rental - own and leased fleet | MSL | 106882 | -38129.2 | 53640.3 | 122393 |
| 2025-12 | 4010 | Equipment rental - own and leased fleet | SPV | 323258 | -136036 | 99012.4 | 286234 |
| 2025-12 | 4010 | Equipment rental - own and leased fleet | PFL | 105695 | -33597.8 | 37230.5 | 109328 |
| 2025-12 | 4010 | Equipment rental - own and leased fleet | MSL | 117470 | -53640.3 | 51685.6 | 115515 |
|   | 4010 | Equipment rental - own and leased fleet - FY2025 |   | 6,568,312.12 | -2,472,281.26 | 2,467,623.68 | 6,563,654.54 |
| 2025-01 | 4020 | Equipment rental - re-rent | SPV | 5917.86 | -4231.61 | 3818.21 | 5504.46 |
| 2025-01 | 4020 | Equipment rental - re-rent | PFL | 5665 | -4248.75 | 4855.71 | 6271.96 |
| 2025-01 | 4020 | Equipment rental - re-rent | MSL | 0 | 0 | 0 | 0 |
| 2025-02 | 4020 | Equipment rental - re-rent | SPV | 6936.97 | -3818.21 | 0 | 3118.76 |
| 2025-02 | 4020 | Equipment rental - re-rent | PFL | 9306.79 | -4855.71 | 0 | 4451.08 |
| 2025-02 | 4020 | Equipment rental - re-rent | MSL | 0 | 0 | 0 | 0 |
| 2025-03 | 4020 | Equipment rental - re-rent | SPV | 4152.86 | 0 | 120.36 | 4273.22 |
| 2025-03 | 4020 | Equipment rental - re-rent | PFL | 0 | 0 | 0 | 0 |
| 2025-03 | 4020 | Equipment rental - re-rent | MSL | 0 | 0 | 0 | 0 |
| 2025-04 | 4020 | Equipment rental - re-rent | SPV | 3370 | -120.36 | 740 | 3989.64 |
| 2025-04 | 4020 | Equipment rental - re-rent | PFL | 2485.71 | 0 | 2727.14 | 5212.85 |
| 2025-04 | 4020 | Equipment rental - re-rent | MSL | 0 | 0 | 0 | 0 |
| 2025-05 | 4020 | Equipment rental - re-rent | SPV | 6628.93 | -740 | 5241.07 | 11130 |
| 2025-05 | 4020 | Equipment rental - re-rent | PFL | 4558.57 | -2727.14 | 3082.86 | 4914.29 |
| 2025-05 | 4020 | Equipment rental - re-rent | MSL | 0 | 0 | 0 | 0 |
| 2025-06 | 4020 | Equipment rental - re-rent | SPV | 14565.5 | -5241.07 | 5033.39 | 14357.9 |
| 2025-06 | 4020 | Equipment rental - re-rent | PFL | 3438.57 | -3082.86 | 1702.5 | 2058.21 |
| 2025-06 | 4020 | Equipment rental - re-rent | MSL | 0 | 0 | 717.14 | 717.14 |
| 2025-07 | 4020 | Equipment rental - re-rent | SPV | 8677.86 | -5033.39 | 4415.36 | 8059.83 |

… (92 more rows in the original file)

**Sheet: Close calendar 2026**

| Month closed | 3rd business day | Unbilled entry posted (5th bus. day) | Books closed (7th bus. day) | Note |
|---|---|---|---|---|
| 2025-12-01 | 2026-01-06 | 2026-01-08 | 2026-01-12 | Year end |
| 2026-01-01 | 2026-02-04 | 2026-02-06 | 2026-02-10 |   |
| 2026-02-01 | 2026-03-04 | 2026-03-06 | 2026-03-10 |   |
| 2026-03-01 | 2026-04-03 | 2026-04-07 | 2026-04-09 | Quarter end |
| 2026-04-01 | 2026-05-05 | 2026-05-07 | 2026-05-11 |   |
| 2026-05-01 | 2026-06-03 | 2026-06-05 | 2026-06-09 |   |
| 2026-06-01 | 2026-07-06 | 2026-07-08 | 2026-07-10 | Quarter end |
| 2026-07-01 | 2026-08-05 | 2026-08-07 | 2026-08-11 |   |
| 2026-08-01 | 2026-09-03 | 2026-09-08 | 2026-09-10 |   |
| 2026-09-01 | 2026-10-05 | 2026-10-07 | 2026-10-09 | Quarter end |
| 2026-10-01 | 2026-11-04 | 2026-11-06 | 2026-11-10 |   |
| 2026-11-01 | 2026-12-03 | 2026-12-07 | 2026-12-09 |   |

**Sheet: Notes**

- Unbilled entry: every open rental day through month end that has not been invoiced yet, at the contract's own rate. Reversed on the first of the next month.
- Credit memos post on the date issued.
- Branch on this report is the branch that wrote the contract.

## Kickoff\_notes\_2026-01-08.docx

[Open the file](inputs/Kickoff_notes_2026-01-08.docx) · Word document, 37 KB

#### Fleet report kickoff - notes

Thursday, January 8, 2026, 7:30 am, Spokane Valley conference room. Notes by Keisha Long.

There: Ronald Jenkins, Judith Kealoha, Stephen Wallace, Pedro Campbell, Shirley Butler (phone), Gary White, Gabriel Carlson, Keisha Long

##### Agreed

1.  A unit counts as on rent on any day the contract bills for it. That means the day it goes out and the day the customer calls it off both count. Days waiting for our truck after it is called off do not.

2.  Demos, loaners and shop use are not rentals. Stephen asked about demos, the answer was no.

3.  The fleet is what we own plus what we have on long-term lease. Machines we re-rent from somebody else to fill a job are not our fleet.

4.  Jenkins Earthworks and R J Aggregate pay us, at their rate, so they count as customers in our own numbers like anyone else.

5.  Month is calendar month. Percentages to one decimal.

6.  The spreadsheet stops after the January report. Last one goes out in February alongside the first new one.

##### Talked about, not settled

- Down units, in or out. Pedro and Gary do not agree.

- Which branch gets credit when one branch writes a contract on another branch's unit. Stephen says the contract branch. Shirley says the yard it came from. This got a little warm.

- How early it can come out. Ronald wants the third business day. Keisha closes on the seventh. Counter staff admitted call-offs sometimes get keyed a week or more late, worst around holidays.

- What goes to the bank. Ronald wants to send Anna Abebe the same page he gets. Keisha prepares the quarterly certificate, next one due January 30.

- Rates. Ronald wants a rate number near the top.

- Gabriel has 60 hours and there are more ideas than that. He will send sizing.

##### To do

| **Who**               | **What**                                                                                                     | **By**   |
|-----------------------|--------------------------------------------------------------------------------------------------------------|----------|
| Ronald                | What he wants on his page, in writing                                                                        | Fri 1/9  |
| Branch managers, Gary | Same                                                                                                         | Mon 1/12 |
| Gabriel               | Hours by piece                                                                                               | Mon 1/12 |
| Keisha                | Pull loan agreement pages and last certificate. GL by branch after close. RentPoint extract, October 2024 on | Mon 1/12 |
| Judith                | Get the spec written. Gabriel starts 2/2                                                                     | \-       |

## Loan\_agreement\_pages\_and\_Q3\_certificate.pdf

[Open the file](inputs/Loan_agreement_pages_and_Q3_certificate.pdf) · PDF, 8 KB

```
--- page 1 of 4 ---
Loan No. 23-004417  scanned for fleet report kickoff 1/12/26 KL
Page 1
LOAN AND SECURITY AGREEMENT
(selected pages)
dated as of May 18, 2023, between PALOUSE FALLS BANK & TRUST (“Bank”) and LATAH RIDGE
EQUIPMENT RENTAL, INC., a Washington corporation (“Borrower”). Loan No. 23-004417. Guarantor:
Ronald Jenkins.
ARTICLE 1. DEFINITIONS
“Affiliate” means, with respect to Borrower, (a) any Person that directly or indirectly controls, is controlled
by, or is under common control with Borrower, and (b) any Person in which Borrower or Guarantor holds,
directly or indirectly, twenty-five percent (25%) or more of the equity interests. As of the Closing Date the
Affiliates of Borrower include Jenkins Earthworks LLC and R J Aggregate, Inc.
“Fleet Utilization Ratio” means, for any Test Period, the ratio, expressed as a percentage, of (a) the sum,
for each day in the Test Period, of the Original Equipment Cost of all Rental Equipment that is On Rent on
that day, to (b) the sum, for each day in the Test Period, of the Original Equipment Cost of all Rental
Equipment on that day.
“On Rent” means, with respect to any item of Rental Equipment and any day, that as of the close of
business on that day the item is out to a customer under a rental contract for which rent is being charged.
“Original Equipment Cost” means the original invoice cost of an item to Borrower as carried in
Borrower’s equipment records, before depreciation and excluding freight, sales tax and later repairs or
improvements.
“Rental Equipment” means all equipment owned by Borrower and held for rental to customers, from the
date placed in service until the date sold or otherwise disposed of, whether or not in working order on any
given day. Rental Equipment does not include equipment leased by Borrower or rented by Borrower from
others.
“Responsible Officer” means the president or chief financial officer of Borrower.
“Test Period” means the four consecutive fiscal quarters ending on the last day of each fiscal quarter.
Borrower’s fiscal year is the calendar year.

--- page 2 of 4 ---
Loan No. 23-004417  scanned for fleet report kickoff 1/12/26 KL
Page 2
ARTICLE 6. AFFIRMATIVE COVENANTS
6.2 Reporting. Borrower shall deliver to Bank: (a) within one hundred twenty (120) days after each fiscal
year end, reviewed annual financial statements; (b) within thirty (30) days after each month end, an
equipment list; and (c) within thirty (30) days after the end of each fiscal quarter, a Compliance Certificate
in the form of Exhibit C, signed by a Responsible Officer, showing in reasonable detail the calculation of
each ratio in Article 7.
6.3 Notice of default. Borrower shall notify Bank in writing within five (5) Business Days after a
Responsible Officer obtains knowledge of any Default or Event of Default, stating its nature and the action
Borrower proposes to take.
6.4 Accuracy of information. All reports, schedules and other information furnished to Bank by or on
behalf of Borrower, whether or not required by this Agreement, shall be true and complete in all material
respects as of the date furnished.
ARTICLE 7. FINANCIAL COVENANTS
7.11 Debt service coverage. Borrower shall maintain a Debt Service Coverage Ratio of not less than 1.20 to
1.00, measured as of the last day of each Test Period.
7.12 Fleet utilization. Borrower shall maintain a Fleet Utilization Ratio of not less than fifty percent
(50.0%), measured as of the last day of each Test Period.
ARTICLE 8. DEFAULT
8.1 Events of Default. Each of the following is an Event of Default: ... (c) failure to comply with any
covenant in Article 7; (d) any certificate, statement or report furnished to Bank proves to have been incorrect
in any material respect when made; ...
[pages 23 to 41 not copied]

--- page 3 of 4 ---
Loan No. 23-004417  scanned for fleet report kickoff 1/12/26 KL
Page 3
FIRST AMENDMENT TO LOAN AND SECURITY AGREEMENT
dated as of November 22, 2024
In consideration of the increase of the Equipment Line to $9,500,000, Bank and Borrower agree:
1. Section 7.12 is amended by replacing “fifty percent (50.0%)” with “fifty-five percent (55.0%)”, effective
for each Test Period ending on or after December 31, 2024.
2. The definition of “On Rent” in Article 1 is amended by adding at the end: “An item is not On Rent on any
day if as of the close of business (a) the customer has called the item off rent, whether or not Borrower has
picked it up; (b) the item is rented to an Affiliate; or (c) the item is out as a demonstration unit, on loan, or in
use by Borrower.”
3. Except as amended, the Agreement remains in full force.
PALOUSE FALLS BANK & TRUST
By: /s/ Anna Abebe, Vice President, Commercial Lending
LATAH RIDGE EQUIPMENT RENTAL, INC.
By: /s/ Ronald Jenkins, President

--- page 4 of 4 ---
Loan No. 23-004417  scanned for fleet report kickoff 1/12/26 KL
Page 4
EXHIBIT C
COMPLIANCE CERTIFICATE
To: Palouse Falls Bank & Trust, attention Anna Abebe. Loan No. 23-004417
Test Period ended: September 30, 2025
The undersigned, a Responsible Officer of Borrower, certifies that the calculations below are made in
accordance with the Agreement and are true and correct, and that no Default or Event of Default exists.
Section
Ratio
Required
Actual
In compliance
7.11
Debt Service Coverage Ratio
1.20 or more
1.41
Yes
7.12
Fleet Utilization Ratio
55.0% or more
62.8%
Yes
Calculation of 7.12: average of monthly utilization, October 2024 through September 2025, per fleet
utilization schedule (attached).
Signed: /s/ Ronald Jenkins, President
Date: October 28, 2025
Prepared by: K. Long
```

## RentPoint\_data\_dictionary.pdf

[Open the file](inputs/RentPoint_data_dictionary.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
RentPoint 8.4 nightly export data dictionary, site 0417
Page 1
RentPoint 8.4 nightly export - data dictionary
Site 0417, Latah Ridge Equipment Rental. Branch codes SPV Spokane Valley, PFL Post Falls, MSL Moses Lake.
Local notes added by Keisha Long, December 2025.
Six tables. The extract workbook has one sheet per table: all fleet, transfers since October 2024, contract lines not
back by October 1, 2024, invoice lines billing any day from October 1, 2024, and work orders active since then.
Blank dates mean it has not happened yet.
FLEET - one row per unit
Field
Type
Description
ASSET_ID
text
Unit number. Key. Re-rented machines get a number starting RR-.
CAT, CLASS_CD,
CLASS_DESC
text
Category, rate class, class name. The rate book is set by class.
MAKE, MODEL,
SERIAL_NO,
MODEL_YR
text
From the data plate.
OWN_CD
text
O owned. L long-term lease. R re-rented from another company.
ORIG_COST
number
Original invoice cost, without freight or tax. For leased units, the lessor's cost from the
lease schedule. Blank for re-rents.
BOOK_VALUE
number
Net book value at last depreciation run. Owned units only.
IN_SERVICE_DT
date
First day on the rental fleet. Counts as a fleet day.
DISPOSAL_DT
date
Day sold, or for a re-rent the day it went back. Not a fleet day. The last fleet day is the
day before.
STATUS_CD
text
As of the export. ON on rent, AV available, DN down, SD sold, RT re-rent returned.
HOME_BR
text
Branch the unit belongs to as of the export.
TRANSFER - one row per move between branches
Field
Type
Description
XFER_NO
number
Key.
ASSET_ID
text
Unit.
FROM_BR, TO_BR
text
Old and new home branch.
XFER_DT
date
First day the unit belongs to TO_BR.
REASON
text
Pick list.
A transfer is a change of home branch. When a branch rents out another branch's unit there is no transfer. The
contract branch is simply different from the home branch.
CONTRACT_LINE - one row per unit per contract
Field
Type
Description
CONTRACT_NO,
LINE_NO
number
Key, together.
CONTRACT_BR
text
Branch that wrote the contract.
CUST_NO
number
Customer. 1000 is our own shop.
CONTRACT_TYPE
text
R rental. D demonstration. I internal, shop use. N loaner, no charge.
ASSET_ID
text
Unit.
DATE_OUT
date
Day the unit went out. First billed day.
OFF_RENT_DT
date
Day the customer called it off rent. Last billed day.

--- page 2 of 3 ---
RentPoint 8.4 nightly export data dictionary, site 0417
Page 2
Field
Type
Description
OFF_KEYED_DT
date
Day the counter entered the call-off. Can be later than OFF_RENT_DT.
RETURN_DT
date
Day the unit was back in a yard.
RATE_BASIS
text
D day, W week of 7 days, M four weeks of 28 days. The basis is set when the contract is
written, by expected length.
RATE_AMT
number
Dollars per unit of RATE_BASIS. Part periods are billed by the day at RATE_AMT / 1, 7
or 28.
LINE_STATUS
text
OPEN not called off. OFF called off, waiting on pickup. CLOSED back in a yard.
Local notes. A unit can be called off and go out to the next customer the same day, and both contracts bill that day.
Until a call-off is keyed the line still shows OPEN, even if the unit has gone out again. When a unit is sold to the
customer who has it on rent, billing stops at the sale but the line stays OPEN until somebody closes it by hand.
INVOICE_LINE - one row per charge
Field
Type
Description
INV_NO
text
Invoice number. CM- is a credit memo, negative amount.
INV_DATE
date
Date issued and posted to the ledger.
CONTRACT_NO,
LINE_NO,
CONTRACT_BR,
CUST_NO, ASSET_ID
From the contract line.
CHARGE_CD
text
RENT rent. DLVY delivery and pickup. DWVR damage waiver.
BILL_FROM,
BILL_THRU
date
First and last day the charge covers, both included. On a credit, the days being credited.
AMOUNT
number
Dollars before sales tax.
GL_ACCT
text
4010 rent, own and leased fleet. 4020 rent, re-rents. 4110 delivery. 4120 damage waiver.
Invoices are cut after the fact, every 28 days from DATE_OUT, and a last one when the call-off is keyed. A day on
rent in one month may be invoiced the next.
WORK_ORDER - one row per job
Field
Type
Description
WO_NO
number
Key.
ASSET_ID
text
Unit.
WO_TYPE
text
REPAIR in our shop. FIELD at the customer's site. PM and INSPECT are routine.
DOWN_FLAG
text
Y if the unit could not be rented or used.
OPEN_DT
date
Day the job was written up.
DOWN_DT
date
First day down.
UP_DT
date
First day fit to rent again. Not a down day.
DESCR, LABOR_HRS
Free text, shop hours.
A FIELD job can be open while the unit is on rent. Rent normally keeps running.
CUSTOMER - one row per account
Field
Type
Description
CUST_NO
number
Key. One customer can have more than one account.
CUST_NAME
text
As typed at the counter.
CITY, ST
text
Billing address.

--- page 3 of 3 ---
RentPoint 8.4 nightly export data dictionary, site 0417
Page 3
Field
Type
Description
ACCT_TYPE
text
COMM commercial, AGRI farm, GOVT government, CASH counter sale, INT internal.
TERMS
text
Payment terms.
```

## RentPoint\_extract\_2026-01-12.xlsx

[Open the file](inputs/RentPoint_extract_2026-01-12.xlsx) · Excel workbook, 1.2 MB

**Sheet: FLEET**

| ASSET\_ID | CAT | CLASS\_CD | CLASS\_DESC | MAKE | MODEL | SERIAL\_NO | MODEL\_YR | OWN\_CD | ORIG\_COST | BOOK\_VALUE | IN\_SERVICE\_DT | DISPOSAL\_DT | STATUS\_CD | HOME\_BR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AB45-1291 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | SVA809860 | 2018 | O | 70440 | 13094.1 | 2018-04-14 |   | DN | PFL |
| AB45-1294 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | LMR292943 | 2017 | O | 69440 | 10416 | 2017-04-21 |   | AV | PFL |
| AB45-1299 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | ZBG389534 | 2020 | O | 77340 | 34533.9 | 2020-10-06 |   | AV | SPV |
| AB45-1303 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | PKD54822 | 2018 | O | 74370 | 16392 | 2018-08-12 |   | ON | SPV |
| AB45-1311 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | ABD999183 | 2023 | O | 85430 | 59207.7 | 2023-02-10 |   | ON | PFL |
| AB45-1318 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | ESU242164 | 2024 | O | 84520 | 66600.6 | 2024-01-06 |   | ON | SPV |
| AB45-1321 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | GLG974443 | 2019 | O | 72840 | 22382.8 | 2019-06-10 | 2025-09-22 | SD | PFL |
| AB45-1326 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | EXV845787 | 2021 | O | 76370 | 40076.5 | 2021-07-05 |   | ON | PFL |
| AB45-1334 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | CKR498092 | 2017 | O | 73900 | 11085 | 2017-08-23 | 2025-12-11 | SD | PFL |
| AB45-1336 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | SSS70194 | 2019 | O | 76590 | 21706.5 | 2019-03-19 |   | AV | SPV |
| AB45-1339 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | ZNX278736 | 2023 | L | 73800 |   | 2023-10-23 |   | ON | SPV |
| AB45-1342 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | JXE73572 | 2023 | O | 80470 | 54890.5 | 2023-01-03 |   | ON | MSL |
| AB45-1345 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | JSC871386 | 2023 | O | 83160 | 61749.2 | 2023-08-01 |   | ON | MSL |
| AB45-1347 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | HFN896492 | 2018 | O | 70420 | 13232.2 | 2018-04-21 | 2025-10-14 | SD | SPV |
| AB45-1349 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | XXH28332 | 2023 | O | 81010 | 63205.6 | 2023-12-10 |   | ON | SPV |
| AB45-1350 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | UTU11187 | 2023 | L | 78070 |   | 2023-09-12 |   | ON | PFL |
| AB45-2764 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | AMH442299 | 2025 | O | 85380 | 80934.4 | 2025-07-15 |   | ON | MSL |
| AB45-2798 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | YEN331692 | 2025 | O | 85370 | 82693.1 | 2025-09-25 |   | ON | MSL |
| AB45-2805 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | GVD323287 | 2024 | O | 85050 | 74211.4 | 2024-10-26 |   | AV | MSL |
| AB45-2825 | Aerial | AB45 | 45 ft articulating boom, 4WD | Genie | Z-45 XC | CDG701526 | 2024 | O | 87200 | 76313.1 | 2024-11-04 |   | ON | SPV |
| AB45-2832 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | PLD800949 | 2025 | O | 88330 | 87618.5 | 2025-12-15 |   | AV | PFL |
| AB45-2858 | Aerial | AB45 | 45 ft articulating boom, 4WD | JLG | 450AJ | VFB326586 | 2025 | O | 85430 | 79138.6 | 2025-05-01 |   | AV | MSL |
| AB60-1356 | Aerial | AB60 | 60 ft telescopic boom, 4WD | Genie | S-60 XC | DVM511996 | 2021 | O | 109400 | 54608.6 | 2021-04-07 |   | AV | SPV |
| AB60-1360 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | GMZ243831 | 2021 | O | 108800 | 55748.8 | 2021-05-23 |   | ON | MSL |
| AB60-1366 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | UAH933890 | 2019 | O | 99510 | 33269.1 | 2019-09-12 |   | DN | PFL |
| AB60-1368 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | XBW846476 | 2023 | L | 95050 |   | 2023-07-12 |   | ON | MSL |
| AB60-1369 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | LJZ951511 | 2024 | O | 115960 | 92876 | 2024-02-20 |   | AV | SPV |
| AB60-1375 | Aerial | AB60 | 60 ft telescopic boom, 4WD | Genie | S-60 XC | SKE937076 | 2019 | O | 99400 | 27684.9 | 2019-03-02 |   | AV | SPV |
| AB60-1377 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | GNS247733 | 2021 | O | 108340 | 61933.4 | 2021-12-15 |   | ON | MSL |
| AB60-1381 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | HUE677645 | 2023 | L | 111770 |   | 2023-08-17 |   | AV | SPV |
| AB60-1389 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | YSR469185 | 2018 | O | 102060 | 23757.6 | 2018-09-24 | 2025-08-21 | SD | SPV |
| AB60-1394 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | ZFJ644530 | 2022 | O | 110760 | 64368.2 | 2022-01-17 |   | AV | SPV |
| AB60-1399 | Aerial | AB60 | 60 ft telescopic boom, 4WD | Genie | S-60 XC | SCD695299 | 2017 | O | 99760 | 14964 | 2017-01-08 |   | ON | SPV |
| AB60-1405 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | WRY382747 | 2023 | L | 111500 |   | 2023-11-15 |   | ON | SPV |
| AB60-2774 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | HVA202085 | 2025 | O | 120950 | 109677 | 2025-02-22 |   | AV | PFL |
| AB60-2838 | Aerial | AB60 | 60 ft telescopic boom, 4WD | JLG | 600S | EJD799953 | 2025 | O | 121580 | 112032 | 2025-04-14 |   | ON | SPV |
| AC18-2354 | Power and air | AC18 | Air compressor 185 cfm | Doosan | P185 | WJA716124 | 2022 | O | 25130 | 16389.9 | 2022-09-21 |   | AV | MSL |
| AC18-2358 | Power and air | AC18 | Air compressor 185 cfm | Doosan | P185 | CRD941590 | 2019 | O | 22050 | 7143.6 | 2019-08-07 |   | ON | MSL |
| AC18-2359 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | SZR726438 | 2023 | O | 23670 | 16670.2 | 2023-03-21 |   | ON | SPV |
| AC18-2367 | Power and air | AC18 | Air compressor 185 cfm | Doosan | P185 | JVC161336 | 2024 | O | 25510 | 20600.5 | 2024-03-14 |   | AV | PFL |
| AC18-2374 | Power and air | AC18 | Air compressor 185 cfm | Doosan | P185 | JTM849147 | 2023 | O | 25190 | 18516 | 2023-07-06 |   | ON | SPV |
| AC18-2377 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | YKK557716 | 2020 | O | 22750 | 9340.28 | 2020-06-03 |   | AV | PFL |
| AC18-2380 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | RMP958936 | 2020 | O | 22980 | 10148.7 | 2020-09-19 |   | ON | PFL |
| AC18-2383 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | THK408063 | 2021 | O | 23350 | 11145 | 2021-01-21 |   | AV | PFL |
| AC18-2385 | Power and air | AC18 | Air compressor 185 cfm | Doosan | P185 | DAV425982 | 2023 | O | 24230 | 18723.5 | 2023-11-14 |   | AV | PFL |
| AC18-2392 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | JRN935610 | 2024 | O | 25390 | 20489 | 2024-03-12 |   | ON | PFL |
| AC18-2398 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | RYP334075 | 2021 | O | 23210 | 12613.8 | 2021-09-08 |   | ON | SPV |
| AC18-2400 | Power and air | AC18 | Air compressor 185 cfm | Doosan | P185 | HZP195798 | 2022 | O | 23590 | 15772.3 | 2022-11-17 |   | AV | PFL |
| AC18-2402 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | WVA165686 | 2024 | O | 24790 | 19897.9 | 2024-02-26 |   | ON | MSL |
| AC18-2403 | Power and air | AC18 | Air compressor 185 cfm | Sullair | 185 | SKH82738 | 2022 | O | 24380 | 14357.8 | 2022-02-13 |   | ON | SPV |
| AW19-1004 | Aerial | AW19 | 19 ft electric scissor lift | JLG | 1930ES | EWW830509 | 2019 | O | 14190 | 3899.14 | 2019-02-17 |   | ON | PFL |
| AW19-1012 | Aerial | AW19 | 19 ft electric scissor lift | JLG | 1930ES | PDH531834 | 2023 | O | 14650 | 11109.9 | 2023-09-25 |   | ON | PFL |
| AW19-1018 | Aerial | AW19 | 19 ft electric scissor lift | Skyjack | SJIII 3219 | ZFN496857 | 2017 | O | 13500 | 2025 | 2017-09-01 |   | ON | MSL |
| AW19-1021 | Aerial | AW19 | 19 ft electric scissor lift | JLG | 1930ES | MNT115199 | 2019 | O | 13590 | 4930.56 | 2019-12-20 |   | ON | PFL |
| AW19-1029 | Aerial | AW19 | 19 ft electric scissor lift | Genie | GS-1930 | ZWU285909 | 2023 | O | 15970 | 12400.4 | 2023-11-27 |   | AV | MSL |
| AW19-1036 | Aerial | AW19 | 19 ft electric scissor lift | JLG | 1930ES | LLH66685 | 2022 | O | 15500 | 9805.98 | 2022-07-15 |   | ON | SPV |
| AW19-1041 | Aerial | AW19 | 19 ft electric scissor lift | Skyjack | SJIII 3219 | UAU203207 | 2022 | O | 15330 | 9826.32 | 2022-08-13 |   | ON | SPV |
| AW19-1045 | Aerial | AW19 | 19 ft electric scissor lift | Genie | GS-1930 | RHF928831 | 2018 | O | 13040 | 2581.56 | 2018-05-26 |   | ON | SPV |
| AW19-1046 | Aerial | AW19 | 19 ft electric scissor lift | Skyjack | SJIII 3219 | LXE485695 | 2022 | O | 14370 | 9120.03 | 2022-07-22 |   | AV | MSL |

… (395 more rows in the original file)

**Sheet: TRANSFER**

| XFER\_NO | ASSET\_ID | FROM\_BR | TO\_BR | XFER\_DT | REASON |
|---|---|---|---|---|---|
| 7100 | AW19-1012 | SPV | PFL | 2024-10-09 | Rebalance |
| 7104 | EM80-1519 | SPV | PFL | 2024-10-14 | Season |
| 7106 | TH10-1915 | SPV | PFL | 2024-10-15 | Customer job |
| 7110 | TH10-1902 | SPV | MSL | 2024-10-30 | Season |
| 7112 | CP20-2017 | SPV | PFL | 2024-11-18 | Branch request |
| 7116 | SS65-1590 | SPV | MSL | 2024-11-23 | Season |
| 7118 | TH06-1843 | MSL | PFL | 2024-11-23 | Season |
| 7122 | DZ65-1807 | MSL | SPV | 2024-12-04 | Customer job |
| 7124 | EX20-1559 | SPV | MSL | 2024-12-10 | Season |
| 7128 | LT04-2324 | SPV | PFL | 2024-12-27 | Rebalance |
| 7130 | SS65-1623 | PFL | MSL | 2025-01-02 | Season |
| 7134 | AB45-1345 | SPV | MSL | 2025-01-04 | Rebalance |
| 7136 | AB45-2805 | SPV | MSL | 2025-01-13 | Customer job |
| 7140 | TH10-1921 | SPV | PFL | 2025-02-03 | Customer job |
| 7142 | EM80-1516 | PFL | MSL | 2025-02-18 | Rebalance |
| 7146 | SS65-1567 | SPV | MSL | 2025-03-06 | Season |
| 7148 | AW19-1164 | SPV | PFL | 2025-04-07 | Rebalance |
| 7152 | GH30-2427 | PFL | MSL | 2025-04-12 | Rebalance |
| 7154 | GH30-2424 | SPV | MSL | 2025-04-19 | Branch request |
| 7158 | TR14-2662 | SPV | PFL | 2025-05-09 | Rebalance |
| 7160 | CS14-2615 | MSL | PFL | 2025-05-10 | Branch request |
| 7164 | AW26-1194 | MSL | PFL | 2025-05-30 | Customer job |
| 7166 | DZ65-1817 | PFL | MSL | 2025-05-31 | Rebalance |
| 7170 | AB60-1377 | PFL | MSL | 2025-06-02 | Customer job |
| 7172 | CS14-2619 | SPV | MSL | 2025-06-02 | Rebalance |
| 7176 | GN70-2251 | SPV | PFL | 2025-06-14 | Customer job |
| 7178 | GN70-2261 | MSL | PFL | 2025-06-19 | Rebalance |
| 7182 | CT33-2113 | MSL | SPV | 2025-07-09 | Branch request |
| 7184 | IH40-2467 | SPV | PFL | 2025-07-28 | Branch request |
| 7188 | CP20-2002 | SPV | PFL | 2025-08-07 | Branch request |
| 7190 | TH06-1855 | PFL | SPV | 2025-08-15 | Customer job |
| 7194 | CT33-2148 | MSL | SPV | 2025-08-16 | Rebalance |
| 7196 | CT33-2143 | MSL | SPV | 2025-08-21 | Customer job |
| 7200 | EM35-1430 | SPV | MSL | 2025-08-30 | Branch request |
| 7202 | CT33-2150 | SPV | MSL | 2025-09-05 | Season |
| 7206 | TH06-1876 | PFL | SPV | 2025-09-06 | Season |
| 7208 | DZ65-1799 | SPV | MSL | 2025-09-18 | Branch request |
| 7212 | SS65-1631 | PFL | SPV | 2025-09-30 | Branch request |
| 7214 | AB60-1366 | MSL | PFL | 2025-10-09 | Branch request |
| 7218 | SS65-1598 | SPV | MSL | 2025-10-18 | Season |
| 7220 | FL50-1933 | PFL | MSL | 2025-11-05 | Season |
| 7224 | EM35-1491 | PFL | SPV | 2025-11-20 | Customer job |
| 7226 | EX20-1547 | SPV | PFL | 2025-12-04 | Rebalance |
| 7230 | TH06-1835 | PFL | SPV | 2025-12-08 | Rebalance |
| 7232 | BH90-1792 | MSL | SPV | 2025-12-10 | Branch request |
| 7236 | BH90-1769 | PFL | MSL | 2025-12-15 | Season |
| 7238 | SS65-1674 | SPV | PFL | 2025-12-17 | Rebalance |
| 7242 | CR66-2170 | SPV | MSL | 2025-12-19 | Season |
| 7244 | EM80-2738 | SPV | MSL | 2026-01-05 | Rebalance |
| 7248 | EM35-1490 | PFL | MSL | 2026-01-06 | Season |
| 7250 | AB45-1299 | PFL | SPV | 2026-01-07 | Branch request |
| 7254 | GH30-2420 | SPV | PFL | 2026-01-08 | Branch request |
| 7256 | AB45-1311 | MSL | PFL | 2026-01-09 | Rebalance |
| 7260 | EM35-1485 | PFL | MSL | 2026-01-09 | Customer job |

**Sheet: CONTRACT\_LINE**

| CONTRACT\_NO | LINE\_NO | CONTRACT\_BR | CUST\_NO | CONTRACT\_TYPE | ASSET\_ID | DATE\_OUT | OFF\_RENT\_DT | OFF\_KEYED\_DT | RETURN\_DT | RATE\_BASIS | RATE\_AMT | LINE\_STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 240685 | 1 | PFL | 2100 | R | AW19-1004 | 2024-05-06 | 2024-10-22 | 2024-10-22 | 2024-10-24 | M | 530 | CLOSED |
| 240808 | 1 | MSL | 1611 | R | SS65-1603 | 2024-05-09 | 2024-10-18 | 2024-10-24 | 2024-10-21 | M | 2215 | CLOSED |
| 240891 | 1 | PFL | 1517 | R | AW26-1230 | 2024-05-11 | 2024-10-03 | 2024-10-03 | 2024-10-04 | M | 745 | CLOSED |
| 240984 | 1 | SPV | 2098 | R | AC18-2402 | 2024-05-13 | 2024-10-29 | 2024-10-30 | 2024-10-31 | M | 1015 | CLOSED |
| 241009 | 1 | SPV | 1868 | R | AB60-1405 | 2024-05-14 | 2024-10-02 | 2024-10-03 | 2024-10-02 | M | 3335 | CLOSED |
| 241181 | 1 | SPV | 1955 | R | TR14-2656 | 2024-05-18 | 2024-10-01 | 2024-10-08 | 2024-10-01 | M | 580 | CLOSED |
| 241468 | 1 | MSL | 1361 | R | CP20-2071 | 2024-06-03 | 2024-10-09 | 2024-10-10 | 2024-10-11 | M | 285 | CLOSED |
| 241569 | 1 | SPV | 1322 | R | AW26-1255 | 2024-06-08 | 2024-10-29 | 2024-11-04 | 2024-10-29 | M | 755 | CLOSED |
| 241713 | 1 | PFL | 1978 | R | CT75-1747 | 2024-06-17 | 2024-10-07 | 2024-10-08 | 2024-10-07 | M | 3155 | CLOSED |
| 241841 | 1 | PFL | 1918 | R | EM35-1485 | 2024-06-22 | 2024-11-25 | 2024-11-26 | 2024-11-25 | M | 2400 | CLOSED |
| 241964 | 1 | PFL | 2100 | R | AW26-1203 | 2024-06-28 | 2024-10-08 | 2024-10-12 | 2024-10-08 | M | 805 | CLOSED |
| 242034 | 1 | SPV | 1301 | R | CT75-1708 | 2024-07-01 | 2024-10-14 | 2024-10-15 | 2024-10-15 | M | 3095 | CLOSED |
| 242055 | 1 | SPV | 1507 | R | EM80-1503 | 2024-07-02 | 2024-10-05 | 2024-10-07 | 2024-10-07 | M | 2950 | CLOSED |
| 242058 | 2 | SPV | 1270 | R | DZ65-1799 | 2024-07-02 | 2024-10-11 | 2024-10-11 | 2024-10-11 | M | 6740 | CLOSED |
| 242076 | 3 | PFL | 1553 | R | TP03-2545 | 2024-07-05 | 2024-10-01 | 2024-10-07 | 2024-10-01 | M | 400 | CLOSED |
| 242118 | 1 | SPV | 1294 | R | AB60-1369 | 2024-07-06 | 2024-10-26 | 2024-10-26 | 2024-10-26 | M | 2920 | CLOSED |
| 242147 | 2 | SPV | 1270 | R | LT04-2324 | 2024-07-08 | 2024-10-02 | 2024-10-02 | 2024-10-02 | M | 665 | CLOSED |
| 242157 | 1 | MSL | 2155 | R | CT75-1696 | 2024-07-09 | 2024-10-14 | 2024-10-15 | 2024-10-14 | M | 3275 | CLOSED |
| 242159 | 1 | MSL | 1623 | R | FL50-1957 | 2024-07-09 | 2024-11-01 | 2024-11-07 | 2024-11-01 | M | 1150 | CLOSED |
| 242171 | 2 | PFL | 1304 | R | TR14-2724 | 2024-07-10 | 2024-12-03 | 2024-12-03 | 2024-12-03 | M | 605 | CLOSED |
| 242205 | 1 | SPV | 1576 | R | CR66-2173 | 2024-07-12 | 2024-10-12 | 2024-10-14 | 2024-10-14 | M | 4685 | CLOSED |
| 242229 | 1 | SPV | 1868 | R | GH30-2413 | 2024-07-13 | 2024-10-07 | 2024-10-17 | 2024-10-07 | M | 4380 | CLOSED |
| 242233 | 1 | MSL | 1057 | R | AW26-1228 | 2024-07-15 | 2024-10-01 | 2024-10-01 | 2024-10-01 | M | 815 | CLOSED |
| 242256 | 1 | PFL | 1923 | R | TR14-2700 | 2024-07-15 | 2024-11-25 | 2024-11-25 | 2024-11-25 | M | 615 | CLOSED |
| 242264 | 2 | SPV | 2374 | R | CP20-2026 | 2024-07-15 | 2024-10-09 | 2024-10-11 | 2024-10-10 | M | 405 | CLOSED |
| 242284 | 1 | PFL | 2149 | R | LT04-2333 | 2024-07-16 | 2024-10-28 | 2024-10-28 | 2024-10-28 | M | 595 | CLOSED |
| 242293 | 2 | PFL | 1517 | R | SS65-1626 | 2024-07-17 | 2024-11-15 | 2024-11-15 | 2024-11-15 | M | 2130 | CLOSED |
| 242296 | 1 | PFL | 1553 | R | CP20-2063 | 2024-07-17 | 2024-11-27 | 2024-11-29 | 2024-11-27 | M | 400 | CLOSED |
| 242310 | 1 | SPV | 1998 | R | GN70-2277 | 2024-07-17 | 2024-11-09 | 2024-11-12 | 2024-11-09 | M | 2470 | CLOSED |
| 242322 | 1 | PFL | 1668 | R | AC18-2392 | 2024-07-18 | 2024-10-12 | 2024-10-22 | 2024-10-12 | M | 1095 | CLOSED |
| 242365 | 1 | SPV | 1962 | R | LT04-2283 | 2024-07-19 | 2024-10-30 | 2024-10-31 | 2024-11-04 | M | 625 | CLOSED |
| 242390 | 3 | PFL | 1874 | R | CP20-2080 | 2024-07-22 | 2024-10-09 | 2024-10-11 | 2024-10-11 | M | 420 | CLOSED |
| 242408 | 1 | PFL | 1491 | R | AW19-1101 | 2024-07-23 | 2025-01-08 | 2025-01-24 | 2025-01-08 | M | 555 | CLOSED |
| 242415 | 1 | PFL | 1886 | R | AC18-2400 | 2024-07-23 | 2024-12-03 | 2024-12-03 | 2024-12-07 | M | 950 | CLOSED |
| 242424 | 1 | SPV | 1163 | R | CP20-2017 | 2024-07-23 | 2024-10-18 | 2024-10-18 | 2024-10-18 | M | 415 | CLOSED |
| 242426 | 1 | SPV | 2294 | R | GN70-2260 | 2024-07-23 | 2024-10-08 | 2024-10-08 | 2024-10-08 | M | 2530 | CLOSED |
| 242443 | 3 | SPV | 1998 | R | AC18-2374 | 2024-07-24 | 2024-11-23 | 2024-11-25 | 2024-11-26 | M | 1010 | CLOSED |
| 242454 | 1 | SPV | 1070 | R | AW19-1087 | 2024-07-25 | 2024-10-01 | 2024-10-01 | 2024-10-02 | M | 545 | CLOSED |
| 242468 | 1 | SPV | 1281 | R | FL50-1981 | 2024-07-25 | 2024-10-01 | 2024-10-01 | 2024-10-03 | M | 1140 | CLOSED |
| 242493 | 2 | SPV | 1270 | R | LT04-2341 | 2024-07-26 | 2024-10-21 | 2024-10-23 | 2024-10-23 | M | 675 | CLOSED |
| 242496 | 1 | MSL | 2242 | R | AW19-1060 | 2024-07-27 | 2024-10-19 | 2024-10-28 | 2024-10-19 | M | 575 | CLOSED |
| 242543 | 2 | MSL | 1745 | R | LT04-2346 | 2024-07-30 | 2024-10-01 | 2024-10-01 | 2024-10-03 | M | 695 | CLOSED |
| 242547 | 1 | SPV | 2093 | R | AB60-1375 | 2024-07-30 | 2024-10-05 | 2024-10-08 | 2024-10-09 | M | 3445 | CLOSED |
| 242582 | 1 | MSL | 2242 | R | SS65-1567 | 2024-08-02 | 2024-10-19 | 2024-10-28 | 2024-10-21 | M | 2065 | CLOSED |
| 242598 | 2 | SPV | 1301 | R | AB60-1394 | 2024-08-02 | 2024-12-21 | 2024-12-23 | 2024-12-21 | M | 3390 | CLOSED |
| 242606 | 1 | SPV | 2245 | R | CP20-2046 | 2024-08-02 | 2024-11-23 | 2024-11-29 | 2024-11-23 | M | 415 | CLOSED |
| 242608 | 1 | SPV | 1080 | R | GN20-2192 | 2024-08-02 | 2024-10-15 | 2024-10-18 | 2024-10-17 | M | 1285 | CLOSED |
| 242616 | 1 | PFL | 1553 | R | AW26-1215 | 2024-08-03 | 2024-10-15 | 2024-10-16 | 2024-10-16 | M | 765 | CLOSED |
| 242641 | 2 | SPV | 1868 | R | AB45-1334 | 2024-08-05 | 2024-11-09 | 2024-11-09 | 2024-11-09 | M | 2895 | CLOSED |
| 242646 | 1 | SPV | 2188 | R | EM35-1430 | 2024-08-05 | 2024-10-26 | 2024-11-06 | 2024-10-26 | M | 2350 | CLOSED |
| 242647 | 2 | SPV | 1308 | R | CP20-2029 | 2024-08-05 | 2024-10-07 | 2024-10-14 | 2024-10-08 | M | 265 | CLOSED |
| 242647 | 4 | SPV | 1308 | R | LT04-2305 | 2024-08-05 | 2024-11-11 | 2024-11-18 | 2024-11-11 | M | 380 | CLOSED |
| 242681 | 1 | SPV | 1966 | R | AB45-1342 | 2024-08-07 | 2024-09-27 | 2024-09-28 | 2024-10-01 | M | 2690 | CLOSED |
| 242689 | 1 | MSL | 2260 | R | AW19-1185 | 2024-08-08 | 2024-11-12 | 2024-11-14 | 2024-11-12 | M | 590 | CLOSED |
| 242690 | 1 | MSL | 1611 | R | CT75-1728 | 2024-08-08 | 2024-10-01 | 2024-10-02 | 2024-10-01 | M | 3235 | CLOSED |
| 242711 | 1 | SPV | 1294 | R | CP20-2100 | 2024-08-08 | 2024-11-16 | 2024-11-19 | 2024-11-16 | M | 410 | CLOSED |
| 242715 | 1 | SPV | 2356 | R | TR14-2662 | 2024-08-08 | 2024-10-31 | 2024-10-31 | 2024-11-01 | M | 610 | CLOSED |
| 242730 | 1 | PFL | 1274 | R | CT75-1751 | 2024-08-10 | 2024-10-05 | 2024-10-05 | 2024-10-07 | M | 3295 | CLOSED |
| 242732 | 1 | PFL | 1978 | R | FL50-1967 | 2024-08-10 | 2024-10-21 | 2024-10-28 | 2024-10-22 | M | 1195 | CLOSED |

… (6,225 more rows in the original file)

**Sheet: INVOICE\_LINE**

| INV\_NO | INV\_DATE | CONTRACT\_NO | LINE\_NO | CONTRACT\_BR | CUST\_NO | ASSET\_ID | CHARGE\_CD | BILL\_FROM | BILL\_THRU | AMOUNT | GL\_ACCT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 120837 | 2024-10-01 | 242233 | 1 | MSL | 1057 | AW26-1228 | RENT | 2024-09-09 | 2024-10-01 | 669.46 | 4010 |
| 120838 | 2024-10-01 | 242454 | 1 | SPV | 1070 | AW19-1087 | RENT | 2024-09-19 | 2024-10-01 | 253.04 | 4010 |
| 120838 | 2024-10-01 | 242454 | 1 | SPV | 1070 | AW19-1087 | DWVR | 2024-09-19 | 2024-10-01 | 35.43 | 4120 |
| 120839 | 2024-10-01 | 242468 | 1 | SPV | 1281 | FL50-1981 | RENT | 2024-09-19 | 2024-10-01 | 529.29 | 4010 |
| 120839 | 2024-10-01 | 242468 | 1 | SPV | 1281 | FL50-1981 | DWVR | 2024-09-19 | 2024-10-01 | 74.1 | 4120 |
| 120841 | 2024-10-01 | 242543 | 2 | MSL | 1745 | LT04-2346 | RENT | 2024-09-24 | 2024-10-01 | 198.57 | 4010 |
| 120841 | 2024-10-01 | 242543 | 2 | MSL | 1745 | LT04-2346 | DWVR | 2024-09-24 | 2024-10-01 | 27.8 | 4120 |
| 120855 | 2024-10-01 | 243231 | 1 | PFL | 1264 | CP20-2054 | RENT | 2024-09-11 | 2024-10-01 | 450 | 4010 |
| 120857 | 2024-10-01 | 243386 | 2 | SPV | 1786 | EX20-1540 | RENT | 2024-09-20 | 2024-10-01 | 4894.29 | 4010 |
| 120857 | 2024-10-01 | 243386 | 2 | SPV | 1786 | EX20-1540 | DWVR | 2024-09-20 | 2024-10-01 | 685.2 | 4120 |
| 120858 | 2024-10-01 | 243405 | 1 | SPV | 1308 | EX20-1561 | RENT | 2024-09-21 | 2024-10-01 | 2922.86 | 4010 |
| 120859 | 2024-10-01 | 243429 | 1 | PFL | 2100 | AW19-1180 | RENT | 2024-09-23 | 2024-10-01 | 263.57 | 4010 |
| 120863 | 2024-10-01 | 243550 | 1 | PFL | 1684 | TH06-1852 | RENT | 2024-09-30 | 2024-10-01 | 744 | 4010 |
| 120864 | 2024-10-01 | 243598 | 1 | MSL | 1623 | TH10-1907 | RENT | 2024-10-01 | 2024-10-01 | 526 | 4010 |
| 120864 | 2024-10-01 | 243598 | 1 | MSL | 1623 | TH10-1907 | DWVR | 2024-10-01 | 2024-10-01 | 73.64 | 4120 |
| 120864 | 2024-10-01 | 243598 | 1 | MSL | 1623 | TH10-1907 | DLVY | 2024-10-01 | 2024-10-01 | 110 | 4110 |
| 120866 | 2024-10-02 | 242147 | 2 | SPV | 1270 | LT04-2324 | RENT | 2024-09-30 | 2024-10-02 | 71.25 | 4010 |
| 120867 | 2024-10-02 | 242171 | 2 | PFL | 1304 | TR14-2724 | RENT | 2024-09-04 | 2024-10-01 | 605 | 4010 |
| 120869 | 2024-10-02 | 242690 | 1 | MSL | 1611 | CT75-1728 | RENT | 2024-09-05 | 2024-10-01 | 3119.46 | 4010 |
| 120869 | 2024-10-02 | 242690 | 1 | MSL | 1611 | CT75-1728 | DWVR | 2024-09-05 | 2024-10-01 | 436.73 | 4120 |
| 120870 | 2024-10-02 | 243100 | 1 | PFL | 2359 | CS14-2626 | RENT | 2024-09-04 | 2024-10-01 | 480 | 4010 |
| 120870 | 2024-10-02 | 243100 | 1 | PFL | 2359 | CS14-2626 | DWVR | 2024-09-04 | 2024-10-01 | 67.2 | 4120 |
| 120871 | 2024-10-02 | 243103 | 1 | SPV | 2282 | AW19-1144 | RENT | 2024-09-04 | 2024-10-01 | 525 | 4010 |
| 120871 | 2024-10-02 | 243103 | 1 | SPV | 2282 | AW19-1144 | DWVR | 2024-09-04 | 2024-10-01 | 73.5 | 4120 |
| 120872 | 2024-10-02 | 243137 | 1 | PFL | 1553 | SS65-1652 | RENT | 2024-09-06 | 2024-10-01 | 1847.86 | 4010 |
| 120873 | 2024-10-02 | 243151 | 1 | SPV | 1786 | GN70-2251 | RENT | 2024-09-06 | 2024-10-02 | 2415.54 | 4010 |
| 120873 | 2024-10-02 | 243151 | 1 | SPV | 1786 | GN70-2251 | DWVR | 2024-09-06 | 2024-10-02 | 338.18 | 4120 |
| 120875 | 2024-10-02 | 243443 | 3 | SPV | 1270 | FL50-1927 | RENT | 2024-09-23 | 2024-10-01 | 552.86 | 4010 |
| 120876 | 2024-10-02 | 243449 | 1 | MSL | 1912 | GN70-2261 | RENT | 2024-09-24 | 2024-10-02 | 1215 | 4010 |
| 120878 | 2024-10-02 | 243493 | 1 | SPV | 1935 | AW19-1041 | RENT | 2024-09-26 | 2024-10-02 | 210 | 4010 |
| 120881 | 2024-10-02 | 243506 | 1 | PFL | 1304 | CP20-2091 | RENT | 2024-09-27 | 2024-10-01 | 114.29 | 4010 |
| 120881 | 2024-10-02 | 243506 | 1 | PFL | 1304 | CP20-2091 | DWVR | 2024-09-27 | 2024-10-01 | 16 | 4120 |
| 120882 | 2024-10-02 | 243562 | 1 | SPV | 2282 | AB45-1303 | RENT | 2024-09-30 | 2024-10-01 | 700 | 4010 |
| 120883 | 2024-10-02 | 243595 | 1 | MSL | 1531 | AW26-1228 | RENT | 2024-10-01 | 2024-10-02 | 182 | 4010 |
| 120883 | 2024-10-02 | 243595 | 1 | MSL | 1531 | AW26-1228 | DWVR | 2024-10-01 | 2024-10-02 | 25.48 | 4120 |
| 120883 | 2024-10-02 | 243595 | 1 | MSL | 1531 | AW26-1228 | DLVY | 2024-10-01 | 2024-10-01 | 95 | 4110 |
| 120884 | 2024-10-02 | 243606 | 1 | SPV | 2271 | TP03-2545 | RENT | 2024-10-01 | 2024-10-01 | 45 | 4010 |
| 120884 | 2024-10-02 | 243606 | 1 | SPV | 2271 | TP03-2545 | DLVY | 2024-10-01 | 2024-10-01 | 95 | 4110 |
| 120885 | 2024-10-03 | 240891 | 1 | PFL | 1517 | AW26-1230 | RENT | 2024-09-28 | 2024-10-03 | 159.64 | 4010 |
| 120886 | 2024-10-03 | 241009 | 1 | SPV | 1868 | AB60-1405 | RENT | 2024-10-01 | 2024-10-02 | 238.21 | 4010 |
| 120887 | 2024-10-03 | 242689 | 1 | MSL | 2260 | AW19-1185 | RENT | 2024-09-05 | 2024-10-02 | 590 | 4010 |
| 120888 | 2024-10-03 | 242711 | 1 | SPV | 1294 | CP20-2100 | RENT | 2024-09-05 | 2024-10-02 | 410 | 4010 |
| 120888 | 2024-10-03 | 242711 | 1 | SPV | 1294 | CP20-2100 | DWVR | 2024-09-05 | 2024-10-02 | 57.4 | 4120 |
| 120889 | 2024-10-03 | 242715 | 1 | SPV | 2356 | TR14-2662 | RENT | 2024-09-05 | 2024-10-02 | 610 | 4010 |
| 120891 | 2024-10-03 | 242838 | 1 | PFL | 1304 | AB45-1326 | RENT | 2024-09-16 | 2024-10-03 | 1671.43 | 4010 |
| 120892 | 2024-10-03 | 242930 | 1 | PFL | 1978 | AW26-1217 | RENT | 2024-09-21 | 2024-10-03 | 362.14 | 4010 |
| 120892 | 2024-10-03 | 242930 | 1 | PFL | 1978 | AW26-1217 | DWVR | 2024-09-21 | 2024-10-03 | 50.7 | 4120 |
| 120894 | 2024-10-03 | 243119 | 1 | MSL | 2242 | CT33-2134 | RENT | 2024-09-05 | 2024-10-02 | 2060 | 4010 |
| 120894 | 2024-10-03 | 243119 | 1 | MSL | 2242 | CT33-2134 | DWVR | 2024-09-05 | 2024-10-02 | 288.4 | 4120 |
| 120895 | 2024-10-03 | 243120 | 1 | PFL | 2251 | EM80-1516 | RENT | 2024-09-05 | 2024-10-02 | 4345 | 4010 |
| 120896 | 2024-10-03 | 243124 | 1 | SPV | 1855 | LT04-2328 | RENT | 2024-09-05 | 2024-10-02 | 650 | 4010 |
| 120898 | 2024-10-03 | 243296 | 1 | PFL | 2072 | CS14-2617 | RENT | 2024-09-16 | 2024-10-02 | 437.14 | 4010 |
| 120898 | 2024-10-03 | 243296 | 1 | PFL | 2072 | CS14-2617 | DWVR | 2024-09-16 | 2024-10-02 | 61.2 | 4120 |
| 120901 | 2024-10-03 | 243542 | 1 | MSL | 1745 | TR14-2690 | RENT | 2024-09-30 | 2024-10-01 | 148 | 4010 |
| 120901 | 2024-10-03 | 243542 | 1 | MSL | 1745 | TR14-2690 | DWVR | 2024-09-30 | 2024-10-01 | 20.72 | 4120 |
| 120902 | 2024-10-03 | 243553 | 1 | PFL | 1772 | FL50-1964 | RENT | 2024-09-30 | 2024-10-03 | 572 | 4010 |
| 120903 | 2024-10-03 | 243603 | 3 | SPV | 2301 | EM35-1479 | RENT | 2024-10-01 | 2024-10-03 | 930 | 4010 |
| 120903 | 2024-10-03 | 243603 | 3 | SPV | 2301 | EM35-1479 | DWVR | 2024-10-01 | 2024-10-03 | 130.2 | 4120 |
| 120903 | 2024-10-03 | 243603 | 3 | SPV | 2301 | EM35-1479 | DLVY | 2024-10-01 | 2024-10-01 | 185 | 4110 |

… (14,233 more rows in the original file)

**Sheet: WORK\_ORDER**

| WO\_NO | ASSET\_ID | WO\_TYPE | DOWN\_FLAG | OPEN\_DT | DOWN\_DT | UP\_DT | DESCR | LABOR\_HRS |
|---|---|---|---|---|---|---|---|---|
| 31379 | CS14-2593 | REPAIR | Y | 2024-08-26 | 2024-08-27 | 2024-10-14 | Drive motor | 1.3 |
| 31410 | GN20-2183 | REPAIR | Y | 2024-09-08 | 2024-09-09 | 2024-10-09 | Alternator | 6.4 |
| 31418 | CT75-1755 | REPAIR | Y | 2024-09-09 | 2024-09-10 | 2024-10-10 | Joystick fault | 0.7 |
| 31436 | TH06-1840 | REPAIR | Y | 2024-09-13 | 2024-09-13 | 2024-10-14 | Tire / track replacement | 6.3 |
| 31451 | AW19-1127 | REPAIR | Y | 2024-09-18 | 2024-09-19 | 2024-10-03 | Charging system | 6.5 |
| 31456 | SS65-1616 | REPAIR | Y | 2024-09-19 | 2024-09-20 | 2024-10-03 | Tire / track replacement | 1.1 |
| 31465 | CS14-2615 | REPAIR | Y | 2024-09-22 | 2024-09-23 | 2024-10-05 | Drive motor | 11.2 |
| 31470 | TP03-2592 | REPAIR | Y | 2024-09-25 | 2024-09-26 | 2024-10-23 | Tire / track replacement | 7.1 |
| 31473 | EM80-1533 | REPAIR | Y | 2024-09-27 | 2024-09-27 | 2024-10-07 | Will not start | 9.2 |
| 31474 | AC18-2367 | REPAIR | Y | 2024-09-29 | 2024-09-30 | 2024-10-31 | Engine overheating | 7.7 |
| 31478 | CS14-2641 | FIELD | Y | 2024-09-30 | 2024-09-30 | 2024-10-01 | Charging system | 0.3 |
| 31481 | TH10-1921 | REPAIR | Y | 2024-09-30 | 2024-10-01 | 2024-10-07 | Hydraulic leak | 3.4 |
| 31485 | AB60-1405 | PM | N | 2024-10-01 |   |   | 500 hr service | 1.7 |
| 31486 | SS65-1652 | REPAIR | Y | 2024-10-02 | 2024-10-02 | 2024-10-07 | Tire / track replacement | 7.2 |
| 31490 | AB45-1321 | REPAIR | Y | 2024-10-02 | 2024-10-03 | 2024-10-08 | Alternator | 5.7 |
| 31494 | EX20-1540 | REPAIR | Y | 2024-10-02 | 2024-10-03 | 2024-11-11 | Boom function fault | 11.7 |
| 31498 | AW26-1203 | PM | N | 2024-10-02 |   |   | Monthly safety check | 3.4 |
| 31500 | CR66-2163 | REPAIR | Y | 2024-10-03 | 2024-10-03 | 2024-11-04 | Drive motor | 8.4 |
| 31502 | CP20-2022 | PM | N | 2024-10-03 |   |   | Annual ANSI inspection | 2.8 |
| 31503 | CS14-2635 | REPAIR | Y | 2024-10-05 | 2024-10-06 | 2024-10-15 | Drive motor | 11.2 |
| 31506 | SS65-1641 | INSPECT | N | 2024-10-05 |   |   | 250 hr service | 3.8 |
| 31509 | TH06-1829 | INSPECT | N | 2024-10-07 |   |   | Wash and check | 1.8 |
| 31511 | AB45-1336 | INSPECT | N | 2024-10-07 |   |   | Monthly safety check | 1.8 |
| 31514 | CT75-1728 | PM | N | 2024-10-07 |   |   | Monthly safety check | 3 |
| 31517 | TR14-2698 | PM | N | 2024-10-07 |   |   | Wash and check | 1.7 |
| 31519 | CT75-1751 | REPAIR | Y | 2024-10-08 | 2024-10-08 | 2024-10-16 | Hydraulic leak | 0.7 |
| 31520 | EM35-1435 | FIELD | Y | 2024-10-08 | 2024-10-09 | 2024-10-12 | Engine overheating | 2.9 |
| 31524 | TR14-2691 | PM | N | 2024-10-08 |   |   | Annual ANSI inspection | 1.1 |
| 31526 | TP03-2534 | PM | N | 2024-10-08 |   |   | 500 hr service | 1.2 |
| 31528 | TP03-2565 | FIELD | Y | 2024-10-09 | 2024-10-09 | 2024-10-11 | Tire / track replacement | 5.8 |
| 31532 | CP20-2039 | INSPECT | N | 2024-10-09 |   |   | Monthly safety check | 0.9 |
| 31533 | TP03-2571 | PM | N | 2024-10-09 |   |   | Wash and check | 2.4 |
| 31534 | AW26-1219 | REPAIR | Y | 2024-10-10 | 2024-10-10 | 2024-11-12 | Damage - customer, waiting on estimate | 1 |
| 31538 | AW26-1230 | INSPECT | N | 2024-10-10 |   |   | Wash and check | 1.3 |
| 31542 | AW19-1094 | REPAIR | Y | 2024-10-11 | 2024-10-11 | 2024-10-15 | Damage - customer, waiting on estimate | 7.6 |
| 31544 | CP20-2080 | REPAIR | Y | 2024-10-11 | 2024-10-12 | 2024-10-23 | Drive motor | 3.4 |
| 31547 | TP03-2558 | INSPECT | N | 2024-10-11 |   |   | 500 hr service | 2.1 |
| 31550 | AW26-1224 | REPAIR | Y | 2024-10-14 | 2024-10-14 | 2024-10-17 | Alternator | 7.7 |
| 31554 | AW19-1071 | REPAIR | Y | 2024-10-16 | 2024-10-16 | 2024-10-25 | Tire / track replacement | 3.2 |
| 31556 | TR14-2677 | INSPECT | N | 2024-10-17 |   |   | Wash and check | 3.7 |
| 31559 | TP03-2524 | PM | N | 2024-10-18 |   |   | Annual ANSI inspection | 0.9 |
| 31560 | TP03-2508 | PM | N | 2024-10-19 |   |   | 500 hr service | 3.2 |
| 31564 | AW19-1152 | REPAIR | Y | 2024-10-21 | 2024-10-21 | 2024-12-09 | Tire / track replacement | 3.9 |
| 31567 | AW26-1217 | REPAIR | Y | 2024-10-21 | 2024-10-21 | 2024-10-30 | Tire / track replacement | 1.9 |
| 31570 | TP03-2577 | REPAIR | Y | 2024-10-21 | 2024-10-21 | 2024-10-24 | Will not start | 17.1 |
| 31571 | TR14-2712 | REPAIR | Y | 2024-10-21 | 2024-10-21 | 2024-11-29 | Charging system | 1.5 |
| 31574 | CP20-2006 | INSPECT | N | 2024-10-21 |   |   | 250 hr service | 3.2 |
| 31575 | TH06-1852 | INSPECT | N | 2024-10-21 |   |   | Wash and check | 2.5 |
| 31577 | SS65-1575 | FIELD | Y | 2024-10-23 | 2024-10-24 | 2024-10-27 | Alternator | 4.1 |
| 31578 | AW19-1018 | FIELD | Y | 2024-10-24 | 2024-10-24 | 2024-10-26 | Tire / track replacement | 5.7 |
| 31582 | CP20-2095 | REPAIR | Y | 2024-10-25 | 2024-10-26 | 2024-11-01 | Damage - customer, waiting on estimate | 2.4 |
| 31585 | TH06-1860 | PM | N | 2024-10-25 |   |   | Wash and check | 1.1 |
| 31586 | SS65-1575 | PM | N | 2024-10-26 |   |   | Annual ANSI inspection | 1 |
| 31590 | CT75-1696 | FIELD | Y | 2024-10-27 | 2024-10-28 | 2024-10-30 | Alternator | 11.7 |
| 31592 | AB60-1369 | INSPECT | N | 2024-10-28 |   |   | Monthly safety check | 0.6 |
| 31595 | AB45-1321 | INSPECT | N | 2024-10-28 |   |   | Monthly safety check | 2.8 |
| 31598 | AW26-1224 | REPAIR | Y | 2024-10-29 | 2024-10-29 | 2024-11-09 | Engine overheating | 3.2 |
| 31601 | SS65-1682 | PM | N | 2024-10-29 |   |   | Wash and check | 0.6 |
| 31602 | FL50-1935 | REPAIR | Y | 2024-10-30 | 2024-10-31 | 2024-11-09 | Alternator | 9.3 |

… (763 more rows in the original file)

**Sheet: CUSTOMER**

| CUST\_NO | CUST\_NAME | CITY | ST | ACCT\_TYPE | TERMS |
|---|---|---|---|---|---|
| 1000 | \*\* Shop / internal use | Spokane Valley | WA | INT |   |
| 1012 | Selkirk Electric Inc | Post Falls | ID | AGRI | Net 30 |
| 1022 | Northline Orchards Inc | Coeur d'Alene | ID | AGRI | Net 30 |
| 1031 | Peone Excavating LLC | Post Falls | ID | GOVT | Net 30 |
| 1033 | Sagebrush Concrete Inc | Liberty Lake | WA | COMM | Net 30 |
| 1044 | Palouse Fire Protection LLC | Liberty Lake | WA | GOVT | Net 30 |
| 1046 | Ponderosa Fire Protection LLC | Cheney | WA | COMM | Net 30 |
| 1057 | Five Mile Drywall LLC | Quincy | WA | AGRI | Net 30 |
| 1065 | Chester Creek Roofing Co | Liberty Lake | WA | COMM | Net 30 |
| 1070 | Northline Excavating LLC | Spokane | WA | AGRI | Net 30 |
| 1080 | Cascade Property Services | Spokane Valley | WA | GOVT | Net 30 |
| 1087 | Selkirk Framing LLC | Othello | WA | COMM | Net 30 |
| 1098 | Deep Creek Fabrication LLC | Moses Lake | WA | GOVT | Net 30 |
| 1107 | Latah Mechanical LLC | Spokane Valley | WA | GOVT | Net 30 |
| 1119 | Ridgeline Framing LLC | Spokane | WA | COMM | Net 30 |
| 1122 | Basalt Painting Inc | Rathdrum | ID | AGRI | Net 30 |
| 1128 | Selkirk Farms LLC | Spokane Valley | WA | AGRI | Net 30 |
| 1138 | Granite Point Drywall LLC | Spokane Valley | WA | AGRI | Net 30 |
| 1146 | Latah Painting Inc | Spokane Valley | WA | COMM | Net 30 |
| 1153 | Palouse Construction LLC | Spokane | WA | COMM | Net 30 |
| 1163 | Ridgeline Fire Protection LLC | Spokane | WA | COMM | Net 30 |
| 1167 | Orchard Prairie Plumbing &amp; Heating | Spokane Valley | WA | COMM | Net 30 |
| 1177 | Deep Creek Plumbing &amp; Heating | Cheney | WA | COMM | Net 30 |
| 1189 | Wild Rose Landscape Inc | Spokane | WA | COMM | Net 30 |
| 1197 | Coulee Utilities LLC | Spokane Valley | WA | COMM | Net 30 |
| 1199 | Chester Creek Landscape Inc | Moses Lake | WA | AGRI | Net 30 |
| 1202 | Silver Pines Hauling | Rathdrum | ID | COMM | Net 30 |
| 1214 | Rimrock Landscape Inc | Cheney | WA | COMM | Net 30 |
| 1223 | Cascade Drywall LLC | Hayden | ID | GOVT | Net 30 |
| 1234 | Wild Rose Masonry Inc | Hayden | ID | COMM | Net 30 |
| 1245 | Granite Point Steel Erectors Inc | Spokane Valley | WA | COMM | Net 30 |
| 1255 | Sagebrush Fire Protection LLC | Rathdrum | ID | AGRI | Net 30 |
| 1262 | Basalt Farms LLC | Spokane | WA | AGRI | Net 30 |
| 1264 | Selkirk Construction LLC | Post Falls | ID | COMM | Net 30 |
| 1266 | Coulee Painting Inc | Liberty Lake | WA | COMM | Net 30 |
| 1270 | Cash sale - Spokane Valley | Spokane Valley | WA | CASH | COD |
| 1274 | Two Rivers Orchards Inc | Hayden | ID | AGRI | Net 30 |
| 1281 | Ponderosa Landscape Inc | Spokane Valley | WA | COMM | Net 30 |
| 1294 | Chester Creek Orchards Inc | Spokane Valley | WA | AGRI | Net 30 |
| 1301 | Latah Orchards Inc | Cheney | WA | AGRI | Net 30 |
| 1304 | Peone Property Services | Coeur d'Alene | ID | GOVT | Net 30 |
| 1308 | Jenkins Earthwks - Odessa job | Odessa | WA | COMM | Net 60 |
| 1315 | Sagebrush Property Services | Othello | WA | COMM | Net 30 |
| 1322 | Peone Utilities LLC | Cheney | WA | COMM | Net 30 |
| 1324 | Tamarack Builders Inc | Ephrata | WA | AGRI | Net 30 |
| 1334 | Tamarack Farms LLC | Liberty Lake | WA | AGRI | Net 30 |
| 1344 | Orchard Prairie Property Services | Liberty Lake | WA | COMM | Net 30 |
| 1348 | Stateline Masonry Inc | Cheney | WA | AGRI | Net 30 |
| 1361 | Jenkins Earthworks LLC | Spokane Valley | WA | COMM | Net 60 |
| 1373 | Two Rivers Masonry Inc | Quincy | WA | COMM | Net 30 |
| 1380 | Cascade Orchards Inc | Hayden | ID | AGRI | Net 30 |
| 1384 | Selkirk Utilities LLC | Post Falls | ID | GOVT | Net 30 |
| 1397 | Timberline Roofing Co | Liberty Lake | WA | COMM | Net 30 |
| 1404 | Saltese Masonry Inc | Spokane | WA | COMM | Net 30 |
| 1410 | Chester Creek Drywall LLC | Coeur d'Alene | ID | COMM | Net 30 |
| 1423 | Huckleberry Roofing Co | Cheney | WA | COMM | Net 30 |
| 1436 | Cascade Mechanical LLC | Liberty Lake | WA | AGRI | Net 30 |
| 1438 | Two Rivers Excavating LLC | Moses Lake | WA | GOVT | Net 30 |
| 1443 | Granite Point Construction LLC | Cheney | WA | GOVT | Net 30 |

… (119 more rows in the original file)

## SPEC-011\_Receivables\_aging.docx

[Open the file](inputs/SPEC-011_Receivables_aging.docx) · Word document, 37 KB

#### SPEC-011 Receivables aging report

| **Version** | **Date**        | **Status**       | **Owner**      |
|-------------|-----------------|------------------|----------------|
| 1.1         | August 14, 2025 | Approved, in use | Judith Kealoha |

##### 1. What it is for

Keisha and the branch managers use it every Monday to decide who gets a call and who goes on hold. It replaces the aging printout from RentPoint, which ages from the due date.

##### 2. Who sees it, and when

| **Reader**      | **What they get**                 | **When**       |
|-----------------|-----------------------------------|----------------|
| Keisha Long     | All customers, all branches       | Monday 6:00 am |
| Branch managers | Same page, opened to their branch | Monday 6:00 am |
| Ronald Jenkins  | Totals only                       | Monday 6:00 am |

##### 3. Where the data comes from

INVOICE_LINE and CUSTOMER from the RentPoint nightly files, plus the open receivables file. Field by field mapping is in the workbook that goes with this spec.

##### 4. Definitions

| **Measure**  | **Rule**                                                                                                                                  | **Not included**                      | **Format**   |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|--------------|
| Open balance | Sum of OPEN_AMT on invoices not fully paid as of the run date                                                                             | Unapplied cash, shown on its own line | \$ whole     |
| Days old     | Run date less invoice date. Day of invoice is day 0                                                                                       | \-                                    | Whole number |
| Bucket       | 0-30, 31-60, 61-90, 91+. An invoice sits whole in one bucket                                                                              | \-                                    | \-           |
| Past 60 %    | Balance in 61-90 and 91+ divided by open balance, for the rows on the page. Total is worked from dollars, not from the branch percentages | Zero balance shows a dash             | 0.0%         |

##### 5. Layout

One page, letter landscape. Four cards across the top (open balance, past 60 \$, past 60 %, number of customers on hold). Table below by customer, largest past-60 balance first, branch filter at top right. Sketch is on the last tab of the workbook.

##### 6. Numbers to build to

For the July 28, 2025 run. The build is accepted when every figure matches to the format shown. Branch detail is in the workbook.

| **Measure**  | **Company** |
|--------------|-------------|
| Open balance | \$1,046,318 |
| Past 60 \$   | \$118,204   |
| Past 60 %    | 11.3%       |

##### 7. Decisions and who made them

| **Decision**                        | **Why**                                                      | **Who, when**       |
|-------------------------------------|--------------------------------------------------------------|---------------------|
| Age from invoice date, not due date | Terms differ by customer and the calls start at the same age | J. Kealoha, 7/22/25 |
| Government accounts stay in         | Excluding them hid the two oldest balances                   | J. Kealoha, 7/22/25 |

##### 8. Left out of this version

Dispute codes. RentPoint has no field for them yet.
