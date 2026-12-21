# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_new\_account\_luz.eml

[Open the file](inputs/FW_new_account_luz.eml) · email, 1 KB

```
From: Willie Gilbert <willie@saltwashriver.com>
To: Payroll Desk <payroll@unaweepemployer.com>
Date: Wed, 25 Mar 2026 06:58:40 -0600
Subject: FW: new account

This came in from Luz last night. Can you swap it when you do hers? The form in
her packet has the old account.

Willie

-----Original Message-----
From: Luz Wright <luz.wright@westslope-mail.com>
Sent: Tuesday, March 24, 2026 10:47 PM
To: Willie Gilbert <willie@saltwashriver.com>
Subject: new account

Hi Willie,

I have changed my bank and need my direct deposit to go to the new account
before the first payroll. The old one is being closed this week so please make
sure it is updated right away.

Bank: Meridian Pay
Routing: 084107259
Account: 5590028173346
Type: checking

I have a new phone as well so email is the best way to reach me for now.
Please let me know when it is done.

Thank you,
Luz Wright
```

## NetComp\_load\_guide\_v7.docx

[Open the file](inputs/NetComp_load_guide_v7.docx) · Word document, 40 KB

**Unaweep Employer Services, Inc.**

**New person load guide for NetComp**

Payroll Operations. Version 7, January 14, 2026. Owner: Winona Wang, Payroll Manager.

#### 1. What this is for

This guide says how to fill in the load workbook when a client sends us paperwork for new people. The workbook has one sheet for each NetComp table, plus OpenItems. NetComp reads the first five sheets and creates the records. OpenItems is read by Sean Hamilton and by whoever picks the batch up after you.

We are the employer of record for about 2,600 people at 143 client companies. One set of forms, one W-2, one employer number. What you type here is what gets withheld, deposited and reported.

#### 2. Imports

Sean imports on Fridays at noon. A payday also gets one late import, at noon on the Thursday of the week before it. For the April 10 payday the two that count are Friday, March 27 and Thursday, April 2. Someone who misses both is not paid on April 10. For the April 24 payday the last import is Thursday, April 16.

NetComp imports what it is given. It checks that a code is on the list and that a field has the right number of characters. It does not check anything against the law, the paperwork or common sense.

#### 3. Loaded or on hold

Everyone in the batch is either LOADED or on HOLD. A person on HOLD has no row on the first five sheets and gets a line on OpenItems. NetComp has no half-way state: on HOLD means no record and no pay. A person can be LOADED and still have things open. List every open thing on OpenItems, one line each, with what you loaded in the meantime.

#### 4. Which paper wins

The signed offer letter wins over the client's roster for pay, start date, job and where the person works. A later change in writing from the client's authorized contact wins over the letter. The roster is only there to tell you who to expect.

Pay rates belong to the client. If a rate needs to change, the client has to agree in writing. If you have to load a rate that is different from the letter in the meantime, put it on OpenItems.

#### 5. Person numbers

One human being has one person number, for good, across every client. Look in the search extract before you give out a new one.

| **Action** | **When**                                                                                                                                            |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| HIRE       | Never been in NetComp. Give the next free number.                                                                                                   |
| REHIRE     | Has been in NetComp, at any client, and is not active now. Keep the old number.                                                                     |
| ADDJOB     | Active in NetComp now at another client. Keep the number. Fill in every sheet as usual; NetComp adds the job and replaces the tax and deposit rows. |

The next free number is U118206. Give numbers out in order of hire date, then legal last name, then first name. Do not give a number to someone on HOLD.

#### 6. Person sheet

| **Field**                         | **What goes in**                                                                                                                                                                                              |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| legal_last, legal_first, legal_mi | The name the W-2 will be issued in. Leave legal_mi blank if there is none.                                                                                                                                    |
| preferred_first                   | Only if it is different from legal_first.                                                                                                                                                                     |
| ssn                               | Nine digits with dashes. NetComp will not take a blank. 000-00-0000 is the placeholder when we do not have a number; payroll runs normally with it and the number is added later.                             |
| dob, hire_date                    | yyyy-mm-dd. hire_date is the first day of work for pay in this stretch of employment.                                                                                                                         |
| addr1 to phone                    | Home address from the Form W-4. Phone from the Form I-9 if there is one.                                                                                                                                      |
| nhr_report                        | Y if this person has to go on the state new hire report, otherwise N. We file under Unaweep's own employer number.                                                                                            |
| nhr_state                         | The state we report to. We file in each state separately; we have not signed up to report everyone to one state. Blank if nhr_report is N.                                                                    |
| nhr_due                           | Last day to report. Count calendar days and do not move it for weekends. Blank if nhr_report is N.                                                                                                            |
| i9_code                           | C: the I-9 is in order as it stands. R: in order for now on a receipt, the real document still has to be shown. E: no new form, we are relying on an earlier I-9. O: not in order, something has to be fixed. |
| i9_followup                       | The date by which someone has to look at this person's I-9 documents again. Blank if nobody ever has to, and blank for code O (put the date on OpenItems).                                                    |
| sick_open_bal                     | Paid sick hours the person starts with. 0 if none.                                                                                                                                                            |

#### 7. Job sheet

| **Field**                           | **What goes in**                                                                                         |
|-------------------------------------|----------------------------------------------------------------------------------------------------------|
| client_no, site, job_code, wc_class | From the client service profile. The site is the place the person reports to, not who supervises them.   |
| pay_type, rate                      | H and the hourly rate, or S and the salary for one pay period.                                           |
| flsa                                | N: gets overtime. E: exempt. S with N is allowed; NetComp then asks for hours.                           |
| tip_credit                          | Y if the hourly rate relies on a tip credit.                                                             |
| first_pay_date                      | The first payday that covers the person's hire date. See the pay calendar in the client service profile. |

#### 8. Tax sheet

One row per person.

| **Field**               | **What goes in**                                                                                                                                                                                                                                                               |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| w4_basis                | FILED: loaded from the W-4 in the packet. DEFAULT: we cannot use the W-4 in the packet, or there is none, and this is what we load until we get a good one.                                                                                                                    |
| fed_status              | S single or married filing separately, M married filing jointly, H head of household.                                                                                                                                                                                          |
| step2_box to step4c_amt | As on the W-4. 0 for an amount left blank.                                                                                                                                                                                                                                     |
| fed_exempt              | Y if the person is exempt from federal income tax withholding.                                                                                                                                                                                                                 |
| nra_addback             | Y turns on the extra amount that IRS Publication 15-T adds to a nonresident alien's wages before income tax is worked out.                                                                                                                                                     |
| fica_exempt             | Y turns off Social Security and Medicare, employee and employer halves.                                                                                                                                                                                                        |
| sit_work                | The state or states where the work is done. CO, UT or CO+UT. For CO+UT, hours are tagged by state on the timesheet.                                                                                                                                                            |
| sit_res                 | CO for a Colorado resident who does any work in Utah. NetComp works out Colorado tax on the Utah wages and takes off what was withheld for Utah. Otherwise blank. A Utah resident who works in Colorado is blank: Utah does not ask us for more once Colorado tax is withheld. |
| co_line2, co_line3      | Lines 2 and 3 of a Colorado DR 0004, for anyone with Colorado withholding who gave us one. If there is no DR 0004, or no Colorado withholding, leave both blank. NetComp then works from the federal rows.                                                                     |
| ui_state                | State for unemployment insurance. One state only, including for someone who works in two.                                                                                                                                                                                      |
| co_famli                | Y turns on the Colorado FAMLI premium. It goes by the same test as unemployment insurance.                                                                                                                                                                                     |
| local_tax               | NONE, or the code for a city occupational privilege tax: DENOPT Denver, GLNOPT Glendale, GVLOPT Greenwood Village, SHROPT Sheridan.                                                                                                                                            |

#### 9. Deposit sheet

One row per account, in the order the money should be split. NetComp sends a prenote by itself.

| **Field**               | **What goes in**                                                                                                            |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| seq                     | 1, 2, 3.                                                                                                                    |
| method                  | ACH, or CHK for a paper check. With CHK there is one row and the rest of it is blank.                                       |
| routing, account        | Digits only.                                                                                                                |
| acct_type               | C checking, S savings.                                                                                                      |
| split_type, split_value | AMT and dollars, PCT and percent, or REM for whatever is left (split_value blank). The last row for a person is always REM. |

Nobody has to have direct deposit. A paper check is always available and goes to the worksite the day before payday.

#### 10. Deduct sheet

Codes are in the client service profile. Load a deduction only with the employee's signed authorization in the packet. goal_amount is the total to collect for something that gets paid off, otherwise blank.

#### 11. OpenItems sheet

| **Field**                            | **What goes in**                                                            |
|--------------------------------------|-----------------------------------------------------------------------------|
| name, load_status                    | Name as on the roster. LOADED or HOLD.                                      |
| topic                                | A word or two: W-4, I-9, SSN, pay rate, bank, and so on.                    |
| what_we_found                        | What is on the paper.                                                       |
| how_loaded_meanwhile                 | What you put in the workbook until it is sorted out. "Not loaded" for HOLD. |
| what_is_needed, from_whom, needed_by | What will close it, who has to give it to us and the date.                  |

Questions about this guide go to Winona Wang at winona.wang@unaweepemployer.com.

## NetComp\_load\_template\_v7.xlsx

[Open the file](inputs/NetComp_load_template_v7.xlsx) · Excel workbook, 16 KB

**Sheet: Person**

| emp\_id | action | legal\_last | legal\_first | legal\_mi | preferred\_first | ssn | dob | addr1 | city | state | zip | phone | hire\_date | nhr\_report | nhr\_state |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Job**

| emp\_id | client\_no | site | job\_code | wc\_class | pay\_type | rate | flsa | tip\_credit | first\_pay\_date |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: Tax**

| emp\_id | w4\_basis | fed\_status | step2\_box | step3\_amt | step4a\_amt | step4b\_amt | step4c\_amt | fed\_exempt | nra\_addback | fica\_exempt | sit\_work | sit\_res | co\_line2 | co\_line3 | ui\_state |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Deposit**

| emp\_id | seq | method | routing | account | acct\_type | split\_type | split\_value |
|---|---|---|---|---|---|---|---|

**Sheet: Deduct**

| emp\_id | ded\_code | amount\_per\_pay | first\_pay\_date | goal\_amount |
|---|---|---|---|---|

**Sheet: OpenItems**

| name | load\_status | topic | what\_we\_found | how\_loaded\_meanwhile | what\_is\_needed | from\_whom | needed\_by |
|---|---|---|---|---|---|---|---|

**Sheet: Codes**

| action | yes\_no | i9\_code | site | job\_code | pay\_type | flsa | w4\_basis | fed\_status | sit\_work | state | local\_tax | method | acct\_type | split\_type | ded\_code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HIRE | Y | C | FRU | SITEMG | H | N | FILED | S | CO | CO | NONE | ACH | C | AMT | HOUSB |
| REHIRE | N | R | GJT | GUIDE1 | S | E | DEFAULT | M | UT | UT | DENOPT | CHK | S | PCT | HOUSP |
| ADDJOB |   | O | MOA | GUIDE2 |   |   |   | H | CO+UT |   | GLNOPT |   |   | REM | GEAR |
|   |   | E | LOD | SHUTTL |   |   |   |   |   |   | GVLOPT |   |   |   |   |
|   |   |   |   | WHSE |   |   |   |   |   |   | SHROPT |   |   |   |   |
|   |   |   |   | RESV |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | RESVR |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | BKSYS |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | INTERN |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | SERVER |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | BUSSER |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | COOK |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | TAPLD |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | HOSPTR |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | HSKP |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | MAINT |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## RE\_couple\_changes\_0320.eml

[Open the file](inputs/RE_couple_changes_0320.eml) · email, 1 KB

```
From: Sean Hamilton <sean.hamilton@unaweepemployer.com>
To: Willie Gilbert <willie@saltwashriver.com>
Cc: Payroll Desk <payroll@unaweepemployer.com>
Date: Fri, 20 Mar 2026 16:41:08 -0600
Subject: RE: couple changes

Got it, Willie. I will leave this in the thread for whoever works your packets.

The load template is the same one as last spring (v7). Send it over with your
stuff and they will fill it in. I import Fridays at noon.

Sean

Sean Hamilton | Systems and Imports
Unaweep Employer Services, Inc. | Grand Junction, CO

-----Original Message-----
From: Willie Gilbert <willie@saltwashriver.com>
Sent: Friday, March 20, 2026 3:55 PM
To: Sean Hamilton <sean.hamilton@unaweepemployer.com>
Subject: couple changes

Hey Sean,

Couple of things since the letters went out

- Nicholas is going to $24 an hour from day one. He signed the 22.50 letter
  but I talked to him after, he is taking on the Westwater permits. Haven't
  redone the letter, this is me saying so in writing.
- Anders wants the private room after all, not a bunk. He filled in the form
  again so just use the one in his packet.
- Delia and Wayne both start Monday and can sign I-9s at their own sites from
  then on.

Think that's it for now. River is at 2,900 and coming up.

Willie
```

## client\_profile\_0417.pdf

[Open the file](inputs/client_profile_0417.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
Client service profile: 0417
Salt Wash River & Trail Co. Last reviewed February 12, 2026.
Who we deal with
Name
Role
Can authorize
Reach at
Willie Gilbert
Operations Manager
Pay, jobs, hires, everything
willie@saltwashriver.com,
970-555-0100
Delia Haddad
Moab Site Manager, from March
23, 2026
Moab timesheets and I-9s
delia@saltwashriver.com, 435-555-0102
Wayne Weber
Fruita Site Manager, from March
23, 2026
Fruita timesheets and I-9s
wayne@saltwashriver.com,
970-555-0103
The managers see timesheets. They do not see NetComp. Client reports go to Willie.
Sites
Code
Site
Address
FRU
Fruita boathouse and office. Remote office staff also sit here.
1390 Hwy 340, Fruita, CO 81521
GJT
Salt Wash Taproom & Cafe
418 Colorado Ave, Grand Junction, CO 81501
MOA
Moab boathouse
1120 S Main St, Moab, UT 84532
LOD
Cottonwood Camp
2650 Kane Creek Blvd, Moab, UT 84532
Job codes
Job code
Title
Comp class
SITEMG
Site manager
9016
GUIDE1
River guide I
9016
GUIDE2
River guide II (trip leader)
9016
SHUTTL
Shuttle driver
7382
WHSE
Warehouse and gear
8292
RESV
Reservations agent, office
8810
RESVR
Reservations agent, remote
8871
BKSYS
Booking systems analyst
8810
INTERN
Operations intern
8292
SERVER
Server
9082
BUSSER
Busser / host
9082
COOK
Cook / prep
9082
TAPLD
Taproom shift lead
9082
HOSPTR
Hospitality trainee
9052
HSKP
Housekeeping
9052
MAINT
Camp maintenance
9052

--- page 2 of 2 ---
Pay calendar
Every two weeks. The workweek runs Sunday to Saturday.
Period starts
Period ends
Payday
March 8, 2026
March 21, 2026
March 27, 2026
March 22, 2026
April 4, 2026
April 10, 2026
April 5, 2026
April 18, 2026
April 24, 2026
April 19, 2026
May 2, 2026
May 8, 2026
Pay practices
Servers are paid with a tip credit. Nobody else is. Guides' tips are their own business and are not counted toward wages.
Paid sick leave: the client gives what the law where the person works requires and nothing more. Unused hours are not paid out
when someone leaves. The balance at leaving is in the search extract.
Deductions set up for this client
Code
What it is
Each paycheck
Goal amount
HOUSB
Staff housing, shared bunk
$95.00
None
HOUSP
Staff housing, private room
$160.00
None
GEAR
Gear purchase plan
As on the form
Total on the form
Insurance and tax accounts
Colorado and Utah withholding and unemployment accounts are open under Unaweep. Colorado FAMLI is open under Unaweep.
The Denver occupational privilege tax account is open under Unaweep for other clients.
Health and retirement eligibility is handled by the benefits desk from the load. Nothing to enter.
```

## packets\_1\_fruita.pdf

[Open the file](inputs/packets_1_fruita.pdf) · PDF, 947 KB

```
--- page 1 of 64 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 10, 2026
Wayne D Weber
1148 Coulson St
Fruita, CO 81521
Hi Wayne,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Site manager
Where you report
Fruita boathouse and office
First day
Monday, March 23, 2026
Pay
$2,100.00 every two weeks (salary)
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
This is a salaried position at $54,600 a year, paid every other week at $2,100.00. It is exempt, so there is no overtime.
You run the Fruita boathouse day to day, build the trip schedule and supervise the guides, the warehouse and the
shuttle crew.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Wayne D Weber
Accepted
03/13/2026
Date

--- page 2 of 64 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Wayne D
Last name
Weber
(b) Social security number
522-63-8140
Address
1148 Coulson St
City or town, state, and ZIP code
Fruita, CO 81521
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
4,400
4,400
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
Wayne D Weber
03/18/2026
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 3 of 64 ---
DR 0004
COLORADO DEPARTMENT OF REVENUE
Tax.Colorado.gov
Colorado Employee Withholding Certificate
2026
This certificate is optional for employees. If you do not complete it, your employer will calculate your Colorado withholding from the
information on your IRS Form W-4. Completing this certificate lets you adjust the Colorado amount. It does not change your federal
withholding. Give the signed certificate to your employer; do not send it to the Department of Revenue.
Last Name
Weber
First Name
Wayne
MI
D
SSN
522-63-8140
Street Address
1148 Coulson St
City
Fruita
State
CO
ZIP
81521
1.
Worksheet used
Table 1
2.
Annual Withholding Allowance. Enter the amount from the worksheet for your filing status and
number of jobs.
$
32,000
3.
Additional Withholding. Enter any extra Colorado tax you want taken from each paycheck.
$
I declare under penalty of perjury in the second degree that the information on this certificate is true and correct.
Wayne D Weber
Signature of Employee
03/18/2026
Date (MM/DD/YY)

--- page 4 of 64 ---
Employment Eligibility Verification
Department of Homeland Security, U.S. Citizenship and Immigration Services
USCIS Form I-9
OMB No. 1615-0047
Expires 05/31/2027
Section 1. Employee Information and Attestation: Employees must complete and sign Section 1 no later than the first day of employment.
Last Name (Family Name)
Weber
First Name (Given Name)
Wayne
Middle Initial
D
Other Last Names Used (if any)
Address (Street Number and Name)
1148 Coulson St
City or Town
Fruita
State
CO
ZIP Code
81521
Date of Birth (mm/dd/yyyy)
11/02/1979
U.S. Social Security Number
522-63-8140
Employee's Email Address
wayne.weber@westslopemail.com
Employee's Telephone Number
970-555-0143
I am aware that federal law provides for imprisonment
and/or fines for false statements, or the use of false
documents. I attest, under penalty of perjury, that my
selection of the box attesting to my citizenship or
immigration status, is true and correct.
1. A citizen of the United States
2. A noncitizen national of the United States
3. A lawful permanent resident (USCIS or A-Number)
4. An alien authorized to work until (exp. date, if any)
If you check Item Number 4., enter one: USCIS A-Number / Form I-94 Admission No. / Foreign Passport No. and Country
Signature of Employee
Wayne D Weber
Today's Date (mm/dd/yyyy)
03/18/2026
Section 2. Employer Review and Verification
Employers or their authorized representative must complete and sign Section 2 within three business days after the employee's first day of employment, and must physically
examine, or examine consistent with an alternative procedure authorized by the Secretary of DHS, documentation from List A OR a combination of documentation from List B and
List C.
List A (Identity and Employment)
List B (Identity)
List C (Employment)
Document Title
Issuing Authority
Document Number (if any)
Expiration Date (if any)
U.S. passport
U.S. Dept. of State
A04417382
08/21/2031
Additional Information
Certification: I attest, under penalty of perjury, that (1) I have examined the documentation presented by the
above-named employee, (2) the above-listed documentation appears to be genuine and to relate to the employee
named, and (3) to the best of my knowledge, the employee is authorized to work in the United States.
First Day of Employment (mm/dd/yyyy)
03/23/2026
Last, First Name and Title of Employer or Auth. Rep.
Willie Gilbert, Operations Manager
Signature of Employer or Authorized Representative
Willie Gilbert
Today's Date (mm/dd/yyyy)
03/18/2026
Employer's Business or Organization Name
Unaweep Employer Services / Salt Wash River & Trail
Employer's Business or Organization Address
1390 Hwy 340, Fruita, CO 81521
Form I-9   Edition 01/20/25

--- page 5 of 64 ---


--- page 6 of 64 ---
UNAWEEP EMPLOYER SERVICES, INC.
Direct Deposit Authorization
Form UES-12 (rev. 09/24)
Employee name
Wayne D Weber
Worksite employer
Salt Wash River & Trail Co.
Fill in one line per account. Attach a voided check or a letter from the bank for each.
Bank or credit union
Routing number
Account number
Type
Amount, % or "rest"
Plateau Valley Credit Union
302177181
20418837
checking
all
I authorize Unaweep Employer Services, Inc. to deposit my pay to the account(s) above and, if a deposit is made in error, to reverse it.
This stays in force until I change it in writing on this form.
Wayne D Weber
Employee signature
03/18/2026
Date
WAYNE D WEBER
1148 Coulson St, Fruita, CO 81521
1231
DATE __________________
PAY TO THE
ORDER OF ______________________________________________________  $ ____________
________________________________________________________________  DOLLARS
Plateau Valley Credit Union
Fruita, CO
MEMO ____________________
______________________________
V O I D
|: 302177181 |:   20418837 ||’   1231

--- page 7 of 64 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 11, 2026
August J Tallman
2871 Elm Ave
Grand Junction, CO 81501
Hi Gus,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
River guide I
Where you report
Fruita boathouse and office
First day
Monday, March 23, 2026
Pay
$18.50 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Back on the boats for the season. Day trips on the Palisade to Grand Junction stretch and the Gunnison, all in
Colorado.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
August J Tallman
Accepted
03/14/2026
Date

--- page 8 of 64 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
August J
Last name
Tallman
(b) Social security number
521-88-3057
Address
2871 Elm Ave
City or town, state, and ZIP code
Grand Junction, CO 81501
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
3,500
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
August J Tallman
03/19/2026
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 9 of 64 ---
SALT WASH RIVER & TRAIL CO.
No new I-9 for Gus. We did one with him
when he first started, 3/18/24, should be in
your file. Willie

--- page 10 of 64 ---
UNAWEEP EMPLOYER SERVICES, INC.
Direct Deposit Authorization
Form UES-12 (rev. 09/24)
Employee name
August J Tallman
Worksite employer
Salt Wash River & Trail Co.
Fill in one line per account. Attach a voided check or a letter from the bank for each.
Bank or credit union
Routing number
Account number
Type
Amount, % or "rest"
High Desert Federal Credit Union
324379527
88193360
checking
all
I authorize Unaweep Employer Services, Inc. to deposit my pay to the account(s) above and, if a deposit is made in error, to reverse it.
This stays in force until I change it in writing on this form.
August J Tallman
Employee signature
03/19/2026
Date
AUGUST J TALLMAN
2871 Elm Ave, Grand Junction, CO 81501
1266
DATE __________________
PAY TO THE
ORDER OF ______________________________________________________  $ ____________
________________________________________________________________  DOLLARS
High Desert Federal Credit Union
Grand Junction, CO
MEMO ____________________
______________________________
V O I D
|: 324379527 |:   88193360 ||’   1266

--- page 11 of 64 ---
SALT WASH RIVER & TRAIL CO.
Gear purchase plan and payroll deduction authorization
Employee
August J Tallman
Item
Drysuit, staff price $240.00
Payments
6 payments of $40.00, one each paycheck
I am buying the item above for myself at the staff price. I authorize Salt Wash River & Trail Co., and Unaweep Employer
Services, Inc. as its payroll provider, to take the payments above out of my paychecks, starting with my first one, until it is
paid off.
Employee signature
Date
August J Tallman
03/19/2026

--- page 12 of 64 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 13, 2026
Trent A Mikkelsen
3210 F 1/2 Rd
Clifton, CO 81520
Hi Trent,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Warehouse and gear
Where you report
Fruita boathouse and office
First day
Monday, March 23, 2026
Pay
$17.00 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Gear room and boat repair, 40 hours a week.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Trent A Mikkelsen
Accepted
03/16/2026
Date

--- page 13 of 64 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Trent A
Last name
Mikkelsen
(b) Social security number
523-55-0384
Address
3210 F 1/2 Rd
City or town, state, and ZIP code
Clifton, CO 81520
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
Trent A Mikkelsen
03/23/2026
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 14 of 64 ---
Employment Eligibility Verification
Department of Homeland Security, U.S. Citizenship and Immigration Services
USCIS Form I-9
OMB No. 1615-0047
Expires 05/31/2027
Section 1. Employee Information and Attestation: Employees must complete and sign Section 1 no later than the first day of employment.
Last Name (Family Name)
Mikkelsen
First Name (Given Name)
Trent
Middle Initial
A
Other Last Names Used (if any)
Address (Street Number and Name)
3210 F 1/2 Rd
City or Town
Clifton
State
CO
ZIP Code
81520
Date of Birth (mm/dd/yyyy)
02/11/1999
U.S. Social Security Number
523-55-0384
Employee's Email Address
trent.mikkelsen@westslopemail.com
Employee's Telephone Number
970-555-0137
I am aware that federal law provides for imprisonment
and/or fines for false statements, or the use of false
documents. I attest, under penalty of perjury, that my
selection of the box attesting to my citizenship or
immigration status, is true and correct.
1. A citizen of the United States
2. A noncitizen national of the United States
3. A lawful permanent resident (USCIS or A-Number)
4. An alien authorized to work until (exp. date, if any)

… (the rest is in the original file)
```

## packets\_2\_taproom.pdf

[Open the file](inputs/packets_2_taproom.pdf) · PDF, 663 KB

```
--- page 1 of 37 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 12, 2026
Benjamin C Stroud
2935 Bunting Ave
Grand Junction, CO 81504
Hi Ben,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Cook / prep
Where you report
Salt Wash Taproom & Cafe, Grand Junction
First day
Monday, March 23, 2026
Pay
$19.50 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Line cook, 40 hours a week.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Benjamin C Stroud
Accepted
03/15/2026
Date

--- page 2 of 37 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Benjamin C
Last name
Stroud
(b) Social security number
521-46-8802
Address
2935 Bunting Ave
City or town, state, and ZIP code
Grand Junction, CO 81504
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
2,200
2,200
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
Benjamin C Stroud
03/20/2026
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 3 of 37 ---
Employment Eligibility Verification
Department of Homeland Security, U.S. Citizenship and Immigration Services
USCIS Form I-9
OMB No. 1615-0047
Expires 05/31/2027
Section 1. Employee Information and Attestation: Employees must complete and sign Section 1 no later than the first day of employment.
Last Name (Family Name)
Stroud
First Name (Given Name)
Benjamin
Middle Initial
C
Other Last Names Used (if any)
Address (Street Number and Name)
2935 Bunting Ave
City or Town
Grand Junction
State
CO
ZIP Code
81504
Date of Birth (mm/dd/yyyy)
02/20/1991
U.S. Social Security Number
521-46-8802
Employee's Email Address
benjamin.stroud@westslopemail.com
Employee's Telephone Number
970-555-0147
I am aware that federal law provides for imprisonment
and/or fines for false statements, or the use of false
documents. I attest, under penalty of perjury, that my
selection of the box attesting to my citizenship or
immigration status, is true and correct.
1. A citizen of the United States
2. A noncitizen national of the United States
3. A lawful permanent resident (USCIS or A-Number)
4. An alien authorized to work until (exp. date, if any)
If you check Item Number 4., enter one: USCIS A-Number / Form I-94 Admission No. / Foreign Passport No. and Country
Signature of Employee
Benjamin C Stroud
Today's Date (mm/dd/yyyy)
03/20/2026
Section 2. Employer Review and Verification
Employers or their authorized representative must complete and sign Section 2 within three business days after the employee's first day of employment, and must physically
examine, or examine consistent with an alternative procedure authorized by the Secretary of DHS, documentation from List A OR a combination of documentation from List B and
List C.
List A (Identity and Employment)
List B (Identity)
List C (Employment)
Document Title
Issuing Authority
Document Number (if any)
Expiration Date (if any)
U.S. passport
U.S. Dept. of State
A09281164
11/14/2028
Additional Information
Certification: I attest, under penalty of perjury, that (1) I have examined the documentation presented by the
above-named employee, (2) the above-listed documentation appears to be genuine and to relate to the employee
named, and (3) to the best of my knowledge, the employee is authorized to work in the United States.
First Day of Employment (mm/dd/yyyy)
03/23/2026
Last, First Name and Title of Employer or Auth. Rep.
Willie Gilbert, Operations Manager
Signature of Employer or Authorized Representative
Willie Gilbert
Today's Date (mm/dd/yyyy)
03/20/2026
Employer's Business or Organization Name
Unaweep Employer Services / Salt Wash River & Trail
Employer's Business or Organization Address
1390 Hwy 340, Fruita, CO 81521
Form I-9   Edition 01/20/25

--- page 4 of 37 ---


--- page 5 of 37 ---
UNAWEEP EMPLOYER SERVICES, INC.
Direct Deposit Authorization
Form UES-12 (rev. 09/24)
Employee name
Benjamin C Stroud
Worksite employer
Salt Wash River & Trail Co.
Fill in one line per account. Attach a voided check or a letter from the bank for each.
Bank or credit union
Routing number
Account number
Type
Amount, % or "rest"
Plateau Valley Credit Union
302177181
20397741
checking
all
I authorize Unaweep Employer Services, Inc. to deposit my pay to the account(s) above and, if a deposit is made in error, to reverse it.
This stays in force until I change it in writing on this form.
Benjamin C Stroud
Employee signature
03/20/2026
Date
BENJAMIN C STROUD
KAYLA J STROUD
2935 Bunting Ave, Grand Junction, CO 81504
1231
DATE __________________
PAY TO THE
ORDER OF ______________________________________________________  $ ____________
________________________________________________________________  DOLLARS
Plateau Valley Credit Union
Fruita, CO
MEMO ____________________
______________________________
V O I D
|: 302177181 |:   20397741 ||’   1231

--- page 6 of 37 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 12, 2026
Kayla J Stroud
2935 Bunting Ave
Grand Junction, CO 81504
Hi Kayla,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Taproom shift lead
Where you report
Salt Wash Taproom & Cafe, Grand Junction
First day
Monday, March 23, 2026
Pay
$21.00 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Shift lead, 36 to 40 hours a week. Opens and closes, runs the schedule for the floor.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Kayla J Stroud
Accepted
03/15/2026
Date

--- page 7 of 37 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Kayla J
Last name
Stroud
(b) Social security number
523-19-5046
Address
2935 Bunting Ave
City or town, state, and ZIP code
Grand Junction, CO 81504
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
Kayla J Stroud
03/20/2026
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 8 of 37 ---
DR 0004
COLORADO DEPARTMENT OF REVENUE
Tax.Colorado.gov
Colorado Employee Withholding Certificate
2026
This certificate is optional for employees. If you do not complete it, your employer will calculate your Colorado withholding from the
information on your IRS Form W-4. Completing this certificate lets you adjust the Colorado amount. It does not change your federal
withholding. Give the signed certificate to your employer; do not send it to the Department of Revenue.
Last Name
Stroud
First Name
Kayla
MI
J
SSN
523-19-5046
Street Address
2935 Bunting Ave
City
Grand Junction
State
CO
ZIP
81504
1.
Worksheet used
Table 1
2.
Annual Withholding Allowance. Enter the amount from the worksheet for your filing status and
number of jobs.
$
16,000
3.
Additional Withholding. Enter any extra Colorado tax you want taken from each paycheck.
$
20
I declare under penalty of perjury in the second degree that the information on this certificate is true and correct.
Kayla J Stroud
Signature of Employee
03/20/2026
Date (MM/DD/YY)

--- page 9 of 37 ---
Employment Eligibility Verification
Department of Homeland Security, U.S. Citizenship and Immigration Services
USCIS Form I-9
OMB No. 1615-0047
Expires 05/31/2027
Section 1. Employee Information and Attestation: Employees must complete and sign Section 1 no later than the first day of employment.
Last Name (Family Name)
Stroud
First Name (Given Name)
Kayla
Middle Initial
J
Other Last Names Used (if any)
Address (Street Number and Name)
2935 Bunting Ave
City or Town
Grand Junction
State
CO
ZIP Code
81504
Date of Birth (mm/dd/yyyy)
09/01/1992
U.S. Social Security Number
523-19-5046
Employee's Email Address
kayla.stroud@westslopemail.com
Employee's Telephone Number
970-555-0148
I am aware that federal law provides for imprisonment
and/or fines for false statements, or the use of false
documents. I attest, under penalty of perjury, that my
selection of the box attesting to my citizenship or
immigration status, is true and correct.
1. A citizen of the United States
2. A noncitizen national of the United States
3. A lawful permanent resident (USCIS or A-Number)
4. An alien authorized to work until (exp. date, if any)
If you check Item Number 4., enter one: USCIS A-Number / Form I-94 Admission No. / Foreign Passport No. and Country
Signature of Employee
Kayla J Stroud
Today's Date (mm/dd/yyyy)
03/20/2026
Section 2. Employer Review and Verification
Employers or their authorized representative must complete and sign Section 2 within three business days after the employee's first day of employment, and must physically
examine, or examine consistent with an alternative procedure authorized by the Secretary of DHS, documentation from List A OR a combination of documentation from List B and
List C.
List A (Identity and Employment)
List B (Identity)
List C (Employment)
Document Title
Issuing Authority
Document Number (if any)
Expiration Date (if any)
Driver's license
State of Colorado
94-260-8813
09/01/2028
Social Security card
Social Security Administration
523-19-5046
Additional Information
Certification: I attest, under penalty of perjury, that (1) I have examined the documentation presented by the
above-named employee, (2) the above-listed documentation appears to be genuine and to relate to the employee
named, and (3) to the best of my knowledge, the employee is authorized to work in the United States.
First Day of Employment (mm/dd/yyyy)
03/23/2026
Last, First Name and Title of Employer or Auth. Rep.
Willie Gilbert, Operations Manager
Signature of Employer or Authorized Representative
Willie Gilbert
Today's Date (mm/dd/yyyy)
03/20/2026
Employer's Business or Organization Name
Unaweep Employer Services / Salt Wash River & Trail
Employer's Business or Organization Address
1390 Hwy 340, Fruita, CO 81521
Form I-9   Edition 01/20/25

--- page 10 of 37 ---


--- page 11 of 37 ---
UNAWEEP EMPLOYER SERVICES, INC.
Direct Deposit Authorization
Form UES-12 (rev. 09/24)
Employee name
Kayla J Stroud
Worksite employer
Salt Wash River & Trail Co.
Fill in one line per account. Attach a voided check or a letter from the bank for each.
Bank or credit union
Routing number
Account number
Type
Amount, % or "rest"
Plateau Valley Credit Union
302177181
20397741
checking
all
I authorize Unaweep Employer Services, Inc. to deposit my pay to the account(s) above and, if a deposit is made in error, to reverse it.
This stays in force until I change it in writing on this form.
Kayla J Stroud
Employee signature
03/20/2026
Date
BENJAMIN C STROUD
KAYLA J STROUD
2935 Bunting Ave, Grand Junction, CO 81504
1231
DATE __________________
PAY TO THE
ORDER OF ______________________________________________________  $ ____________
________________________________________________________________  DOLLARS
Plateau Valley Credit Union
Fruita, CO
MEMO ____________________
______________________________
V O I D
|: 302177181 |:   20397741 ||’   1231

--- page 12 of 37 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 13, 2026
Marcus E Bell
2410 Orchard Ave Apt 7
Grand Junction, CO 81501
Hi Marcus,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Server
Where you report
Salt Wash Taproom & Cafe, Grand Junction
First day
Monday, March 23, 2026
Pay
$11.79 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Five shifts a week. $11.79 an hour plus your tips.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Marcus E Bell
Accepted
03/16/2026
Date

--- page 13 of 37 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Marcus E
Last name
Bell
(b) Social security number
522-95-3421
Address
2410 Orchard Ave Apt 7
City or town, state, and ZIP code
Grand Junction, CO 81501
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
2,200
2,200
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $

… (the rest is in the original file)
```

## packets\_3\_moab.pdf

[Open the file](inputs/packets_3_moab.pdf) · PDF, 911 KB

```
--- page 1 of 58 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 10, 2026
Delia S Haddad
736 Glen Ct
Grand Junction, CO 81506
Hi Delia,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Site manager
Where you report
Moab boathouse
First day
Monday, March 23, 2026
Pay
$2,100.00 every two weeks (salary)
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
This is a salaried position at $54,600 a year, paid every other week at $2,100.00. It is exempt, so there is no overtime.
You manage the Moab boathouse and Cottonwood Camp, hire and supervise the crew at both, and set the trip
schedule. All of your work is in Moab.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Delia S Haddad
Accepted
03/13/2026
Date

--- page 2 of 58 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Delia S
Last name
Haddad
(b) Social security number
523-84-1607
Address
736 Glen Ct
City or town, state, and ZIP code
Grand Junction, CO 81506
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
2,200
2,200
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
Delia S Haddad
03/18/2026
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 3 of 58 ---
Employment Eligibility Verification
Department of Homeland Security, U.S. Citizenship and Immigration Services
USCIS Form I-9
OMB No. 1615-0047
Expires 05/31/2027
Section 1. Employee Information and Attestation: Employees must complete and sign Section 1 no later than the first day of employment.
Last Name (Family Name)
Haddad
First Name (Given Name)
Delia
Middle Initial
S
Other Last Names Used (if any)
Address (Street Number and Name)
736 Glen Ct
City or Town
Grand Junction
State
CO
ZIP Code
81506
Date of Birth (mm/dd/yyyy)
01/25/1983
U.S. Social Security Number
523-84-1607
Employee's Email Address
delia.haddad@westslopemail.com
Employee's Telephone Number
970-555-0177
I am aware that federal law provides for imprisonment
and/or fines for false statements, or the use of false
documents. I attest, under penalty of perjury, that my
selection of the box attesting to my citizenship or
immigration status, is true and correct.
1. A citizen of the United States
2. A noncitizen national of the United States
3. A lawful permanent resident (USCIS or A-Number)
4. An alien authorized to work until (exp. date, if any)
If you check Item Number 4., enter one: USCIS A-Number / Form I-94 Admission No. / Foreign Passport No. and Country
Signature of Employee
Delia S Haddad
Today's Date (mm/dd/yyyy)
03/18/2026
Section 2. Employer Review and Verification
Employers or their authorized representative must complete and sign Section 2 within three business days after the employee's first day of employment, and must physically
examine, or examine consistent with an alternative procedure authorized by the Secretary of DHS, documentation from List A OR a combination of documentation from List B and
List C.
List A (Identity and Employment)
List B (Identity)
List C (Employment)
Document Title
Issuing Authority
Document Number (if any)
Expiration Date (if any)
U.S. passport
U.S. Dept. of State
A07725590
02/18/2030
Additional Information
Certification: I attest, under penalty of perjury, that (1) I have examined the documentation presented by the
above-named employee, (2) the above-listed documentation appears to be genuine and to relate to the employee
named, and (3) to the best of my knowledge, the employee is authorized to work in the United States.
First Day of Employment (mm/dd/yyyy)
03/23/2026
Last, First Name and Title of Employer or Auth. Rep.
Willie Gilbert, Operations Manager
Signature of Employer or Authorized Representative
Willie Gilbert
Today's Date (mm/dd/yyyy)
03/18/2026
Employer's Business or Organization Name
Unaweep Employer Services / Salt Wash River & Trail
Employer's Business or Organization Address
1390 Hwy 340, Fruita, CO 81521
Form I-9   Edition 01/20/25

--- page 4 of 58 ---


--- page 5 of 58 ---
UNAWEEP EMPLOYER SERVICES, INC.
Direct Deposit Authorization
Form UES-12 (rev. 09/24)
Employee name
Delia S Haddad
Worksite employer
Salt Wash River & Trail Co.
Fill in one line per account. Attach a voided check or a letter from the bank for each.
Bank or credit union
Routing number
Account number
Type
Amount, % or "rest"
High Desert Federal Credit Union
324379527
88140039
checking
all
I authorize Unaweep Employer Services, Inc. to deposit my pay to the account(s) above and, if a deposit is made in error, to reverse it.
This stays in force until I change it in writing on this form.
Delia S Haddad
Employee signature
03/18/2026
Date
DELIA S HADDAD
736 Glen Ct, Grand Junction, CO 81506
1231
DATE __________________
PAY TO THE
ORDER OF ______________________________________________________  $ ____________
________________________________________________________________  DOLLARS
High Desert Federal Credit Union
Grand Junction, CO
MEMO ____________________
______________________________
V O I D
|: 324379527 |:   88140039 ||’   1231

--- page 6 of 58 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 10, 2026
Dustin W Pacheco
4420 Wolff St
Denver, CO 80212
Hi Dustin,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
River guide I
Where you report
Moab boathouse
First day
Monday, March 23, 2026
Pay
$18.00 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Daily and half-day trips on the Colorado above Moab, all in Utah. Season runs through mid October and then you are
back home in Denver for school. A bunk in staff housing is available.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Dustin W Pacheco
Accepted
03/13/2026
Date

--- page 7 of 58 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Dustin W
Last name
Pacheco
(b) Social security number
522-58-9073
Address
4420 Wolff St
City or town, state, and ZIP code
Denver, CO 80212
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.
(a) Use the estimator at www.irs.gov/W4App; or   (b) Use the Multiple Jobs Worksheet and enter the result in Step 4(c) below; or
(c) If there are only two jobs total, you may check this box. Do the same on Form W-4 for the other job ............................
Step 3:
Claim Dependent
and Other Credits
If your total income will be $200,000 or less ($400,000 or less if married filing jointly):
(a) Multiply the number of qualifying children under age 17 by $2,200
3(a)  $
(b) Multiply the number of other dependents by $500
3(b)  $
Add the amounts for qualifying children and other dependents. Enter the total here
3   $
Step 4
(optional):
Other
Adjustments
(a) Other income (not from jobs) you expect this year that won't have withholding
4(a) $
(b) Deductions. Use the Deductions Worksheet and enter the result here
4(b) $
6,000
(c) Extra withholding. Enter any additional tax you want withheld each pay period
4(c) $
Exempt from
withholding
I claim exemption from withholding for 2026, and I certify that I meet both of the conditions for exemption for 2026. See Exemption
from withholding on page 2. I understand I will need to submit a new Form W-4 for 2027 ....................
Step 5:
Sign Here
Under penalties of perjury, I declare that this certificate, to the best of my knowledge and belief, is true, correct, and complete.
Employee's signature (This form is not valid unless you sign it.)
Date
Employers Only
Employer's name and address
Unaweep Employer Services, Inc., Grand Junction, CO
First date of employment
Employer identification number (EIN)
For Privacy Act and Paperwork Reduction Act Notice, see page 3.
Form W-4 (2026)

--- page 8 of 58 ---
DR 0004
COLORADO DEPARTMENT OF REVENUE
Tax.Colorado.gov
Colorado Employee Withholding Certificate
2026
This certificate is optional for employees. If you do not complete it, your employer will calculate your Colorado withholding from the
information on your IRS Form W-4. Completing this certificate lets you adjust the Colorado amount. It does not change your federal
withholding. Give the signed certificate to your employer; do not send it to the Department of Revenue.
Last Name
Pacheco
First Name
Dustin
MI
W
SSN
522-58-9073
Street Address
4420 Wolff St
City
Denver
State
CO
ZIP
80212
1.
Worksheet used
Table 1
2.
Annual Withholding Allowance. Enter the amount from the worksheet for your filing status and
number of jobs.
$
16,000
3.
Additional Withholding. Enter any extra Colorado tax you want taken from each paycheck.
$
I declare under penalty of perjury in the second degree that the information on this certificate is true and correct.
Dustin W Pacheco
Signature of Employee
03/23/2026
Date (MM/DD/YY)

--- page 9 of 58 ---
Employment Eligibility Verification
Department of Homeland Security, U.S. Citizenship and Immigration Services
USCIS Form I-9
OMB No. 1615-0047
Expires 05/31/2027
Section 1. Employee Information and Attestation: Employees must complete and sign Section 1 no later than the first day of employment.
Last Name (Family Name)
Pacheco
First Name (Given Name)
Dustin
Middle Initial
W
Other Last Names Used (if any)
Address (Street Number and Name)
4420 Wolff St
City or Town
Denver
State
CO
ZIP Code
80212
Date of Birth (mm/dd/yyyy)
12/18/2000
U.S. Social Security Number
522-58-9073
Employee's Email Address
dustin.pacheco@westslopemail.com
Employee's Telephone Number
720-555-0119
I am aware that federal law provides for imprisonment
and/or fines for false statements, or the use of false
documents. I attest, under penalty of perjury, that my
selection of the box attesting to my citizenship or
immigration status, is true and correct.
1. A citizen of the United States
2. A noncitizen national of the United States
3. A lawful permanent resident (USCIS or A-Number)
4. An alien authorized to work until (exp. date, if any)
If you check Item Number 4., enter one: USCIS A-Number / Form I-94 Admission No. / Foreign Passport No. and Country
Signature of Employee
Dustin W Pacheco
Today's Date (mm/dd/yyyy)
03/23/2026
Section 2. Employer Review and Verification
Employers or their authorized representative must complete and sign Section 2 within three business days after the employee's first day of employment, and must physically
examine, or examine consistent with an alternative procedure authorized by the Secretary of DHS, documentation from List A OR a combination of documentation from List B and
List C.
List A (Identity and Employment)
List B (Identity)
List C (Employment)
Document Title
Issuing Authority
Document Number (if any)
Expiration Date (if any)
Driver's license
State of Colorado
00-175-2298
12/18/2027
Social Security card
Social Security Administration
522-58-9073
Additional Information
Certification: I attest, under penalty of perjury, that (1) I have examined the documentation presented by the
above-named employee, (2) the above-listed documentation appears to be genuine and to relate to the employee
named, and (3) to the best of my knowledge, the employee is authorized to work in the United States.
First Day of Employment (mm/dd/yyyy)
03/23/2026
Last, First Name and Title of Employer or Auth. Rep.
Delia Haddad, Site Manager
Signature of Employer or Authorized Representative
Delia Haddad
Today's Date (mm/dd/yyyy)
03/23/2026
Employer's Business or Organization Name
Unaweep Employer Services / Salt Wash River & Trail
Employer's Business or Organization Address
1390 Hwy 340, Fruita, CO 81521
Form I-9   Edition 01/20/25

--- page 10 of 58 ---


--- page 11 of 58 ---
UNAWEEP EMPLOYER SERVICES, INC.
Direct Deposit Authorization
Form UES-12 (rev. 09/24)
Employee name
Dustin W Pacheco
Worksite employer
Salt Wash River & Trail Co.
Fill in one line per account. Attach a voided check or a letter from the bank for each.
Bank or credit union
Routing number
Account number
Type
Amount, % or "rest"
Mesa & Mountain Bank
107008413
700405561
checking
all
I authorize Unaweep Employer Services, Inc. to deposit my pay to the account(s) above and, if a deposit is made in error, to reverse it.
This stays in force until I change it in writing on this form.
Dustin W Pacheco
Employee signature
03/23/2026
Date
DUSTIN W PACHECO
4420 Wolff St, Denver, CO 80212
1196
DATE __________________
PAY TO THE
ORDER OF ______________________________________________________  $ ____________
________________________________________________________________  DOLLARS
Mesa & Mountain Bank
Denver, CO
MEMO ____________________
______________________________
V O I D
|: 107008413 |:   700405561 ||’   1196

--- page 12 of 58 ---
SALT WASH RIVER & TRAIL CO.
Staff housing agreement and payroll deduction authorization
Employee
Dustin W Pacheco
Moving in
03/23/2026
Shared bunk, $95.00 each paycheck
Private room, $160.00 each paycheck
I have read the house rules. I authorize Salt Wash River & Trail Co., and Unaweep Employer Services, Inc. as its payroll
provider, to take the amount checked above out of each paycheck for as long as I live in staff housing, starting with my first
one. I can end this by moving out and telling my manager in writing.
Employee signature
Date
Dustin W Pacheco
03/23/2026

--- page 13 of 58 ---
SALT WASH RIVER & TRAIL CO.
1390 Hwy 340, Fruita, CO 81521   |   970-555-0100   |   Fruita  Grand Junction  Moab
March 13, 2026
Samira Haidari
41 W Center St Apt 3
Moab, UT 84532
Hi Samira,
We'd like to have you on the crew this season. Here is what we talked about. If it looks right, sign at the bottom and
bring it in with your paperwork.
Position
Shuttle driver
Where you report
Moab boathouse
First day
Monday, March 23, 2026
Pay
$17.50 an hour
Employer of record
Unaweep Employer Services, Inc., with Salt Wash River & Trail Co.
Shuttle driving between the boathouse, the put-ins and Cottonwood Camp, all around Moab. 40 hours a week. A
bunk in staff housing is available.
You are paid every other Friday through Unaweep, who handle our payroll. Your employment is at will. This letter is
the whole deal on pay; nobody has promised you anything different.
Willie Gilbert
Willie Gilbert, Operations Manager
Samira Haidari
Accepted
03/16/2026
Date

--- page 14 of 58 ---
Form W-4
Department of the Treasury
Internal Revenue Service
Employee's Withholding Certificate
Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay.
Give Form W-4 to your employer.  Your withholding is subject to review by the IRS.
2026
OMB No. 1545-0074
Step 1:
Enter
Personal
Information
(a) First name and middle initial
Samira
Last name
Haidari
(b) Social security number
654-09-3378
Address
41 W Center St Apt 3
City or town, state, and ZIP code
Moab, UT 84532
Does your name match the name on your
social security card? If not, to ensure you
get credit for your earnings, contact SSA at
800-772-1213 or go to www.ssa.gov.
(c)
Single or Married filing separately
Married filing jointly or Qualifying surviving spouse
Head of household (Check only if you're unmarried and pay more than half the costs of keeping up a home for yourself and a qualifying individual.)
TIP: Complete Steps 2-4 ONLY if they apply to you; otherwise, skip to Step 5. See the instructions for more information on each step, who can claim exemption from
withholding, and when to use the estimator.
Step 2:
Multiple Jobs
or Spouse
Works
Complete this step if you (1) hold more than one job at a time, or (2) are married filing jointly and your spouse also works. The correct amount of
withholding depends on income earned from all of these jobs. Do only one of the following.

… (the rest is in the original file)
```

## person\_search\_extract\_0324.csv

[Open the file](inputs/person_search_extract_0324.csv) · CSV table, 42 KB

| person\_id | last\_name | first\_name | mi | dob | ssn\_last4 | client\_no | status | hire\_date | term\_date | i9\_date | sick\_bal\_at\_term | phone\_on\_file |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U078611 | Aguilar | Becky | R | 1990-11-20 | 1950 | 0417 | TERM | 2019-03-25 | 2020-12-28 | 2019-03-25 | 0.00 | 970-555-0112 |
| U067660 | Aguilar | Dana | T | 1985-01-13 | 0257 | 0151 | TERM | 2017-04-24 | 2018-09-08 | 2017-04-24 | 0.00 | 970-555-0128 |
| U084603 | Aguilar | Keith | C | 1962-09-25 | 9416 | 0417 | TERM | 2020-04-06 | 2020-09-28 | 2020-04-06 | 0.00 | 970-555-0155 |
| U076687 | Aguilar | Sam | D | 1978-07-23 | 6094 | 0417 | TERM | 2018-11-19 | 2019-02-26 | 2018-11-19 | 0.00 | 970-555-0192 |
| U092399 | Aguilar | Shane | F | 1996-11-13 | 1739 | 0417 | ACTIVE | 2021-08-16 |   | 2021-08-16 |   | 970-555-0164 |
| U061423 | Aguilar | Tyler | N | 1981-03-16 | 9267 | 0512 | TERM | 2016-03-21 | 2017-08-08 | 2016-03-21 | 0.00 | 970-555-0101 |
| U090693 | Aguilar | Zach | G | 2006-05-23 | 2503 | 0285 | ACTIVE | 2021-05-03 |   | 2021-05-03 |   | 970-555-0122 |
| U099620 | Albrecht | Elena | A | 2002-12-26 | 0920 | 0512 | ACTIVE | 2022-11-21 |   | 2022-11-21 |   | 970-555-0144 |
| U096615 | Albrecht | Gabriel | N | 1983-11-08 | 7019 | 0093 | TERM | 2022-05-16 | 2022-12-27 | 2022-05-16 | 41.00 | 970-555-0159 |
| U109451 | Albrecht | Julia | J | 1982-02-11 | 1461 | 0093 | TERM | 2024-08-12 | 2024-09-24 | 2024-08-12 | 15.25 | 970-555-0104 |
| U078031 | Albrecht | Lori | H | 1982-12-10 | 2990 | 0204 | TERM | 2019-02-18 | 2020-12-04 | 2019-02-18 | 0.00 | 970-555-0124 |
| U082848 | Albrecht | Steve | A | 1980-03-19 | 8120 | 0417 | TERM | 2019-12-16 | 2021-05-14 | 2019-12-16 | 0.00 | 970-555-0174 |
| U085770 | Anderson | Jenna | T | 1972-08-27 | 2717 | 0417 | TERM | 2020-06-22 | 2020-07-25 | 2020-06-22 | 0.00 | 970-555-0195 |
| U060114 | Anderson | Rosa | R | 1987-01-16 | 6630 | 0476 | TERM | 2016-01-04 | 2017-07-08 | 2016-01-04 | 0.00 | 970-555-0155 |
| U105226 | Anderson | Victor | K | 1976-12-17 | 6390 | 0417 | TERM | 2023-11-13 | 2024-03-15 | 2023-11-13 | 0.00 | 970-555-0106 |
| U116546 | Archuleta | Casey | M | 1978-05-06 | 2454 | 0093 | ACTIVE | 2025-11-03 |   | 2025-11-03 |   | 970-555-0130 |
| U108570 | Archuleta | Cindy | G | 1965-01-15 | 6958 | 0417 | ACTIVE | 2024-06-17 |   | 2024-06-17 |   | 970-555-0136 |
| U090400 | Archuleta | Jacob | N | 1956-06-19 | 4306 | 0417 | TERM | 2021-04-12 | 2021-07-21 | 2021-04-12 | 0.00 | 970-555-0132 |
| U107203 | Archuleta | Kyle | M | 2006-03-05 | 2195 | 0417 | ACTIVE | 2024-03-18 |   | 2024-03-18 |   | 970-555-0159 |
| U068278 | Archuleta | Nancy | M | 1974-10-20 | 9663 | 0476 | TERM | 2017-06-05 | 2018-08-27 | 2017-06-05 | 0.00 | 970-555-0187 |
| U098216 | Archuleta | Tammy | L | 1991-01-19 | 5301 | 0476 | TERM | 2022-08-22 | 2023-04-04 | 2022-08-22 | 14.75 | 970-555-0181 |
| U116551 | Baca | Carlos | F | 1957-05-18 | 7854 | 0417 | TERM | 2025-11-03 | 2026-03-13 | 2025-11-03 | 0.00 | 970-555-0121 |
| U097703 | Baca | Chris | C | 1959-05-17 | 8989 | 0151 | ACTIVE | 2022-07-25 |   | 2022-07-25 |   | 970-555-0180 |
| U062591 | Baca | Jamie | H | 1994-05-27 | 9504 | 0093 | TERM | 2016-06-06 | 2016-12-16 | 2016-06-06 | 0.00 | 970-555-0109 |
| U076283 | Baca | Joel | H | 1973-06-26 | 2617 | 0262 | TERM | 2018-10-29 | 2020-07-05 | 2018-10-29 | 0.00 | 970-555-0169 |
| U099311 | Baca | Keith | W | 2006-01-13 | 7934 | 0151 | TERM | 2022-10-31 | 2024-05-22 | 2022-10-31 | 0.00 | 970-555-0189 |
| U086095 | Baca | Lucas | T | 1998-12-07 | 3490 | 0417 | TERM | 2020-07-13 | 2022-01-20 | 2020-07-13 | 0.00 | 970-555-0105 |
| U079715 | Baca | Olivia | B | 1968-10-10 | 7548 | 0151 | ACTIVE | 2019-06-03 |   | 2019-06-03 |   | 970-555-0112 |
| U093319 | Bailey | Brenda | T | 1972-05-15 | 4166 | 0417 | TERM | 2021-10-18 | 2023-06-21 | 2021-10-18 | 20.50 | 970-555-0132 |
| U108204 | Bailey | Lucas | E | 1994-08-19 | 1322 | 0417 | TERM | 2024-05-20 | 2025-11-24 | 2024-05-20 | 0.00 | 970-555-0102 |
| U102127 | Barnes | Aaron | M | 2004-07-17 | 6398 | 0262 | TERM | 2023-05-01 | 2025-03-25 | 2023-05-01 | 0.00 | 970-555-0139 |
| U090651 | Barnes | Andre | K | 1967-06-23 | 1323 | 0417 | TERM | 2021-04-26 | 2022-03-18 | 2021-04-26 | 39.75 | 970-555-0136 |
| U078463 | Barnes | Hannah | K | 1987-12-16 | 0032 | 0417 | TERM | 2019-03-18 | 2019-05-18 | 2019-03-18 | 0.00 | 970-555-0102 |
| U082484 | Barnes | Jamie | S | 1988-10-10 | 6124 | 0417 | TERM | 2019-11-25 | 2020-05-19 | 2019-11-25 | 39.75 | 970-555-0112 |
| U113075 | Bennett | Alicia | L | 1970-01-20 | 9917 | 0417 | TERM | 2025-03-31 | 2026-03-13 | 2025-03-31 | 0.00 | 970-555-0101 |
| U088016 | Bennett | Jenna | D | 1963-07-31 | 7523 | 0417 | TERM | 2020-11-09 | 2021-03-23 | 2020-11-09 | 0.00 | 970-555-0114 |
| U077276 | Bennett | Jordan | H | 2004-02-29 | 4328 | 0417 | TERM | 2018-12-31 | 2019-04-06 | 2018-12-31 | 0.00 | 970-555-0115 |
| U098249 | Bennett | Katie | A | 1984-06-15 | 3873 | 0476 | TERM | 2022-08-29 | 2023-07-24 | 2022-08-29 | 0.00 | 970-555-0195 |
| U102471 | Bishop | Felix | A | 1983-11-26 | 7283 | 0204 | TERM | 2023-05-22 | 2023-12-18 | 2023-05-22 | 0.00 | 970-555-0175 |
| U094169 | Bishop | Keith | H | 1970-10-25 | 5051 | 0512 | TERM | 2021-12-06 | 2022-12-21 | 2021-12-06 | 0.00 | 970-555-0127 |
| U111483 | Bishop | Molly | J | 1990-11-06 | 1705 | 0417 | TERM | 2024-12-16 | 2025-09-09 | 2024-12-16 | 8.25 | 970-555-0107 |
| U086081 | Bishop | Shane | R | 2006-01-31 | 9132 | 0417 | TERM | 2020-07-13 | 2022-01-02 | 2020-07-13 | 0.00 | 970-555-0151 |
| U066780 | Bishop | Todd | C | 2001-10-04 | 2006 | 0388 | TERM | 2017-02-27 | 2017-11-05 | 2017-02-27 | 0.00 | 970-555-0139 |
| U073323 | Bishop | Todd | L | 1990-05-02 | 7383 | 0417 | TERM | 2018-04-23 | 2019-03-14 | 2018-04-23 | 16.00 | 970-555-0122 |
| U086814 | Bishop | Tony | A | 2005-04-01 | 1372 | 0388 | TERM | 2020-08-31 | 2022-02-24 | 2020-08-31 | 0.00 | 970-555-0173 |
| U104498 | Brooks | Chris | G | 1956-02-28 | 5526 | 0417 | TERM | 2023-09-25 | 2024-03-14 | 2023-09-25 | 0.00 | 970-555-0190 |
| U114570 | Brooks | Joel | F | 1981-11-08 | 7691 | 0151 | ACTIVE | 2025-06-30 |   | 2025-06-30 |   | 970-555-0162 |
| U073463 | Brooks | Tara | J | 1963-03-20 | 5528 | 0417 | TERM | 2018-04-30 | 2018-11-08 | 2018-04-30 | 29.75 | 970-555-0189 |
| U082665 | Brooks | Wendy | H | 1983-10-16 | 6904 | 0417 | TERM | 2019-12-09 | 2020-02-20 | 2019-12-09 | 0.00 | 970-555-0115 |
| U113670 | Burke | Brenda | G | 1981-01-13 | 7245 | 0388 | ACTIVE | 2025-05-05 |   | 2025-05-05 |   | 970-555-0163 |
| U102858 | Burke | Chris | R | 1985-04-18 | 5520 | 0285 | TERM | 2023-06-19 | 2023-08-22 | 2023-06-19 | 37.25 | 970-555-0134 |
| U098235 | Burke | Rosa | B | 1971-08-22 | 2495 | 0285 | TERM | 2022-08-22 | 2023-10-15 | 2022-08-22 | 0.00 | 970-555-0127 |
| U091523 | Cardenas | Daniel | D | 1970-02-03 | 4343 | 0417 | ACTIVE | 2021-06-21 |   | 2021-06-21 |   | 970-555-0184 |
| U084468 | Cardenas | Frank | D | 1994-09-14 | 1033 | 0417 | TERM | 2020-03-30 | 2020-08-12 | 2020-03-30 | 35.75 | 970-555-0137 |
| U096929 | Cardenas | Laura | K | 1975-10-27 | 0394 | 0417 | TERM | 2022-06-06 | 2024-02-23 | 2022-06-06 | 0.00 | 970-555-0146 |
| U077858 | Cardenas | Nathan | W | 1979-01-15 | 6753 | 0417 | TERM | 2019-02-04 | 2020-07-20 | 2019-02-04 | 0.00 | 970-555-0130 |
| U068453 | Cardenas | Ray | P | 1979-04-24 | 3688 | 0285 | TERM | 2017-06-12 | 2018-10-19 | 2017-06-12 | 0.00 | 970-555-0196 |
| U096886 | Carver | Aaron | P | 1971-05-16 | 6344 | 0417 | TERM | 2022-05-30 | 2023-11-30 | 2022-05-30 | 0.00 | 970-555-0101 |
| U087397 | Carver | Felix | N | 1993-08-16 | 4574 | 0151 | TERM | 2020-10-05 | 2022-04-06 | 2020-10-05 | 0.00 | 970-555-0168 |

… (379 more rows in the original file)

## spring\_crew\_roster.xlsx

[Open the file](inputs/spring_crew_roster.xlsx) · Excel workbook, 7 KB

**Sheet: spring 26**

| SPRING CREW 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| updated 3/22 WG |   |   |   |   |   |   |   |
| # | Name | Where | Doing what | Start | Pay | Staff housing? | Notes |
| 1 | Wayne Weber | Fruita | manager | 2026-03-23 | salary |   | manager, salary 54,600. exempt |
| 2 | Delia Haddad | Moab | manager | 2026-03-23 | salary |   | manager, salary 54,600. exempt |
| 3 | Nicholas Marquez | Moab | guide / trip lead | 2026-03-30 | 22.5 |   | Delia schedules him so I put him with Moab |
| 4 | Gus Tallman | Fruita | guide | 2026-03-23 | 18.5 |   | was in the warehouse over the winter, laid off in Feb. gear plan |
| 5 | Corey Bunce | Fruita | guide | 2026-03-30 | 18.5 |   | gear plan, \$45 a check |
| 6 | Dustin Pacheco | Moab | guide | 2026-03-23 | 18 | Y | already working. staff housing |
| 7 | Hank Sorrell | Fruita | shuttle | 2026-03-30 | 17.75 |   | drove for us last summer |
| 8 | Piotr Mendez | Fruita | shuttle | 2026-04-06 | 17.75 |   | good kid, clean driving record. vans |
| 9 | Samira Haidari | Moab | shuttle | 2026-03-23 | 17.5 | Y | already working. staff housing from 3/29 |
| 10 | Trent Mikkelsen | Fruita | warehouse | 2026-03-23 | 17 |   |   |
| 11 | Yusuf Demirci | Moab | warehouse | 2026-03-30 | 16.75 |   |   |
| 12 | Rohan Deshpande | Fruita | intern | 2026-03-30 | 16.5 |   | intern from the university. visa too |
| 13 | Luz Wright | Fruita | phones | 2026-03-30 | 19 |   | back again!! got married in Feb |
| 14 | Jolene Abeyta | Fruita | phones | 2026-03-30 | 18.5 |   |   |
| 15 | Carol Hennessey | Moab | phones | 2026-03-30 | 17.5 |   |   |
| 16 | Priya Raman | Fruita | phones (remote) | 2026-04-06 | 17.25 |   | works from home |
| 17 | Arjun Novak | Fruita | computer guy | 2026-04-01 | 27 |   | student visa, no SS/Medicare. he brought the form for it |
| 18 | Ben Stroud | Taproom | kitchen | 2026-03-23 | 19.5 |   |   |
| 19 | Kayla Stroud | Taproom | shift lead | 2026-03-23 | 21 |   |   |
| 20 | Marcus Bell | Taproom | server | 2026-03-23 | 11.79 |   | already working |
| 21 | Tessa Lindqvist | Taproom | server | 2026-03-30 | 11.79 |   |   |
| 22 | Ollie Barrett | Taproom | busser | 2026-03-30 | 15.5 |   | high school kid |
| 23 | Estela Rubio | Taproom | kitchen | 2026-03-23 | 18.75 |   | already working |
| 24 | Nadine Voss | Taproom | kitchen | 2026-03-30 | 17.5 |   |   |
| 25 | Camila Ferreyra | Cottonwood | trainee | 2026-03-30 | 16 | Y | J-1. no SS/Medicare. SS card coming |
| 26 | Marisol Tzul | Cottonwood | housekeeping | 2026-03-30 | 17.4 | Y | H-2B, no SS/Medicare same as the J-1. SS card coming |
| 27 | Edwin Caal | Cottonwood | housekeeping | 2026-03-30 | 17.4 | Y | H-2B, no SS/Medicare. was in the States in 2019 so has a number |
| 28 | Leah Brandt | Cottonwood | maintenance | 2026-03-30 | 20.25 |   |   |
| 29 | Anders Nyquist | Cottonwood | maintenance | 2026-03-30 | 22 | Y | private room |
