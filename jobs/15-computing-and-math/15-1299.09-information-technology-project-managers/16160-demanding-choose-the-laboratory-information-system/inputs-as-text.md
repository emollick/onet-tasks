# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_charter\_and\_selection\_rules.docx

[Open the file](inputs/01_charter_and_selection_rules.docx) · Word document, 39 KB

#### LIMS Replacement: Charter and Selection Rules

Project IS-2026-04. Version 1.3, approved by the steering committee on 2 March 2026. Replaces v1.2 (19 January), which was written before the board vote.

##### 1. Why we are doing this

Platte Fork Analytical tests water, soil and air for about 130 clients from its Denver laboratory and a small branch in Grand Junction. We have 190 staff and hold ISO/IEC 17025 accreditation, plus state certifications for drinking water. All samples, results and reports run through BenchTrack 6, the laboratory information management system (LIMS) we have used since January 2016.

Quillen Software ends standard support for BenchTrack 6 on 31 December 2026. Our own IT policy (IS-07) does not let us run a production system that the vendor no longer supports. We also need the system to do work it cannot do today, above all PFAS by isotope dilution.

##### 2. Who decides

| **Person**        | **Role**                        | **Part in this project**                        |
|-------------------|---------------------------------|-------------------------------------------------|
| Guadalupe Rivera  | Laboratory Director             | Steering committee chair; panel                 |
| Nathan Richardson | Chief Financial Officer         | Steering committee                              |
| Homer Flores      | Quality Manager                 | Steering committee; panel                       |
| Pamela Daniels    | Director of Information Systems | Sponsor; signs the contract                     |
| Alexis Meyer      | IT Project Manager              | Runs the selection and makes the recommendation |
| Terry Pruitt      | Systems and LIMS Administrator  | Panel                                           |
| Bobby Perry       | Sample Receiving Supervisor     | Panel                                           |
| Julia Butler      | Client Services Manager         | Panel                                           |
| Justin Pierce     | Organics Manager                | Panel                                           |

##### 3. Limits

Board resolution 2026-07, 18 February 2026:

- The five-year evaluated cost of the new system is not to exceed \$800,000.

- Cash paid to vendors on this project in calendar 2026 is not to exceed \$230,000. This includes anything paid to keep BenchTrack supported.

- The board expects the new system to be live before 31 December 2026.

The steering committee may move the go-live date if it records why. It may not raise either money limit. That takes a board vote, and the next board meeting is 24 June 2026.

Operating limits:

- No cutover between 1 May and 30 September. That is field season and login runs at double the winter rate.

- No cutover in October 2026. The accreditation assessment is on site 19-23 October.

- The Front Range PFAS contract starts 1 January 2027. The client will accept results from our controlled workbook until 30 June 2027. From 1 July 2027 its contract calls for isotope dilution results calculated in, and reported from, the LIMS.

##### 4. Mandatory requirements

There are 14 mandatory requirements (M-01 to M-14). A vendor must meet all of them to be recommended. Codes on the response form are the vendor's claim. The project manager reaches a finding on each from all the evidence: the proposal, the demo and the reference calls.

A gap may be accepted only if there is good reason to expect it to be closed by the time we need it, and the closing of it can be written into the contract as a condition with a date and a way out for us. The steering committee decides on the project manager's advice.

##### 5. Five-year evaluated cost

- Sixty months from contract signature. Target signature is 1 June 2026, so Year 1 runs to 31 May 2027.

- Dollars as billed. No discounting, no sales tax, no cost for our own staff time.

- Quantities come from our own records and forecasts, counted the way each vendor's contract counts them. They do not come from the round figures in the RFP.

- Where a vendor licenses by people signed in at the same time, use the July 2025 peak plus 10%, rounded up to the size the vendor sells.

- Where a price increase after the fixed period is capped, use the cap. Where it is not capped, use 8% a year on the last fixed price.

- Add 10% contingency to one-time vendor charges.

- Add what it costs to keep BenchTrack supported until we are off it.

##### 6. Scoring

Six panel members score each proposal on seven criteria worth 70 points. Price is worth 30: the lowest evaluated cost gets 30 and the others get 30 times the lowest divided by their own. Only vendors that meet the mandatory requirements are ranked for award.

Scores belong to the people who gave them. If later evidence bears on a score, the project manager reports it and may ask the panel to look again. The score is guidance to the committee and does not bind it.

##### 7. Calendar

| **Step**                    | **Date**               |
|-----------------------------|------------------------|
| RFP LIMS-2026-02 issued     | 9 February 2026        |
| Proposals due               | 13 March 2026          |
| Demos                       | 23-27 March 2026       |
| Panel scores in             | 3 April 2026           |
| Reference calls             | 6-15 April 2026        |
| Steering committee decision | 30 April 2026, 1:30 pm |
| Contract talks              | May 2026               |
| Target signature            | 1 June 2026            |
| Earliest kickoff            | 15 June 2026           |

###### Change log

v1.1 12 January: added Julia to panel. v1.2 19 January: draft limits. v1.3 2 March: board limits, PFAS contract dates, rule on gaps in section 4.

## 02\_requirements\_and\_vendor\_responses.xlsx

[Open the file](inputs/02_requirements_and_vendor_responses.xlsx) · Excel workbook, 14 KB

**Sheet: Read first**

| RFP LIMS-2026-02: requirements and vendor responses |   |
|---|---|
| Issued | 9 February 2026 to seven firms. Five replied by 13 March 2026. One (a hospital lab product) was set aside at first read. Four went to demo. |
| Response codes | Y = meets today with standard, supported product. C = meets after configuration by a trained customer administrator. P = partly meets. R = on the product roadmap. N = does not meet. Codes are the vendors' own. |
| M and D | M = mandatory, D = desirable. How mandatory items are judged is set out in the charter, section 4. |
| What bidders were told | About 60,000 samples a year. About 160 users. 57 instruments in service. Data in BenchTrack from January 2016. Two sites, Denver and Grand Junction. Target go-live before 31 December 2026. |
| Price forms | Bidders were asked to price on those figures and to state their own charging units. Price tables are in the proposals. |
| Compiled by | T. Pruitt, 17 March 2026. Comments pasted from the vendor forms without edits, apart from trimming marketing language. |

**Sheet: Responses**

| ID | Area | Requirement | Corvane | Corvane comment | Halvorsen | Halvorsen comment | Quillen | Quillen comment | Truebatch | Truebatch comment |
|---|---|---|---|---|---|---|---|---|---|---|
| M-01 | Sample login | Log samples from a chain of custody with multiple containers, matrices and preservatives per sample. | Y | Standard, incl. tablet login | Y | Standard | Y | As in BenchTrack 6 today | Y | Standard |
| M-02 | Workflow | Schedule, prepare and analyze work by method across departments with holding-time alerts. | Y | Standard boards | Y | Standard | Y | Standard | Y | Standard; hold times by matrix |
| M-03 | Batch QC | Build preparation and analysis batches. Tie each field sample to its method blank, LCS/LCSD, MS/MSD and duplicate. Re-evaluate and flag all linked results when a batch changes. Must be standard supported product, not custom code. | Y | Batch QC supported through Workflow Studio | Y | Environmental module, standard | Y | Standard | Y | Standard; core of the product |
| M-04 | Calculations | Final results with dilution, moisture, MDL/RL logic and significant figures by method. | Y | Formula builder | Y | Standard | Y | Standard | Y | Standard |
| M-05 | Data packages | Produce Level II, III and IV data packages from the system. | C | Level II and III templates supplied; Level IV built from template kit | Y | Level II-IV | Y | Level II-IV | Y | Level II-IV incl. bookmarked PDF |
| M-06 | EDD | Produce the EDD formats we use today (12 formats, Attachment C). | Y | All 12 in library or fixed fee | C | 9 in library, 3 to configure, in estimate | Y | Carried over | Y | 11 in library, 1 built in fixed fee |
| M-07 | Isotope dilution | Calculate PFAS by isotope dilution, with labeled-compound recovery limits and flags, inside the system. | C | Formula builder template for isotope dilution | Y | Standard since 2023 | R | Release 9.2, targeted Q4 2026. See proposal 3.4 | Y | Standard since release 11 |
| M-08 | Audit trail | Record who, when, old value, new value and reason for every change to a result. Cannot be switched off. | Y | Standard | Y | Standard | Y | Standard | Y | Standard |
| M-09 | Legacy data | Results, links to raw data and audit trail from 1 January 2016 on stay retrievable for our retention period. | C | 24 months loaded; customer keeps its own export of older data | Y | Full load in estimate | Y | In-place upgrade, all data stays | Y | Two options priced, see proposal 6 |
| M-10 | Access control | Role-based access by site, department and function. | Y | Standard | Y | Standard | Y | Standard | Y | Standard |
| M-11 | Security assurance | SOC 2 Type II report, or equal independent audit, covering the service we would use, in our hands before production data is loaded. | Y | SOC 2 Type II report referenced, see proposal Appendix B | Y | Type II, period ended 30 Sep 2025 | Y | Type II, period ended 30 Nov 2025 | P | Type I dated 12 Dec 2025. Type II period in progress, see proposal 7 |
| M-12 | Sign-on | Single sign-on with our Microsoft Entra ID, with multi-factor sign-in. | Y | SAML / OIDC | Y | SAML | Y | SAML | Y | SAML; desktop client uses same sign-on |
| M-13 | Data return | Full copy of our data on request and at the end of the contract. | Y | API export | Y | Database copy | Y | Database copy | Y | See proposal 8.6 |
| M-14 | Availability | Hosted service available 99.5% or better each month. | Y | 99.9% | Y | 99.9% | Y | 99.5% | Y | 99.5% |
| D-01 | Sample login | Bar-code and tablet login at the receiving dock. | Y | Native tablet app | C | Browser on tablet | P | Bar code only | P | Bar code yes; tablet through browser, not optimized |
| D-02 | Sample login | Bottle order and cooler tracking. | Y | Standard | C | Configurable | Y | Standard | Y | Standard |
| D-03 | Sample login | Read PDF chain of custody forms automatically. | Y | AI-assisted reader | N |   | N |   | R | Under review for release 13 |
| D-04 | Workflow | Analyst workload dashboard. | Y | Drag and drop | Y | Standard | P | Report only | P | List view; chart pack extra |
| D-05 | Workflow | Subcontract lab tracking. | P | Manual status | Y | Standard | Y | Standard | Y | Standard |
| D-06 | Batch QC | Control charts and limit updates by method and matrix. | C | Chart kit | Y | Standard | Y | Standard | Y | Standard |
| D-07 | Batch QC | MDL study support under the current EPA procedure. | C | Template | Y | Standard | P | Export to workbook | Y | Standard |
| D-08 | Calculations | Hold standards and reagents with expiry and link to batches. | Y | Standard | Y | Standard | Y | Standard | Y | Standard |
| D-09 | Reporting | Client portal with result status and downloads. | Y | Standard, branded | Y | Extra site license included | C | Portal 2 add-on, included | Y | Standard, plain |
| D-10 | Reporting | Compare results with permit or cleanup limits. | Y | Standard | Y | Standard | Y | Standard | Y | Standard |
| D-11 | Reporting | Custom report writer our staff can use. | Y | Drag and drop | C | Needs SQL skill | C | Crystal-based | C | Report designer; training included |
| D-12 | Reporting | CDPHE drinking water upload. | Y | In library | C | To configure | Y | Standard | Y | Standard |
| D-13 | Integration | Pass invoicing data to our accounting system. | Y | API | Y | Connector | Y | Existing file | C | File export |
| D-14 | Integration | Two-way instrument link (worklists out, results in). | P | Results in; worklists for some models | Y | Standard | P | As today | Y | Both ways where instrument software allows |
| D-15 | Integration | Open, documented API. | Y | REST | Y | REST | P | Read only | C | REST, 60% of functions |
| D-16 | Integration | Keep working at Grand Junction when the link drops. | P | Tablet app queues login | C | Local node, extra cost | N |   | P | Instrument files queue and resend |
| D-17 | Quality | Corrective action and nonconformance tracking. | Y | Standard | Y | Standard | N |   | Y | Standard |
| D-18 | Quality | Analyst training and demonstration of capability records. | C | Forms | Y | Standard | N |   | Y | Standard |
| D-19 | Quality | Vendor-supplied validation protocol and executed test scripts. | N | Customer responsibility | Y | In estimate | N | Not needed for an upgrade | Y | Priced as validation pack |
| D-20 | Security | Data held in the United States. | Y |   | Y |   | Y |   | Y | Two US data centers |
| D-21 | Security | Separate test environment for the life of the contract. | Y | Included | Y | Included | P | 90 days during upgrade | Y | Included |
| D-22 | Security | Notice of a security incident within 72 hours. | Y | 72 hours | Y | 48 hours | Y | 72 hours | P | "Without undue delay" |
| D-23 | Support | Support desk 7 am to 7 pm Mountain. | Y | 24 x 5 chat | Y | 24 x 7 for priority 1 | P | 8 to 5 Eastern | Y | 7 to 7 Mountain |
| D-24 | Support | Named customer success contact. | Y |   | Y |   | N |   | C | Shared contact |
| D-25 | Support | User group or customer input to the roadmap. | Y | Community forum | Y | Annual meeting | Y | Annual meeting | Y | Annual meeting, customers vote on items |
| D-26 | General | Modern web interface on all functions. | Y |   | P | Admin tools are desktop | P | Web front end over older forms | P | About two thirds web; rest desktop client |

## 03\_corvane\_proposal.pdf

[Open the file](inputs/03_corvane_proposal.pdf) · PDF, 11 KB

```
--- page 1 of 5 ---
Corvane Informatics
The lab platform people like to use
Proposal to Platte Fork Analytical, Inc.
12 March 2026
Corvane Informatics, Inc., Austin, Texas. proposals@corvaneinformatics.com

--- page 2 of 5 ---
Corvane Informatics  |  Response to RFP LIMS-2026-02  |  Confidential
Page 2
1. Our understanding
Platte Fork wants one modern system from cooler to client report, live before BenchTrack support ends on 31
December 2026. You have about 160 users, 57 instruments and 60,000 samples a year across Denver and
Grand Junction. You want to take on PFAS work without adding paperwork.
Corvane is a cloud platform founded in Austin in 2017. We have 212 staff and 240 laboratory customers in
food, cannabis, materials, clinical research and environmental testing. Eleven customers are environmental
laboratories. In our 2025 customer survey, 94% of users rated the platform easy or very easy to use.
2. The platform
Everything runs in the browser or our tablet app. No desktop software. Four new releases a year arrive on their
own, with nothing for your IT team to install.
•
Receive. Tablet login with bar codes, cooler photos and a chain of custody reader.
•
Work. Boards by department show what is due and what is close to its holding time.
•
Batch. Prep and analysis batches with blanks, control samples and spikes are supported through Workflow
Studio, our visual rules tool.
•
Calculate. Formula Builder covers dilution, moisture, MDL and isotope dilution from templates.
•
Report. Level II and III templates, EDD library and a branded client portal.
•
Improve. Dashboards on turnaround, rework and workload.
Workflow Studio lets a trained administrator set most routing rules without code. Rules that act across records,
such as re-evaluating results when their parent record changes, are written as Studio scripts by Corvane
Services or by customers with JavaScript skills.
3. Data and integration
Instrument results are collected by the Corvane Agent, either from the instrument or from the chromatography
or instrument data system in front of it. We will load 24 months of BenchTrack results. For older data you keep
your own export, and we will give you a folder structure for it. Open REST API, included.
4. Unlimited users
We do not count users. Every analyst, manager, field crew lead and client can have a login at no added
charge. Labs your size often save six figures over user-based licensing.

--- page 3 of 5 ---
Corvane Informatics  |  Response to RFP LIMS-2026-02  |  Confidential
Page 3
5. Delivery plan
We go live in two phases so you see value before year end.
Phase
Scope
Start
Live
Phase 1
Sample login for all work. Metals, wet chemistry, microbiology,
radiochemistry. Reports for these departments.
15 June 2026
30 November 2026
Phase 2
Organics: volatiles, semivolatiles, pesticides, PFAS. Level IV
packages. Client portal.
1 December 2026
31 March 2027
You will be live on Corvane a full month before your 31 December date. During Phase 2 organics stays on
BenchTrack. Work that needs both departments is logged in Corvane and the organics portion is logged again
in BenchTrack. The two sets of results can be combined in the report by your project managers.
Time we will need from your team, in hours:
Phase
Weeks
QA
IT / LIMS
admin
Organics
Inorganics,
wet chem
Receiving,
client
services
Phase 1
24
70
90
30
110
50
Phase 2
17
40
50
110
20
30
Total
41
110
140
140
130
80
The plan covers configuration, interfaces, training (four remote sessions and one week on site) and user
testing. Customer is responsible for any regulatory qualification or validation activities, and these are not in the
plan or the hours above.
6. Support
Chat and phone 24 hours a day, five days a week. Median first reply 11 minutes in 2025. A named customer
success manager meets you each month. Service availability 99.9% a month, with a 5% credit for each half
point missed.
7. Price
Prices are in US dollars and firm for a June 2026 signature. The term is five years. Platform and instrument
fees rise 3% a year and no more.
Item
Year 1
Year 2
Year 3
Year 4
Year 5
Five years
Platform, Band A
$84,000
$86,520
$89,116
$91,789
$94,543
$445,967
57 connected instruments at
$420
$23,940
$24,658
$25,398
$26,160
$26,945
$127,101
Implementation, fixed fee
$95,000
$95,000
Data load, 24 months
$28,000
$28,000
Total
$230,940
$111,178
$114,514
$117,949
$121,487
$696,068
Platform bands, Year 1 prices. Your 60,000 samples a year sit in Band A with room to grow.

--- page 4 of 5 ---
Corvane Informatics  |  Response to RFP LIMS-2026-02  |  Confidential
Page 4
Band
Sample Records a year
Annual fee
A
up to 75,000
$84,000
B
75,001 to 100,000
$112,000
C
100,001 to 125,000
$146,000
D
125,001 to 160,000
$183,000
E
over 160,000
by quotation
Not included: Studio scripting beyond the standard configuration ($225 an hour), custom Level IV templates,
travel beyond the one site week, and validation support.

--- page 5 of 5 ---
Corvane Informatics  |  Response to RFP LIMS-2026-02  |  Confidential
Page 5
Appendix A. Order form terms (extract)
A.1 Platform means the hosted Corvane service in the edition named on the order form.
A.2 Authorized Users means the people Customer allows to use the Platform. There is no limit on number.
A.3 Sample Record means a record in the Platform that carries its own sample identifier, whatever its source or purpose. Records
voided within 24 hours are not counted. Records brought in by the initial data load are not counted.
A.4 Connected Instrument means each physical instrument whose results reach the Platform, directly or through another data
system.
A.5 Bands. The band for a contract year is set by the Sample Records created in that year. The band on the order form is the
minimum. If Customer passes into a higher band, the fee for that band applies to the whole contract year and is billed in arrears.
A.6 Fees are payable yearly in advance from the signature date. Implementation and data load fees are payable 50% at signature
and 50% at Phase 1 go-live.
A.7 Liability of either party is limited to fees paid in the twelve months before the claim. Breach of confidentiality is limited to twice
that amount.
A.8 Data return. For 60 days after the term Customer may export its data through the API.
Appendix B. Security summary
The Platform runs in the Northgate Cloud central region on shared infrastructure with logical separation by customer. Data is
encrypted in transit and at rest. Northgate Cloud holds a SOC 2 Type II report for the period 1 October 2024 to 30 September 2025,
which we can share under a non-disclosure agreement. Corvane's own development, access and support processes are aligned to
the SOC 2 criteria. An outside firm ran a penetration test in August 2025 with no critical findings. Security incidents are notified within
72 hours.
Appendix C. References
Sunmark Nutrition Labs, Phoenix, AZ. Gulf Prairie Environmental, Beaumont, TX. Contact details sent separately.
```

## 04\_halvorsen\_proposal.pdf

[Open the file](inputs/04_halvorsen_proposal.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Halvorsen Scientific Systems
Halvorsen LIMS Enterprise with Environmental Module
Proposal for Platte Fork Analytical, Inc., Denver, Colorado
13 March 2026
Halvorsen Scientific Systems, Minneapolis, Minnesota. rfp@halvorsenscientific.com

--- page 2 of 3 ---
Halvorsen Scientific Systems  |  Response to RFP LIMS-2026-02  |  Confidential
Page 2
1. Executive summary
Halvorsen Scientific Systems has built laboratory software since 1991. Halvorsen LIMS Enterprise is in use at
610 sites in 22 countries, including 74 environmental and public health laboratories. We propose the Enterprise
edition with the Environmental Module, hosted by Halvorsen in two US data centers.
We meet all 14 mandatory requirements. Thirteen are standard product. One (three of your twelve EDD
formats) needs configuration that is in our estimate.
2. Solution
2.1 Environmental Module. Sample login by chain of custody, method-based scheduling, holding-time
control, preparation and analysis batches with full QC linkage, control charts, Level II to IV data packages,
permit limit checks. Isotope dilution has been standard since 2023.
2.2 Quality. Corrective action, training records, document control and equipment calibration are in the base
product.
2.3 Instruments. The Halvorsen Connect gateway reads from instrument data systems and serial devices. Up to
25 gateway channels are in the base subscription. Systems that share a network folder or database share a
channel.
2.4 Administration. Most customers of your size have one full-time LIMS administrator and a trained deputy.
3. Security and assurance
SOC 2 Type II report on the Halvorsen hosted service, period 1 October 2024 to 30 September 2025, no
exceptions in the auditor's opinion. ISO/IEC 27001 certificate held since 2016. Both are available under
non-disclosure agreement. Incident notice within 48 hours.
4. Implementation
Implementation is carried out by Kestrel Row Consulting, our certified partner in Minneapolis, under Halvorsen
oversight. Kestrel Row has delivered 31 Halvorsen projects. Phases run in order. Validation protocol, executed
vendor scripts and support for your validation are part of phase 4.
Phase
Weeks
QA
IT / LIMS
admin
Organics
Inorganics, wet
chem
Receiving,
client services
1. Requirements and design
8
50
60
50
50
30
2. Configuration, reports, gateway
16
80
200
90
80
50
3. Data migration, January 2016 on
10
90
220
30
30
20
4. Validation, training, parallel run
10
200
80
120
110
70
Total
44
420
560
290
270
170
The plan of 44 weeks is based on the customer hours shown being available when needed. From a 15 June 2026
start it gives a go-live in April 2027. We recognize that this is later than your target date. In our judgment a
shorter plan for a laboratory with your method list would not be responsible.

--- page 3 of 3 ---
Halvorsen Scientific Systems  |  Response to RFP LIMS-2026-02  |  Confidential
Page 3
5. Pricing
Subscription is by named user. Each person with an account needs a license. Subscription starts at signature and
is payable yearly in advance. The yearly increase is fixed at 4% for the first five years.
Item
Basis
Amount
Full user subscription
142 named users at $1,020 a year
$144,840 a year
View-only subscription
21 named users at $210 a year
$4,410 a year
Year 1 subscription
$149,250
Years 2 to 5
4% a year
$155,220, $161,429, $167,886,
$174,601
Five-year subscription
$808,386
Implementation services
Estimate, 1,480 hours at $195, billed as worked
$288,600
Travel
Estimate, billed at cost
$22,000
Five-year total
$1,118,986
User counts come from the account list supplied by Platte Fork in answer to bidder question 14. Additional
users are charged at the same rates.
Services are billed monthly on actual hours. The figure above is an estimate given in good faith and is not a
ceiling. Changes in data quality, scope or customer availability may change the hours.
6. Principal terms
-
Five-year term.
-
Liability limited to fees paid in the previous 12 months; $2 million for breach of customer data.
-
Full database copy on exit at no charge, within 30 days.
-
Availability 99.9% a month, with credits of 5% to 15% of the monthly fee.
-
Kestrel Row project manager and lead named in the contract and not changed without your consent.
-
This offer is open until 30 June 2026.
7. References
A state agriculture laboratory and a water utility laboratory in the upper Midwest. Names were given to your
administrator by telephone at the customers' request.
```

## 05\_quillen\_proposal.pdf

[Open the file](inputs/05_quillen_proposal.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Quillen Software
BenchTrack Cloud for Platte Fork Analytical
Response to RFP LIMS-2026-02, customer site 4471
11 March 2026
Quillen Software, Columbus, Ohio. sales@quillensoftware.com

--- page 2 of 3 ---
Quillen Software  |  Response to RFP LIMS-2026-02  |  Confidential
Page 2
1. The easy move
You have run BenchTrack since 2016. You know it, your clients know its reports, and your staff can work it in
their sleep. BenchTrack Cloud is the same system, hosted by us, with a web front end and a better portal. Over
60 BenchTrack 6 customers have made the move since 2024.
2. What changes and what does not
Area
Change
Screens
New web front end. Field names and steps stay the same.
Data
Upgraded in place. All records from January 2016 come with you, audit trail included.
Instruments
Existing interfaces carry over. We test each one with you.
Reports and EDDs
Carried over. We re-point 34 reports and 12 EDDs.
Servers
None. We host in two US data centers.
Portal
Portal 2 replaces the current portal.
3. Meeting your requirements
3.1 We meet 13 of 14 mandatory items with the current release, 9.1.
3.2 Batch QC, data packages and holding times work as they do for you today.
3.3 Our hosted service has a SOC 2 Type II report for the period 1 December 2024 to 30 November 2025.
3.4 PFAS. Isotope dilution is planned for release 9.2, targeted for Q4 2026. It will cover EPA Methods 533 and
1633, with labeled-compound recoveries and limits. Until then, customers calculate in a controlled workbook
and import final results. We know this matters to you and several other customers.
Statements about future releases describe current plans. They are not a commitment to deliver any feature and should not be relied
on in a purchase decision. Timing and content may change without notice.
4. Plan
Twenty weeks from kickoff. With a start on 15 June 2026 you would be live on 2 November 2026. As this is an
upgrade of a system already in use, no revalidation is anticipated. Time we need from your team, in hours:
Phase
Weeks
QA
IT / LIMS
admin
Organics
Inorganics,
wet chem
Receiving,
client
services
Upgrade, testing and training
20
70
120
50
50
50
Total
20
70
120
50
50
50
We suggest a weekend cutover. Release 9.2 would be applied to your site as a routine update when it ships.
5. Price
Site subscription, any number of users, instruments or samples, for laboratories of up to 250 staff. Five-year
term. The yearly increase is fixed at 5%. Payable yearly in advance from signature.

--- page 3 of 3 ---
Quillen Software  |  Response to RFP LIMS-2026-02  |  Confidential
Page 3
Item
Year 1
Year 2
Year 3
Year 4
Year 5
Five years
Subscription
$68,000
$71,400
$74,970
$78,719
$82,654
$375,743
Upgrade services, fixed
$74,000
$74,000
Total
$142,000
$71,400
$74,970
$78,719
$82,654
$449,743
Upgrade services are billed half at signature and half at go-live. Sign by 30 June 2026 and extended support
fees for BenchTrack 6 are waived until your upgrade is done.
6. Terms
•
Liability limited to fees paid in the previous 12 months.
•
Database copy on exit, no charge.
•
Availability 99.5% a month.
•
Support 8 am to 5 pm Eastern, Monday to Friday.
•
Offer open until 30 June 2026.
7. References
City of Marlow utility laboratory. Tidewater Analytical Group, Norfolk, VA.
```

## 06\_truebatch\_proposal.pdf

[Open the file](inputs/06_truebatch_proposal.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
Truebatch Software
LIMS for environmental laboratories
Proposal to Platte Fork Analytical, Inc.
13 March 2026
Truebatch Software, LLC, Knoxville, Tennessee. bids@truebatchsoftware.com

--- page 2 of 4 ---
Truebatch Software  |  Response to RFP LIMS-2026-02  |  Confidential
Page 2
1. Who we are
Truebatch Software makes one product for one kind of customer: LIMS for environmental laboratories. We
started in Knoxville in 1998. 88 laboratories run Truebatch today, from 12 to 400 staff. Our people have worked
in labs like yours. We have 43 employees.
In October 2025 Truebatch was bought by Garnet Peak Software Partners, which holds 14 specialist software
companies. Our team, product and office are unchanged.
2. How the product fits
The preparation batch and the analysis batch are the center of the product. Every result knows its blank, control
sample, spikes and duplicate. When a batch changes, the links and flags are worked out again and the audit trail
shows why. This is standard and has been since version 3.
-
PFAS by isotope dilution, EPA 533, 537.1 and 1633, standard since release 11.
-
Level II, III and IV data packages with bookmarks.
-
Eleven of your 12 EDD formats are in the library. We will build the other within the fixed fee.
-
Control charts, MDL studies, standards and reagents, training records.
-
Client portal.
Our screens are dense. About two thirds of functions run in the browser. The rest use a Windows client. Moving
the rest to the browser is the main work in releases 13 and 14. Tablet login works through the browser and is not
yet tuned for small screens.
3. Instruments
Truebatch Link reads result files, database tables and serial output, and sends worklists back where the
instrument software allows. The charge is per connection. A connection is one network share, database or
network port that Link reads. It does not matter how many instruments write to it, and folders inside a share are
not counted separately.
4. Licenses
Licenses are concurrent and sold in packs of five. A license is held by a person who is signed in. Someone
signed in at two workstations holds one license. A session that is idle for 20 minutes gives its license back.
Instrument and system accounts do not use licenses. Any number of people may have accounts, view-only
included. During the first 36 months you may add packs at the price in this proposal.
We do not know your sign-in pattern. For this proposal we have assumed 110 licenses for your 160 users, which
is our usual two-thirds rule.
5. Implementation
Phases run in order. Validation and the parallel run start only after you have accepted the migrated data, because
they are done on the finished system. The validation pack gives you the protocol and our executed scripts, and
your hours in phase 4 allow for using it. We do not recommend going live before your Quality Manager has
signed the validation.
Customer hours with migration Option A, all data from January 2016:

--- page 3 of 4 ---
Truebatch Software  |  Response to RFP LIMS-2026-02  |  Confidential
Page 3
Phase
Weeks
QA
IT / LIMS
admin
Organics
Inorganics, wet
chem
Receiving,
client services
1. Discovery and design
6
30
30
30
30
20
2. Configuration, reports, connections
14
40
120
60
50
40
3. Data migration, Option A
14
160
330
40
40
10
4. Validation, training, parallel run
8
150
60
90
80
60
Total
42
380
540
220
200
130
Customer hours with migration Option B, 24 months plus archive:
Phase
Weeks
QA
IT / LIMS
admin
Organics
Inorganics, wet
chem
Receiving,
client services
1. Discovery and design
6
30
30
30
30
20
2. Configuration, reports, connections
14
40
120
60
50
40
3. Data migration, Option B
6
40
100
10
10
10
4. Validation, training, parallel run
8
150
60
90
80
60
Total
34
260
310
190
170
130
From kickoff on 15 June 2026, our plan durations give a go-live of 5 April 2027 with Option A and 8 February
2027 with Option B, if your people have the hours above when each phase needs them. We cannot promise 31
December 2026 for a laboratory of your size and would be wary of anyone who did. The configured system is
delivered to your test environment at the end of phase 2, about 2 November 2026.
6. Migration options
Item
What you get
Price
6.1 Option A
All samples, results, raw-data links and audit trail from January 2016 loaded
into Truebatch. Older records need review and clean-up by your staff.
$86,000
6.2 Option B
Most recent 24 months loaded into Truebatch, audit trail included. Everything
from January 2016 placed in a searchable read-only archive: results, final
reports and raw-data links. Audit trail of archived records is not included.
$38,000, plus archive
hosting of $3,600 a year
from Year 2
6.3 Archive audit trail
Adds the full audit trail to the Option B archive, searchable by sample and user.
$6,500
7. Security
We host in two US data centers. Our independent auditor issued a SOC 2 Type I report on the Truebatch hosted
service on 12 December 2025, with no exceptions. The Type II examination by the same firm covers 1 January
to 30 June 2026. The engagement letter is in place and the report is due in September 2026. We can share the
Type I report and the engagement letter. The data centers have their own SOC 2 Type II reports.
8. Price and terms
8.1 Price as proposed, with Option A and the counts in your RFP.

--- page 4 of 4 ---
Truebatch Software  |  Response to RFP LIMS-2026-02  |  Confidential
Page 4
Item
Basis
Amount
Subscription, Year 1
110 licenses at $1,180, billed at 50% while you are
implementing
$64,900
Subscription, Years 2 and 3
110 licenses at $1,180
$129,800 a year
Subscription, Years 4 and 5
Shown at today's price for budgeting only
$129,800 a year
Truebatch Link
57 connections at $2,900, one time
$165,300
Implementation services
Fixed fee, travel included
$128,000
Migration Option A
Fixed fee
$86,000
Validation pack
Protocol and executed scripts
$14,000
Five-year total
$977,400
Subscription, Link maintenance, hosting, test environment and support are included in the license price.
Subscription is payable yearly in advance.
8.2 Term and renewal. Initial term 36 months from signature, prices fixed. The agreement then renews for 12
months at a time at the list price in force, unless either party gives notice 120 days before the end of the term.
8.3 Payment. One-time charges are due 60% at signature and 40% on delivery of the configured system to the
test environment. Connections, migration and the validation pack are included in this schedule.
8.4 Acceptance. Each deliverable is taken as accepted ten business days after delivery unless Customer reports
a material defect in writing.
8.5 Liability. Truebatch's total liability for any claim is limited to the fees paid in the three months before the
claim.
8.6 Data on exit. Truebatch will supply a backup of Customer's data in Truebatch format within 60 days of the
end of the agreement. Other formats are available at our hourly rate in force.
8.7 Staffing. Truebatch assigns and may change project staff at its discretion.
8.8 Assignment. Customer may not assign the agreement without consent. Truebatch may assign it to an
affiliate or a successor.
8.9 Service level. Availability 99.5% a month, scheduled maintenance excepted. Availability is a target.
Security incidents are notified without undue delay.
8.10 Validity. Prices are open for acceptance until 22 May 2026.
9. References
Ohio Valley Testing, Evansville, IN. Redbud Analytical, Tulsa, OK. Cascade Shoreline Laboratories, Tacoma,
WA. Redbud was a hard project and we would like you to hear about it from them.
```

## 07\_panel\_scores.xlsx

[Open the file](inputs/07_panel_scores.xlsx) · Excel workbook, 17 KB

**Sheet: Summary**

| Panel scoring summary - RFP LIMS-2026-02 |   |   |   |   |   |
|---|---|---|---|---|---|
| Scored 30 March - 3 April 2026 from the written proposals and the demos of 23-27 March. Reference calls came after. Cells are the plain average of the scores given. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 4.1667 | 4 | 3.5 | 4.5 |
| Reports, data packages and EDDs | 12 | 4.1667 | 4.1667 | 3.6667 | 4 |
| Ease of use | 10 | 4.6667 | 3.2 | 3.5 | 2.5 |
| Instruments and integration | 8 | 4 | 4.2 | 4 | 3.6667 |
| Implementation approach | 10 | 4.3333 | 3.4 | 4.1667 | 3 |
| Security and hosting | 5 | 4.1667 | 4.3333 | 3.6667 | 2.8333 |
| Vendor strength and support | 5 | 3.8333 | 4.3333 | 3.5 | 3 |
| Technical points (out of 70) | 70 | 59.0667 | 54.5867 | 51.7 | 50.3 |
| Five-year price as proposed |   | 696068 | 1118986 | 449743 | 977400 |
| Price points (out of 30), lowest price = 30 |   | 19.3836 | 12.0576 | 30 | 13.8043 |
| Total | 100 | 78.4502 | 66.6443 | 81.7 | 64.1043 |
| Prices on row 13 are straight off the proposal price tables. Not yet checked or put on a common footing. - TP 4/3 |   |   |   |   |   |

**Sheet: Guadalupe Rivera**

| Score sheet - Guadalupe Rivera |   |   |   |   |   |
|---|---|---|---|---|---|
| RFP LIMS-2026-02. Score 1 (poor) to 5 (excellent). Leave blank if you did not see it. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 4 | 4 | 3 | 5 |
| Reports, data packages and EDDs | 12 | 4 | 4 | 4 | 4 |
| Ease of use | 10 | 5 | 3 | 3 | 3 |
| Instruments and integration | 8 | 4 | 5 | 4 | 4 |
| Implementation approach | 10 | 4 | 4 | 4 | 3 |
| Security and hosting | 5 | 4 | 4 | 3 | 3 |
| Vendor strength and support | 5 | 4 | 4 | 4 | 3 |
| Comments |   | Best looking product by a mile. My analysts would fight for this one. |   |   | Knows our work cold. Looks like 2009. |

**Sheet: Homer Flores**

| Score sheet - Homer Flores |   |   |   |   |   |
|---|---|---|---|---|---|
| RFP LIMS-2026-02. Score 1 (poor) to 5 (excellent). Leave blank if you did not see it. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 4 | 4 | 3 | 4 |
| Reports, data packages and EDDs | 12 | 3 | 4 | 3 | 3 |
| Ease of use | 10 | 4 | 3 | 3 | 2 |
| Instruments and integration | 8 | 3 | 4 | 3 | 3 |
| Implementation approach | 10 | 4 | 4 | 3 | 3 |
| Security and hosting | 5 | 4 | 4 | 3 | 2 |
| Vendor strength and support | 5 | 4 | 4 | 3 | 3 |
| Comments |   | Would like to see batch QC done on our own data, not theirs. |   |   | Audit trail screens were the clearest of the four. Type II report still to come. |

**Sheet: Terry Pruitt**

| Score sheet - Terry Pruitt |   |   |   |   |   |
|---|---|---|---|---|---|
| RFP LIMS-2026-02. Score 1 (poor) to 5 (excellent). Leave blank if you did not see it. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 4 | 4 | 4 | 4 |
| Reports, data packages and EDDs | 12 | 5 | 4 | 4 | 5 |
| Ease of use | 10 | 5 | 4 | 4 | 2 |
| Instruments and integration | 8 | 4 | 4 | 5 | 4 |
| Implementation approach | 10 | 4 | 3 | 4 | 3 |
| Security and hosting | 5 | 4 | 5 | 4 | 3 |
| Vendor strength and support | 5 | 4 | 5 | 4 | 3 |
| Comments |   |   | Solid but heavy. Two admins minimum? | Easiest path for me. Same database underneath. |   |

**Sheet: Bobby Perry**

| Score sheet - Bobby Perry |   |   |   |   |   |
|---|---|---|---|---|---|
| RFP LIMS-2026-02. Score 1 (poor) to 5 (excellent). Leave blank if you did not see it. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 4 | 5 | 3 | 5 |
| Reports, data packages and EDDs | 12 | 5 | 4 | 4 | 4 |
| Ease of use | 10 | 5 |   | 4 | 3 |
| Instruments and integration | 8 | 5 |   | 4 | 4 |
| Implementation approach | 10 | 4 |   | 5 | 3 |
| Security and hosting | 5 | 5 | 5 | 4 | 3 |
| Vendor strength and support | 5 | 4 | 4 | 4 | 3 |
| Comments |   | Login on the tablet was great. | Had to leave at 10:40 for a truck. Left blank what I did not see. |   |   |

**Sheet: Julia Butler**

| Score sheet - Julia Butler |   |   |   |   |   |
|---|---|---|---|---|---|
| RFP LIMS-2026-02. Score 1 (poor) to 5 (excellent). Leave blank if you did not see it. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 5 | 4 | 4 | 5 |
| Reports, data packages and EDDs | 12 | 4 | 4 | 4 | 4 |
| Ease of use | 10 | 5 | 3 | 4 | 3 |
| Instruments and integration | 8 | 4 | 4 | 4 | 4 |
| Implementation approach | 10 | 5 | 3 | 5 | 3 |
| Security and hosting | 5 | 4 | 4 | 4 | 3 |
| Vendor strength and support | 5 | 4 | 4 | 3 | 3 |
| Comments |   | Client portal!! |   | Clients would notice no change, which is good and bad. |   |

**Sheet: Justin Pierce**

| Score sheet - Justin Pierce |   |   |   |   |   |
|---|---|---|---|---|---|
| RFP LIMS-2026-02. Score 1 (poor) to 5 (excellent). Leave blank if you did not see it. |   |   |   |   |   |
| Criterion | Weight | Corvane | Halvorsen | Quillen | Truebatch |
| Fit to environmental lab workflow | 20 | 4 | 3 | 4 | 4 |
| Reports, data packages and EDDs | 12 | 4 | 5 | 3 | 4 |
| Ease of use | 10 | 4 | 3 | 3 | 2 |
| Instruments and integration | 8 | 4 | 4 | 4 | 3 |
| Implementation approach | 10 | 5 | 3 | 4 | 3 |
| Security and hosting | 5 | 4 | 4 | 4 | 3 |
| Vendor strength and support | 5 | 3 | 5 | 3 | 3 |
| Comments |   |   |   | PFAS still lives in our spreadsheets with this one, at least for now. | PFAS math right the first time, incl. recoveries on the labeled compounds. |

## 08\_demo\_and\_reference\_notes.docx

[Open the file](inputs/08_demo_and_reference_notes.docx) · Word document, 40 KB

#### LIMS demos and reference calls: notes

Terry Pruitt. Demos 23-27 March 2026, reference calls 6-15 April 2026. Typed up from my notebook so forgive the shorthand. Quotes are close to word for word.

##### Part 1. Demos

Each vendor had three hours and the same eight-step script: (1) log in a 12-sample groundwater order, (2) build a metals prep batch with QC, then move two samples to another batch, (3) run a PFAS isotope dilution result, (4) print a Level IV package, (5) make an EQuIS file, (6) show the audit trail on a changed result, (7) have an administrator add a test, (8) export our data.

###### Corvane, Monday 23 March

Step 1. Tablet login, photo of the cooler, done in four minutes. Bobby tried it himself and was grinning. Best of the week.

Step 2. Opened a finished metals batch with the blank, LCS and spikes already attached. Clean screen, red and green flags. Guadalupe asked them to do the second half of the step and move two samples to the next batch. The samples moved. The flags and the link to the old blank stayed where they were. Presenter said "that rule would be a Workflow Studio script, our services folks write those all the time." They were running long so we went on.

Step 3. Built the calculation live in the formula builder from a template. Right answer on our test data. Recovery limits had to be typed in per compound.

Step 4. Level II looked excellent. Level IV was a mock-up PDF.

Steps 5-8. EQuIS file passed the checker. Audit trail fine. Justin added a test with no help in two minutes. Export through the API, showed a JSON file.

Room was buzzing. Julia wants the client portal now.

###### Halvorsen, Tuesday 24 March

Steps 1-3. All done, all by the book. Login took eleven minutes. Batch move worked, flags re-ran. PFAS fine.

Step 4. Full Level IV, 214 pages, bookmarked.

Steps 5-8. Fine. Adding a test took a consultant and about 20 fields. The work would be done by a partner firm in Minneapolis; two of their people were on the call and were sharp. Bobby left at 10:40 for a truck.

###### Quillen (BenchTrack Cloud), Thursday 26 March

Steps 1-2. Same as what we do today with rounder corners. Batch move worked.

Step 3. Not shown. Product manager walked through slides for release 9.2. Asked for a date he said "Q4 is the target, we feel good about it." Asked if they would put it in the contract he said he would have to take that back. No answer as of 15 April; I have chased twice.

Steps 4-8. Fine, all familiar. Export is a database copy.

###### Truebatch, Friday 27 March

Step 1. Nine minutes, mostly keyboard. Screens are busy. Bobby: "I'd need a week before I stopped swearing at it."

Step 2. Built the batch, moved two samples, everything re-linked and re-flagged without anyone touching it. Homer asked to pull the LCS and re-run; also fine.

Step 3. PFAS right first time, labeled-compound recoveries flagged on their own. Justin threw in a sample with a failed recovery and it was caught.

Step 4. Level IV, bookmarked. Step 5 passed. Step 6, best audit trail of the four.

Step 7. Took the presenter six minutes and two windows. Step 8. Exported a backup file in their own format. When I asked for CSV or SQL she said "we can do that, it is just hours."

The demo was run by their senior implementation consultant, not sales. 19 years in environmental labs. She would be "likely" on our project.

##### Part 2. Reference calls

Two or three each, names supplied by the vendors. I called all of them with the same question list. Lab names only, we promised not to quote individuals.

###### Corvane 1: Sunmark Nutrition Labs, Phoenix (7 April)

Food and supplement testing. 41 staff, about 9,000 samples a year. Live 22 months, went live in ten weeks. Would buy again tomorrow. Love the tablet app and portal. No batch QC in our sense; each product lot stands alone. Their lab director is on the Corvane customer advisory board and has spoken at the user meeting twice.

###### Corvane 2: Gulf Prairie Environmental, Beaumont (9 April)

Environmental lab. 68 staff, about 22,000 client samples a year. Live 14 months. Analysts like it. "We had services write the prep batch logic, three months after we thought we were done. It works now." Extra cost was \$61,000. Each big release since has needed the scripts checked again.

Also said the bill surprised them in year two: "We went up a band and we had not grown. Read the order form." Had no time to go into it.

Support quick and friendly. Did their own validation after go-live, with a finding from their assessor for the order they did it in.

###### Halvorsen 1: a state agriculture laboratory (8 April)

160 staff. Live four years. Rock solid. Project ran 19 months against a plan of 11. Services were estimated at 1,150 hours and came in at 1,910, all billed. "Worth it in the end but hold on to your wallet."

###### Halvorsen 2: a water utility laboratory in the upper Midwest (10 April)

35 staff. Live two years. Happy. One full-time administrator plus half of another.

###### Quillen 1: City of Marlow utility laboratory (6 April)

18 staff. Moved from BenchTrack 6 to Cloud last summer over about ten weeks. Smooth. They do metals, wet chemistry and coliforms. No organics.

###### Quillen 2: Tidewater Analytical Group, Norfolk (13 April)

Environmental lab, 120 staff. On Cloud 14 months. Good on the daily work. On PFAS: "Isotope dilution was coming in 8.9, then in 9.0. We were first told spring 2024. We are still on workbooks." Could not say whether 9.2 was any different.

###### Truebatch 1: Ohio Valley Testing, Evansville (7 April)

Environmental lab, 240 staff, three sites, about 130,000 samples a year. Live three years. "Ugly and it never loses a sample." New hires take about a month to get quick. Went live two weeks late. Renewal in January 2026 went up 11%, the first one since the change of ownership; before that it was 3% every year.

###### Truebatch 2: Redbud Analytical, Tulsa (14 April)

Environmental lab, 95 staff. Seven months late and they are still sore about it. Started with two years of data to load. In month four their new owner asked for everything back to 2009, about the time the Truebatch lead consultant was moved to another customer. Clean-up of old records fell on their QA manager, who was also running an assessment. "Nobody had hours for it." Working well now, fourteen months in. Would they buy again? Long pause, then "yes, but I would hold on to the consultant and leave the old data alone."

###### Truebatch 3: Cascade Shoreline Laboratories, Tacoma (15 April)

Environmental lab, 150 staff, big PFAS program, about 70,000 samples a year. Live 20 months. Isotope dilution runs untouched. Used the vendor validation pack, finished validation before cutover, assessor had no findings on the LIMS. Same consultant start to finish. Said the support desk has been slower since the sale, two days instead of one for ordinary tickets.

##### Loose ends

- I have not asked Quillen about the extension price again, the email from March is in the folder.

- Nobody has talked terms with anyone. All four know we decide on 30 April and nothing more.

- Truebatch told me on the 15th they are 43 people and profitable. Did not offer accounts and I did not ask.

## 09\_lab\_operations\_data.xlsx

[Open the file](inputs/09_lab_operations_data.xlsx) · Excel workbook, 20 KB

**Sheet: Instruments**

| Instrument list - Denver and Grand Junction |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Maintained by T. Pruitt. Last walked down 2 March 2026. Bench meters and balances are left off; those readings are typed in and will stay that way. |   |   |   |   |   |   |   |   |   |
| Asset | Site | Department | Technique | Make / model | Year | Status | Data system | Results written to | Notes |
| PF-1041 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer Avio 550 | 2011 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP02 |   |
| PF-1048 | Denver | Metals | Mercury CVAA | Teledyne QuickTrace M-7600 | 2021 | In service | QuickTrace | \\\\pf-hg01\\results\\HG02 |   |
| PF-1055 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer NexION 1000 | 2023 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP03 |   |
| PF-1062 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer NexION 2000 | 2022 | In service | Syngistix | \\\\PF-icp01\\syngistix\\ICP04 |   |
| PF-1069 | Denver | Metals | ICP-MS | Thermo iCAP RQ | 2015 | In service | Qtegra | \\\\pf-icp02\\qtegra\\export | On lease to Aug 2028 |
| PF-1076 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer Avio 550 | 2021 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP05 |   |
| PF-1083 | Denver | Metals | GFAA | PerkinElmer AAnalyst 600 | 2005 | Retired 2025 | WinLab32 | \\\\pf-old02\\winlab\\AA1 | Parts only |
| PF-1090 | Denver | Metals | Mercury CVAA | Teledyne QuickTrace M-7600 | 2011 | In service | QuickTrace | \\\\pf-hg01\\results\\HG01 |   |
| PF-1097 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer NexION 2000 | 2013 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP01 |   |
| PF-1104 | Denver | Microbiology | Quanti-Tray reader | IDEXX Sealer PLUS / reader PC | 2009 | In service | CSV drop | \\\\pf-mic01\\quanti\\out |   |
| PF-1111 | Denver | Organics | LC-MS/MS | Agilent 6470B | 2015 | In service | MassHunter | \\\\pf-ms01\\mhunter\\LCMS03 | PFAS - second unit, qualified Nov 2025 |
| PF-1118 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2021 | In service | MassHunter | \\\\pf-voa01\\data\\MSV06 | Low-level 8260 SIM |
| PF-1125 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890B | 2014 | In service | OpenLab CDS | \\\\PF-cds02\\openlab\\GC04 |   |
| PF-1132 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890A | 2020 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC03 | Pesticides / PCBs only |
| PF-1139 | Denver | Organics | GC-ECD | HP 6890 | 2003 | Retired 2024 | ChemStation | \\\\pf-old02\\chem\\GC11 | Awaiting surplus |
| PF-1146 | Denver | Organics | GC-ECD / GC-FID | Agilent 8890 | 2020 | In service | OpenLab CDS | \\\\PF-cds02\\openlab\\GC08 | Backup for GC05 |
| PF-1153 | Denver | Organics | GC/MS - semivolatiles | Agilent 8890/5977B | 2009 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS01 |   |
| PF-1160 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890B | 2022 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC07 |   |
| PF-1167 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890A | 2019 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC09 |   |
| PF-1174 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890A | 2020 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC06 |   |
| PF-1181 | Denver | Organics | HPLC-UV | Dionex UltiMate 3000 | 2012 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\LC01 |   |
| PF-1188 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2012 | In service | MassHunter | \\\\pf-voa01\\data\\MSV07 |   |
| PF-1195 | Denver | Organics | HPLC-UV | Dionex UltiMate 3000 | 2015 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\LC02 | Explosives |
| PF-1202 | Denver | Organics | GC/MS - semivolatiles | Agilent 7890B/5977A | 2016 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS06 |   |
| PF-1209 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890B | 2018 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC01 |   |
| PF-1216 | Denver | Organics | GC/MS - semivolatiles | Agilent 8890/5977B | 2014 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS05 | PAH SIM |
| PF-1223 | Denver | Organics | GC-ECD / GC-FID | Agilent 8890 | 2021 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC05 |   |
| PF-1230 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2019 | In service | MassHunter | \\\\PF-voa01\\data\\MSV08 |   |
| PF-1237 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2023 | In service | MassHunter | \\\\pf-voa01\\data\\MSV01 | Teledyne Tekmar P&amp;T front end |
| PF-1244 | Denver | Organics | Extraction log | Dionex ASE 350 | 2017 | In service | ASE log export | \\\\pf-ext01\\ase\\log |   |
| PF-1251 | Denver | Organics | LC-MS/MS | Agilent 6470B | 2022 | In service | MassHunter | \\\\pf-ms01\\mhunter\\LCMS01 |   |
| PF-1258 | Denver | Organics | GC-ECD / GC-FID | Agilent 8890 | 2013 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC02 |   |
| PF-1265 | Denver | Organics | GC/MS - semivolatiles | Agilent 8890/5977B | 2011 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS03 |   |
| PF-1272 | Denver | Organics | LC-MS/MS | Agilent 6495C | 2012 | In service | MassHunter | \\\\pf-ms01\\mhunter\\LCMS02 | PFAS |
| PF-1279 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2009 | In service | MassHunter | \\\\pf-voa01\\data\\MSV03 |   |
| PF-1286 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2016 | In service | MassHunter | \\\\pf-voa01\\data\\MSV05 |   |
| PF-1293 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2022 | In service | MassHunter | \\\\PF-voa01\\data\\MSV04 |   |
| PF-1300 | Denver | Organics | GC/MS - semivolatiles | Agilent 7890B/5977A | 2010 | In service | MassHunter | \\\\PF-ms01\\mhunter\\MSS04 |   |
| PF-1307 | Denver | Organics | GC/MS - semivolatiles | Agilent 7890B/5977A | 2023 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS02 |   |
| PF-1314 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2017 | In service | MassHunter | \\\\pf-voa01\\data\\MSV02 |   |
| PF-1321 | Denver | Radiochemistry | Gamma spectroscopy | Ortec GEM HPGe | 2021 | In service | GammaVision | \\\\pf-rad01\\gamma\\out |   |
| PF-1328 | Denver | Radiochemistry | Gas proportional counter | Protean WPC-9550 | 2012 | In service | Vista | \\\\pf-rad01\\gpc\\out |   |
| PF-1335 | Denver | Wet chemistry | Ion chromatography | Dionex Integrion | 2018 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC02 |   |
| PF-1342 | Denver | Wet chemistry | Autotitrator (stand-alone) | Mantech PC-1300 | 2011 | In service | Serial | 10.20.4.31:4001 | Through serial-to-IP box |
| PF-1349 | Denver | Wet chemistry | Autotitrator | Metrohm 855 | 2016 | In service | tiamo | \\\\pf-wet01\\titrator\\T01 |   |
| PF-1356 | Denver | Wet chemistry | Ion chromatography | Dionex Integrion | 2020 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC05 |   |
| PF-1363 | Denver | Wet chemistry | TKN digestion / distillation | Foss Kjeltec 8400 | 2022 | In service | SQL export | SQL: PF-SQL02\\KJELTEC |   |
| PF-1370 | Denver | Wet chemistry | Autotitrator | Metrohm 855 | 2011 | In service | tiamo | \\\\pf-wet01\\titrator\\T02 |   |
| PF-1377 | Denver | Wet chemistry | BOD robot | Skalar SP2000 | 2009 | In service | Serial | 10.20.4.32:4001 |   |
| PF-1384 | Denver | Wet chemistry | TOC | Shimadzu TOC-L | 2018 | In service | LabSolutions TOC | \\\\pf-wet01\\toc\\TOC01 |   |
| PF-1391 | Denver | Wet chemistry | Ion chromatography | Dionex ICS-6000 | 2010 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC01 |   |
| PF-1398 | Denver | Wet chemistry | Ion chromatography | Dionex ICS-2100 | 2012 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC03 |   |
| PF-1405 | Denver | Wet chemistry | Ion chromatography | Dionex ICS-6000 | 2009 | In service | Chromeleon 7 | \\\\PF-cds01\\chromeleon\\IC04 |   |
| PF-1412 | Denver | Wet chemistry | Discrete / flow analyzer | Seal AQ400 | 2021 | In service | Vendor export | \\\\pf-wet01\\discrete\\DA01 |   |
| PF-1419 | Denver | Wet chemistry | TOC | Shimadzu TOC-L | 2018 | In service | LabSolutions TOC | \\\\pf-wet01\\toc\\TOC02 |   |
| PF-1426 | Denver | Wet chemistry | Discrete analyzer | Konelab 20 | 2006 | Retired 2023 | Vendor export | \\\\pf-old03\\kone\\out |   |
| PF-1433 | Denver | Wet chemistry | Discrete / flow analyzer | Lachat QuikChem 8500 | 2011 | In service | Vendor export | \\\\pf-wet01\\discrete\\DA03 |   |

… (3 more rows in the original file)

**Sheet: Monthly volumes**

| BenchTrack monthly counts, Jan 2024 - Mar 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Count of sample records by type. Each record has its own lab ID in BenchTrack. QC records are the ones the lab makes itself: method blank, lab control (LCS/LCSD), matrix spike (MS/MSD), duplicate. |   |   |   |   |   |   |
| Month | Field samples | Method blanks | LCS / LCSD | MS / MSD | Duplicates | Work orders |
| 2024-01-01 | 3343 | 341 | 531 | 531 | 182 | 382 |
| 2024-02-01 | 3139 | 325 | 507 | 507 | 174 | 359 |
| 2024-03-01 | 4326 | 443 | 691 | 691 | 237 | 494 |
| 2024-04-01 | 4614 | 475 | 739 | 739 | 254 | 527 |
| 2024-05-01 | 5206 | 529 | 825 | 825 | 283 | 595 |
| 2024-06-01 | 6125 | 628 | 978 | 978 | 336 | 700 |
| 2024-07-01 | 5816 | 593 | 925 | 925 | 317 | 665 |
| 2024-08-01 | 5901 | 597 | 930 | 930 | 319 | 674 |
| 2024-09-01 | 5211 | 533 | 830 | 830 | 285 | 596 |
| 2024-10-01 | 4991 | 518 | 808 | 808 | 277 | 570 |
| 2024-11-01 | 3405 | 348 | 542 | 542 | 186 | 389 |
| 2024-12-01 | 3278 | 342 | 533 | 533 | 183 | 375 |
| 2025-01-01 | 3453 | 349 | 544 | 544 | 187 | 405 |
| 2025-02-01 | 3284 | 341 | 531 | 531 | 182 | 386 |
| 2025-03-01 | 4483 | 472 | 736 | 736 | 253 | 490 |
| 2025-04-01 | 4851 | 489 | 762 | 762 | 262 | 560 |
| 2025-05-01 | 5363 | 560 | 873 | 873 | 300 | 616 |
| 2025-06-01 | 6398 | 655 | 1021 | 1021 | 350 | 698 |
| 2025-07-01 | 6142 | 626 | 975 | 975 | 335 | 715 |
| 2025-08-01 | 6129 | 637 | 993 | 993 | 341 | 679 |
| 2025-09-01 | 5415 | 549 | 855 | 855 | 294 | 623 |
| 2025-10-01 | 5169 | 546 | 851 | 851 | 292 | 596 |
| 2025-11-01 | 3535 | 367 | 572 | 572 | 196 | 403 |
| 2025-12-01 | 3427 | 359 | 559 | 559 | 192 | 408 |
| 2026-01-01 | 3577 | 364 | 567 | 567 | 195 | 409 |
| 2026-02-01 | 3468 | 359 | 559 | 559 | 192 | 396 |
| 2026-03-01 | 4615 | 486 | 757 | 757 | 260 | 527 |

**Sheet: Volume forecast**

| Field sample forecast for LIMS planning |   |   |   |
|---|---|---|---|
| J. Butler / G. Rivera, 11 March 2026. Field samples only. Base grows about 4% a year. Front Range PFAS program starts 1 January 2027 at 600 field samples a month. |   |   |   |
| LIMS contract year | Base work | Front Range PFAS program | Total field samples |
| Year 1 (Jun 2026 - May 2027) | 61000 | 3000 | 64000 |
| Year 2 (Jun 2027 - May 2028) | 63400 | 7200 | 70600 |
| Year 3 (Jun 2028 - May 2029) | 65900 | 7200 | 73100 |
| Year 4 (Jun 2029 - May 2030) | 68600 | 7200 | 75800 |
| Year 5 (Jun 2030 - May 2031) | 71300 | 7200 | 78500 |

**Sheet: Staff time for project**

| Hours our own people can give the LIMS project, by month |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| G. Rivera with department heads, 18 March 2026. These are ceilings with overtime already counted. Hours not used in a month are gone; they do not roll forward. Contractors cannot stand in for QA or the analysts. |   |   |   |   |   |   |
| Month | QA | IT / LIMS admin | Organics | Inorganics and wet chem | Receiving and client services | Comment |
| 2026-06-01 | 30 | 60 | 30 | 30 | 20 | Full-month figures. Earliest kickoff is 15 June. |
| 2026-07-01 | 25 | 60 | 24 | 30 | 20 | Field season |
| 2026-08-01 | 25 | 60 | 24 | 30 | 20 |   |
| 2026-09-01 | 40 | 60 | 40 | 40 | 30 | Season tails off mid-month |
| 2026-10-01 | 0 | 60 | 50 | 50 | 40 | Accreditation assessment 19-23 October; QA fully committed |
| 2026-11-01 | 60 | 70 | 60 | 60 | 40 |   |
| 2026-12-01 | 40 | 50 | 40 | 40 | 30 | Holidays |
| 2027-01-01 | 80 | 80 | 70 | 70 | 50 |   |
| 2027-02-01 | 80 | 80 | 70 | 70 | 50 |   |
| 2027-03-01 | 80 | 80 | 70 | 70 | 50 |   |
| 2027-04-01 | 80 | 80 | 60 | 60 | 40 |   |
| 2027-05-01 | 30 | 60 | 30 | 30 | 20 | Field season starts |
| 2027-06-01 | 25 | 60 | 24 | 30 | 20 |   |
| 2027-07-01 | 25 | 60 | 24 | 30 | 20 |   |
| 2027-08-01 | 25 | 60 | 24 | 30 | 20 |   |
| 2027-09-01 | 40 | 60 | 40 | 40 | 30 |   |
| 2027-10-01 | 80 | 80 | 60 | 60 | 40 |   |
| 2027-11-01 | 80 | 80 | 60 | 60 | 40 |   |
| 2027-12-01 | 60 | 60 | 40 | 40 | 30 |   |
| H. Flores, planning figure for QA time to write and run a full LIMS validation here: about 240 QA hours if we write the protocols ourselves, about 130 if the vendor hands us test scripts already run on its side. It comes at the end, on the configured system. |   |   |   |   |   |   |

**Sheet: User accounts**

| BenchTrack accounts by role, active at 28 February 2026 |   |   |   |   |
|---|---|---|---|---|
| Role | Denver | Grand Junction | Total | Comment |
| Analyst - organics | 38 | 0 | 38 |   |
| Analyst - inorganics | 36 | 5 | 41 | Includes micro and radiochemistry |
| Sample receiving | 18 | 3 | 21 |   |
| Reporting / project management | 25 | 1 | 26 |   |
| QA | 7 | 0 | 7 |   |
| Supervisor | 8 | 1 | 9 |   |
| View only | 20 | 1 | 21 | Sales, finance, field crew leads |
| Service account | 9 | 0 | 9 | Instrument uploads; not people |
| Full users 142, view only 21. New PFAS analysts will come from cross-training, no added headcount planned. |   |   |   |   |

## 10\_benchtrack\_sessions\_jul2025.csv

[Open the file](inputs/10_benchtrack_sessions_jul2025.csv) · CSV table, 1.4 MB

| session\_id | user\_id | role | workstation | login | last\_activity | session\_end | end\_type |
|---|---|---|---|---|---|---|---|
| 884120 | svc\_inst01 | Service account | SRV-LIMS01 | 2025-07-01 00:00:36 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884121 | svc\_inst02 | Service account | SRV-LIMS01 | 2025-07-01 00:00:43 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884122 | svc\_inst03 | Service account | SRV-LIMS01 | 2025-07-01 00:00:50 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884123 | svc\_inst04 | Service account | SRV-LIMS01 | 2025-07-01 00:00:57 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884124 | svc\_inst05 | Service account | SRV-LIMS01 | 2025-07-01 00:01:04 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884125 | svc\_inst06 | Service account | SRV-LIMS01 | 2025-07-01 00:01:12 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884126 | svc\_inst07 | Service account | SRV-LIMS01 | 2025-07-01 00:01:19 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884127 | svc\_inst08 | Service account | SRV-LIMS01 | 2025-07-01 00:01:26 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884128 | svc\_inst09 | Service account | SRV-LIMS01 | 2025-07-01 00:01:33 | 2025-07-01 23:54:00 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884129 | u263 | Analyst - inorganics | WS-060 | 2025-07-01 06:23:25 | 2025-07-01 07:30:14 | 2025-07-01 07:54:04 | USER |
| 884130 | u260 | Analyst - organics | WS-025 | 2025-07-01 06:25:00 | 2025-07-01 09:07:20 | 2025-07-01 09:09:47 | USER |
| 884131 | u191 | Analyst - inorganics | WS-043 | 2025-07-01 06:29:25 | 2025-07-01 08:33:45 | 2025-07-01 09:12:37 | USER |
| 884132 | u193 | Sample receiving | WS-032 | 2025-07-01 06:35:18 | 2025-07-01 07:51:48 | 2025-07-01 08:04:27 | USER |
| 884133 | u317 | Analyst - inorganics | WS-079 | 2025-07-01 06:36:53 | 2025-07-01 08:07:58 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884134 | u270 | Analyst - inorganics | WS-073 | 2025-07-01 06:37:47 | 2025-07-01 10:48:09 | 2025-07-01 10:55:35 | USER |
| 884135 | u287 | Sample receiving | WS-078 | 2025-07-01 06:38:40 | 2025-07-01 08:06:14 | 2025-07-01 08:06:34 | USER |
| 884136 | u215 | Reporting / PM | WS-047 | 2025-07-01 06:39:41 | 2025-07-01 07:13:44 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884137 | u134 | QA | WS-089 | 2025-07-01 06:39:49 | 2025-07-01 08:44:14 | 2025-07-01 08:51:03 | USER |
| 884138 | u297 | Reporting / PM | WS-095 | 2025-07-01 06:41:25 | 2025-07-01 07:36:35 | 2025-07-01 07:38:58 | USER |
| 884139 | u278 | Analyst - organics | WS-054 | 2025-07-01 06:41:34 | 2025-07-01 07:45:54 | 2025-07-01 07:53:37 | USER |
| 884140 | u250 | Analyst - inorganics | WS-072 | 2025-07-01 06:43:44 | 2025-07-01 08:12:07 | 2025-07-01 08:17:35 | USER |
| 884141 | u101 | Analyst - inorganics | WS-081 | 2025-07-01 06:44:14 | 2025-07-01 08:52:27 | 2025-07-01 09:01:17 | USER |
| 884142 | u190 | Sample receiving | WS-010 | 2025-07-01 06:49:25 | 2025-07-01 08:09:26 | 2025-07-01 08:14:54 | USER |
| 884143 | u135 | Reporting / PM | WS-086 | 2025-07-01 06:51:34 | 2025-07-01 08:46:07 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884144 | u106 | Analyst - organics | WS-041 | 2025-07-01 06:54:36 | 2025-07-01 08:59:16 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884145 | u203 | Analyst - inorganics | WS-083 | 2025-07-01 06:55:12 | 2025-07-01 07:55:24 | 2025-07-01 08:17:09 | USER |
| 884146 | u196 | Analyst - organics | WS-091 | 2025-07-01 06:55:56 | 2025-07-01 07:35:42 | 2025-07-01 07:42:03 | USER |
| 884147 | u252 | Reporting / PM | WS-029 | 2025-07-01 06:56:21 | 2025-07-01 07:57:34 | 2025-07-01 07:58:22 | USER |
| 884148 | u286 | Analyst - organics | WS-028 | 2025-07-01 06:58:18 | 2025-07-01 07:33:53 | 2025-07-01 07:39:00 | USER |
| 884149 | u178 | Reporting / PM | WS-067 | 2025-07-01 06:58:41 | 2025-07-01 07:50:15 | 2025-07-01 08:05:35 | USER |
| 884150 | u163 | Reporting / PM | WS-028 | 2025-07-01 06:58:55 | 2025-07-01 08:50:08 | 2025-07-01 08:51:14 | USER |
| 884151 | u275 | Sample receiving | WS-031 | 2025-07-01 06:58:55 | 2025-07-01 07:31:35 | 2025-07-01 07:33:21 | USER |
| 884152 | u269 | Reporting / PM | WS-061 | 2025-07-01 06:59:01 | 2025-07-01 08:15:15 | 2025-07-01 08:16:44 | USER |
| 884153 | u242 | Sample receiving | WS-091 | 2025-07-01 07:00:09 | 2025-07-01 08:00:38 | 2025-07-01 08:11:21 | USER |
| 884154 | u258 | QA | WS-074 | 2025-07-01 07:00:59 | 2025-07-01 08:11:35 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884155 | u295 | Analyst - organics | WS-026 | 2025-07-01 07:01:30 | 2025-07-01 11:33:55 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884156 | u235 | QA | WS-085 | 2025-07-01 07:01:53 | 2025-07-01 07:45:15 | 2025-07-01 07:53:23 | USER |
| 884157 | u182 | Reporting / PM | WS-031 | 2025-07-01 07:03:06 | 2025-07-01 07:47:00 | 2025-07-01 07:49:42 | USER |
| 884158 | u152 | Analyst - organics | WS-032 | 2025-07-01 07:03:12 | 2025-07-01 08:18:46 | 2025-07-01 08:25:35 | USER |
| 884159 | u204 | Reporting / PM | WS-049 | 2025-07-01 07:03:25 | 2025-07-01 08:55:01 | 2025-07-01 09:01:11 | USER |
| 884160 | u143 | Analyst - inorganics | WS-070 | 2025-07-01 07:04:55 | 2025-07-01 07:47:31 | 2025-07-01 08:06:10 | USER |
| 884161 | u298 | Analyst - inorganics | WS-058 | 2025-07-01 07:05:27 | 2025-07-01 07:45:47 | 2025-07-01 07:49:15 | USER |
| 884162 | u238 | Analyst - organics | WS-092 | 2025-07-01 07:05:48 | 2025-07-01 08:01:49 | 2025-07-01 08:04:52 | USER |
| 884163 | u302 | Analyst - inorganics | WS-002 | 2025-07-01 07:06:26 | 2025-07-01 08:17:03 | 2025-07-01 08:25:55 | USER |
| 884164 | u234 | Supervisor | WS-037 | 2025-07-01 07:08:21 | 2025-07-01 07:51:47 | 2025-07-01 08:04:08 | USER |
| 884165 | u104 | Reporting / PM | WS-089 | 2025-07-01 07:09:09 | 2025-07-01 08:01:43 | 2025-07-01 08:03:45 | USER |
| 884166 | u220 | Sample receiving | WS-059 | 2025-07-01 07:10:48 | 2025-07-01 08:44:51 | 2025-07-01 09:00:13 | USER |
| 884167 | u282 | QA | WS-076 | 2025-07-01 07:12:01 | 2025-07-01 09:41:30 | 2025-07-01 09:45:50 | USER |
| 884168 | u176 | Analyst - organics | WS-074 | 2025-07-01 07:12:37 | 2025-07-01 07:58:51 | 2025-07-01 08:11:03 | USER |
| 884169 | u127 | Supervisor | WS-032 | 2025-07-01 07:13:32 | 2025-07-01 13:17:35 | 2025-07-01 13:18:46 | USER |
| 884170 | u210 | Supervisor | WS-079 | 2025-07-01 07:14:45 | 2025-07-01 08:33:51 | 2025-07-01 08:37:08 | USER |
| 884171 | u171 | Analyst - inorganics | WS-071 | 2025-07-01 07:16:24 | 2025-07-01 08:26:25 | 2025-07-01 08:35:38 | USER |
| 884172 | u176 | Analyst - organics | WS-059 | 2025-07-01 07:17:15 | 2025-07-01 07:42:13 | 2025-07-01 23:59:00 | NIGHTLY\_RESET |
| 884173 | u208 | Sample receiving | WS-058 | 2025-07-01 07:19:09 | 2025-07-01 08:11:43 | 2025-07-01 08:16:37 | USER |
| 884174 | u216 | Analyst - inorganics | WS-028 | 2025-07-01 07:19:40 | 2025-07-01 09:09:46 | 2025-07-01 09:23:56 | USER |
| 884175 | u160 | Analyst - organics | WS-086 | 2025-07-01 07:20:15 | 2025-07-01 11:14:13 | 2025-07-01 11:25:18 | USER |
| 884176 | u239 | Analyst - organics | WS-008 | 2025-07-01 07:21:18 | 2025-07-01 09:08:01 | 2025-07-01 09:37:27 | USER |
| 884177 | u136 | Analyst - organics | WS-063 | 2025-07-01 07:21:41 | 2025-07-01 07:59:56 | 2025-07-01 08:03:38 | USER |
| 884178 | u112 | Analyst - organics | WS-033 | 2025-07-01 07:21:45 | 2025-07-01 08:15:31 | 2025-07-01 08:15:38 | USER |

… (13,540 more rows in the original file)

## 11\_work\_orders\_2025.csv

[Open the file](inputs/11_work_orders_2025.csv) · CSV table, 470 KB

| work\_order | received | client | project\_type | field\_samples | VOA | SVOA | PFAS | METALS | WETCHEM | MICRO | edd\_format | data\_pkg\_level | tat\_days |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25010001 | 2025-01-02 | C1083 | Wastewater permit | 26 | 1 | 1 | 0 | 1 | 1 | 1 | CDPHE DW | II | 5 |
| 25010002 | 2025-01-02 | C1103 | Mining / AMD | 3 | 0 | 0 | 0 | 0 | 1 | 0 | Client CSV v3 | II | 5 |
| 25010003 | 2025-01-02 | C1266 | Mining / AMD | 5 | 0 | 0 | 0 | 1 | 1 | 0 | PDF only | II | 3 |
| 25010004 | 2025-01-02 | C1266 | Mining / AMD | 1 | 0 | 0 | 0 | 0 | 1 | 0 | PDF only | II | 10 |
| 25010005 | 2025-01-02 | C1264 | Remediation | 19 | 1 | 1 | 0 | 1 | 0 | 0 | Client CSV v3 | IV | 10 |
| 25010006 | 2025-01-02 | C1212 | Remediation | 25 | 1 | 1 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010007 | 2025-01-02 | C1106 | Drinking water | 4 | 0 | 0 | 0 | 1 | 1 | 0 | Locus EIM | II | 10 |
| 25010008 | 2025-01-02 | C1008 | Remediation | 7 | 1 | 0 | 0 | 0 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010009 | 2025-01-02 | C1169 | Mining / AMD | 3 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 5 |
| 25010010 | 2025-01-02 | C1152 | Landfill | 14 | 0 | 1 | 0 | 1 | 1 | 0 | Client CSV v2 | II | 2 |
| 25010011 | 2025-01-02 | C1083 | Wastewater permit | 10 | 0 | 0 | 0 | 1 | 1 | 1 | CDPHE DW | II | 5 |
| 25010012 | 2025-01-02 | C1262 | Wastewater permit | 11 | 0 | 0 | 0 | 1 | 0 | 0 | EQuIS EZ | II | 10 |
| 25010013 | 2025-01-02 | C1383 | Mining / AMD | 17 | 0 | 0 | 0 | 1 | 1 | 0 | CDPHE DW | II | 5 |
| 25010014 | 2025-01-02 | C1008 | Remediation | 8 | 1 | 1 | 0 | 1 | 0 | 0 | EQuIS 4-file | III | 10 |
| 25010015 | 2025-01-02 | C1286 | Remediation | 4 | 0 | 1 | 0 | 1 | 0 | 0 | CDPHE DW | II | 2 |
| 25010016 | 2025-01-02 | C1008 | Remediation | 17 | 1 | 1 | 0 | 1 | 0 | 0 | EQuIS 4-file | IV | 10 |
| 25010017 | 2025-01-02 | C1022 | Drinking water | 5 | 0 | 0 | 0 | 0 | 1 | 1 | EQuIS 4-file | II | 10 |
| 25010018 | 2025-01-02 | C1264 | Remediation | 4 | 0 | 1 | 0 | 1 | 0 | 0 | Client CSV v3 | II | 1 |
| 25010019 | 2025-01-02 | C1300 | Drinking water | 7 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | III | 10 |
| 25010020 | 2025-01-02 | C1101 | Landfill | 14 | 0 | 1 | 0 | 0 | 1 | 0 | CDPHE DW | III | 10 |
| 25010021 | 2025-01-03 | C1086 | Mining / AMD | 6 | 1 | 0 | 0 | 0 | 0 | 0 | CDPHE DW | II | 10 |
| 25010022 | 2025-01-03 | C1146 | Stormwater | 17 | 1 | 0 | 0 | 1 | 1 | 0 | Client CSV v2 | II | 10 |
| 25010023 | 2025-01-03 | C1247 | Drinking water | 13 | 0 | 0 | 0 | 0 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010024 | 2025-01-03 | C1321 | Landfill | 7 | 1 | 0 | 0 | 1 | 0 | 0 | EQuIS EZ | II | 10 |
| 25010025 | 2025-01-03 | C1139 | Mining / AMD | 20 | 0 | 0 | 0 | 1 | 1 | 0 | PDF only | II | 5 |
| 25010026 | 2025-01-03 | C1086 | Mining / AMD | 2 | 0 | 0 | 0 | 1 | 0 | 0 | CDPHE DW | II | 10 |
| 25010027 | 2025-01-03 | C1132 | Groundwater monitoring | 15 | 0 | 0 | 0 | 0 | 1 | 0 | EQuIS EZ | II | 10 |
| 25010028 | 2025-01-03 | C1117 | Mining / AMD | 10 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 5 |
| 25010029 | 2025-01-03 | C1130 | Groundwater monitoring | 3 | 1 | 0 | 0 | 1 | 1 | 0 | ERPIMS | II | 10 |
| 25010030 | 2025-01-03 | C1089 | Drinking water | 19 | 1 | 0 | 0 | 1 | 0 | 1 | EQuIS EZ | II | 10 |
| 25010031 | 2025-01-03 | C1169 | Mining / AMD | 3 | 0 | 0 | 0 | 0 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010032 | 2025-01-03 | C1191 | Wastewater permit | 9 | 0 | 1 | 0 | 1 | 1 | 0 | Client CSV v3 | II | 10 |
| 25010033 | 2025-01-03 | C1155 | Groundwater monitoring | 17 | 1 | 1 | 0 | 0 | 1 | 0 | Client CSV v2 | II | 10 |
| 25010034 | 2025-01-03 | C1130 | Groundwater monitoring | 14 | 0 | 1 | 0 | 0 | 1 | 0 | ERPIMS | II | 2 |
| 25010035 | 2025-01-03 | C1008 | Remediation | 3 | 1 | 1 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010036 | 2025-01-04 | C1314 | Wastewater permit | 6 | 1 | 0 | 0 | 0 | 1 | 0 | PDF only | II | 5 |
| 25010037 | 2025-01-04 | C1039 | Drinking water | 7 | 0 | 0 | 0 | 1 | 0 | 0 | Client CSV v2 | II | 10 |
| 25010038 | 2025-01-04 | C1130 | Groundwater monitoring | 8 | 1 | 0 | 0 | 1 | 0 | 0 | ERPIMS | II | 10 |
| 25010039 | 2025-01-04 | C1101 | Landfill | 5 | 0 | 1 | 0 | 1 | 1 | 0 | CDPHE DW | II | 10 |
| 25010040 | 2025-01-06 | C1106 | Drinking water | 14 | 1 | 0 | 0 | 0 | 1 | 0 | Locus EIM | II | 1 |
| 25010041 | 2025-01-06 | C1146 | Stormwater | 6 | 1 | 1 | 0 | 1 | 1 | 0 | Client CSV v2 | II | 10 |
| 25010042 | 2025-01-06 | C1238 | Remediation | 33 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010043 | 2025-01-06 | C1169 | Mining / AMD | 5 | 0 | 0 | 0 | 0 | 1 | 0 | EQuIS 4-file | II | 3 |
| 25010044 | 2025-01-06 | C1169 | Mining / AMD | 9 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010045 | 2025-01-06 | C1227 | Drinking water | 6 | 0 | 0 | 0 | 1 | 0 | 0 | Client CSV v3 | II | 10 |
| 25010046 | 2025-01-06 | C1008 | Remediation | 30 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010047 | 2025-01-06 | C1262 | Wastewater permit | 11 | 1 | 1 | 0 | 0 | 1 | 0 | EQuIS EZ | II | 1 |
| 25010048 | 2025-01-06 | C1191 | Wastewater permit | 10 | 1 | 0 | 0 | 1 | 1 | 1 | Client CSV v3 | IV | 1 |
| 25010049 | 2025-01-06 | C1169 | Mining / AMD | 12 | 0 | 0 | 0 | 1 | 1 | 0 | EQuIS 4-file | II | 10 |
| 25010050 | 2025-01-06 | C1273 | Wastewater permit | 2 | 0 | 0 | 0 | 1 | 0 | 0 | Client CSV v3 | II | 10 |
| 25010051 | 2025-01-06 | C1321 | Landfill | 11 | 1 | 0 | 0 | 0 | 1 | 0 | EQuIS EZ | II | 10 |
| 25010052 | 2025-01-06 | C1007 | Wastewater permit | 10 | 1 | 1 | 0 | 1 | 0 | 0 | EQuIS 4-file | II | 5 |
| 25010053 | 2025-01-06 | C1022 | Drinking water | 5 | 1 | 0 | 0 | 0 | 1 | 1 | EQuIS 4-file | II | 3 |
| 25010054 | 2025-01-06 | C1070 | Wastewater permit | 4 | 0 | 0 | 0 | 1 | 1 | 1 | GeoTracker EDF | II | 10 |
| 25010055 | 2025-01-06 | C1368 | Remediation | 10 | 1 | 1 | 0 | 1 | 0 | 0 | PDF only | II | 10 |
| 25010056 | 2025-01-06 | C1273 | Wastewater permit | 2 | 0 | 0 | 0 | 1 | 1 | 1 | Client CSV v3 | II | 5 |
| 25010057 | 2025-01-06 | C1159 | Groundwater monitoring | 10 | 0 | 1 | 0 | 0 | 1 | 0 | CDPHE DW | II | 5 |
| 25010058 | 2025-01-06 | C1106 | Drinking water | 4 | 0 | 1 | 0 | 0 | 0 | 0 | Locus EIM | II | 10 |
| 25010059 | 2025-01-06 | C1048 | Groundwater monitoring | 3 | 0 | 1 | 0 | 1 | 1 | 0 | Client CSV v3 | II | 10 |

… (6,520 more rows in the original file)

## 12\_benchtrack\_support\_extension.eml

[Open the file](inputs/12_benchtrack_support_extension.eml) · email, 2 KB

```
From: Quillen Support Renewals <renewals@quillensoftware.com>
To: Terry Pruitt <terry.pruitt@plattefork-lab.com>
Cc: Pamela Daniels <pamela.daniels@plattefork-lab.com>
Date: Tue, 24 Mar 2026 10:42:17 -0400
Subject: RE: BenchTrack 6 - options after December 31 [case 0098127]

Hello Terry,

Thank you for your patience. Here is what we can offer for site 4471 (Platte
Fork Analytical) after standard support for BenchTrack 6 ends on December 31,
2026. Your maintenance is paid up to that date.

Extended support is sold in fixed six-month blocks. We do not prorate or split
them.

  Block 1   January 1 - June 30, 2027     $34,500   order by September 30, 2026
  Block 2   July 1 - December 31, 2027    $34,500   order by March 31, 2027

Invoices go out when the order is received, net 30. There will be no extended
support for BenchTrack 6 after December 31, 2027. Late orders cannot be
accepted because we staff the team from the orders in hand.

Extended support covers fault fixes and security patches. It does not cover new
features or new EDD formats.

If you sign for BenchTrack Cloud by June 30, 2026, we will waive extended
support fees until your upgrade is complete.

After support ends you may keep a read-only copy for your records.

Regards,
Support Renewals
Quillen Software, Columbus, Ohio

> From: Terry Pruitt
> Sent: Monday, March 16, 2026 4:18 PM
> Subject: BenchTrack 6 - options after December 31
>
> Hi - we know standard support stops at the end of the year. If our
> replacement runs late, what can we buy to stay covered, for how long, and
> by when do you need to know? Need it in writing for our file please.
>
> Terry Pruitt
> Systems and LIMS Administrator, Platte Fork Analytical, Inc., Denver
```
