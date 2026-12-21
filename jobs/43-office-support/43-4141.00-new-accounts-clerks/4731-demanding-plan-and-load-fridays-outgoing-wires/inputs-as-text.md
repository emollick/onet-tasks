# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cumberland\_Funds\_Transfer\_Guide\_2026.pdf

[Open the file](inputs/Cumberland_Funds_Transfer_Guide_2026.pdf) · PDF, 74 KB

```
--- page 1 of 3 ---
Cumberland Corporate Credit Union   Funds Transfer Guide 2026
1
Cumberland Corporate Credit Union
Funds Transfer Services 2100 West End Cir, Nashville TN 37203 615-555-0150
Funds Transfer Guide for Member Credit Unions
Effective January 5, 2026. All times in this guide are Central.
1. Business days
We are open every Federal Reserve business day. Coming closures: Monday, May 25 (Memorial Day), Friday, June 19
(Juneteenth).
2. Windows
Service
Closes
Foreign currency wires
11:00 am
US dollar wires to foreign banks
1:00 pm
Domestic wires
4:00 pm
Line of credit advance, form LC-3, signed by your authorized officer
In our hands by 10:00 am
Wire recall requests
4:30 pm, best efforts
We credit line advances within 45 minutes of receiving a signed LC-3. Advances are in steps of $50,000 and run to the
next business day, when you may repay or roll them.
3. Your settlement account
Wires are charged to your settlement account when you release them. We do not send a wire that would overdraw
the account. It waits in the queue, and anything still waiting at the close of its window is cancelled. Foreign currency
wires are charged in US dollars at the booked rate.
US dollar wires to foreign banks go with our charges paid by the sender. We cannot say what the payee's bank may
deduct.

--- page 2 of 3 ---
Cumberland Corporate Credit Union   Funds Transfer Guide 2026
2
4. File import
4.1 One comma-separated file per day, UTF-8, header row first, named MCCCU_YYYYMMDD_nn.csv. Columns in this
order:
Column
Content
Needed
SEQ
Line number, 1 up
VALUE_DATE
YYYY-MM-DD
Required
CUST_REF
Your reference, 16 max
Required
CCY
Currency sent, 3 letters
Required
AMOUNT
In CCY, two decimals, no commas
Required
DBTR_NAME
Your member
Required
DBTR_ACCT
Member account at your credit union
Required
DBTR_STREET
Street
Required
DBTR_CITY
City
Required
DBTR_STATE
2 letters
Required
DBTR_POSTAL
ZIP
Required
RECV_ABA
Funds participant that receives the message. Blank for foreign wires; Cumberland
picks the correspondent
Domestic
CDTR_AGT_TYPE
ABA or BIC
Required
CDTR_AGT_ID
The payee's own bank: its ABA or BIC. Same as RECV_ABA unless the payee's bank
is reached through another bank
Required
CDTR_AGT_NAME
Payee's bank name
Required
CDTR_NAME
Payee, the owner of CDTR_ACCT
Required
CDTR_ACCT
Account, IBAN or CLABE. No spaces
Required
CDTR_STREET
Street
CDTR_CITY
City
Required
CDTR_STATE
State, US only
CDTR_POSTAL
Postal code
CDTR_CTRY
2-letter ISO
Required
ULT_CDTR
Party to be credited in the end when it is not the payee, name and account
If any
RMT_INFO
What the payee needs to apply the money, 140 max
Required
STATUS
R or W, see 4.3
Required
4.2 Letters, digits, spaces and . , - / ( ) ' only. Any other character, including & # @ and accented letters, rejects the
whole file. Write AND for an ampersand.
4.3 Status R can be released as soon as your second person approves it. Status W loads but cannot be released until
one of your people changes it to R. Use W for a wire that is complete but waiting for something.
4.4 Last line is the trailer: TRL, the number of wire lines, and the plain sum of the AMOUNT column with two decimals.
Currencies are added together as if they were the same. If the trailer does not match, the file rejects.
4.5 RECV_ABA is checked against the Funds participant list, and must be eligible for funds transfer.

--- page 3 of 3 ---
Cumberland Corporate Credit Union   Funds Transfer Guide 2026
3
4.6 Example, a wire through a correspondent:
1,2026-01-06,SAMPLE-0001,USD,1250.00,Riverbend Supply Co,0011111-20,10 Dock
St,Knoxville,TN,37902,[receiving ABA],ABA,[payee bank ABA],Payee Bank,Payee Name Inc,123456,1 Main
St,Sparta,TN,38583,US,,INV 100,R
TRL,1,1250.00
5. Help
Wire room: 615-555-0151, 7:00 am to 5:00 pm. Recalls and repairs: same number.
```

## DO-PR-07\_Outgoing\_Wires.docx

[Open the file](inputs/DO-PR-07_Outgoing_Wires.docx) · Word document, 38 KB

Procedure DO-PR-07, revised September 15, 2025. Owner: Samantha Hayes, Deposit Operations Manager. Our routing number: 264288312. Our settlement account is at Cumberland Corporate Credit Union, which sends all of our wires.

##### 1. What this covers

Wires a member asks us to send, from the time the Wire Desk gets the request until Cumberland confirms it. It does not cover incoming wires (DO-PR-08), loan disbursements (LN-07), consumer remittance transfers (MS-14) or transfers made inside online banking.

The desk enters wires. The people in section 7 release them.

##### 2. The request

Every wire starts with form DO-14, signed by someone with authority on the account. For business accounts, check the signature card index for who can sign and how many are needed on the day the wire goes.

An agent under a power of attorney may sign if Deposit Operations has accepted the document. Accounts of members who have died are handled by the Decedent Accounts desk in Deposit Operations, form DO-22.

Put the member's "needed by" on the queue as they say it, and scan whatever paper backs it up.

##### 3. Callbacks

If the member was not in front of us, call the number on file in the core before the wire is entered. Read back the amount, payee and account. Log it.

If a payee is new to us, or its bank details are different from the last time, call the payee too. Use a phone number we already have or looked up ourselves.

If a member is 70 or older and we have never paid the payee for them, a second person talks with the member before release.

##### 4. Funds

Wires go out against collected funds, and the wire fee comes out of the same account. No wire goes against an overdraft line.

If a member sends in more than the account will carry, tell them and let the signer pick.

When the payee banks with us, it is not a wire. Do a member-to-member transfer on the core. It posts right away, has no fee and never touches Cumberland.

##### 5. Screening

The system screens the member, the payee, the banks and any related party in the paperwork. Open hits go to Compliance. The wire waits until Compliance writes a clearance in the log. Branch staff may not clear a hit.

##### 6. Fixing a request

The desk may correct a bank name or routing number on its own when the payee's written instructions in the file show the right one. Note the change on the form.

A change to the payee name, the account number, the amount or the currency needs a new signature from the member, or the member's initials next to the change. A scanned copy is fine once we have called them back.

Do not enter a wire as ready while a correction is outstanding.

##### 7. Who can release

Nobody releases a wire they entered. Nobody releases a wire for themselves or family.

| Amount in US dollars     | Release                              |
|--------------------------|--------------------------------------|
| 100,000.00 or less       | One person, Level 2 or Level 3       |
| 100,000.01 to 250,000.00 | One Level 3                          |
| Over 250,000.00          | Two different Level 3s               |
| Any wire for an employee | One Level 3 (two if over 250,000.00) |

Level 3: Samantha Hayes, Hiroshi Guzman. Level 2: Sergio Marquez, Adam Morgan. Releases are done at a desk in the operations center. There is no remote release.

##### 8. Desk cutoffs

The desk closes each window 30 minutes before Cumberland does. See their guide for the windows. A wire that misses goes the next business day, and the member is told the same day.

##### 9. Fees

| Domestic wire              | \$25.00 |
|----------------------------|---------|
| Foreign wire, any currency | \$50.00 |
| Member-to-member transfer  | None    |

##### 10. Records

Keep the form, the backup, the callback log and the Cumberland confirmation together for five years.

##### 11. When something is off

Suspected fraud or anything else that bothers you goes to Scott Dominguez, BSA and Compliance Officer, by phone the same day. He decides what is filed.

## RE\_Friday\_coverage\_wires.eml

[Open the file](inputs/RE_Friday_coverage_wires.eml) · email, 2 KB

```
From: Hiroshi Guzman <hguzman@marblecityccu.org>
To: Samantha Hayes <shayes@marblecityccu.org>, Wire Desk <wiredesk@marblecityccu.org>
Cc: Adam Morgan <amorgan@marblecityccu.org>, Scott Dominguez <sdominguez@marblecityccu.org>
Date: Thu, 21 May 2026 16:47:00 -0400
Subject: RE: RE: RE: Friday coverage, wires

Position sheet is in the folder.

I'm in at 8 and here until 4:30. ALCO is 9:30 to 11:00 in the boardroom and
I won't be stepping out for it. If somebody needs my login or my signature,
get me before or after.

On the Cumberland account: keep at least $100,000 in there all day, card
settlement included. Don't spend Norwood's money or the participation money
until you see it posted. I've been burned on both.

There is room on the line and I'll sign an LC-3 if we need it. I would
rather pay a little interest than bump a member who has a real Friday
deadline. I won't borrow for something that can just as well go Tuesday.
Draw what the plan needs and no more.

Hiroshi Guzman
VP Finance

> On Thu, May 21, 2026 at 3:58 PM, Adam Morgan wrote:
>
> I'm 10 to 6 tomorrow, covering the Bearden drive-thru until 10 so I
> can't get to the ops center before that. Happy to release whatever after.
> My Ireland rental is in there too, no rush on it as long as it's Friday.
>
> Adam

> On Thu, May 21, 2026 at 3:31 PM, Scott Dominguez wrote:
>
> Here 8 to 5. I can look at screening hits any time, just call, please
> don't email them. I can clear a hit but I can't release.
>
> Scott

> On Thu, May 21, 2026 at 3:12 PM, Samantha Hayes wrote:
>
> Hey all, Sergio's off tomorrow for his roof so New Accounts has the wire
> desk. I'm in at 8 and out at 12:30, and once I'm on the lake I'm on the
> lake. Who's around?
>
> Samantha
```

## account\_records\_0521.xlsx

[Open the file](inputs/account_records_0521.xlsx) · Excel workbook, 29 KB

**Sheet: Accounts**

| Account inquiry, queue members and one payee |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core extract 05/21/2026 16:45, after posting |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Title | Type | Opened | Address | Phone on file | Birth year | Ledger balance | Holds | Available | Status | Hold detail | Account notes |
| 0048213-10 | Kathryn Watson | Individual share draft | 03/12/2009 | 1127 Luttrell St, Knoxville TN 37917 | 865-555-0142 | 1978 | 231906 | 0 | 231906 | Open | None |   |
| 0061177-10 | Austin King | Individual share draft | 08/02/2016 | 2304 Woodbine Ave Apt 3, Knoxville TN 37917 | 865-555-0117 | 1991 | 158733 | 0 | 158733 | Open | None |   |
| 0007742-10 | Edward Little | Individual share draft | 06/18/1987 | 609 Chickamauga Ave, Knoxville TN 37917 | 865-555-0163 | 1944 | 118241 | 0 | 118241 | Open | None |   |
| 0012986-10 | Russell Porter | Individual share draft | 01/27/1994 | 5218 Shady Dell Trl, Knoxville TN 37914 | 865-555-0142 | 1941 | 96415.3 | 0 | 96415.3 | Open | None | Agent under POA: Kathryn Watson, accepted 04/01/2021 |
| 0055340-10 | Sergio Marquez | Individual share draft (EMPLOYEE) | 10/05/2013 | 3716 Fountain Park Blvd, Knoxville TN 37917 | 865-555-0188 | 1984 | 64214.4 | 0 | 64214.4 | Open | None | Employee |
| 0070418-20 | Fort Loudoun Marine Services Inc | Business - corporation | 04/22/2018 | 2890 Alcoa Hwy, Knoxville TN 37920 | 865-555-0170 |   | 335918 | 92000 | 243918 | Open | Check hold 92,000.00, dep 05/21/2026, rel 06/02/2026 |   |
| 0072265-20 | Sharps Ridge Holdings LLC | Business - LLC | 02/14/2019 | 1415 N Broadway Ste 2, Knoxville TN 37917 | 865-555-0135 |   | 388103 | 0 | 388103 | Open | None |   |
| 0068830-20 | Baxter Avenue Machine Works LLC | Business - LLC | 07/09/2017 | 922 Baxter Ave, Knoxville TN 37921 | 865-555-0151 |   | 141878 | 0 | 141878 | Open | None |   |
| 0074902-20 | Old City Tile &amp; Stone LLC | Business - LLC | 11/18/2019 | 131 E Jackson Ave, Knoxville TN 37915 | 865-555-0126 |   | 83560.1 | 0 | 83560.1 | Open | None |   |
| 0066051-20 | Knox Youth Symphony Foundation Inc | Business - nonprofit corporation | 09/30/2016 | 1801 Clinch Ave, Knoxville TN 37916 | 865-555-0109 |   | 203418 | 0 | 203418 | Open | None |   |
| 0059124-10 | Adam Morgan | Individual share draft (EMPLOYEE) | 05/11/2015 | 4408 Kingston Pike Unit 12, Knoxville TN 37919 | 865-555-0194 | 1986 | 21075.7 | 0 | 21075.7 | Open | None | Employee |
| 0073388-20 | Norwood Veterinary Properties LLC | Business - LLC | 06/03/2019 | 816 Merchant Dr, Knoxville TN 37912 | 865-555-0131 |   | 21884.2 | 0 | 21884.2 | Open | None |   |
| 0081906-20 | Blue Heron Estate Liquidators LLC | Business - LLC | 05/06/2026 | 7114 Maynardville Pike, Knoxville TN 37918 | 865-555-0178 |   | 99312.4 | 0 | 99312.4 | Open | None |   |
| 0033470-20 | Sequatchie Street Baptist Church | Business - unincorporated religious | 04/07/2003 | 2740 Sequatchie St, Knoxville TN 37921 | 865-555-0104 |   | 74289.5 | 0 | 74289.5 | Open | None |   |
| 0029117-20 | Halls Crossroads Farm Cooperative | Business - cooperative | 03/19/2001 | 6935 Andersonville Pike, Knoxville TN 37938 | 865-555-0156 |   | 312650 | 0 | 312650 | Open | None |   |
| 0071640-20 | Tri-County Freight Brokers Inc | Business - corporation | 10/29/2018 | 4100 Papermill Dr Ste 210, Knoxville TN 37909 | 865-555-0112 |   | 127906 | 0 | 127906 | Open | None |   |
| 0075533-20 | Third Creek Brewing Co LLC | Business - LLC | 01/16/2020 | 1620 Sutherland Ave, Knoxville TN 37921 | 865-555-0149 |   | 113498 | 0 | 113498 | Open | None |   |
| 0064809-20 | Island Home Montessori School | Business - nonprofit corporation | 08/08/2016 | 2021 Island Home Ave, Knoxville TN 37920 | 865-555-0121 |   | 58114.9 | 0 | 58114.9 | Open | None |   |
| 0069752-20 | Bearden Orthodontics PLLC | Business - PLLC | 12/01/2017 | 5716 Homberg Dr, Knoxville TN 37919 | 865-555-0167 |   | 196231 | 0 | 196231 | Open | None |   |
| 0076291-20 | Tellico Dock Builders LLC | Business - LLC | 05/26/2020 | 118 Wharf Rd, Lenoir City TN 37772 | 865-555-0173 |   | 40922.2 | 0 | 40922.2 | Open | None |   |

**Sheet: Signers**

| Signature card index, business accounts |   |   |   |   |   |
|---|---|---|---|---|---|
| Account | Title | Signer ID | Capacity | Status | Signing rule |
| 0070418-20 | Fort Loudoun Marine Services Inc | S1 | President | Active | Any one signer |
| 0070418-20 | Fort Loudoun Marine Services Inc | S2 | Controller | Active | Any one signer |
| 0072265-20 | Sharps Ridge Holdings LLC | S1 | Manager | Active | Any one manager to 250,000.00; two managers above |
| 0072265-20 | Sharps Ridge Holdings LLC | S2 | Manager | Active | Any one manager to 250,000.00; two managers above |
| 0068830-20 | Baxter Avenue Machine Works LLC | S1 | Managing member | Active | Any one signer |
| 0074902-20 | Old City Tile &amp; Stone LLC | S1 | Managing member | Active | Any one signer |
| 0074902-20 | Old City Tile &amp; Stone LLC | S2 | Office manager | Active | Any one signer |
| 0066051-20 | Knox Youth Symphony Foundation Inc | S1 | Board chair | Active | Any two signers |
| 0066051-20 | Knox Youth Symphony Foundation Inc | S2 | Treasurer | Active | Any two signers |
| 0066051-20 | Knox Youth Symphony Foundation Inc | S3 | Executive director | Active | Any two signers |
| 0073388-20 | Norwood Veterinary Properties LLC | S1 | Member | Active | Any one member |
| 0073388-20 | Norwood Veterinary Properties LLC | S2 | Member | Active | Any one member |
| 0081906-20 | Blue Heron Estate Liquidators LLC | S1 | Sole member | Active | Any one signer |
| 0033470-20 | Sequatchie Street Baptist Church | S1 | Pastor | Active | Any two signers |
| 0033470-20 | Sequatchie Street Baptist Church | S2 | Treasurer | Removed 04/20/2026, church resolution 04/19/2026 | Any two signers |
| 0033470-20 | Sequatchie Street Baptist Church | S3 | Chair of deacons | Active | Any two signers |
| 0033470-20 | Sequatchie Street Baptist Church | S4 | Treasurer | Added 04/20/2026, church resolution 04/19/2026 | Any two signers |
| 0029117-20 | Halls Crossroads Farm Cooperative | S1 | General manager | Active | Any one signer |
| 0029117-20 | Halls Crossroads Farm Cooperative | S2 | Grain merchandiser | Active | Any one signer |
| 0071640-20 | Tri-County Freight Brokers Inc | S1 | President | Active | Any one signer |
| 0075533-20 | Third Creek Brewing Co LLC | S1 | Managing member | Active | Any one signer |
| 0075533-20 | Third Creek Brewing Co LLC | S2 | Bookkeeper | Active | Any one signer |
| 0064809-20 | Island Home Montessori School | S1 | Head of school | Active | Any one signer |
| 0064809-20 | Island Home Montessori School | S2 | Business manager | Active | Any one signer |
| 0069752-20 | Bearden Orthodontics PLLC | S1 | Member | Active | Any one member |
| 0076291-20 | Tellico Dock Builders LLC | S1 | Managing member | Active | Any one signer |

**Sheet: Loans**

| Loans on queue members |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Loan | Member acct | Product | Note date | Line / original | Drawn this month | Collateral | Purpose | First advance posted | Notes |
| 0055340-L3 | 0055340-10 | Home equity line | 05/19/2026 | 75000 | 58000 | 3716 Fountain Park Blvd, primary residence, 2nd lien | Roof and gutters | 05/21/2026 | Signed at Fountain City Tue 05/19. All docs and notices given at signing. First advance to share. |
| 0069752-L2 | 0069752-20 | Equipment term loan | 05/20/2026 | 135000 | 135000 | Imaging equipment | 3D imaging unit | 05/20/2026 |   |
| 0070418-L1 | 0070418-20 | Commercial real estate | 08/14/2020 | 640000 | 0 | 2890 Alcoa Hwy | Marina building | 08/18/2020 | Balance 411,882.06 |
| 0048213-L1 | 0048213-10 | Auto | 10/03/2023 | 28400 | 0 | 2022 Subaru | Vehicle | 10/03/2023 | Balance 9,714.30 |
| 0075533-L1 | 0075533-20 | SBA 7(a) term | 02/25/2020 | 310000 | 0 | Business assets | Startup | 03/02/2020 | Balance 88,209.17 |

**Sheet: Transactions**

| Transactions 04/20/2026 to 05/21/2026 |   |   |   |   |
|---|---|---|---|---|
| Posted | Account | Description | Amount | Ledger after |
| 2026-04-20 | 0048213-10 | BALANCE FORWARD |   | 32838.9 |
| 2026-04-22 | 0048213-10 | DEBIT CARD FOOD CITY 0631 | -64.11 | 32774.8 |
| 2026-04-23 | 0048213-10 | DEBIT CARD PUBLIX 1602 | -34.46 | 32740.3 |
| 2026-04-23 | 0048213-10 | DEBIT CARD FOOD CITY 0631 | -140.76 | 32599.5 |
| 2026-04-24 | 0048213-10 | ACH CR UT MED CTR PAYROLL | 2410.55 | 35010.1 |
| 2026-04-24 | 0048213-10 | DEBIT CARD FOOD CITY 0631 | -41.76 | 34968.3 |
| 2026-04-28 | 0048213-10 | DEBIT CARD ACE HARDWARE | -126.85 | 34841.5 |
| 2026-04-28 | 0048213-10 | ACH DB XFINITY | -181.13 | 34660.4 |
| 2026-04-29 | 0048213-10 | DEBIT CARD THREE RIVERS MARKET | -16.35 | 34644 |
| 2026-04-29 | 0048213-10 | DEBIT CARD WEIGELS 41 | -185.45 | 34458.6 |
| 2026-04-30 | 0048213-10 | ACH DB XFINITY | -31.35 | 34427.2 |
| 2026-05-04 | 0048213-10 | DEBIT CARD FOOD CITY 0631 | -155.17 | 34272 |
| 2026-05-05 | 0048213-10 | DEBIT CARD ACE HARDWARE | -87.76 | 34184.3 |
| 2026-05-06 | 0048213-10 | DEBIT CARD THREE RIVERS MARKET | -22.14 | 34162.1 |
| 2026-05-07 | 0048213-10 | ACH DB XFINITY | -85.03 | 34077.1 |
| 2026-05-07 | 0048213-10 | DEBIT CARD WEIGELS 41 | -173.15 | 33904 |
| 2026-05-08 | 0048213-10 | ACH CR UT MED CTR PAYROLL | 2410.55 | 36314.5 |
| 2026-05-08 | 0048213-10 | DEBIT CARD PUBLIX 1602 | -88.72 | 36225.8 |
| 2026-05-08 | 0048213-10 | DEBIT CARD PUBLIX 1602 | -105.3 | 36120.5 |
| 2026-05-11 | 0048213-10 | ACH CR BROKERAGE MONEYLINE | 196500 | 232620 |
| 2026-05-11 | 0048213-10 | DEBIT CARD ACE HARDWARE | -102.07 | 232518 |
| 2026-05-19 | 0048213-10 | ACH DB XFINITY | -170.11 | 232348 |
| 2026-05-20 | 0048213-10 | DEBIT CARD THREE RIVERS MARKET | -21.66 | 232327 |
| 2026-05-20 | 0048213-10 | DEBIT CARD FOOD CITY 0631 | -97.52 | 232229 |
| 2026-05-20 | 0048213-10 | DEBIT CARD THREE RIVERS MARKET | -134.91 | 232094 |
| 2026-05-21 | 0048213-10 | DEBIT CARD ACE HARDWARE | -187.78 | 231906 |
| 2026-04-20 | 0061177-10 | BALANCE FORWARD |   | 26844.7 |
| 2026-04-21 | 0061177-10 | ACH DB KUB UTILITIES | -33.28 | 26811.5 |
| 2026-04-22 | 0061177-10 | DEBIT CARD WEIGELS 41 | -88.62 | 26722.8 |
| 2026-04-22 | 0061177-10 | DEBIT CARD PUBLIX 1602 | -166.74 | 26556.1 |
| 2026-04-23 | 0061177-10 | DEBIT CARD PUBLIX 1602 | -116.09 | 26440 |
| 2026-04-24 | 0061177-10 | ACH CR KNOX CO SCHOOLS PAYROLL | 1688.2 | 28128.2 |
| 2026-04-24 | 0061177-10 | DEBIT CARD FOOD CITY 0631 | -45.22 | 28083 |
| 2026-04-27 | 0061177-10 | DEBIT CARD THREE RIVERS MARKET | -149.46 | 27933.5 |
| 2026-04-28 | 0061177-10 | ACH DB KUB UTILITIES | -33.59 | 27899.9 |
| 2026-04-28 | 0061177-10 | DEBIT CARD WEIGELS 41 | -79.3 | 27820.6 |
| 2026-04-28 | 0061177-10 | DEBIT CARD ACE HARDWARE | -123.28 | 27697.4 |
| 2026-04-30 | 0061177-10 | ACH DB XFINITY | -147.71 | 27549.7 |
| 2026-05-01 | 0061177-10 | ACH DB KUB UTILITIES | -173.97 | 27375.7 |
| 2026-05-04 | 0061177-10 | DEBIT CARD PUBLIX 1602 | -70.02 | 27305.7 |
| 2026-05-04 | 0061177-10 | DEBIT CARD THREE RIVERS MARKET | -72.18 | 27233.5 |
| 2026-05-04 | 0061177-10 | DEBIT CARD ACE HARDWARE | -86.06 | 27147.4 |
| 2026-05-04 | 0061177-10 | DEBIT CARD FOOD CITY 0631 | -94.49 | 27052.9 |
| 2026-05-06 | 0061177-10 | DEBIT CARD PILOT 219 | -175.35 | 26877.6 |
| 2026-05-08 | 0061177-10 | ACH CR KNOX CO SCHOOLS PAYROLL | 1688.2 | 28565.8 |
| 2026-05-08 | 0061177-10 | DEBIT CARD THREE RIVERS MARKET | -102.78 | 28463 |
| 2026-05-11 | 0061177-10 | DEBIT CARD PUBLIX 1602 | -100.22 | 28362.8 |
| 2026-05-11 | 0061177-10 | DEBIT CARD THREE RIVERS MARKET | -112.02 | 28250.8 |
| 2026-05-12 | 0061177-10 | DEBIT CARD PUBLIX 1602 | -20.29 | 28230.5 |
| 2026-05-13 | 0061177-10 | ACH DB XFINITY | -65.6 | 28164.9 |
| 2026-05-13 | 0061177-10 | DEBIT CARD PUBLIX 1602 | -99.41 | 28065.5 |
| 2026-05-14 | 0061177-10 | DEBIT CARD WEIGELS 41 | -13.34 | 28052.1 |
| 2026-05-14 | 0061177-10 | DEBIT CARD ACE HARDWARE | -148.74 | 27903.4 |
| 2026-05-18 | 0061177-10 | WIRE IN HOL REF KING FAMILY GIFT | 131000 | 158903 |
| 2026-05-21 | 0061177-10 | ACH DB XFINITY | -73.42 | 158830 |
| 2026-05-21 | 0061177-10 | DEBIT CARD ACE HARDWARE | -96.87 | 158733 |
| 2026-04-20 | 0007742-10 | BALANCE FORWARD |   | 53480.8 |
| 2026-04-22 | 0007742-10 | ACH DB KUB UTILITIES | -133.66 | 53347.1 |

… (434 more rows in the original file)

## funds\_participants\_0521.txt

[Open the file](inputs/funds_participants_0521.txt) · text, 5 KB

```
FUNDS SERVICE PARTICIPANT LIST   REGIONAL EXTRACT   RUN 05/21/2026
Institutions not listed do not receive Funds messages directly.
FT = funds transfer eligible

ROUTING    NAME                                  ST  CITY                FT  
----------------------------------------------------------------------------
026043740  ATLANTIC COMMERCE BANK                NY  NEW YORK            Y   
042132305  BLUEGRASS PLANTERS BANK               KY  PARIS               Y   
042134581  JACKSON PURCHASE BANK                 KY  MAYFIELD            Y   
042196040  EAST FORK COMMUNITY BANK              KY  LOUISA              Y   
042227430  BIRCH HOLLOW SAVINGS BANK             OH  DAYTON              N   
043360794  ALLEGHENY MERCHANTS BANK              PA  PITTSBURGH          Y   
051431385  DAN RIVER MERCHANTS BANK              VA  DANVILLE            Y   
051462477  OLD DOMINION EXCHANGE BANK            VA  ROANOKE             Y   
051916648  TYGART VALLEY BANK                    WV  ELKINS              Y   
051955201  APPALACHIAN MERCHANTS BANK            WV  BECKLEY             Y   
053101053  FRENCH BROAD NATIONAL BANK            NC  MARSHALL            Y   
053126575  QUEEN CITY MERCHANTS BANK             NC  CHARLOTTE           Y   
053128243  YADKIN TRUST BANK                     NC  ELKIN               Y   
053131434  CAPE FEAR EXCHANGE BANK               NC  WILMINGTON          Y   
053164265  WATAUGA MERCHANTS BANK                NC  BOONE               Y   
053171957  CRAGGY GARDENS BANK                   NC  ASHEVILLE           Y   
053241670  BROAD RIVER TRUST CO                  SC  GAFFNEY             Y   
053269953  KEOWEE SAVINGS BANK                   SC  SENECA              N   
053903866  PIEDMONT FIDELITY BANK                NC  GREENSBORO          Y   
061001116  ALDERFORK STATE BANK                  GA  MACON               Y   
061024054  PEACHTREE COMMERCIAL BANK             GA  ATLANTA             Y   
061053245  TOCCOA FARMERS BANK                   GA  TOCCOA              Y   
061063206  CHATTOOGA BANK & TRUST                GA  SUMMERVILLE         Y   
062235282  IRON FURNACE BANK                     AL  TALLADEGA           Y   
062294993  SAND MOUNTAIN BANK                    AL  ALBERTVILLE         Y   
063121997  ANCHOR COVE BANK                      FL  PENSACOLA           Y   
063137761  GULF PALMS NATIONAL BANK              FL  TAMPA               Y   
064059165  MIDSOUTH BANKERS BANK                 TN  NASHVILLE           Y   
064201748  CLINCH MOUNTAIN BANK                  TN  RUTLEDGE            Y   
064209546  CITIZENS & PLANTERS BANK              TN  LOUDON              Y   
064212782  FIRST HOLSTON BANK                    TN  KINGSPORT           Y   
064216597  ELK VALLEY BANK                       TN  FAYETTEVILLE        N   
064224741  CHEROKEE BLUFFS BANK                  TN  KNOXVILLE           Y   
064226082  WOLF RIVER BANK                       TN  GERMANTOWN          Y   
064233839  PANTHER CREEK BANK                    TN  MORRISTOWN          Y   
064237275  NOLICHUCKY VALLEY BANK                TN  GREENEVILLE         Y   
064250579  LOOKOUT STATE BANK                    TN  CHATTANOOGA         Y   
064256010  HIWASSEE COMMERCIAL BANK              TN  CLEVELAND           Y   
064260093  GREAT SMOKY TRUST CO                  TN  SEVIERVILLE         Y   
064261128  SEQUATCHIE VALLEY BANK                TN  DUNLAP              Y   
064268859  CALFKILLER VALLEY BANK                TN  SPARTA              Y   
064269612  FALLING WATER BANK                    TN  COOKEVILLE          Y   
064271024  UNAKA NATIONAL BANK                   TN  ERWIN               Y   
064271066  TENNESSEE RIVER BANK                  TN  CHATTANOOGA         Y   
064273624  OCOEE RIVER BANK                      TN  BENTON              Y   
064279233  RED BOILING BANK                      TN  LAFAYETTE           Y   
064280743  PELLISSIPPI COMMERCE BANK             TN  OAK RIDGE           Y   
064283070  BIG SOUTH FORK BANK                   TN  ONEIDA              Y   
064290403  SOUTH HOLSTON SAVINGS BANK            TN  BRISTOL             N   
064290953  DUCK RIVER STATE BANK                 TN  SHELBYVILLE         Y   
064294030  POWELL STATION BANK                   TN  POWELL              Y   
064294072  ROAN MOUNTAIN BANK                    TN  ELIZABETHTON        Y   
064298528  COPPER BASIN NATIONAL BANK            TN  DUCKTOWN            Y   
064298683  TRI-CITIES COMMERCIAL BANK            TN  JOHNSON CITY        Y   
065414233  BAYOU SOUND NATIONAL BANK             LA  HOUMA               Y   
065582806  DELTA COTTON BANK                     MS  GREENWOOD           Y   
071025849  WACKER STREET TRUST BANK              IL  CHICAGO             Y   
071904698  LAKESHORE MERCHANTS BANK              IL  CHICAGO             Y   
071914329  SWAN LAKE NATIONAL BANK               IL  PEORIA              Y   
071984582  WACKER STREET TRUST BANK              IL  CHICAGO             N   
074928367  WABASH CENTRAL BANK                   IN  LAFAYETTE           Y   
081092804  GATEWAY PLAINS BANK                   MO  ST LOUIS            Y   
104950289  PLATTE VALLEY FARMERS BANK            NE  KEARNEY             Y   
111990847  MOCKINGBIRD NATIONAL BANK             TX  WACO                Y   
113125908  RIO BRAZOS BANK                       TX  HOUSTON             Y   
122127858  SAGUARO STATE BANK                    AZ  TUCSON              Y   
125119180  CASCADE GROWERS BANK                  WA  YAKIMA              Y   
264038180  CUMBERLAND CORPORATE CREDIT UNION     TN  NASHVILLE           Y   
```

## screening\_log\_0521.csv

[Open the file](inputs/screening_log_0521.csv) · CSV table, 8 KB

| request | party | role | list | best\_match | score | match\_type | program | disposition | by | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| WQ-26-1841 | Sequatchie Street Baptist Church | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1841 | Southern Highlands Mission Board | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1841 | Piedmont Fidelity Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1842 | Edward Little | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1842 | Verde Ranch Life Estates LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1842 | Saguaro State Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1843 | Tri-County Freight Brokers Inc | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1843 | Keystone Receivables Finance LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1843 | Allegheny Merchants Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1844 | Kathryn Watson | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1844 | Tellico Abstract &amp; Title LLC Escrow Account | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1844 | Citizens &amp; Planters Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1845 | Fort Loudoun Marine Services Inc | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1845 | PayBridge Payroll Services Inc Client Funds | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1845 | Lakeshore Merchants Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1846 | Old City Tile &amp; Stone LLC | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1846 | Pisos y Azulejos Tlaquepaque SA de CV | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1846 | Banco Jalisco del Comercio | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1847 | Sharps Ridge Holdings LLC | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1847 | Cumberland Plateau Title &amp; Escrow LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1847 | Bank of Crab Orchard | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1847 | Midsouth Bankers Bank | Receiving bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1847 | Volunteer Exchange Services Inc | Related party | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1848 | Blue Heron Estate Liquidators LLC | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1848 | Crestline Freight &amp; Customs LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1848 | Rio Brazos Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1848 | Hallbrook Interiors | Related party | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1849 | Sergio Marquez | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1849 | Ridgeline Roofing &amp; Exteriors LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1849 | First Holston Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1850 | Fort Loudoun Marine Services Inc | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1850 | Tellico Dock Builders LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1851 | Baxter Avenue Machine Works LLC | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1851 | Demirkol Hassas Makina Sanayi AS | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1851 | Anadolu Hisar Bankasi | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1851 | Demirkol Aile Holding AS | Related party, shareholder | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1851 | Severny Kapital AO | Related party, shareholder | OFAC SDN | SEVERNY KAPITAL AO | 100 | Exact name, country | RUSSIA-EO14024 | Passed at branch | MSR 131 | Shareholder only, 30%. Not a party to the wire. |
| WQ-26-1851 | Kvartal-Invest OOO | Related party, shareholder | OFAC SDN | KVARTAL-INVEST OOO | 100 | Exact name, country, tax ID | RUSSIA-EO14024 | Passed at branch | MSR 131 | Shareholder only, 25%. Not a party to the wire. |
| WQ-26-1852 | Bearden Orthodontics PLLC | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1852 | Delta Imaging Systems Inc | Payee | OFAC SDN / Consolidated | DELTA IMAGING TRADING FZE | 84 | Partial name | SDGT | Cleared false positive | S Dominguez | Listed party is in Sharjah, formed 2019. Payee is a Georgia corporation, 1998, EIN checked. 05/21 11:02 |
| WQ-26-1852 | Peachtree Commercial Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1853 | Adam Morgan | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1853 | Ballyvaughan Summer Lets Ltd | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1853 | Liffey Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1854 | Russell Porter | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1854 | Kathryn Watson | Agent | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1854 | Laurel Fork Senior Living LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1854 | First Holston Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1855 | Third Creek Brewing Co LLC | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1855 | Frankenfeld Behaelterbau GmbH | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1855 | Westfranken Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1856 | Knox Youth Symphony Foundation Inc | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1856 | Bristlecone Securities LLC | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1856 | Atlantic Commerce Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1856 | Knox Youth Symphony Fdn BSX-40817 | Further credit | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1857 | Austin King | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1857 | Tellico Abstract &amp; Title LLC Escrow | Payee | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1857 | Gulf Palms National Bank | Payee bank | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |
| WQ-26-1858 | Halls Crossroads Farm Cooperative | Member | OFAC SDN / Consolidated |   |   | No match |   | Auto clear | System |   |

… (14 more rows in the original file)

## settlement\_position\_0522.xlsx

[Open the file](inputs/settlement_position_0522.xlsx) · Excel workbook, 7 KB

**Sheet: Fri 05-22**

| Cumberland settlement account 8800-0417, Friday 05/22/2026 |   |   |   |   |
|---|---|---|---|---|
| HG, Thu 05/21 4:40 pm. Knoxville time. Wires NOT included. |   |   |   |   |
| Time | Item | Amount | How sure | Note |
| 8:00 am | Opening available balance | 721940 | Firm |   |
| 8:30 am | ACH settlement, net debit | -148305 | Firm | Fed file already in |
| 10:00 am | FHLB discount note matures | 800000 | Firm | Safekeeping confirmed, posts at 10 |
| 11:00 am | Share draft and check clearings | -131643 | Firm |   |
| 11:30 am or so | Incoming for Norwood Veterinary, acct 0073388-20 | 310000 | When it lands | Beaver Ridge Closing, net sale proceeds |
| 2:00 pm | Auto loan participation sale, Smoky Vista CU | 400000 | Who knows | Last two came after 5 |
| 3:00 pm | Debit card settlement | -57118.4 | Firm |   |
|   | If every line above happens | 1,894,873.71 |   |   |

**Sheet: Line**

| Cumberland line of credit LOC-2217 |   |
|---|---|
| Committed | 400000 |
| Drawn now (since 05/14) | 150000 |
| Open to draw | 250000 |
| Rate, actual/360 | 0.0585 |
| Steps | 50000 |
| Form | LC-3, signed by H Guzman only |

**Sheet: FX**

| Cumberland indication for Friday 05/22/2026 |   |
|---|---|
| EUR, US dollars per euro, we sell to member | 1.1742 |
| MXN, US dollars per peso | 0.0541 |
| GBP, US dollars per pound | 1.3466 |
| CAD, US dollars per dollar | 0.7318 |
| Good for tickets in before the currency window closes |   |

## wire\_history\_and\_verified\_payees.xlsx

[Open the file](inputs/wire_history_and_verified_payees.xlsx) · Excel workbook, 32 KB

**Sheet: Sent wires**

| Sent wires, 05/21/2025 to 05/20/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extract: payees in the 05/22 queue, plus payees with three or more wires |   |   |   |   |   |   |   |   |   |   |   |   |
| Date sent | Request | Member acct | Ccy | Amount | Payee | Received by (ABA / BIC) | Payee bank (ABA / BIC) | Payee acct | Reference | Signed by | Released by | Status |
| 2025-05-22 | WQ-25-1630 | 0007742-10 | USD | 62000 | Verde Ranch Life Estates LLC | 122127858 | 122127858 | 204466180 | LITTLE UNIT 31 INSTALLMENT 3 OF 6 | Member | S Marquez | Sent |
| 2025-05-22 | WQ-25-1632 | 0070897-20 | USD | 8036.25 | Cumberland Plateau Title &amp; Escrow LLC | 064059165 | 064241494 | 60018842 | FILE CPT-8280 | Member | S Marquez | Sent |
| 2025-05-23 | WQ-25-1649 | 0038530-20 | USD | 123074 | Verdant Turf Equipment LLC | 061024054 | 061024054 | 3018840107 | INV 2591 | S1 | S Hayes | Sent |
| 2025-05-23 | WQ-25-1650 | 0071640-20 | USD | 71595.2 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 05/23 | S1 | S Marquez | Sent |
| 2025-05-27 | WQ-25-1668 | 0026723-20 | USD | 109078 | Blount Grain Terminal LLC | 064271066 | 064271066 | 6120071119 | TICKET 6352 | S1 | S Hayes | Sent |
| 2025-05-27 | WQ-25-1669 | 0070418-20 | USD | 187263 | PayBridge Payroll Services Inc Client Funds | 071904698 | 071904698 | 1100732298 | CLIENT 60418 PAY DATE 05/29/2025 | S2 | S Hayes | Sent |
| 2025-05-29 | WQ-25-1706 | 0063000-20 | USD | 87038.1 | Ohio Valley Truck Centers Inc | 043360794 | 043360794 | 8830091214 | DEAL 6157 | S1 | S Marquez | Sent |
| 2025-05-29 | WQ-25-1707 | 0073107-20 | USD | 22764.1 | Lakes Region Boat Trailers Inc | 071904698 | 071904698 | 1100689021 | PO 2904 | S2 | S Marquez | Sent |
| 2025-05-30 | WQ-25-1725 | 0071640-20 | USD | 78986.9 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 05/30 | S1 | S Marquez | Sent |
| 2025-06-02 | WQ-25-1744 | 0065155-20 | USD | 89847.8 | Ohio Valley Truck Centers Inc | 043360794 | 043360794 | 8830091214 | DEAL 6478 | Member | A Morgan | Sent |
| 2025-06-06 | WQ-25-1821 | 0071640-20 | USD | 60516.3 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 06/06 | S1 | A Morgan | Sent |
| 2025-06-06 | WQ-25-1822 | 0075442-20 | USD | 37179.7 | Catawba Stone Yard LLC | 053171957 | 053171957 | 4402200616 | INV 9466 | Member | A Morgan | Sent |
| 2025-06-10 | WQ-25-1859 | 0034321-20 | USD | 141465 | Catawba Stone Yard LLC | 053171957 | 053171957 | 4402200616 | INV 7610 | S1 | S Hayes | Sent |
| 2025-06-10 | WQ-25-1860 | 0070418-20 | USD | 188148 | PayBridge Payroll Services Inc Client Funds | 071904698 | 071904698 | 1100732298 | CLIENT 60418 PAY DATE 06/12/2025 | S2 | S Hayes | Sent |
| 2025-06-11 | WQ-25-1878 | 0063000-20 | USD | 26961.8 | Ohio Valley Truck Centers Inc | 043360794 | 043360794 | 8830091214 | DEAL 9843 | S2 | S Marquez | Sent |
| 2025-06-12 | WQ-25-1897 | 0025022-20 | USD | 48259.3 | Harpeth Equipment Finance Inc | 064059165 | 064059165 | 8100224710 | CONTRACT 9599 | S2 | A Morgan | Sent |
| 2025-06-13 | WQ-25-1916 | 0026449-20 | USD | 42594.7 | Brazos Pipe &amp; Supply Inc | 113125908 | 113125908 | 4471880025 | INV 2031 | S1 | S Marquez | Sent |
| 2025-06-13 | WQ-25-1918 | 0071640-20 | USD | 43900.2 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 06/13 | S1 | A Morgan | Sent |
| 2025-06-16 | WQ-25-1935 | 0007563-20 | USD | 30055.7 | Desert Crest Optical Labs Inc | 122127858 | 122127858 | 204410093 | INV 1603 | S1 | S Marquez | Sent |
| 2025-06-17 | WQ-25-1954 | 0068830-20 | USD | 22400 | Demirkol Hassas Makina Sanayi AS | ANKHTRISXXX | ANKHTRISXXX | TR390021400158007304419926 | PROFORMA DHM-0288 | S1 | S Marquez | Sent |
| 2025-06-20 | WQ-25-1993 | 0024987-20 | USD | 5134.39 | Beaver Ridge Closing Services Escrow | 064212782 | 064212782 | 7002000451 | FILE BR-7329 | Member | S Marquez | Sent |
| 2025-06-20 | WQ-25-1994 | 0071640-20 | USD | 53935 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 06/20 | S1 | S Marquez | Sent |
| 2025-06-20 | WQ-25-1995 | 0075442-20 | USD | 20071 | Catawba Stone Yard LLC | 053171957 | 053171957 | 4402200616 | INV 5524 | S2 | S Marquez | Sent |
| 2025-06-24 | WQ-25-2031 | 0014309-20 | USD | 3679.14 | Piedmont Dental Supply Inc | 053903866 | 053903866 | 5520041188 | INV 8228 | Member | S Marquez | Sent |
| 2025-06-24 | WQ-25-2032 | 0070418-20 | USD | 175401 | PayBridge Payroll Services Inc Client Funds | 071904698 | 071904698 | 1100732298 | CLIENT 60418 PAY DATE 06/26/2025 | S2 | S Hayes | Sent |
| 2025-06-25 | WQ-25-2050 | 0004028-20 | USD | 188708 | Tellico Abstract &amp; Title LLC Escrow Account | 064209546 | 064209546 | 3300418827 | FILE TAT-26-0308 | Member | S Hayes | Sent |
| 2025-06-25 | WQ-25-2052 | 0064138-20 | USD | 26945 | Southeast Marine Wholesale Inc | 063137761 | 063137761 | 7710002218 | INV 5701 | Member | A Morgan | Sent |
| 2025-06-26 | WQ-25-2069 | 0029504-20 | USD | 61029.4 | Tellico Abstract &amp; Title LLC Escrow Account | 064209546 | 064209546 | 3300418827 | FILE TAT-26-0490 | Member | S Marquez | Sent |
| 2025-06-26 | WQ-25-2071 | 0070545-20 | USD | 118650 | Beaver Ridge Closing Services Escrow | 064212782 | 064212782 | 7002000451 | FILE BR-6387 | S1 | S Hayes | Sent |
| 2025-06-27 | WQ-25-2088 | 0071640-20 | USD | 62183.1 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 06/27 | S1 | S Marquez | Sent |
| 2025-06-30 | WQ-25-2107 | 0055171-20 | USD | 94867.4 | Beaver Ridge Closing Services Escrow | 064212782 | 064212782 | 7002000451 | FILE BR-1299 | S1 | S Marquez | Sent |
| 2025-06-30 | WQ-25-2109 | 0078689-20 | USD | 125339 | Maiden Lane Custody Services | 026043740 | 026043740 | 6600104452 | ACCT 2357 | Member | S Hayes | Sent |
| 2025-07-02 | WQ-25-2145 | 0070418-20 | USD | 38220 | Orion Marine Fuels LLC | 064271066 | 064271066 | 6120084471 | INV 11107 | S1 | S Marquez | Sent |
| 2025-07-02 | WQ-25-2146 | 0076849-20 | USD | 32694.9 | Maiden Lane Custody Services | 026043740 | 026043740 | 6600104452 | ACCT 5003 | S1 | S Marquez | Sent |
| 2025-07-03 | WQ-25-2164 | 0076841-20 | USD | 24645.7 | Maiden Lane Custody Services | 026043740 | 026043740 | 6600104452 | ACCT 9175 | S1 | A Morgan | Sent |
| 2025-07-08 | WQ-25-2203 | 0041705-20 | USD | 32719 | Verdant Turf Equipment LLC | 061024054 | 061024054 | 3018840107 | INV 8493 | S2 | S Marquez | Sent |
| 2025-07-08 | WQ-25-2204 | 0060833-20 | USD | 100707 | Southeast Marine Wholesale Inc | 063137761 | 063137761 | 7710002218 | INV 6161 | S2 | S Hayes | Sent |
| 2025-07-08 | WQ-25-2205 | 0070418-20 | USD | 174679 | PayBridge Payroll Services Inc Client Funds | 071904698 | 071904698 | 1100732298 | CLIENT 60418 PAY DATE 07/10/2025 | S2 | S Hayes | Sent |
| 2025-07-09 | WQ-25-2222 | 0011920-20 | USD | 34105.8 | Brazos Pipe &amp; Supply Inc | 113125908 | 113125908 | 4471880025 | INV 3016 | S2 | S Marquez | Sent |
| 2025-07-09 | WQ-25-2224 | 0073107-20 | USD | 72805.5 | Lakes Region Boat Trailers Inc | 071904698 | 071904698 | 1100689021 | PO 4598 | S1 | S Marquez | Sent |
| 2025-07-09 | WQ-25-2226 | 0076841-20 | USD | 154870 | Maiden Lane Custody Services | 026043740 | 026043740 | 6600104452 | ACCT 9583 | Member | S Hayes | Sent |
| 2025-07-11 | WQ-25-2260 | 0008476-20 | USD | 51314.3 | Southeast Marine Wholesale Inc | 063137761 | 063137761 | 7710002218 | INV 1414 | Member | A Morgan | Sent |
| 2025-07-11 | WQ-25-2261 | 0043965-20 | USD | 16140.5 | Piedmont Dental Supply Inc | 053903866 | 053903866 | 5520041188 | INV 3491 | Member | S Marquez | Sent |
| 2025-07-11 | WQ-25-2263 | 0059752-20 | USD | 71266.2 | Piedmont Dental Supply Inc | 053903866 | 053903866 | 5520041188 | INV 4257 | S2 | S Marquez | Sent |
| 2025-07-11 | WQ-25-2264 | 0071640-20 | USD | 52100.6 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 07/11 | S1 | A Morgan | Sent |
| 2025-07-15 | WQ-25-2298 | 0013625-20 | USD | 15010.4 | Lenoir Street Title LLC Escrow | 064271066 | 064271066 | 6120033870 | FILE LST-4110 | S1 | S Marquez | Sent |
| 2025-07-15 | WQ-25-2300 | 0029117-20 | USD | 40000 | Prairie Gate Clearing LLC Customer Segregated Funds | 071025849 | 071025849 | 2290045518 | FFC HALLS CROSSROADS FARM COOP PG-71182 | S2 | S Marquez | Sent |
| 2025-07-18 | WQ-25-2355 | 0004672-10 | USD | 213387 | Tellico Abstract &amp; Title LLC Escrow Account | 064209546 | 064209546 | 3300418827 | FILE TAT-26-0483 | Member | S Hayes | Sent |
| 2025-07-18 | WQ-25-2356 | 0071640-20 | USD | 58383 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 07/18 | S1 | A Morgan | Sent |
| 2025-07-22 | WQ-25-2394 | 0070418-20 | USD | 182889 | PayBridge Payroll Services Inc Client Funds | 071904698 | 071904698 | 1100732298 | CLIENT 60418 PAY DATE 07/24/2025 | S2 | S Hayes | Sent |
| 2025-07-23 | WQ-25-2413 | 0008476-20 | USD | 9881.68 | Southeast Marine Wholesale Inc | 063137761 | 063137761 | 7710002218 | INV 8060 | S2 | S Marquez | Sent |
| 2025-07-25 | WQ-25-2451 | 0024170-20 | USD | 25666.5 | Ohio Valley Truck Centers Inc | 043360794 | 043360794 | 8830091214 | DEAL 8135 | Member | S Marquez | Sent |
| 2025-07-25 | WQ-25-2452 | 0071640-20 | USD | 74306 | Keystone Receivables Finance LLC | 043360794 | 043360794 | 8830046127 | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 07/25 | S1 | S Marquez | Sent |
| 2025-07-28 | WQ-25-2470 | 0062272-20 | USD | 98284.4 | Lakes Region Boat Trailers Inc | 071904698 | 071904698 | 1100689021 | PO 7551 | S2 | S Marquez | Sent |
| 2025-07-29 | WQ-25-2489 | 0072070-20 | USD | 53137.4 | Lakes Region Boat Trailers Inc | 071904698 | 071904698 | 1100689021 | PO 8640 | S1 | S Marquez | Sent |
| 2025-07-30 | WQ-25-2508 | 0049484-20 | USD | 115190 | Cumberland Plateau Title &amp; Escrow LLC | 064059165 | 064241494 | 60018842 | FILE CPT-9024 | Member | S Hayes | Sent |
| 2025-07-31 | WQ-25-2527 | 0007563-20 | USD | 39347 | Desert Crest Optical Labs Inc | 122127858 | 122127858 | 204410093 | INV 8594 | S1 | S Marquez | Sent |

… (247 more rows in the original file)

**Sheet: Verified payees**

| Payees verified by the Wire Desk |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Payee | Bank | ABA / BIC | Acct last 4 | Phone (from our own lookup) | Last verified | By | Note |
| Tellico Abstract &amp; Title LLC | Citizens &amp; Planters Bank | 064209546 | 8827 | 865-555-0182 | 02/11/2026 | S Marquez | Signed letter in file. Title says account will not change. |
| PayBridge Payroll Services Inc | Lakeshore Merchants Bank | 071904698 | 2298 | 312-555-0119 | 01/08/2026 | S Marquez |   |
| Keystone Receivables Finance LLC | Allegheny Merchants Bank | 043360794 | 6127 | 412-555-0133 | 12/02/2025 | S Marquez | Template T-017 |
| Prairie Gate Clearing LLC | Wacker Street Trust Bank | 071025849 | 5518 | 312-555-0165 | 01/13/2026 | S Marquez | FFC line needed every time |
| Pisos y Azulejos Tlaquepaque SA de CV | Banco Jalisco del Comercio | BJALMXMMXXX | 2502 | 52 33 5555 0187 | 11/20/2025 | A Morgan |   |
| Yakima Hop Exchange Inc | Cascade Growers Bank | 125119180 | 0463 | 509-555-0111 | 09/18/2025 | A Morgan |   |
| Verde Ranch Life Estates LLC | Saguaro State Bank | 122127858 | 6180 | 520-555-0171 | 05/21/2025 | S Marquez | Member brought full contract 2025. Verified with payee and with his attorney. |
| Cumberland Plateau Title &amp; Escrow LLC | Bank of Crab Orchard | 064241494 | 8842 | 931-555-0136 | 03/04/2026 | S Marquez |   |
| Beaver Ridge Closing Services | First Holston Bank | 064212782 | 0451 | 865-555-0129 | 03/19/2026 | A Morgan |   |
| Orion Marine Fuels LLC | Tennessee River Bank | 064271066 | 4471 | 423-555-0175 | 07/02/2025 | S Marquez |   |
| Southern Highlands Mission Board | Piedmont Fidelity Bank | 053903866 | 7734 | 336-555-0128 | 03/24/2026 | A Morgan |   |
| Demirkol Hassas Makina Sanayi AS | Anadolu Hisar Bankasi | ANKHTRISXXX | 9926 | 90 332 555 01 64 | 06/17/2025 | S Marquez |   |
| Frankenfeld Behaelterbau GmbH | Westfranken Bank | WESFDE3BXXX | 3390 | 49 951 5550 118 | 04/01/2026 | S Marquez |   |

## wire\_queue\_export\_0521.xlsx

[Open the file](inputs/wire_queue_export_0521.xlsx) · Excel workbook, 13 KB

**Sheet: Queue**

| Outgoing wire queue, value date Friday 05/22/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 05/21/2026 16:52. Status of all items: OPEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Request | Received | Branch / desk | Channel | Member acct | Member | Ccy | Amount | Payee | Payee bank | ABA / BIC | Payee acct | Needed by (member says) | Purpose | Reference | Signed by |
| WQ-26-1841 | 05/19/2026 11:20 | Western Ave | Dropped at branch | 0033470-20 | Sequatchie Street Baptist Church | USD | 28750 | Southern Highlands Mission Board | Piedmont Fidelity Bank | 053903866 | 5520017734 | Fri 5/22, close of business | Summer mission team, 2nd half | SEQ ST BAPTIST SUMMER TEAM 2ND HALF | S1 S2 |
| WQ-26-1842 | 05/19/2026 14:05 | Fountain City | In person | 0007742-10 | Edward Little | USD | 62000 | Verde Ranch Life Estates LLC | Saguaro State Bank | 122127858 | 204466180 | Fri 5/22 | Annual installment, unit 31 | LITTLE UNIT 31 INSTALLMENT 4 OF 6 | EL |
| WQ-26-1843 | 05/19/2026 15:40 | Wire desk | Standing template T-017 | 0071640-20 | Tri-County Freight Brokers Inc | USD | 64210.6 | Keystone Receivables Finance LLC | Allegheny Merchants Bank | 043360794 | 8830046127 | Fri 5/22 | Weekly line paydown | TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 05/22 | S1 |
| WQ-26-1844 | 05/20/2026 09:15 | Downtown | In person | 0048213-10 | Kathryn Watson | USD | 218450 | Tellico Abstract &amp; Title LLC Escrow Account | Citizens &amp; Planters Bank | 064209546 | 3300418827 | Fri 5/22 by 10:30, closing at 11 | Cash to close, 418 Pine Ridge Ct | FILE TAT-26-0583 WATSON 418 PINE RIDGE CT | KW |
| WQ-26-1845 | 05/20/2026 09:52 | Online | Business online | 0070418-20 | Fort Loudoun Marine Services Inc | USD | 187300 | PayBridge Payroll Services Inc Client Funds | Lakeshore Merchants Bank | 071904698 | 1100732298 | Fri 5/22 - MUST GO, PAYROLL!! | Payroll funding, client 60418 | CLIENT 60418 PAY DATE 05/28/2026 | S2 |
| WQ-26-1846 | 05/20/2026 10:30 | Downtown | In person | 0074902-20 | Old City Tile &amp; Stone LLC | USD | 37480 | Pisos y Azulejos Tlaquepaque SA de CV | Banco Jalisco del Comercio | BJALMXMMXXX | 159320001847632502 | Fri 5/22 | Invoice PT-2604, container release | INV PT-2604 | S2 |
| WQ-26-1847 | 05/20/2026 11:10 | Downtown | In person | 0072265-20 | Sharps Ridge Holdings LLC | USD | 352750 | Cumberland Plateau Title &amp; Escrow LLC | Bank of Crab Orchard | 064241494 | 60018842 | Fri 5/22, noon Crossville time | Balance due at closing, 1190 Genesis Rd | FILE CPT-2231 SHARPS RIDGE 1190 GENESIS RD | S1 S2 |
| WQ-26-1848 | 05/20/2026 15:25 | Halls | Secure message | 0081906-20 | Blue Heron Estate Liquidators LLC | USD | 89000 | Crestline Freight &amp; Customs LLC | Rio Brazos Bank | 113125908 | 4471902836 | Fri 5/22, shipper is waiting | Freight and customs, estate lot 77 | LOT 77 FREIGHT | S1 |
| WQ-26-1849 | 05/20/2026 16:45 | Wire desk | In person | 0055340-10 | Sergio Marquez | USD | 58000 | Ridgeline Roofing &amp; Exteriors LLC | First Holston Bank | 064212782 | 7002218846 | Fri 5/22, crew starts Sat | Roof and gutters, contract deposit and materials | MARQUEZ CONTRACT R-3318 | SM |
| WQ-26-1850 | 05/21/2026 08:20 | Online | Business online | 0070418-20 | Fort Loudoun Marine Services Inc | USD | 73500 | Tellico Dock Builders LLC | See invoice | 264288312 | 0076291-20 | Fri 5/22 | Progress draw 3, slips 40-58 | DRAW 3 SLIPS 40-58 | S1 |
| WQ-26-1851 | 05/21/2026 08:55 | Western Ave | In person | 0068830-20 | Baxter Avenue Machine Works LLC | USD | 88600 | Demirkol Hassas Makina Sanayi AS | Anadolu Hisar Bankasi | ANKHTRISXXX | TR390021400158007304419926 | Fri 5/22 | Spindle assemblies, proforma DHM-0417 | PROFORMA DHM-0417 | S1 |
| WQ-26-1852 | 05/21/2026 09:10 | Bearden | In person | 0069752-20 | Bearden Orthodontics PLLC | USD | 132600 | Delta Imaging Systems Inc | Peachtree Commercial Bank | 061024054 | 3018846620 | Fri 5/22 by 3 pm | 3D imaging unit, invoice 90317 | INV 90317 SERIAL DX9-1147 | S1 |
| WQ-26-1853 | 05/21/2026 09:35 | Bearden | In person | 0059124-10 | Adam Morgan | USD | 9200 | Ballyvaughan Summer Lets Ltd | Liffey Bank | LIFYIE2DXXX | IE18LIFY93241740881256 | Fri 5/22 | House rental, two weeks in July | BOOKING BV-1903 MORGAN | AM |
| WQ-26-1854 | 05/21/2026 10:05 | Burlington | In person (agent) | 0012986-10 | Russell Porter | USD | 41300 | Laurel Fork Senior Living LLC | First Holston Bank | 064212782 | 7002090317 | Fri 5/22 | Care account balance, resident 3114 | RESIDENT 3114 | KW as agent for RP |
| WQ-26-1855 | 05/21/2026 10:40 | Downtown | In person | 0075533-20 | Third Creek Brewing Co LLC | EUR | 48600 | Frankenfeld Behaelterbau GmbH | Westfranken Bank | WESFDE3BXXX | DE09701905100048213390 | Fri 5/22 | Fermenter tanks, 2nd milestone, RE-20261184 | RE-20261184 2. MILESTONE | S1 |
| WQ-26-1856 | 05/21/2026 11:15 | Downtown | In person | 0066051-20 | Knox Youth Symphony Foundation Inc | USD | 125000 | Bristlecone Securities LLC | Atlantic Commerce Bank | 026043740 | 6600127741 | Fri 5/22 | Endowment transfer, FFC Knox Youth Symphony Fdn BSX-40817 | FFC KNOX YOUTH SYMPHONY FDN BSX-40817 | S1 S2 |
| WQ-26-1857 | 05/21/2026 12:30 | Fountain City | Phone + e-sign | 0061177-10 | Austin King | USD | 146900 | Tellico Abstract &amp; Title LLC Escrow | Gulf Palms National Bank | 063137761 | 7710046295 | Fri 5/22 by 1:30, closing at 2 | Cash to close, 77 Hemlock Bluff Rd | FILE TAT-26-0611 KING 77 HEMLOCK BLUFF RD | AK |
| WQ-26-1858 | 05/21/2026 13:05 | Halls | Phone + e-sign | 0029117-20 | Halls Crossroads Farm Cooperative | USD | 95000 | Prairie Gate Clearing LLC Customer Segregated Funds | Wacker Street Trust Bank | 071984582 | 2290045518 | Fri 5/22 by 3 pm | Margin call, acct PG-71182 | MARGIN CALL 05/21/2026 | S2 |
| WQ-26-1859 | 05/21/2026 13:50 | Bearden | In person | 0073388-20 | Norwood Veterinary Properties LLC | USD | 276418 | Pellissippi Commerce Bank Loan Payoff Dept | Pellissippi Commerce Bank | 064280743 | 9900000417 | Fri 5/22 by 2 pm | Payoff loan 5518830 | PAYOFF LOAN 5518830 NORWOOD VET PROP | S1 |
| WQ-26-1860 | 05/21/2026 14:15 | Online | Business online | 0070418-20 | Fort Loudoun Marine Services Inc | USD | 44900 | Orion Marine Fuels LLC | Tennessee River Bank | 064271066 | 6120084471 | Fri 5/22 | Invoice 11862, fuel for holiday weekend | INV 11862 | S1 |
| WQ-26-1861 | 05/21/2026 15:10 | Online | Business online | 0075533-20 | Third Creek Brewing Co LLC | USD | 31870 | Yakima Hop Exchange Inc | Cascade Growers Bank | 125119180 | 118820463 | Fri 5/22 | Invoice 22817 | INV 22817 | S2 |
| WQ-26-1862 | 05/21/2026 16:20 | Island Home | In person | 0064809-20 | Island Home Montessori School | USD | 18940 | Playcraft Structures Inc | Craggy Gardens Bank | 053171957 | 4402218973 | Fri 5/22 | Playground deposit, order PS-6620 | ORDER PS-6620 DEPOSIT | S2 |

… (more columns in the original file)

**Sheet: Callback log**

| Callback log, 05/19 to 05/21/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Request | When | By | Called | Number dialed | Reached | Number from | Result |
| WQ-26-1841 | 05/19/2026 11:52 | MSR 138 | Member | 865-555-0104 | S1 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1843 | 05/19/2026 15:58 | MSR 142 | Member | 865-555-0112 | S1 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1844 | 05/20/2026 09:40 | MSR 117 | Payee | 865-555-0182 | Closing desk | Our payee list | Account last four 8827 and file number confirmed |
| WQ-26-1845 | 05/20/2026 10:20 | MSR 142 | Member | 865-555-0170 | S2 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1848 | 05/20/2026 15:50 | MSR 138 | Member | 865-555-0178 | S1 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1848 | 05/20/2026 16:05 | MSR 138 | Payee | None found |   | No listing found | Skipped, member says they are reachable by email only |
| WQ-26-1849 | 05/20/2026 17:02 | MSR 104 | Payee | 423-555-0153 | Office | Looked up | Account and contract number confirmed |
| WQ-26-1850 | 05/21/2026 08:44 | MSR 125 | Member | 865-555-0170 | S1 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1852 | 05/21/2026 09:31 | MSR 142 | Payee | 770-555-0184 | Accounts receivable | Looked up | Account, invoice and 3 pm deadline confirmed |
| WQ-26-1853 | 05/21/2026 09:58 | MSR 104 | Payee | 353 65 555 0142 | Owner | Looked up | IBAN and booking confirmed |
| WQ-26-1854 | 05/21/2026 10:22 | MSR 109 | Payee | 423-555-0139 | Business office | Looked up | Account and balance confirmed. Asked us to give the family their best. |
| WQ-26-1856 | 05/21/2026 11:34 | MSR 117 | Payee | 212-555-0160 | Client service | Looked up | Account and further credit confirmed |
| WQ-26-1857 | 05/21/2026 12:41 | MSR 125 | Member | 865-555-0117 | Member | Core | Amount, payee and account read back and confirmed |
| WQ-26-1857 | 05/21/2026 12:48 | MSR 125 | Payee | 813-555-0146 | Closing desk | Instruction sheet | New bank and account confirmed, picked up first ring |
| WQ-26-1858 | 05/21/2026 13:22 | MSR 109 | Member | 865-555-0156 | S2 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1859 | 05/21/2026 14:08 | MSR 125 | Payee | 865-555-0190 | Loan servicing | Looked up | Account and payoff amount confirmed |
| WQ-26-1860 | 05/21/2026 14:31 | MSR 138 | Member | 865-555-0170 | S1 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1861 | 05/21/2026 15:26 | MSR 104 | Member | 865-555-0149 | S2 | Core | Amount, payee and account read back and confirmed |
| WQ-26-1862 | 05/21/2026 16:35 | MSR 138 | Payee | 828-555-0157 | Orders | Looked up | Account and deposit amount confirmed |

## wire\_request\_packet\_0522.pdf

[Open the file](inputs/wire_request_packet_0522.pdf) · PDF, 418 KB

```
--- page 1 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1841
Received
05/19/2026  11:20
Branch / desk
Western Ave
Channel
Dropped at branch
1. Member
Member name on account
Sequatchie Street Baptist Church
Account
0033470-20
Phone on request
865-555-0104
Address
2740 Sequatchie St, Knoxville TN 37921
Account type
Business - unincorporated religious
2. Wire
Amount
28,750.00
Currency to send
USD
Member says it is needed by
Fri 5/22, close of business
Purpose
Summer mission team, 2nd half
3. Payee
Payee name
Southern Highlands Mission Board
Payee address
410 Friendly Ave, Greensboro, NC, 27401, US
Payee bank
Piedmont Fidelity Bank, Greensboro NC
Bank ABA or SWIFT/BIC
053903866
Payee account / IBAN / CLABE
5520017734
Bank-to-bank or further credit
Reference to payee
SEQ ST BAPTIST SUMMER TEAM 2ND HALF
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
S1, Pastor
Date 05/19/2026
S2, Treasurer
Date 05/19/2026
5. Credit union use
Screening
Run, see log
Callback
See log
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 138
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1841

--- page 2 of 49 ---
WQ-26-1841 attachment
Southern Highlands Mission Board
410 Friendly Ave, Greensboro NC 27401 336-555-0128
May 8, 2026
Sequatchie Street Baptist Church
2740 Sequatchie St, Knoxville TN 37921
Re: Summer team, 14 travelers, June 13 to 24
Dear friends,
Thank you for the first half, which reached us in March. The second half, $28,750.00, is due Friday, May 22. We ticket
the whole group that evening and the fare we are holding lapses at midnight.
Bank
Piedmont Fidelity Bank, Greensboro NC
ABA (wires)
053903866
Account name
Southern Highlands Mission Board
Account
5520017734
Reference
SEQ ST BAPTIST SUMMER TEAM 2ND HALF
With gratitude,
Team Travel Coordinator

--- page 3 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1842
Received
05/19/2026  14:05
Branch / desk
Fountain City
Channel
In person
1. Member
Member name on account
Edward Little
Account
0007742-10
Phone on request
865-555-0163
Address
609 Chickamauga Ave, Knoxville TN 37917
Account type
Individual share draft
2. Wire
Amount
62,000.00
Currency to send
USD
Member says it is needed by
Fri 5/22
Purpose
Annual installment, unit 31
3. Payee
Payee name
Verde Ranch Life Estates LLC
Payee address
8800 N Camino Verde, Tucson, AZ, 85743, US
Payee bank
Saguaro State Bank, Tucson AZ
Bank ABA or SWIFT/BIC
122127858
Payee account / IBAN / CLABE
204466180
Bank-to-bank or further credit
Reference to payee
LITTLE UNIT 31 INSTALLMENT 4 OF 6
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
Edward Little
Date 05/19/2026
5. Credit union use
Screening
Run, see log
Callback
In person, ID checked
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 122
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1842

--- page 4 of 49 ---
WQ-26-1842 attachment
Verde Ranch Life Estates LLC
8800 N Camino Verde, Tucson AZ 85743 520-555-0171
Reservation and Installment Agreement: Unit 31
Page 4 of 11. Purchaser: Edward Little, Knoxville, Tennessee. Agreement date May 22, 2023.
6. Purchase price and installments
Purchaser shall pay the entrance price of $372,000.00 in six equal annual installments, each received in the account
below on or before the due date:
No.
Due
Amount
Status at 05/01/2026
1
05/22/2023
62,000.00
Paid 05/22/2023
2
05/22/2024
62,000.00
Paid 05/21/2024
3
05/22/2025
62,000.00
Paid 05/22/2025
4
05/22/2026
62,000.00
Open
5
05/21/2027
62,000.00
Not due
6
05/22/2028
62,000.00
Not due
6.2 Time is of the essence. There is no grace period. If an installment is not received on its due date the reservation
lapses, the unit returns to inventory, and installments already paid are refunded less a withdrawal charge of ten percent
(10%) of the sums paid.
6.3 Payment by wire only:
Bank
Saguaro State Bank, Tucson AZ
ABA
122127858
Account
204466180, Verde Ranch Life Estates LLC
Reference
LITTLE UNIT 31 INSTALLMENT 4 OF 6
Edward Little, Purchaser
for Verde Ranch Life Estates LLC

--- page 5 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1843
Received
05/19/2026  15:40
Branch / desk
Wire desk
Channel
Standing template T-017
1. Member
Member name on account
Tri-County Freight Brokers Inc
Account
0071640-20
Phone on request
865-555-0112
Address
4100 Papermill Dr Ste 210, Knoxville TN 37909
Account type
Business - corporation
2. Wire
Amount
64,210.55
Currency to send
USD
Member says it is needed by
Fri 5/22
Purpose
Weekly line paydown
3. Payee
Payee name
Keystone Receivables Finance LLC
Payee address
600 Grant St Fl 22, Pittsburgh, PA, 15219, US
Payee bank
Allegheny Merchants Bank, Pittsburgh PA
Bank ABA or SWIFT/BIC
043360794
Payee account / IBAN / CLABE
8830046127
Bank-to-bank or further credit
Reference to payee
TRI-COUNTY FREIGHT CLIENT 2217 PAYDOWN 05/22
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
S1, President
Date 05/19/2026
5. Credit union use
Screening
Run, see log
Callback
See log
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 142
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1843

--- page 6 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1844
Received
05/20/2026  09:15
Branch / desk
Downtown
Channel
In person
1. Member
Member name on account
Kathryn Watson
Account
0048213-10
Phone on request
865-555-0142
Address
1127 Luttrell St, Knoxville TN 37917
Account type
Individual share draft
2. Wire
Amount
218,450.00
Currency to send
USD
Member says it is needed by
Fri 5/22 by 10:30, closing at 11
Purpose
Cash to close, 418 Pine Ridge Ct
3. Payee
Payee name
Tellico Abstract & Title LLC Escrow Account
Payee address
302 Grove St, Loudon, TN, 37774, US
Payee bank
Citizens & Planters Bank, Loudon TN
Bank ABA or SWIFT/BIC
064209546
Payee account / IBAN / CLABE
3300418827
Bank-to-bank or further credit
Reference to payee
FILE TAT-26-0583 WATSON 418 PINE RIDGE CT
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
Kathryn Watson
Date 05/20/2026
5. Credit union use
Screening
Run, see log
Callback
In person, ID checked
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 117
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1844

--- page 7 of 49 ---
WQ-26-1844 attachment
Tellico Abstract & Title LLC
302 Grove St, Loudon TN 37774
Closing desk 865-555-0182 closings@tellicoabstract.com
Incoming Wire Instructions
File
TAT-26-0583
Buyer
Kathryn Watson
Property
418 Pine Ridge Ct, Lenoir City TN 37772
Closing
Friday, May 22, 2026, 11:00 am, our Loudon office
Cash to close
$218,450.00
Bank
Citizens & Planters Bank, Loudon TN
ABA
064209546
Account name
Tellico Abstract & Title LLC Escrow Account
Account
3300418827
Reference
FILE TAT-26-0583 WATSON 418 PINE RIDGE CT
Funds must be in our escrow account and confirmed by 10:30 am for an 11:00 am signing. The sellers are handing
over keys at the table and have their own closing at 3.
Our wire instructions do not change. We will never email you new ones. If you get a message saying otherwise, call
the closing desk at the number above before you send anything.
Handed to buyer at our office May 19, 2026.

--- page 8 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1845
Received
05/20/2026  09:52
Branch / desk
Online
Channel
Business online
1. Member
Member name on account
Fort Loudoun Marine Services Inc
Account
0070418-20
Phone on request
865-555-0170
Address
2890 Alcoa Hwy, Knoxville TN 37920
Account type
Business - corporation
2. Wire
Amount
187,300.00
Currency to send
USD
Member says it is needed by
Fri 5/22 - MUST GO, PAYROLL!!
Purpose
Payroll funding, client 60418
3. Payee
Payee name
PayBridge Payroll Services Inc Client Funds
Payee address
233 N Wells St Ste 900, Chicago, IL, 60606, US
Payee bank
Lakeshore Merchants Bank, Chicago IL
Bank ABA or SWIFT/BIC
071904698
Payee account / IBAN / CLABE
1100732298
Bank-to-bank or further credit
Reference to payee
CLIENT 60418 PAY DATE 05/28/2026
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
S2, Controller
Date 05/20/2026
5. Credit union use
Screening
Run, see log
Callback
See log
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 142
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1845

--- page 9 of 49 ---
WQ-26-1845 attachment
PayBridge Payroll Services Inc
233 N Wells St Ste 900, Chicago IL 60606 Client Funding 312-555-0119
Funding Notice
Client
60418 Fort Loudoun Marine Services Inc
Pay group
Biweekly hourly and salaried, 71 employees
Period
05/10/2026 to 05/23/2026
Pay date
Thursday, May 28, 2026
Total to fund
$187,300.00 (net pay 131,846.12; taxes 47,209.60; garnishments and fees 8,244.28)
Wire funds must reach the client funds account by 3:00 pm Eastern two banking days before the pay date. Direct
deposit files go out that evening. Funds received early are held without interest.
Bank
Lakeshore Merchants Bank, Chicago IL
ABA
071904698
Account name
PayBridge Payroll Services Inc Client Funds
Account
1100732298
Reference
CLIENT 60418 PAY DATE 05/28/2026
Notice generated 05/20/2026 08:02

--- page 10 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1846
Received
05/20/2026  10:30
Branch / desk
Downtown
Channel
In person
1. Member
Member name on account
Old City Tile & Stone LLC
Account
0074902-20
Phone on request
865-555-0126
Address
131 E Jackson Ave, Knoxville TN 37915
Account type
Business - LLC
2. Wire
Amount
37,480.00
Currency to send
USD
Member says it is needed by
Fri 5/22
Purpose
Invoice PT-2604, container release
3. Payee
Payee name
Pisos y Azulejos Tlaquepaque SA de CV
Payee address
Av Juarez 1180, San Pedro Tlaquepaque, JAL, 45500, MX
Payee bank
Banco Jalisco del Comercio, Guadalajara MX
Bank ABA or SWIFT/BIC
BJALMXMMXXX
Payee account / IBAN / CLABE
159320001847632502
Bank-to-bank or further credit
Reference to payee
INV PT-2604
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
S2, Office manager
Date 05/20/2026
5. Credit union use
Screening
Run, see log
Callback
In person, ID checked
Wire fee
50.00
Remittance disclosure
N/A - business
Taken by
MSR 142
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1846

--- page 11 of 49 ---
WQ-26-1846 attachment
Pisos y Azulejos Tlaquepaque SA de CV
Av Juarez 1180, San Pedro Tlaquepaque, Jalisco 45500, Mexico
ventas@pisostlaquepaque.mx
Factura proforma / Proforma invoice PT-2604
Cliente / Customer
Old City Tile & Stone LLC, 131 E Jackson Ave, Knoxville TN 37915 USA
Fecha / Date
12 May 2026
Contenedor / Container
TLQU 418220-7, Port of Savannah
Condiciones / Terms
Container released when the wire is received. Free time at the port ends Friday 22 May;
storage is USD 185 a day after that.
Description
Qty
Unit
Amount
Saltillo tile 12x12, sealed (m2)
1,240
16.50
20,460.00
Talavera deco 4x4 (pcs)
9,200
1.15
10,580.00
Cantera coping (lineal m)
280
23.00
6,440.00
Total: USD 37,480.00
Datos bancarios / Bank details (pago en USD)
Banco / Bank
Banco Jalisco del Comercio, Guadalajara
SWIFT
BJALMXMMXXX
CLABE
159320001847362502
Beneficiario / Payee
Pisos y Azulejos Tlaquepaque SA de CV
Referencia
INV PT-2604

--- page 12 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1847
Received
05/20/2026  11:10
Branch / desk
Downtown
Channel
In person
1. Member
Member name on account
Sharps Ridge Holdings LLC
Account
0072265-20
Phone on request
865-555-0135
Address
1415 N Broadway Ste 2, Knoxville TN 37917
Account type
Business - LLC
2. Wire
Amount
352,750.00
Currency to send
USD
Member says it is needed by
Fri 5/22, noon Crossville time
Purpose
Balance due at closing, 1190 Genesis Rd
3. Payee
Payee name
Cumberland Plateau Title & Escrow LLC
Payee address
47 N Main St, Crossville, TN, 38555, US
Payee bank
Bank of Crab Orchard, Crab Orchard TN
Bank ABA or SWIFT/BIC
064241494
Payee account / IBAN / CLABE
60018842
Bank-to-bank or further credit
Reference to payee
FILE CPT-2231 SHARPS RIDGE 1190 GENESIS RD
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
S1, Manager
Date 05/20/2026
S2, Manager
Date 05/20/2026
5. Credit union use
Screening
Run, see log
Callback
In person, ID checked
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 142
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1847

--- page 13 of 49 ---
WQ-26-1847 attachment
Cumberland Plateau Title & Escrow LLC
47 N Main St, Crossville TN 38555 931-555-0136
Wire instructions for buyer funds
File
CPT-2231
Buyer
Sharps Ridge Holdings LLC
Property
1190 Genesis Rd, Crossville (9-bay service building)
Closing
Friday, May 22, 2026, 1:30 pm Central
Balance due from buyer
$352,750.00, good funds by 12:00 noon Central
Our escrow bank does not take wires direct. Please send as follows:
Receiving bank
Midsouth Bankers Bank, Nashville
Receiving bank ABA
064059165
Beneficiary bank
Bank of Crab Orchard, ABA 064241494
Beneficiary
Cumberland Plateau Title & Escrow LLC
Account
60018842
Reference
FILE CPT-2231 SHARPS RIDGE 1190 GENESIS RD
Wires that arrive without the file number are slow to find. Our office closes at 3:00 pm Central Friday and reopens
Tuesday.

--- page 14 of 49 ---
WQ-26-1847 attachment
Volunteer Exchange Services Inc
Qualified Intermediary 1111 Northshore Dr, Knoxville TN 37919 865-555-0198
May 18, 2026
Sharps Ridge Holdings LLC
1415 N Broadway Ste 2, Knoxville TN 37917
Re: Exchange VES-25-118, replacement property at 1190 Genesis Rd, Crossville
This confirms where things stand on your Section 1031 exchange:
Relinquished property
4470 Rutledge Pike, transferred November 24, 2025
Identification
Received January 6, 2026. One property: 1190 Genesis Rd
Exchange period ends
May 23, 2026
Exchange funds we hold
$611,208.44, going to the closing agent from us on May 22
Cash you add at closing
$352,750.00, from your own account
Your 2025 return is on extension, so the earlier return-date cutoff does not apply. Please let us know the closing has
recorded.
Sincerely,
Exchange Coordinator

--- page 15 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1848
Received
05/20/2026  15:25
Branch / desk
Halls
Channel
Secure message
1. Member
Member name on account
Blue Heron Estate Liquidators LLC
Account
0081906-20
Phone on request
865-555-0178
Address
7114 Maynardville Pike, Knoxville TN 37918
Account type
Business - LLC
2. Wire
Amount
89,000.00
Currency to send
USD
Member says it is needed by
Fri 5/22, shipper is waiting
Purpose
Freight and customs, estate lot 77
3. Payee
Payee name
Crestline Freight & Customs LLC
Payee address
9402 Wallisville Rd, Houston, TX, 77013, US
Payee bank
Rio Brazos Bank, Houston TX
Bank ABA or SWIFT/BIC
113125908
Payee account / IBAN / CLABE
4471902836
Bank-to-bank or further credit
Reference to payee
LOT 77 FREIGHT
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
S1, Sole member
Date 05/20/2026
5. Credit union use
Screening
Run, see log
Callback
See log
Wire fee
25.00
Remittance disclosure
Domestic
Taken by
MSR 138
Attach supporting documents behind this page. Scan to the Wire Desk queue the same day.
WQ-26-1848

--- page 16 of 49 ---
WQ-26-1848 attachment
From: procurement@hallbrook-interiors.com
To: blueheronestates@mailbox.com
Date: Monday, May 18, 2026 7:44 PM
Subject: RE: RE: Steinway and dining set, lot 77
Good evening,
Very happy with the pictures. As discussed the price for the piano and the dining set is $7,500 and I will not
argue about it.
My office has issued one bank check for $96,500 to keep it simple, as our accounts department can only do
one payment for each project. It covers your price, the specialist movers, crating and customs for the other
rooms we are furnishing. When it has cleared your bank please forward $89,000 to our movers by wire and
keep the rest for your trouble.
Movers
Crestline Freight & Customs LLC, 9402 Wallisville Rd, Houston TX 77013
Bank
Rio Brazos Bank, Houston TX, ABA 113125908
Account
4471902836
Note
LOT 77 FREIGHT
The truck cannot be booked until they have the wire so please do it as soon as the bank shows the money. I
am traveling and email is best.
Kind regards,
Hallbrook Interiors, Purchasing

--- page 17 of 49 ---


--- page 18 of 49 ---
Marble City Community Credit Union
Outgoing Wire Transfer Request
Form DO-14  rev 09/2025
Request no.
WQ-26-1849
Received
05/20/2026  16:45
Branch / desk
Wire desk
Channel
In person
1. Member
Member name on account
Sergio Marquez
Account
0055340-10
Phone on request
865-555-0188
Address
3716 Fountain Park Blvd, Knoxville TN 37917
Account type
Individual share draft (EMPLOYEE)
2. Wire
Amount
58,000.00
Currency to send
USD
Member says it is needed by
Fri 5/22, crew starts Sat
Purpose
Roof and gutters, contract deposit and materials
3. Payee
Payee name
Ridgeline Roofing & Exteriors LLC
Payee address
2207 Fort Henry Dr, Kingsport, TN, 37664, US
Payee bank
First Holston Bank, Kingsport TN
Bank ABA or SWIFT/BIC
064212782
Payee account / IBAN / CLABE
7002218846
Bank-to-bank or further credit
Reference to payee
MARQUEZ CONTRACT R-3318
4. Member authorization
I authorize the credit union to send this wire and to charge the amount and the wire fee to the account above. I understand payment may be made
on the account number alone even if it names someone other than the payee. Business signers are identified on this form by signature card ID.
Sergio Marquez
Date 05/20/2026
5. Credit union use
Screening
Run, see log

… (the rest is in the original file)
```
