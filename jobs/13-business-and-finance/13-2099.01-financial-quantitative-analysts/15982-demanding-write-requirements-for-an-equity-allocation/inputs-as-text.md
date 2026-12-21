# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-10\_Goldberg\_McKenzie\_inputs.eml

[Open the file](inputs/2026-04-10_Goldberg_McKenzie_inputs.eml) · email, 2 KB

```
From: Hector Goldberg <hector.goldberg@coburgridgevaluation.com>
To: Patrick Butler <patrick.butler@coburgridgevaluation.com>, Hiroshi Mendez <hiroshi.mendez@coburgridgevaluation.com>
Date: Fri, 10 Apr 2026 15:42:00 -0700
Subject: McKenzie Photonics CR-2026-012: engagement inputs

Patrick, Hiroshi,

McKenzie inputs as they stand this afternoon. Valuation date is March 31, 2026. The report goes to George Santiago on Friday, May 8.

Term. The board has not agreed on timing. Two directors expect a sale in the fall of 2028 and the Series C director wants to run a process a year sooner. I am carrying both until they settle:

  BASE    exit September 30, 2028   2.5 years   volatility 65%
  EARLY   exit September 30, 2027   1.5 years   volatility 70%

Volatility is from the peer set over matching look-back periods. Memo to file is done.

Equity value. Solve to the Series C closing of March 17. Nothing material happened between closing and March 31. The two C-1 buyers were new to the company. The C-2 shares went to existing noteholders. Sean Martin's closing memo has the detail.

Discount for lack of marketability. 25% in both cases.

Cap table. George's export is dated April 10. He tells me the share counts are right to the day he printed it. On conversion he says "everything is still one for one, nobody has changed anything in the system." There were a few exercises and departures around quarter end, all on the last tab.

Options. The board approved 310,000 new options on April 9, with the price to be set from our report. He needs it.

Rates. The curve file in the folder is a fixture for building and testing only. I will swap in the published curve for the report run. The March 31 row is the one to test with.

Hector

--
Hector Goldberg
Senior Manager, Coburg Ridge Valuation Advisors
Eugene, Oregon
```

## Delling\_Marsh\_letter\_2026-02-27.pdf

[Open the file](inputs/Delling_Marsh_letter_2026-02-27.pdf) · PDF, 3 KB

```
Delling & Marsh LLP
1
Delling & Marsh LLP
Certified Public Accountants | Portland, Oregon
February 27, 2026
Patrick Butler
Coburg Ridge Valuation Advisors
Eugene, Oregon
Valuation specialist review: Row River Instruments, Inc., year ended December 31, 2025, and our
requirements for 2026 audits
Dear Patrick,
We have finished our review of your common stock valuation for Row River as of September 30, 2025
(report CR-2025-031, issued November 14, 2025), used by management to account for options under
ASC 718.
What we did
We agreed the capitalization inputs to the company's records, agreed the volatility peer set and the
discount for lack of marketability to your support, footed the allocation and agreed the concluded value of
$0.49 to the report. We noted no exceptions. Consistent with the size of the engagement we relied on the
workbook as provided. We did not build an independent allocation.
What changes for 2026
From the first quarter of 2026 our firm rebuilds every common stock allocation independently when
options are granted in the year. We expect our concluded value to agree with yours within 1%. McKenzie
Photonics is also our client and its March 31, 2026 valuation falls under this procedure. For each
conclusion please be ready to give us, from the run that supports the report:
(a) every input as used, with the document and section it came from;
(b) the breakpoint schedule, with total equity value and common share value at each breakpoint and the
event that causes it;
(c) the holders sharing in each tranche and their percentages;
(d) the value allocated to each class, agreed to total equity value;
(e) where equity value was solved from a financing, the instruments and price it was solved to, and the
remaining difference;
(f) the model version, the date and time of the run, and who prepared and who reviewed it; and
(g) confirmation that rerunning the stored inputs on the stored version gives the same result.
A spreadsheet or data file is fine for all of this. We do not need a formatted exhibit.
We keep our copy for seven years and expect you to be able to reproduce a run for as long.
Yours sincerely,
Carl Harris
Director, Valuation Services
```

## Engine\_build\_notes\_and\_questions\_v2.docx

[Open the file](inputs/Engine_build_notes_and_questions_v2.docx) · Word document, 39 KB

#### Equity engine: build notes and questions

From: Hiroshi Mendez, Whiteaker Code Works  
To: Coburg Ridge  
April 10, 2026. Version 2

##### What I plan to build

A Python package with a small desktop screen on top. It reads one JSON case file per engagement, computes breakpoints, prices the tranches, allocates, and writes results. It runs on the office machines with no server. Tyler Cooper will review my code and write the automated tests from whatever expected numbers you give us.

I know how to price a call option. I have not worked with cap tables before this, so where I say "default" below, that is my guess from reading Omar's workbook and the McKenzie export. Where you give me nothing I will build the default.

I drafted the McKenzie case file (mckenzie_case_draft.json) from Hector's notes to settle the layout. Change any field you like.

##### Questions

| **\#** | **Topic**                          | **My default, or what I need**                                                                                                                                                          |
|--------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1      | Case file                          | If a field is missing for a preferred class I plan to fill in 1x, non-participating, converts 1:1, and carry on.                                                                        |
| 2      | As-of date                         | The export has an Outstanding column on every sheet. I will read share counts from there.                                                                                               |
| 3      | Conversion ratio                   | I will take it from the Conv. ratio column on the Summary sheet, because it is already filled in for every class.                                                                       |
| 4      | Order of conversion                | Non-participating classes convert in order of original issue price, lowest first. I sort once and walk up the list.                                                                     |
| 5      | When to compute breakpoints        | They come from the cap table, so I will compute them once when a case is loaded and store them. Changing term or volatility then only reruns the pricing, which keeps the screen quick. |
| 6      | Preferred warrants                 | McKenzie has one, for 60,000 Series A shares at \$2.00. I would put it in the list with the options, as an option at a \$2.00 strike.                                                   |
| 7      | Equal breakpoints                  | If two events land on the same value I get a tranche of zero width. I will drop one of them, keeping the first.                                                                         |
| 8      | Interest rate                      | I read the curve file, interpolate, divide by 100 and pass the result to the pricing function as r. Is two decimals of a percent enough?                                                |
| 9      | Backsolve                          | Bisection on total equity until the Series C-1 value equals \$3.00. Stop when the equity bracket is under \$1,000?                                                                      |
| 10     | Rounding                           | Breakpoints to whole dollars and per share values to cents as I go, so that every number on screen ties to the next one.                                                                |
| 11     | Number type                        | Ordinary double precision floats unless you object.                                                                                                                                     |
| 12     | Discount for lack of marketability | Multiply every class by one minus the discount?                                                                                                                                         |
| 13     | Checks                             | I will show a warning if the classes do not sum to total equity. Anything else?                                                                                                         |
| 14     | Golden test                        | I plan to use the Row River workbook as my golden test: same inputs, same answer. What tolerance?                                                                                       |

##### Estimate

My agreement with you has a ceiling of 90 hours for the first build. Each line includes my own unit tests. Lines can be taken or left separately, and I cannot do part of one for part of the hours.

| **Line** | **Item**                                                                              | **Hours** | **Note**                                                                                             |
|----------|---------------------------------------------------------------------------------------|-----------|------------------------------------------------------------------------------------------------------|
| E1       | Case file layout, input screen, validation                                            | 12        |                                                                                                      |
| E2       | Cap table typed or pasted into a template (CSV)                                       | 4         | Someone here fills it in for each case                                                               |
| E3       | Direct import of the Carta-style export (xlsx)                                        | 18        | Layout varies by company                                                                             |
| E4       | Breakpoints: common, options, common warrants, non-participating preferred, seniority | 16        |                                                                                                      |
| E5       | Capped and uncapped participation                                                     | 5         |                                                                                                      |
| E6       | Cumulative dividends                                                                  | 6         | Not in any past case I was shown. Suggest phase 2                                                    |
| E7       | Warrants exercisable into preferred                                                   | 8         | One instrument, 60,000 shares. Suggest phase 2 and use my default in question 6, which costs nothing |
| E8       | Tranche pricing and allocation                                                        | 6         |                                                                                                      |
| E9       | Backsolve: one class to one price                                                     | 5         |                                                                                                      |
| E10      | Rate curve file and interpolation                                                     | 2         |                                                                                                      |
| E11      | Stored run record and rerun                                                           | 8         | Inputs, outputs, version, time, names                                                                |
| E12      | Results to Excel                                                                      | 8         |                                                                                                      |
| E13      | PDF exhibit in the report format                                                      | 14        |                                                                                                      |
| E14      | Anti-dilution calculator                                                              | 7         |                                                                                                      |
| E15      | Term and volatility grid                                                              | 5         |                                                                                                      |
| E16      | Scenario weighting (IPO, sale, dissolution) over the OPM                              | 18        |                                                                                                      |
| E17      | Discount for lack of marketability models                                             | 9         | Otherwise a typed percentage, no cost                                                                |
| E18      | Logins and permissions                                                                | 10        | Otherwise names typed on the run                                                                     |
| E19      | Loading your acceptance pack as automated tests                                       | 4         |                                                                                                      |
|          | All lines                                                                             | 165       |                                                                                                      |

Dates: I start Monday, April 20. With a 90 hour scope I hand over a first build on Friday, May 1 and fix what your acceptance pack turns up by Wednesday, May 6.

## MM-07\_OPM\_methodology\_rev3.docx

[Open the file](inputs/MM-07_OPM_methodology_rev3.docx) · Word document, 37 KB

#### MM-07 Option pricing method (OPM) allocations

Coburg Ridge Valuation Advisors, Eugene, Oregon  
Methodology memo, revision 3, January 14, 2025. Owner: O. Peterson. Approved: P. Butler

##### 1. Use

This memo sets how the firm allocates total equity value among the classes of a private company's capital structure when it uses the option pricing method. It applies to common stock valuations for Section 409A and ASC 718. It does not cover how total equity value is estimated from income or market approaches, or the scenario methods.

##### 2. Claims to include

2.1 Model every class and instrument outstanding at the valuation date. The valuation date governs, not the date the capitalization table was printed.

2.2 Include all outstanding options, vested and unvested, and all outstanding warrants. Group options by exercise price.

2.3 Leave out plan shares that are reserved but not granted, and awards whose exercise price has not been set at the valuation date.

2.4 Rights are taken from the company's charter and the instruments themselves. The capitalization table is evidence of share counts.

##### 3. Breakpoints and participation

3.1 A breakpoint is a level of total equity value at which the set of holders sharing in the next dollar changes. List them from lowest to highest.

3.2 Between two breakpoints, the increment is shared among the participating holders. Within liquidation preferences it is shared by the amounts owed at that level of seniority. Above them it is shared by as-converted shares.

3.3 Each class acts on its own economics. Model no agreement between classes unless a document provides for one.

##### 4. Pricing the tranches

4.1 Each breakpoint is the strike of a European call on total equity, priced with the Black-Scholes formula with no dividend yield. The value of a tranche is the call at its lower breakpoint less the call at its upper breakpoint. The last tranche is the call at the last breakpoint.

4.2 Time is measured in years from the valuation date to the expected liquidity event and carried as given in the engagement file.

4.3 Volatility is the equity volatility concluded in the engagement file.

4.4 The risk-free rate comes from the Treasury par yield curve for the valuation date, interpolated on a straight line between the two nearest maturities to match the term.

##### 5. Solving to a financing (backsolve)

5.1 Where the company sold securities to new investors at arm's length within 90 days of the valuation date, solve for the total equity value at which the model returns the price those investors paid. No adjustment is made for the days between closing and the valuation date unless something material happened.

5.2 Shares issued to existing holders on conversion of notes are claims to be modelled but are not evidence of price.

##### 6. Discount for lack of marketability

6.1 Apply the discount once, after the allocation, to common stock only. Preferred values are shown on a marketable basis.

##### 7. Rounding and presentation

7.1 The concluded value per common share is stated to the nearest cent. Supporting values per share are shown to four decimals and breakpoints to the nearest dollar.

7.2 The schedule in the report shows every breakpoint with the event that causes it.

##### 8. Review

8.1 No value leaves the office without a named preparer and a different named reviewer.

8.2 The workbook or run supporting each report is kept for seven years.

## McKenzie\_Fourth\_Restated\_Charter.pdf

[Open the file](inputs/McKenzie_Fourth_Restated_Charter.pdf) · PDF, 17 KB

```
--- page 1 of 6 ---
McKenzie Photonics, Inc. | Fourth Amended and Restated Certificate of Incorporation | Filed 03/16/2026
1
FOURTH AMENDED AND RESTATED CERTIFICATE OF INCORPORATION
OF
McKENZIE PHOTONICS, INC.
(Pursuant to Sections 242 and 245 of the General Corporation Law of the State of Delaware)
McKenzie Photonics, Inc., a corporation organized and existing under the General Corporation Law of the
State of Delaware (the "Corporation"), certifies as follows.
1. The name of the Corporation is McKenzie Photonics, Inc. Its original Certificate of Incorporation was
filed with the Secretary of State of the State of Delaware on May 14, 2019. Its Third Amended and Restated
Certificate of Incorporation was filed on June 8, 2023.
2. The Board of Directors adopted resolutions proposing to amend and restate the Certificate of
Incorporation, declaring the amendment and restatement advisable and in the best interests of the
Corporation and its stockholders. The holders of the requisite number of shares approved it by written
consent under Section 228 of the General Corporation Law.
3. The text of the Certificate of Incorporation is amended and restated in its entirety as follows.
ARTICLES FIRST, SECOND AND THIRD
FIRST. The name of the Corporation is McKenzie Photonics, Inc.
SECOND. The registered office of the Corporation in the State of Delaware is at the office of its registered
agent in the County of New Castle, as stated in the records of the Secretary of State.
THIRD. The purpose of the Corporation is to engage in any lawful act or activity for which corporations
may be organized under the General Corporation Law.
ARTICLE FOURTH: CAPITAL STOCK
The total number of shares that the Corporation may issue is (i) 20,000,000 shares of Common Stock,
$0.0001 par value per share ("Common Stock"), and (ii) 8,650,000 shares of Preferred Stock, $0.0001 par
value per share ("Preferred Stock"). Of the Preferred Stock, 1,500,000 shares are designated "Series Seed
Preferred Stock", 2,500,000 "Series A Preferred Stock", 1,800,000 "Series B Preferred Stock", 2,000,000
"Series C-1 Preferred Stock" and 850,000 "Series C-2 Preferred Stock". The Series C-1 Preferred Stock and
the Series C-2 Preferred Stock are together the "Series C Preferred Stock".
A. COMMON STOCK
1. General. The voting, dividend and liquidation rights of the holders of Common Stock are subject to and
qualified by the rights, powers and preferences of the holders of Preferred Stock.
2. Voting. Each share of Common Stock carries one vote at all meetings of stockholders. There is no
cumulative voting. The number of authorized shares of Common Stock may be increased or decreased by
the vote of holders of a majority of the voting power of the Corporation, irrespective of Section 242(b)(2) of
the General Corporation Law.
B. PREFERRED STOCK
1. Dividends.

--- page 2 of 6 ---
McKenzie Photonics, Inc. | Fourth Amended and Restated Certificate of Incorporation | Filed 03/16/2026
2
1.1 Original Issue Prices. "Original Issue Price" means, per share and subject to appropriate
adjustment for any stock dividend, stock split, combination or similar recapitalization of the series
concerned: $0.80 for the Series Seed Preferred Stock; $2.00 for the Series A Preferred Stock; $5.00 for
the Series B Preferred Stock; $3.00 for the Series C-1 Preferred Stock; and $2.40 for the Series C-2
Preferred Stock.
1.2 Series B Accruing Dividends. From and after the date of issuance of each share of Series B
Preferred Stock (June 9, 2023, the "Series B Original Issue Date"), dividends at the rate per annum of
eight percent (8%) of the Series B Original Issue Price accrue on that share (the "Accruing
Dividends"). Accruing Dividends accrue from day to day on the basis of the actual number of days
elapsed and a year of 365 days, whether or not declared, and are cumulative. They are simple and do
not compound. Accruing Dividends cease to accrue on the fifth anniversary of the Series B Original
Issue Date, and amounts accrued to that date remain payable as provided in this Part B. Except as set
forth in Section 2.2, the Corporation is under no obligation to pay Accruing Dividends unless and until
declared by the Board of Directors.
1.3 Other dividends. The Corporation may not declare, pay or set aside any dividend on any other
class or series (other than dividends on Common Stock payable in Common Stock) unless the holders
of Preferred Stock first receive, or simultaneously receive, a dividend on each outstanding share of
Preferred Stock in an amount equal to that which would be payable had the share been converted into
Common Stock. No series of Preferred Stock other than the Series B Preferred Stock carries a
cumulative dividend.
2. Liquidation, Dissolution or Winding Up; Certain Mergers, Consolidations and Asset Sales.
2.1 Series C Preferred Stock. In the event of any voluntary or involuntary liquidation, dissolution or
winding up of the Corporation or Deemed Liquidation Event, the holders of Series C Preferred Stock
then outstanding are entitled to be paid, before any payment to the holders of any other class or series,
an amount per share equal to one and one-quarter (1.25) times the applicable Original Issue Price, plus
any dividends declared but unpaid on that share. The Series C-1 Preferred Stock and the Series C-2
Preferred Stock rank equally. If the assets available are insufficient to pay the full amount, the holders
of Series C Preferred Stock share ratably in proportion to the amounts otherwise payable.
2.2 Series B Preferred Stock. After payment in full of the amounts required by Section 2.1, the
holders of Series B Preferred Stock are entitled to be paid, before any payment to the holders of Series
A Preferred Stock, Series Seed Preferred Stock or Common Stock, an amount per share equal to the
Series B Original Issue Price, plus any Accruing Dividends accrued but unpaid on that share, whether
or not declared, together with any other dividends declared but unpaid. If the assets available are
insufficient, the holders of Series B Preferred Stock share ratably.
2.3 Series A and Series Seed Preferred Stock. After payment in full of the amounts required by
Sections 2.1 and 2.2, the holders of Series A Preferred Stock and Series Seed Preferred Stock, on an
equal footing with each other, are entitled to be paid, before any payment to the holders of Common
Stock, an amount per share equal to the applicable Original Issue Price, plus any dividends declared but
unpaid on that share. If the assets available are insufficient, those holders share ratably in proportion to
the amounts otherwise payable.
2.4 Remaining assets. After payment in full of all amounts required by Sections 2.1, 2.2 and 2.3, the
remaining assets are distributed among the holders of Series A Preferred Stock and Common Stock,
pro rata on the basis of the number of shares held, treating for this purpose each share of Series A

--- page 3 of 6 ---
McKenzie Photonics, Inc. | Fourth Amended and Restated Certificate of Incorporation | Filed 03/16/2026
3
Preferred Stock as converted into Common Stock under Section 4 immediately before the event, until
the holders of Series A Preferred Stock have received an aggregate of $5.00 per share (subject to
appropriate adjustment for stock splits and the like), inclusive of amounts paid under Section 2.3. After
that point the holders of Series A Preferred Stock receive nothing further under this Section 2.4 and the
balance is distributed to the holders of Common Stock pro rata.
2.5 Greater amount on conversion. If the holders of any series of Preferred Stock would receive a
greater amount per share had all shares of that series been converted into Common Stock under Section
4 immediately before the event than the amount payable to them under Sections 2.1 through 2.4, then
each share of that series is deemed converted and its holder receives the amount payable on the
resulting Common Stock in place of, and not in addition to, the amounts in Sections 2.1 through 2.4.
Each series is tested separately.
2.6 Deemed Liquidation Events. Each of the following is a "Deemed Liquidation Event" unless the
holders of a majority of the outstanding shares of Preferred Stock, voting together on an as-converted
basis, elect otherwise by written notice at least five days before its effective date:
(a) a merger or consolidation in which the Corporation is a constituent party, or a subsidiary of the
Corporation is a constituent party and the Corporation issues shares of its capital stock, except one
in which the capital stock of the Corporation outstanding immediately before continues to
represent a majority by voting power of the surviving or parent corporation; or
(b) the sale, lease, transfer, exclusive license or other disposition, in a single transaction or series
of related transactions, of all or substantially all the assets of the Corporation and its subsidiaries
taken as a whole, or of one or more subsidiaries holding substantially all those assets, except to a
wholly owned subsidiary.
2.7 Effecting a Deemed Liquidation Event. The Corporation may not effect a merger under Section
2.6(a) unless the agreement provides that the consideration payable to stockholders is allocated under
Sections 2.1 through 2.5. In a transaction under Section 2.6(b), if the Corporation does not dissolve
within ninety days, it must use the consideration received, net of retained liabilities, to redeem the
Preferred Stock at the amounts set by those Sections, if the holders of a majority of the Preferred Stock
so request.
2.8 Non-cash and contingent amounts. The amount deemed paid on a merger or sale is the cash or the
value of the property distributed, as determined in good faith by the Board of Directors. Where part of
the consideration is payable only on satisfaction of contingencies, the part that is not contingent is
allocated as if it were the only consideration, and any additional consideration is allocated taking the
earlier payment into account.
3. Voting.
3.1 General. Each holder of Preferred Stock casts the number of votes equal to the number of whole
shares of Common Stock into which its shares are convertible on the record date. Except as provided
by law or this Certificate, holders of Preferred Stock vote together with the holders of Common Stock
as a single class.
3.2 Directors. The holders of Series C Preferred Stock, as a separate class, elect one director. The
holders of Series B Preferred Stock, as a separate class, elect one director. The holders of Series A
Preferred Stock and Series Seed Preferred Stock, together as a single class, elect one director. The
holders of Common Stock elect two directors.

--- page 4 of 6 ---
McKenzie Photonics, Inc. | Fourth Amended and Restated Certificate of Incorporation | Filed 03/16/2026
4
3.3 Protective provisions. For so long as at least 1,000,000 shares of Preferred Stock remain
outstanding, the Corporation may not, without the written consent of holders of a majority of the
Preferred Stock: (a) liquidate, dissolve or effect a Deemed Liquidation Event; (b) amend this
Certificate in a manner adverse to the Preferred Stock; (c) create any class or series ranking senior to or
on parity with the Series C Preferred Stock; (d) redeem or repurchase shares other than at cost from
departing service providers; or (e) incur indebtedness for borrowed money above $2,500,000.
4. Conversion.
4.1 Right to convert. Each share of Preferred Stock is convertible at the option of its holder, at any
time and without payment of additional consideration, into the number of fully paid shares of Common
Stock determined by dividing the applicable Original Issue Price by the applicable Conversion Price in
effect at the time of conversion. The "Conversion Price" immediately after the filing of this Certificate
and before any issuance of Series C Preferred Stock is: $0.80 for the Series Seed; $2.00 for the Series
A; $5.00 for the Series B; $3.00 for the Series C-1; and $2.40 for the Series C-2. Each Conversion
Price is subject to adjustment as provided below.
4.2 Accruing Dividends on conversion. Upon conversion or deemed conversion of a share of Series B
Preferred Stock, Accruing Dividends that have not been declared are extinguished. They are not paid
and do not increase the number of shares of Common Stock issuable.
4.3 Mechanics. No fractional shares are issued upon conversion. In lieu of a fraction to which the
holder would otherwise be entitled, the Corporation pays cash equal to that fraction multiplied by the
fair market value of a share of Common Stock as determined in good faith by the Board of Directors.
The Corporation must at all times keep available sufficient authorized but unissued Common Stock to
effect conversion of all outstanding Preferred Stock.
4.4 Adjustments to Conversion Price for diluting issues.
4.4.1 Definitions. "Option" means any right, option or warrant to subscribe for, purchase or
otherwise acquire Common Stock or Convertible Securities. "Convertible Securities" means any
evidences of indebtedness, shares or other securities directly or indirectly convertible into or
exchangeable for Common Stock, excluding Options. "Additional Shares of Common Stock"
means all shares of Common Stock issued, or deemed issued under Section 4.4.3, by the
Corporation after the filing of this Certificate, other than Exempted Securities. "Exempted
Securities" means: (a) shares issued as a dividend or on a split covered by Section 4.5; (b)
Common Stock or Options issued to employees, directors or consultants under a plan approved by
the Board of Directors; (c) shares actually issued on exercise of Options or conversion of
Convertible Securities under their terms; and (d) warrants to purchase Common Stock issued to
purchasers of Series C-1 Preferred Stock under the Series C Preferred Stock Purchase Agreement,
and the shares issuable on their exercise. Shares of Series C-2 Preferred Stock issued on
cancellation of the Corporation's 2025 convertible promissory notes (the "Bridge Notes") are not
Exempted Securities, and the consideration received for them is the aggregate principal and
accrued interest cancelled.
4.4.2 Waiver. No adjustment in the Conversion Price of a series is made as a result of an issuance
if the Corporation receives written notice from the holders of a majority of the then outstanding
shares of that series agreeing that no adjustment is to be made.
4.4.3 Deemed issue. If the Corporation issues Options or Convertible Securities (other than
Exempted Securities), the maximum number of shares of Common Stock issuable on their

--- page 5 of 6 ---
McKenzie Photonics, Inc. | Fourth Amended and Restated Certificate of Incorporation | Filed 03/16/2026
5
exercise or conversion is deemed issued at the time of that issue, for the aggregate consideration
received and receivable for them. Series C Preferred Stock is a Convertible Security for this
purpose.
4.4.4 Adjustment formula. If the Corporation issues Additional Shares of Common Stock for a
consideration per share less than the Conversion Price of a series in effect immediately before the
issue, that Conversion Price is reduced, concurrently with the issue, to a price (calculated to the
nearest one-hundredth of a cent) determined by the formula: CP2 = CP1 x (A + B) / (A + C). In
this formula "CP2" is the Conversion Price in effect immediately after the issue and "CP1" the
Conversion Price in effect immediately before it. "A" is the number of shares of Common Stock
outstanding immediately before the issue, treating as outstanding all shares of Common Stock
issuable on exercise of Options outstanding immediately before the issue, vested or unvested, and
on conversion of Convertible Securities outstanding, or issuable on exercise of Options
outstanding, immediately before the issue, but excluding the Bridge Notes and shares reserved
under any plan and not subject to an outstanding Option. "B" is the number of shares of Common
Stock that would have been issued had the Additional Shares been issued at a price per share
equal to CP1, determined by dividing the aggregate consideration received by the Corporation in
respect of the issue by CP1. "C" is the number of Additional Shares of Common Stock issued in
the transaction.
4.4.5 Single closing. All Additional Shares of Common Stock issued at a single closing are
treated as one issue for one aggregate consideration.
4.5 Splits, dividends and reorganizations. If the Corporation subdivides or combines the outstanding
Common Stock, or pays a dividend in Common Stock, each Conversion Price is proportionately
adjusted. If the Common Stock is changed into other securities or property by reclassification, merger
or otherwise (other than in a Deemed Liquidation Event), each share of Preferred Stock is thereafter
convertible into what a holder of the Common Stock issuable on its conversion would have received.
4.6 Certificate as to adjustments. On each adjustment of a Conversion Price under this Section 4, the
Corporation must, as promptly as reasonably practicable and in any event within fifteen business days,
compute the adjustment and furnish each holder of the affected series a certificate setting it out with the
facts on which it is based. The adjustment takes effect whether or not the certificate has been furnished.
4.7 Notice of record date. The Corporation must send the holders of Preferred Stock at least ten days'
prior notice of any record date for a dividend, any capital reorganization or any Deemed Liquidation
Event.
5. Mandatory conversion. All outstanding shares of Preferred Stock convert automatically at the then
effective conversion rate on the earlier of (a) the closing of a firm-commitment underwritten public offering
of Common Stock at a price of at least $9.00 per share (subject to adjustment for splits and the like) resulting
in at least $40,000,000 of gross proceeds to the Corporation, and (b) the date specified by vote or written
consent of the holders of a majority of the Preferred Stock, voting together on an as-converted basis,
provided that no series converts under clause (b) without the consent of holders of a majority of that series.
6. Redemption. Except as provided in Section 2.7, the Preferred Stock is not redeemable. Shares redeemed
or converted are retired and may not be reissued.
7. Waiver. Any right of a series of Preferred Stock may be waived on behalf of all its holders by the
affirmative written consent of the holders of a majority of the shares of that series then outstanding.

--- page 6 of 6 ---
McKenzie Photonics, Inc. | Fourth Amended and Restated Certificate of Incorporation | Filed 03/16/2026
6
8. Notices. Notices to holders of Preferred Stock are mailed, postage prepaid, to the address last shown on
the records of the Corporation or given by electronic communication under the General Corporation Law,
and are deemed sent on mailing or transmission.
ARTICLES FIFTH THROUGH NINTH
FIFTH. Subject to any additional vote required by this Certificate, the Board of Directors may make, repeal,
alter, amend and rescind any or all of the Bylaws of the Corporation.
SIXTH. Elections of directors need not be by written ballot unless the Bylaws so provide. The books of the
Corporation may be kept outside the State of Delaware.
SEVENTH. To the fullest extent permitted by law, a director or officer of the Corporation is not personally
liable to the Corporation or its stockholders for monetary damages for breach of fiduciary duty.
EIGHTH. The Corporation may provide indemnification of, and advancement of expenses to, its directors,
officers and agents in excess of that otherwise permitted by Section 145 of the General Corporation Law.
NINTH. The Corporation renounces, to the fullest extent permitted by law, any interest or expectancy in
business opportunities presented to a non-employee director or a holder of Preferred Stock other than in that

… (the rest is in the original file)
```

## McKenzie\_cap\_table\_export\_2026-04-10.xlsx

[Open the file](inputs/McKenzie_cap_table_export_2026-04-10.xlsx) · Excel workbook, 19 KB

**Sheet: Summary**

| McKenzie Photonics, Inc. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Capitalization summary |   |   |   |   |   |   |   |   |   |
| Position as of 04/10/2026. Generated 04/10/2026 09:14 PT by g.santiago |   |   |   |   |   |   |   |   |   |
| Holder names replaced by holder IDs at the Company's request. |   |   |   |   |   |   |   |   |   |
| Class | Cert. prefix | Authorized | Outstanding | Original issue price | Conv. ratio | As-converted | Liq. multiple | Participating | Dividend |
| Common Stock | CS | 20000000 | 6200000 |   | 1 | 6200000 |   |   |   |
| Series Seed Preferred | SEED | 1500000 | 1500000 | 0.8 | 1 | 1500000 | 1 | No | Non-cumulative |
| Series A Preferred | PA | 2500000 | 2400000 | 2 | 1 | 2400000 | 1 | Yes, capped | Non-cumulative |
| Series B Preferred | PB | 1800000 | 1800000 | 5 | 1 | 1800000 | 1 | No | 8% cumulative |
| Series C-1 Preferred | PC1 | 2000000 | 2000000 | 3 | 1 | 2000000 | 1.25 | No | Non-cumulative |
| Series C-2 Preferred | PC2 | 850000 | 850000 | 2.4 | 1 | 850000 | 1.25 | No | Non-cumulative |
| Options outstanding (2019 Equity Incentive Plan) |   |   | 1554500 |   |   | 1554500 |   |   |   |
| Options approved, exercise price pending |   |   | 310000 |   |   | 310000 |   |   |   |
| Warrants to purchase Common |   |   | 400000 |   |   | 400000 |   |   |   |
| Warrants to purchase Series A Preferred |   |   | 60000 |   |   | 60000 |   |   |   |
| Shares available for grant under the Plan |   |   | 327500 |   |   | 327500 |   |   |   |
| Fully diluted |   |   |   |   |   | 17402000 |   |   |   |
| Conversion ratios are maintained by the Company. Last edited 06/14/2023. |   |   |   |   |   |   |   |   |   |

**Sheet: Stock ledger**

| Certificate | Class | Holder | Issue date | Shares | Price paid per share | Consideration | Notes |
|---|---|---|---|---|---|---|---|
| CS-001 | Common | HLD-001 | 2019-05-20 | 2400000 | 0.0001 | 240 | Founder stock |
| CS-002 | Common | HLD-002 | 2019-05-20 | 2000000 | 0.0001 | 200 | Founder stock |
| CS-003 | Common | HLD-003 | 2019-05-20 | 650000 | 0.0001 | 65 | Founder stock |
| CS-004 | Common | HLD-004 | 2019-05-20 | 350000 | 0.0001 | 35 | Founder stock |
| CS-005 | Common | HLD-005 | 2019-05-20 | 200000 | 0.0001 | 20 | Founder stock |
| CS-006 | Common | EMP-027 | 2021-08-27 | 20000 | 0.15 | 3000 | Exercise of ES-005 |
| CS-007 | Common | EMP-044 | 2021-12-08 | 45000 | 0.15 | 6750 | Exercise of ES-003 |
| CS-008 | Common | EMP-062 | 2022-06-20 | 35000 | 0.45 | 15750 | Exercise of ES-013 |
| CS-009 | Common | EMP-063 | 2022-08-29 | 55000 | 0.15 | 8250 | Exercise of ES-007 |
| CS-010 | Common | EMP-006 | 2022-10-21 | 75000 | 0.15 | 11250 | Exercise of ES-002 |
| CS-011 | Common | EMP-032 | 2022-11-25 | 75000 | 0.15 | 11250 | Exercise of ES-004 |
| CS-012 | Common | EMP-028 | 2023-04-07 | 60000 | 0.15 | 9000 | Exercise of ES-006 |
| CS-013 | Common | EMP-036 | 2023-05-30 | 50000 | 0.45 | 22500 | Exercise of ES-014 |
| CS-014 | Common | EMP-046 | 2024-05-07 | 75000 | 0.45 | 33750 | Exercise of ES-015 |
| CS-015 | Common | EMP-037 | 2025-03-03 | 55000 | 1.1 | 60500 | Exercise of ES-025 |
| CS-016 | Common | EMP-049 | 2026-03-20 | 40000 | 0.45 | 18000 | Exercise of ES-019 |
| CS-017 | Common | EMP-029 | 2026-04-06 | 15000 | 0.15 | 2250 | Exercise of ES-009 |
| SEED-01 | Series Seed | INV-01 | 2019-10-03 | 625000 | 0.8 | 500000 |   |
| SEED-02 | Series Seed | INV-02 | 2019-10-03 | 500000 | 0.8 | 400000 |   |
| SEED-03 | Series Seed | INV-03 | 2019-10-03 | 250000 | 0.8 | 200000 |   |
| SEED-04 | Series Seed | INV-04 | 2019-10-03 | 125000 | 0.8 | 100000 |   |
| PA-01 | Series A | INV-05 | 2021-02-11 | 1500000 | 2 | 3000000 |   |
| PA-02 | Series A | INV-01 | 2021-02-11 | 500000 | 2 | 1000000 |   |
| PA-03 | Series A | INV-06 | 2021-02-11 | 250000 | 2 | 500000 |   |
| PA-04 | Series A | INV-02 | 2021-02-11 | 150000 | 2 | 300000 |   |
| PB-01 | Series B | INV-07 | 2023-06-09 | 1200000 | 5 | 6000000 |   |
| PB-02 | Series B | INV-05 | 2023-06-09 | 400000 | 5 | 2000000 |   |
| PB-03 | Series B | INV-08 | 2023-06-09 | 200000 | 5 | 1000000 |   |
| PC1-01 | Series C-1 | INV-09 | 2026-03-17 | 1333334 | 3 | 4000002 | Cash |
| PC1-02 | Series C-1 | INV-10 | 2026-03-17 | 666666 | 3 | 1999998 | Cash |
| PC2-01 | Series C-2 | INV-05 | 2026-03-17 | 500000 | 2.4 | 1200000 | Cancellation of 2025 Bridge Notes, principal and interest |
| PC2-02 | Series C-2 | INV-01 | 2026-03-17 | 225000 | 2.4 | 540000 | Cancellation of 2025 Bridge Notes, principal and interest |
| PC2-03 | Series C-2 | INV-06 | 2026-03-17 | 125000 | 2.4 | 300000 | Cancellation of 2025 Bridge Notes, principal and interest |

**Sheet: Option ledger**

| Grant | Holder | Type | Grant date | Quantity granted | Exercise price | Exercised to date | Last exercise date | Returned to plan | Return date | Outstanding | Vested | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ES-001 | EMP-030 | ISO | 2019-11-04 | 41500 | 0.15 | 0 |   | 0 |   | 41500 | 41500 | Outstanding |
| ES-002 | EMP-006 | ISO | 2019-11-04 | 106000 | 0.15 | 75000 | 2022-10-21 | 0 |   | 31000 | 31000 | Outstanding |
| ES-003 | EMP-044 | ISO | 2020-03-31 | 65500 | 0.15 | 45000 | 2021-12-08 | 0 |   | 20500 | 20500 | Outstanding |
| ES-004 | EMP-032 | ISO | 2020-03-31 | 126500 | 0.15 | 75000 | 2022-11-25 | 0 |   | 51500 | 51500 | Outstanding |
| ES-005 | EMP-027 | NSO | 2020-05-07 | 123000 | 0.15 | 20000 | 2021-08-27 | 0 |   | 103000 | 103000 | Outstanding |
| ES-006 | EMP-028 | NSO | 2020-05-07 | 111500 | 0.15 | 60000 | 2023-04-07 | 0 |   | 51500 | 51500 | Outstanding |
| ES-007 | EMP-063 | ISO | 2020-08-18 | 75500 | 0.15 | 55000 | 2022-08-29 | 0 |   | 20500 | 20500 | Outstanding |
| ES-008 | EMP-054 | ISO | 2020-08-18 | 31000 | 0.15 | 0 |   | 0 |   | 31000 | 31000 | Outstanding |
| ES-009 | EMP-029 | ISO | 2020-08-18 | 20500 | 0.15 | 15000 | 2026-04-06 | 0 |   | 5500 | 5500 | Outstanding |
| ES-010 | EMP-056 | ISO | 2020-10-05 | 20500 | 0.15 | 0 |   | 0 |   | 20500 | 20500 | Outstanding |
| ES-011 | EMP-003 | NSO | 2020-10-05 | 32500 | 0.15 | 0 |   | 12000 | 2021-10-29 | 20500 | 20500 | Outstanding |
| ES-012 | EMP-050 | NSO | 2021-03-24 | 54000 | 0.45 | 0 |   | 0 |   | 54000 | 54000 | Outstanding |
| ES-013 | EMP-062 | NSO | 2021-03-24 | 62000 | 0.45 | 35000 | 2022-06-20 | 0 |   | 27000 | 27000 | Outstanding |
| ES-014 | EMP-036 | ISO | 2021-03-24 | 71500 | 0.45 | 50000 | 2023-05-30 | 0 |   | 21500 | 21500 | Outstanding |
| ES-015 | EMP-046 | NSO | 2021-06-14 | 129500 | 0.45 | 75000 | 2024-05-07 | 0 |   | 54500 | 54500 | Outstanding |
| ES-016 | EMP-060 | ISO | 2021-06-14 | 32500 | 0.45 | 0 |   | 0 |   | 32500 | 32500 | Outstanding |
| ES-017 | EMP-053 | ISO | 2021-07-27 | 54500 | 0.45 | 0 |   | 0 |   | 54500 | 54500 | Outstanding |
| ES-018 | EMP-052 | ISO | 2021-07-27 | 11000 | 0.45 | 0 |   | 0 |   | 11000 | 11000 | Outstanding |
| ES-019 | EMP-049 | NSO | 2021-09-27 | 72500 | 0.45 | 40000 | 2026-03-20 | 0 |   | 32500 | 32500 | Outstanding |
| ES-020 | EMP-010 | ISO | 2021-12-08 | 16500 | 0.45 | 0 |   | 0 |   | 16500 | 16500 | Outstanding |
| ES-021 | EMP-016 | NSO | 2021-12-08 | 58500 | 0.45 | 0 |   | 4000 | 2022-10-04 | 54500 | 54500 | Outstanding |
| ES-022 | EMP-007 | ISO | 2021-12-08 | 16500 | 0.45 | 0 |   | 0 |   | 16500 | 16500 | Outstanding |
| ES-023 | EMP-026 | ISO | 2021-12-08 | 18500 | 0.45 | 0 |   | 7500 | 2022-08-29 | 11000 | 11000 | Outstanding |
| ES-024 | EMP-041 | ISO | 2022-03-11 | 10500 | 1.1 | 0 |   | 0 |   | 10500 | 10500 | Outstanding |
| ES-025 | EMP-037 | ISO | 2022-03-11 | 65000 | 1.1 | 55000 | 2025-03-03 | 0 |   | 10000 | 10000 | Outstanding |
| ES-026 | EMP-047 | ISO | 2022-03-11 | 49000 | 1.1 | 0 |   | 0 |   | 49000 | 49000 | Outstanding |
| ES-027 | EMP-021 | NSO | 2022-03-11 | 24500 | 1.1 | 0 |   | 0 |   | 24500 | 24500 | Outstanding |
| ES-028 | EMP-048 | ISO | 2022-03-18 | 24500 | 1.1 | 0 |   | 0 |   | 24500 | 24500 | Outstanding |
| ES-029 | EMP-040 | ISO | 2022-03-18 | 49000 | 1.1 | 0 |   | 0 |   | 49000 | 49000 | Outstanding |
| ES-030 | EMP-023 | ISO | 2022-04-13 | 24500 | 1.1 | 0 |   | 0 |   | 24500 | 24500 | Outstanding |
| ES-031 | EMP-005 | ISO | 2022-04-13 | 14500 | 1.1 | 0 |   | 0 |   | 14500 | 14500 | Outstanding |
| ES-032 | EMP-073 | ISO | 2022-07-07 | 19500 | 1.1 | 0 |   | 0 |   | 19500 | 18281 | Outstanding |
| ES-033 | EMP-018 | ISO | 2022-07-07 | 49000 | 1.1 | 0 |   | 0 |   | 49000 | 45937 | Outstanding |
| ES-034 | EMP-045 | ISO | 2022-08-29 | 18500 | 1.1 | 0 |   | 4000 | 2023-04-10 | 14500 | 14500 | Outstanding |
| ES-035 | EMP-074 | ISO | 2022-08-29 | 19500 | 1.1 | 0 |   | 0 |   | 19500 | 17875 | Outstanding |
| ES-036 | EMP-068 | NSO | 2022-08-29 | 23500 | 1.1 | 0 |   | 4000 | 2023-08-24 | 19500 | 19500 | Outstanding |
| ES-037 | EMP-015 | ISO | 2023-09-26 | 19000 | 1.62 | 0 |   | 0 |   | 19000 | 12270 | Outstanding |
| ES-038 | EMP-011 | ISO | 2023-09-26 | 37500 | 1.62 | 0 |   | 0 |   | 37500 | 24218 | Outstanding |
| ES-039 | EMP-064 | ISO | 2023-09-26 | 7500 | 1.62 | 0 |   | 0 |   | 7500 | 4843 | Outstanding |
| ES-040 | EMP-059 | ISO | 2023-10-30 | 15000 | 1.62 | 0 |   | 0 |   | 15000 | 9375 | Outstanding |
| ES-041 | EMP-009 | ISO | 2023-10-30 | 7500 | 1.62 | 0 |   | 0 |   | 7500 | 4687 | Outstanding |
| ES-042 | EMP-025 | ISO | 2023-11-03 | 37500 | 1.62 | 0 |   | 0 |   | 37500 | 22656 | Outstanding |
| ES-043 | EMP-024 | ISO | 2023-11-03 | 11500 | 1.62 | 0 |   | 0 |   | 11500 | 6947 | Outstanding |
| ES-044 | EMP-071 | ISO | 2023-11-03 | 7500 | 1.62 | 0 |   | 0 |   | 7500 | 4531 | Outstanding |
| ES-045 | EMP-019 | NSO | 2023-11-03 | 37500 | 1.62 | 0 |   | 0 |   | 37500 | 22656 | Outstanding |
| ES-046 | EMP-072 | ISO | 2023-11-03 | 35000 | 1.62 | 0 |   | 35000 | 2026-03-25 | 0 | 0 | Forfeited |
| ES-047 | EMP-035 | NSO | 2023-12-11 | 11500 | 1.62 | 0 |   | 0 |   | 11500 | 6708 | Outstanding |
| ES-048 | EMP-033 | ISO | 2024-01-30 | 7500 | 1.62 | 0 |   | 0 |   | 7500 | 4218 | Outstanding |
| ES-049 | EMP-022 | ISO | 2024-01-30 | 19000 | 1.62 | 0 |   | 4000 | 2024-07-15 | 15000 | 10687 | Outstanding |
| ES-050 | EMP-039 | ISO | 2024-01-30 | 37500 | 1.62 | 0 |   | 0 |   | 37500 | 21093 | Outstanding |
| ES-051 | EMP-043 | ISO | 2024-01-30 | 26500 | 1.62 | 0 |   | 7500 | 2024-09-23 | 19000 | 14906 | Outstanding |
| ES-052 | EMP-013 | ISO | 2024-10-04 | 7000 | 2.3 | 0 |   | 0 |   | 7000 | 2625 | Outstanding |
| ES-053 | EMP-065 | ISO | 2024-10-04 | 35500 | 2.3 | 0 |   | 0 |   | 35500 | 13312 | Outstanding |
| ES-054 | EMP-057 | NSO | 2024-11-25 | 14000 | 2.3 | 0 |   | 0 |   | 14000 | 4958 | Outstanding |
| ES-055 | EMP-012 | ISO | 2024-11-25 | 22000 | 2.3 | 0 |   | 22000 | 2026-04-03 | 0 | 0 | Forfeited |
| ES-056 | EMP-014 | ISO | 2025-05-19 | 21000 | 2.3 | 0 |   | 0 |   | 21000 | 0 | Outstanding |
| ES-057 | EMP-066 | ISO | 2025-05-19 | 10500 | 2.3 | 0 |   | 0 |   | 10500 | 0 | Outstanding |
| ES-058 | EMP-067 | ISO | 2025-05-19 | 7000 | 2.3 | 0 |   | 0 |   | 7000 | 0 | Outstanding |
| ES-059 | EMP-031 | ISO | 2025-05-23 | 7000 | 2.3 | 0 |   | 0 |   | 7000 | 0 | Outstanding |

… (7 more rows in the original file)

**Sheet: Warrants**

| Warrant | Holder | Issue date | Exercisable for | Shares | Exercise price | Expires | Issued with | Status |
|---|---|---|---|---|---|---|---|---|
| PW-01 | LDR-01 | 2022-04-28 | Series A Preferred | 60000 | 2 | 2032-04-28 | Loan and Security Agreement dated 04/28/2022 | Outstanding |
| CW-01 | INV-09 | 2026-03-17 | Common | 266667 | 0.01 | 2036-03-17 | Series C-1 purchase, certificate PC1-01 | Outstanding |
| CW-02 | INV-10 | 2026-03-17 | Common | 133333 | 0.01 | 2036-03-17 | Series C-1 purchase, certificate PC1-02 | Outstanding |

**Sheet: Transactions 2026**

| Date | Transaction | Security | Holder | Quantity | Price | Plan / class |
|---|---|---|---|---|---|---|
| 2026-01-16 | Forfeiture (termination) | ES-063 | EMP-004 | 15000 |   | 2019 Plan |
| 2026-01-28 | Forfeiture (termination) | ES-060 | EMP-034 | 4000 |   | 2019 Plan |
| 2026-03-17 | Issuance | PC1-01 | INV-09 | 1333334 | 3 | Series C-1 |
| 2026-03-17 | Issuance | PC1-02 | INV-10 | 666666 | 3 | Series C-1 |
| 2026-03-17 | Issuance | PC2-01 | INV-05 | 500000 | 2.4 | Series C-2 |
| 2026-03-17 | Issuance | PC2-02 | INV-01 | 225000 | 2.4 | Series C-2 |
| 2026-03-17 | Issuance | PC2-03 | INV-06 | 125000 | 2.4 | Series C-2 |
| 2026-03-17 | Warrant issuance | CW-01 | INV-09 | 266667 | 0.01 | Common |
| 2026-03-17 | Warrant issuance | CW-02 | INV-10 | 133333 | 0.01 | Common |
| 2026-03-20 | Option exercise | ES-019 | EMP-049 | 40000 | 0.45 | Common |
| 2026-03-25 | Forfeiture (termination) | ES-046 | EMP-072 | 35000 |   | 2019 Plan |
| 2026-04-03 | Forfeiture (termination) | ES-055 | EMP-012 | 22000 |   | 2019 Plan |
| 2026-04-06 | Option exercise | ES-009 | EMP-029 | 15000 | 0.15 | Common |
| 2026-04-09 | Grant approved, price pending | ES-064 | EMP-061 | 180000 |   | 2019 Plan |
| 2026-04-09 | Grant approved, price pending | ES-065 | EMP-069 | 90000 |   | 2019 Plan |
| 2026-04-09 | Grant approved, price pending | ES-066 | EMP-017 | 40000 |   | 2019 Plan |

## OPM\_workbook\_v4.2\_Row\_River.xlsx

[Open the file](inputs/OPM_workbook_v4.2_Row_River.xlsx) · Excel workbook, 16 KB

**Sheet: Inputs**

| Coburg Ridge Valuation Advisors |   |
|---|---|
| Option pricing method allocation workbook v4.2 |   |
| Company | Row River Instruments, Inc. |
| Engagement | CR-2025-031 |
| Valuation date | 2025-09-30 |
| Total equity value (from income approach, report section 6) | 8200000 |
| Expected term, years | 3 |
| Equity volatility | 0.55 |
| Treasury par yield, 3-year | 0.0362 |
| Discount for lack of marketability | 0.25 |
| Preparer | O. Peterson |
| Reviewer | P. Butler |
| Report issued | 2025-11-14 |
| Blue = typed input. Black = formula. |   |

**Sheet: Capital**

| Class | Shares | Original issue price / strike | Liq. preference per share | Conv. ratio | Seniority (1 = first) | Total preference | Shares from (common \$) | Terms per charter |
|---|---|---|---|---|---|---|---|---|
| Common | 4800000 |   |   | 1 |   |   | 0 | Includes 310,000 unvested restricted shares |
| Series Seed Preferred | 1400000 | 0.6 | 0.6 | 1 | 2 | 840000 |   | 1x, non-participating. Converts 1:1 at holder's option. Junior to Series A |
| Series A Preferred | 2200000 | 1.5 | 1.5 | 1 | 1 | 3300000 | 1.5 | 1x, non-participating. Converts 1:1 at holder's option. Senior to Series Seed |
| Options @ \$0.12 | 650000 | 0.12 |   | 1 |   |   | 0.12 | 2018 Plan, vested and unvested |
| Options @ \$0.38 | 480000 | 0.38 |   | 1 |   |   | 0.38 | 2018 Plan, vested and unvested |
| Ungranted plan shares (412,000) are not modelled. |   |   |   |   |   |   |   |   |

**Sheet: Breakpoints**

| Breakpoints and participation |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tranche | Event at start of tranche | Common \$ at start | Breakpoint (total equity) | Common | Series Seed | Series A | Options 0.12 | Options 0.38 | Total shares / \$ |
| 1 | Series A preference |   | 0 | 0 | 0 | 3300000 | 0 | 0 | 3300000 |
| 2 | Series Seed preference |   | 3300000 | 0 | 840000 | 0 | 0 | 0 | 840000 |
| 3 | Common shares | 0 | 4140000 | 4800000 | 1400000 | 0 | 0 | 0 | 6200000 |
| 4 | Options at \$0.12 exercise | 0.12 | 4884000 | 4800000 | 1400000 | 0 | 650000 | 0 | 6850000 |
| 5 | Options at \$0.38 exercise | 0.38 | 6665000 | 4800000 | 1400000 | 0 | 650000 | 480000 | 7330000 |
| 6 | Series Seed converts | 0.6 | 8277600 | 4800000 | 1400000 | 0 | 650000 | 480000 | 7330000 |
| 7 | Series A converts | 1.5 | 14874600 | 4800000 | 1400000 | 2200000 | 650000 | 480000 | 9530000 |
| Tranches 1 and 2 are shared by preference dollars. Tranches 3 onward are shared by as-converted shares. |   |   |   |   |   |   |   |   |   |

**Sheet: Allocation**

| Tranche | Breakpoint | d1 | d2 | Call value | Tranche value | Common | Series Seed | Series A | Options 0.12 | Options 0.38 | Check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 |   |   | 8200000 | 2,642,574.36 | 0 | 0 | 2,642,574.36 | 0 | 0 | 0 |
| 2 | 3300000 | 1.5458 | 0.5932 | 5,557,425.64 | 512642 | 0 | 512642 | 0 | 0 | 0 | 0 |
| 3 | 4140000 | 1.3077 | 0.3551 | 5,044,783.23 | 403627 | 312485 | 91141.5 | 0 | 0 | 0 | 0 |
| 4 | 4884000 | 1.1343 | 0.1816 | 4,641,156.52 | 805193 | 564223 | 164565 | 0 | 76405.2 | 0 | 0 |
| 5 | 6665000 | 0.8079 | -0.1447 | 3,835,963.30 | 573819 | 375761 | 109597 | 0 | 50884.4 | 37576.1 | 0 |
| 6 | 8277600 | 0.5804 | -0.3722 | 3,262,144.21 | 1,433,882.22 | 938968 | 273866 | 0 | 127152 | 93896.8 | 0 |
| 7 | 14874600 | -0.0348 | -0.9874 | 1,828,261.99 | 1,828,261.99 | 920845 | 268580 | 422054 | 124698 | 92084.5 | 0 |
| Total |   |   |   |   | 8200000 | 3,112,283.04 | 1,420,391.63 | 3,064,628.54 | 379139 | 223557 | 0 |
| Shares |   |   |   |   |   | 4800000 | 1400000 | 2200000 | 650000 | 480000 |   |
| Per share |   |   |   |   |   | 0.6484 | 1.0146 | 1.393 | 0.5833 | 0.4657 |   |
| Equity less allocated |   |   |   |   | 0 |   |   |   |   |   |   |

**Sheet: Conclusion**

| Conclusion as issued |   |
|---|---|
| Common, marketable basis | 0.6484 |
| Less discount for lack of marketability | 0.25 |
| Common, non-marketable basis | 0.4863 |
| Concluded fair market value per common share | 0.49 |
| Allocated value agrees to total equity (Allocation row 12). Agreed to report table 9, 11/12/2025, PB. |   |

**Sheet: Version log**

| Version | Date | By | Change |
|---|---|---|---|
| 3.0 | 2022-05-09 | OP | Seven-tranche layout |
| 4.0 | 2024-02-21 | OP | Participation test moved to Capital column H so tranches fill themselves |
| 4.1 | 2024-10-30 | OP | Added check column on Allocation |
| 4.2 | 2025-10-07 | OP | Row River set up; options split by strike |

## Series\_C\_closing\_memo\_2026-03-19.pdf

[Open the file](inputs/Series_C_closing_memo_2026-03-19.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
McKenzie Photonics, Inc. | Closing memorandum | File 4471-018
1
CLOSING MEMORANDUM
McKenzie Photonics, Inc. | Series C Preferred Stock financing
To: George Santiago, Chief Financial Officer
From: Sean Martin, counsel to the Company
Date: March 19, 2026
File: 4471-018
1. Closing
The Initial Closing under the Series C Preferred Stock Purchase Agreement dated March 16, 2026 (the
"SPA") took place on Tuesday, March 17, 2026. No further closings are permitted under SPA Section 1.2.
The Fourth Amended and Restated Certificate of Incorporation (the "Charter") was accepted for filing on
March 16, 2026.
2. Securities issued
Holder
Security
Shares
Price per share
Consideration
INV-09
Series C-1
1,333,334
$3.00
$4,000,002.00 cash
INV-10
Series C-1
666,666
$3.00
$1,999,998.00 cash
INV-05
Series C-2
500,000
$2.40
$1,200,000.00 notes cancelled
INV-01
Series C-2
225,000
$2.40
$540,000.00 notes cancelled
INV-06
Series C-2
125,000
$2.40
$300,000.00 notes cancelled
INV-09 led the round. INV-09 and INV-10 had no prior holding in the Company and negotiated the price at
arm's length. INV-01, INV-05 and INV-06 are existing holders whose notes converted at the 20% discount
fixed in the notes.
3. Bridge Notes
Holder
Principal
Accrued interest per payoff letter
Cancelled
INV-05
$1,100,000.00
$100,000.00
$1,200,000.00
INV-01
$500,000.00
$40,000.00
$540,000.00
INV-06
$275,000.00
$25,000.00
$300,000.00
Total
$1,875,000.00
$165,000.00
$2,040,000.00
4. Common Warrants
Under SPA Section 1.3 each purchaser of Series C-1 received at Closing, for no additional consideration,
a warrant to purchase one share of Common Stock for every five shares of Series C-1 purchased,
rounded to the nearest whole share (INV-09: 266,667; INV-10: 133,333). The exercise price is $0.01 per
share. The warrants were exercisable in full on issue, run ten years, are detachable and separately
transferable, and net exercise automatically immediately before a Deemed Liquidation Event. Holders of
Series C-2 received no warrants.
5. Lender warrant
The warrant issued to LDR-01 on April 28, 2022 for 60,000 shares of Series A Preferred Stock at $2.00
per share remains outstanding and was not amended in the financing. It is exercisable for Series A

--- page 2 of 2 ---
McKenzie Photonics, Inc. | Closing memorandum | File 4471-018
2
Preferred Stock only. If unexercised, it is exercised automatically immediately before a Deemed
Liquidation Event when a share of Series A Preferred Stock is then worth more than the exercise price.
6. Consents and waivers
Item
Status at Closing
Stockholder consent approving the Charter (all classes)
Signed 03/13/2026
Waiver of pre-emptive rights and notice, Series Seed, A
and B holders
Signed 03/13/2026
Waiver of Charter Section 4.4 adjustment, Series B
holders
Form sent to INV-07, INV-05 and INV-08 on 03/10/2026.
INV-05 (400,000 shares) signed. INV-07 and INV-08 have
not signed. Closing proceeded without it.
Good standing certificates, Delaware and Oregon
Received 03/16/2026
Lender consent, LDR-01
Received 03/12/2026
7. After closing
(a) Form D and Oregon notice filing: ours, due within 15 days of first sale.
(b) Section 4.6 certificate to holders: Company to compute. We will review the draft.
(c) New Section 409A valuation before any further option is granted: Company, with Coburg Ridge
Valuation Advisors.
(d) Capitalization records: Company to post the Series C certificates and the warrants.
(e) Closing set with all signature pages: ours, to follow by April 3.
S.M.
```

## mckenzie\_case\_draft.json

[Open the file](inputs/mckenzie_case_draft.json) · JSON data, 2 KB

```
{
  "case_id": "CR-2026-012",
  "company": "McKenzie Photonics, Inc.",
  "schema": "draft-0.3",
  "drafted_by": "H. Mendez from H. Goldberg notes",
  "valuation_date": "2026-03-31",
  "currency": "USD",
  "classes": [
    {
      "id": "COM",
      "type": "common"
    },
    {
      "id": "SEED",
      "type": "preferred",
      "oip": 0.8,
      "liq_multiple": 1.0,
      "participating": false,
      "conv_ratio": 1.0,
      "seniority": 3
    },
    {
      "id": "A",
      "type": "preferred",
      "oip": 2.0,
      "liq_multiple": 1.0,
      "participating": true,
      "participation_cap_multiple": 2.5,
      "conv_ratio": 1.0,
      "seniority": 3
    },
    {
      "id": "B",
      "type": "preferred",
      "oip": 5.0,
      "liq_multiple": 1.0,
      "participating": false,
      "conv_ratio": 1.0,
      "seniority": 2
    },
    {
      "id": "C1",
      "type": "preferred",
      "oip": 3.0,
      "liq_multiple": 1.25,
      "participating": false,
      "conv_ratio": 1.0,
      "seniority": 1
    },
    {
      "id": "C2",
      "type": "preferred",
      "oip": 2.4,
      "liq_multiple": 1.25,
      "participating": false,
      "conv_ratio": 1.0,
      "seniority": 1
    }
  ],
  "options_and_warrants": "read from cap table export",
  "scenarios": [
    {
      "id": "BASE",
      "exit_date": "2028-09-30",
      "term_years": 2.5,
      "volatility": 0.65
    },
    {
      "id": "EARLY",
      "exit_date": "2027-09-30",
      "term_years": 1.5,
      "volatility": 0.7
    }
  ],
  "rate_curve": "treasury_par_curve_test_fixture.csv",
  "backsolve": {
    "class": "C1",
    "price_per_share": 3.0,
    "transaction_date": "2026-03-17"
  },
  "dlom": {
    "applies_to": [
      "COM"
    ],
    "rate": 0.25
  }
}
```

## treasury\_par\_curve\_test\_fixture.csv

[Open the file](inputs/treasury_par_curve_test_fixture.csv) · CSV table, 2 KB

| # Engine test fixture keyed by the office. Par yields, percent. Not the published series; do not use in a report. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| date | 1M | 3M | 6M | 1Y | 2Y | 3Y | 5Y | 7Y | 10Y | 20Y | 30Y |
| 2026-03-02 | 3.73 | 3.72 | 3.71 | 3.69 | 3.75 | 3.87 | 4.03 | 4.19 | 4.34 | 4.91 | 4.93 |
| 2026-03-03 | 3.78 | 3.75 | 3.76 | 3.68 | 3.76 | 3.89 | 4.08 | 4.16 | 4.37 | 4.91 | 4.92 |
| 2026-03-04 | 3.73 | 3.71 | 3.71 | 3.67 | 3.78 | 3.86 | 4.05 | 4.21 | 4.33 | 4.90 | 4.93 |
| 2026-03-05 | 3.75 | 3.77 | 3.69 | 3.68 | 3.75 | 3.88 | 4.07 | 4.21 | 4.35 | 4.89 | 4.95 |
| 2026-03-06 | 3.80 | 3.71 | 3.67 | 3.65 | 3.73 | 3.89 | 4.05 | 4.20 | 4.37 | 4.90 | 4.96 |
| 2026-03-09 | 3.76 | 3.74 | 3.74 | 3.71 | 3.76 | 3.87 | 4.02 | 4.25 | 4.38 | 4.88 | 4.94 |
| 2026-03-10 | 3.76 | 3.71 | 3.70 | 3.70 | 3.76 | 3.87 | 4.05 | 4.18 | 4.28 | 4.89 | 4.93 |
| 2026-03-11 | 3.73 | 3.76 | 3.73 | 3.68 | 3.74 | 3.83 | 4.01 | 4.16 | 4.34 | 4.93 | 4.96 |
| 2026-03-12 | 3.77 | 3.70 | 3.75 | 3.69 | 3.68 | 3.90 | 4.02 | 4.21 | 4.34 | 4.86 | 4.92 |
| 2026-03-13 | 3.73 | 3.76 | 3.72 | 3.68 | 3.82 | 3.88 | 4.08 | 4.10 | 4.32 | 4.90 | 4.99 |
| 2026-03-16 | 3.73 | 3.74 | 3.73 | 3.75 | 3.77 | 3.89 | 4.08 | 4.14 | 4.34 | 4.87 | 4.95 |
| 2026-03-17 | 3.81 | 3.76 | 3.71 | 3.68 | 3.75 | 3.85 | 4.02 | 4.18 | 4.32 | 4.89 | 4.93 |
| 2026-03-18 | 3.79 | 3.73 | 3.69 | 3.70 | 3.76 | 3.85 | 4.04 | 4.20 | 4.33 | 4.87 | 4.95 |
| 2026-03-19 | 3.74 | 3.71 | 3.72 | 3.72 | 3.75 | 3.91 | 4.03 | 4.16 | 4.34 | 4.90 | 4.95 |
| 2026-03-20 | 3.76 | 3.74 | 3.75 | 3.70 | 3.79 | 3.87 | 4.02 | 4.19 | 4.35 | 4.90 | 4.92 |
| 2026-03-23 | 3.74 | 3.71 | 3.71 | 3.71 | 3.74 | 3.87 | 3.96 | 4.18 | 4.33 | 4.88 | 4.97 |
| 2026-03-24 | 3.76 | 3.74 | 3.71 | 3.70 | 3.73 | 3.88 | 4.03 | 4.14 | 4.33 | 4.87 | 4.93 |
| 2026-03-25 | 3.77 | 3.70 | 3.76 | 3.67 | 3.75 | 3.86 | 3.99 | 4.16 | 4.36 | 4.91 | 4.92 |
| 2026-03-26 | 3.73 | 3.67 | 3.67 | 3.69 | 3.72 | 3.90 | 4.00 | 4.13 | 4.31 | 4.88 | 4.95 |
| 2026-03-27 | 3.75 | 3.68 | 3.73 | 3.71 | 3.75 | 3.83 | 4.08 | 4.19 | 4.35 | 4.85 | 4.92 |
| 2026-03-30 | 3.74 | 3.74 | 3.69 | 3.68 | 3.71 | 3.86 | 3.99 | 4.16 | 4.32 | 4.90 | 4.90 |
| 2026-03-31 | 3.74 | 3.72 | 3.70 | 3.68 | 3.74 | 3.86 | 4.01 | 4.16 | 4.31 | 4.88 | 4.92 |
| 2026-04-01 | 3.70 | 3.73 | 3.70 | 3.68 | 3.72 | 3.87 | 4.01 | 4.16 | 4.27 | 4.91 | 4.98 |
| 2026-04-02 | 3.78 | 3.70 | 3.71 | 3.69 | 3.73 | 3.87 | 3.98 | 4.15 | 4.29 | 4.89 | 4.93 |
| 2026-04-06 | 3.76 | 3.68 | 3.69 | 3.64 | 3.78 | 3.81 | 4.01 | 4.14 | 4.29 | 4.87 | 4.88 |
| 2026-04-07 | 3.74 | 3.70 | 3.76 | 3.63 | 3.73 | 3.89 | 4.03 | 4.17 | 4.26 | 4.89 | 4.90 |
| 2026-04-08 | 3.80 | 3.70 | 3.72 | 3.62 | 3.71 | 3.84 | 3.99 | 4.18 | 4.29 | 4.91 | 4.90 |
| 2026-04-09 | 3.78 | 3.69 | 3.71 | 3.64 | 3.76 | 3.85 | 3.97 | 4.19 | 4.29 | 4.86 | 4.91 |
| 2026-04-10 | 3.79 | 3.71 | 3.72 | 3.69 | 3.70 | 3.82 | 4.02 | 4.17 | 4.29 | 4.84 | 4.91 |
