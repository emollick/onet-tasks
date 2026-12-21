# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## REL-POL-03\_release\_policy.pdf

[Open the file](inputs/REL-POL-03_release_policy.pdf) · PDF, 3 KB

```
Pell & Marchbank Auctioneers  REL-POL-03 v2.2
Page 1
Release policy
REL-POL-03, version 2.2. In force from 1 June 2026. Owner: Timothy Stevens, Infrastructure and Release.
1. Scope
Applies to every change to the Saleroom platform in production: website, bidding, invoicing, payments and apps.
2. When we deploy
2.1 Production deployments take place on Sundays between 06:00 and 14:00 New York time.
2.2 There is no deployment from the tenth calendar day before a live sale to the second calendar day after it,
both included. For a run of sales the rule applies to each.
2.3 There is no deployment on any day when a timed sale is open.
2.4 There is no deployment from 7 December to 8 January, while Finance closes the year.
2.5 Turning a switch on in production counts as a deployment. Turning one off does not.
3. Go or no-go
3.1 The meeting is at 14:00 on the Thursday before the deployment. Susan Hughes chairs. QA, Development,
Infrastructure and the business owners attend.
3.2 QA circulates the test summary by 17:00 on the Wednesday. Testing that finishes later is not considered.
3.3 A release does not go with an open defect of severity 1 or 2.
4. What every release must have
4.1 The full regression pack, passed.
4.2 Acceptance by the business owners of the packages that are switched on.
4.3 A rehearsal of the deployment and of the way back, in Staging.
4.4 If card payments or bidder registration are changed for users: an external penetration test, with nothing
critical or high left open.
4.5 A patch to the version in production that touches one area runs only that area's part of the pack. For
invoicing that is about 6 hours. Rules 4.2 and 4.3 still apply to it.
5. New bidding software
5.1 A new or replaced bidding engine completes one timed sale in production before it is used for any live sale
with a low estimate above $5 million.
6. Environments
6.1 QA1 is for functional testing. It is about one fifth the size of production. It has two slots, one for trunk or the
release build and one for the version now in production.
6.2 Staging is the same size as production. It holds one build at a time. All bookings go through Infrastructure.
6.3 There is no third environment, and none can be added before spring 2027.
7. Emergency changes
7.1 A fix to restore a service that has failed may go in at any time with the approval of the Director of Technology
Delivery. New features and planned changes may not use this route.
```

## defects\_R4.6\_to\_R4.8.csv

[Open the file](inputs/defects_R4.6_to_R4.8.csv) · CSV table, 25 KB

| Key | Release | Item | Summary | Severity | Raised | Fix in build | First retest | Second fix in build | Status |
|---|---|---|---|---|---|---|---|---|---|
| SAL-2841 | 4.6 | R46-02 | Premium line rounds half down | S3 | 2026-02-11 | 2026-02-13 | Passed |   | Closed |
| SAL-2842 | 4.6 | R46-02 | Currency symbol missing for GBP lots after time-out | S3 | 2026-02-11 | 2026-02-19 | Failed | 2026-02-24 | Closed |
| SAL-2845 | 4.6 | R46-02 | Currency symbol missing for GBP lots on multi-session sales | S2 | 2026-02-11 | 2026-02-13 | Passed |   | Closed |
| SAL-2848 | 4.6 | R46-02 | Second page missing on invoices over 12 lots for overseas bidders | S3 | 2026-02-11 | 2026-02-18 | Passed |   | Closed |
| SAL-2849 | 4.6 | R46-02 | Ship-to address prints bill-to | S3 | 2026-02-12 | 2026-02-20 | Failed | 2026-02-24 | Closed |
| SAL-2852 | 4.6 | R46-02 | PDF blank for guest buyers on withdrawn lots | S2 | 2026-02-12 | 2026-02-13 | Passed |   | Closed |
| SAL-2853 | 4.6 | R46-02 | Premium line rounds half down for agent accounts | S2 | 2026-02-12 | 2026-02-18 | Passed |   | Closed |
| SAL-2854 | 4.6 | R46-01 | Autobid stops one increment early | S1 | 2026-02-13 | 2026-02-17 | Passed |   | Closed |
| SAL-2857 | 4.6 | R46-01 | Ceiling ignored when two autobids tie on withdrawn lots | S4 | 2026-02-13 | 2026-02-23 | Passed |   | Closed |
| SAL-2858 | 4.6 | R46-01 | Ceiling change not saved on lot page refresh on withdrawn lots | S3 | 2026-02-13 | 2026-02-20 | Passed |   | Closed |
| SAL-2861 | 4.6 | R46-01 | Ceiling field accepts negative value for overseas bidders | S2 | 2026-02-13 | 2026-02-17 | Passed |   | Closed |
| SAL-2862 | 4.6 | R46-01 | Ceiling field accepts negative value on multi-session sales | S2 | 2026-02-13 | 2026-02-20 | Passed |   | Closed |
| SAL-2864 | 4.6 | R46-01 | Ceiling change not saved on lot page refresh on multi-session sales | S4 | 2026-02-13 |   |   |   | Deferred |
| SAL-2867 | 4.6 | R46-01 | Ceiling field accepts negative value for joint accounts | S3 | 2026-02-13 | 2026-02-18 | Passed |   | Closed |
| SAL-2869 | 4.6 | R46-01 | Ceiling change not saved on lot page refresh for overseas bidders | S3 | 2026-02-13 | 2026-02-20 | Passed |   | Closed |
| SAL-2872 | 4.6 | R46-01 | Underbidder not notified when ceiling passed for agent accounts | S3 | 2026-02-13 | 2026-02-20 | Passed |   | Closed |
| SAL-2873 | 4.6 | R46-01 | Ceiling ignored when two autobids tie after time-out | S2 | 2026-02-13 | 2026-02-18 | Failed | 2026-02-19 | Closed |
| SAL-2876 | 4.6 | R46-02 | Second page missing on invoices over 12 lots | S2 | 2026-02-13 | 2026-02-18 | Passed |   | Closed |
| SAL-2879 | 4.6 | R46-02 | PDF blank for guest buyers | S1 | 2026-02-13 | 2026-02-18 | Passed |   | Closed |
| SAL-2880 | 4.6 | R46-02 | Currency symbol missing for GBP lots | S2 | 2026-02-13 | 2026-02-19 | Passed |   | Closed |
| SAL-2881 | 4.6 | R46-02 | Ship-to address prints bill-to on withdrawn lots | S1 | 2026-02-13 | 2026-02-18 | Failed | 2026-02-23 | Closed |
| SAL-2882 | 4.6 | R46-02 | Ship-to address prints bill-to for agent accounts | S2 | 2026-02-13 | 2026-02-18 | Passed |   | Closed |
| SAL-2884 | 4.6 | R46-02 | Second page missing on invoices over 12 lots after time-out | S4 | 2026-02-13 | 2026-02-23 | Passed |   | Closed |
| SAL-2885 | 4.6 | R46-04 | Banner overlaps menu at 768 px | S2 | 2026-02-25 | 2026-02-26 | Failed | 2026-03-03 | Closed |
| SAL-2886 | 4.6 | R46-04 | Carousel skips third sale | S3 | 2026-02-25 | 2026-03-06 | Passed |   | Closed |
| SAL-2889 | 4.6 | R46-04 | Sale dates wrap onto two lines | S3 | 2026-02-25 | 2026-03-10 | Passed |   | Closed |
| SAL-2892 | 4.6 | R46-04 | Footer links point to old domain | S4 | 2026-02-25 |   |   |   | Deferred |
| SAL-2895 | 4.6 | R46-04 | Sale dates wrap onto two lines (Safari) | S3 | 2026-02-25 | 2026-03-03 | Passed |   | Closed |
| SAL-2896 | 4.6 | R46-04 | Footer links point to old domain for overseas bidders | S4 | 2026-02-25 | 2026-02-27 | Passed |   | Closed |
| SAL-2897 | 4.6 | R46-04 | Banner overlaps menu at 768 px after time-out | S2 | 2026-02-25 | 2026-02-26 | Passed |   | Closed |
| SAL-2898 | 4.6 | R46-04 | Footer links point to old domain (Safari) | S3 | 2026-02-25 | 2026-02-27 | Passed |   | Closed |
| SAL-2899 | 4.6 | R46-02 | Currency symbol missing for GBP lots for agent accounts | S3 | 2026-02-26 | 2026-03-09 | Failed | 2026-03-12 | Closed |
| SAL-2901 | 4.6 | R46-03 | Duplicate label on retry | S4 | 2026-02-26 | 2026-03-03 | Failed | 2026-03-05 | Closed |
| SAL-2903 | 4.6 | R46-04 | Alt text missing on hero image | S3 | 2026-02-26 | 2026-03-03 | Passed |   | Closed |
| SAL-2904 | 4.6 | R46-04 | Carousel skips third sale (Edge) | S3 | 2026-02-26 | 2026-03-03 | Passed |   | Closed |
| SAL-2907 | 4.6 | R46-02 | Ship-to address prints bill-to for overseas bidders | S4 | 2026-02-27 | 2026-03-05 | Passed |   | Closed |
| SAL-2908 | 4.6 | R46-03 | Zip+4 rejected by courier | S2 | 2026-02-27 | 2026-03-03 | Passed |   | Closed |
| SAL-2911 | 4.6 | R46-03 | Label void does not clear tracking number | S3 | 2026-02-27 | 2026-03-05 | Passed |   | Closed |
| SAL-2914 | 4.6 | R46-03 | Label request times out for crates for overseas bidders | S2 | 2026-02-27 | 2026-03-02 | Passed |   | Closed |
| SAL-2917 | 4.6 | R46-03 | Duplicate label on retry for agent accounts | S3 | 2026-02-27 | 2026-03-06 | Passed |   | Closed |
| SAL-2918 | 4.6 | R46-03 | Zip+4 rejected by courier for joint accounts | S2 | 2026-02-27 | 2026-03-05 | Passed |   | Closed |
| SAL-2919 | 4.6 | R46-03 | Hazmat flag not sent after time-out | S3 | 2026-02-27 | 2026-03-02 | Passed |   | Closed |
| SAL-2922 | 4.6 | R46-01 | Ceiling ignored when two autobids tie | S3 | 2026-03-02 | 2026-03-09 | Passed |   | Closed |
| SAL-2925 | 4.6 | R46-01 | Ceiling change not saved on lot page refresh | S2 | 2026-03-02 | 2026-03-04 | Passed |   | Closed |
| SAL-2926 | 4.6 | R46-01 | Ceiling ignored when two autobids tie for agent accounts | S3 | 2026-03-02 | 2026-03-06 | Passed |   | Closed |
| SAL-2928 | 4.6 | R46-01 | Underbidder not notified when ceiling passed for overseas bidders | S4 | 2026-03-02 | 2026-03-06 | Passed |   | Closed |
| SAL-2930 | 4.6 | R46-03 | Label void does not clear tracking number for joint accounts | S3 | 2026-03-02 | 2026-03-09 | Passed |   | Closed |
| SAL-2931 | 4.6 | R46-03 | Zip+4 rejected by courier for overseas bidders | S3 | 2026-03-02 | 2026-03-11 | Passed |   | Closed |
| SAL-2932 | 4.6 | R46-03 | Label void does not clear tracking number for overseas bidders | S3 | 2026-03-02 | 2026-03-06 | Passed |   | Closed |
| SAL-2935 | 4.6 | R46-03 | Hazmat flag not sent for overseas bidders | S4 | 2026-03-02 | 2026-03-05 | Passed |   | Closed |
| SAL-2937 | 4.6 | R46-04 | Sale dates wrap onto two lines after time-out | S2 | 2026-03-02 | 2026-03-04 | Passed |   | Closed |
| SAL-2938 | 4.6 | R46-01 | Ceiling field accepts negative value | S1 | 2026-03-03 | 2026-03-04 | Passed |   | Closed |
| SAL-2939 | 4.6 | R46-01 | Underbidder not notified when ceiling passed | S2 | 2026-03-03 | 2026-03-04 | Passed |   | Closed |
| SAL-2940 | 4.6 | R46-01 | Ceiling change not saved on lot page refresh for agent accounts | S3 | 2026-03-03 | 2026-03-06 | Passed |   | Closed |
| SAL-2943 | 4.6 | R46-01 | Underbidder not notified when ceiling passed on multi-session sales | S2 | 2026-03-03 | 2026-03-06 | Passed |   | Closed |
| SAL-2944 | 4.6 | R46-01 | Underbidder not notified when ceiling passed on withdrawn lots | S4 | 2026-03-03 | 2026-03-04 | Passed |   | Closed |
| SAL-2945 | 4.6 | R46-01 | Ceiling ignored when two autobids tie for joint accounts | S2 | 2026-03-03 | 2026-03-05 | Passed |   | Closed |
| SAL-2948 | 4.6 | R46-03 | Zip+4 rejected by courier after time-out | S3 | 2026-03-03 | 2026-03-06 | Passed |   | Closed |
| SAL-2949 | 4.6 | R46-01 | Ceiling change not saved on lot page refresh for joint accounts | S4 | 2026-03-04 | 2026-03-09 | Passed |   | Closed |

… (177 more rows in the original file)

## email\_corvane\_account\_closure.eml

[Open the file](inputs/email_corvane_account_closure.eml) · email, 1 KB

```
From: Corvane Payments Merchant Services <merchant.services@corvanepayments.com>
To: Frances King <frances.king@pellmarchbank.com>
Date: Mon, 24 Aug 2026 09:15:02 -0400
Subject: Account 7730-1184: closure on 30 November 2026

Dear Ms King,

Further to our letter of 14 August, merchant account 7730-1184 closes at
23:59 New York time on Monday 30 November 2026.

After that time we accept no requests on the account. This includes new
payments, deposit holds, refunds, and further instalments against payments
we took earlier.

Should you need longer, the account can be kept open to 31 January 2027 for
a single fee of $6,500. We need the signed form (attached to the letter) by
Friday 30 October 2026. The fee is not refundable, and we cannot accept
the form after that date.

Merchant Services
Corvane Payments
```

## email\_greywall\_pen\_test.eml

[Open the file](inputs/email_greywall_pen_test.eml) · email, 1 KB

```
From: Greywall Security Scheduling <scheduling@greywallsecurity.com>
To: Timothy Stevens <timothy.stevens@pellmarchbank.com>
Date: Fri, 04 Sep 2026 10:07:33 -0400
Subject: Penetration test dates, autumn 2026 (ref GW-26-118)

Dear Timothy,

We have three five-day slots left this autumn:

  Mon 19 to Fri 23 October
  Mon 2 to Fri 6 November
  Mon 16 to Fri 20 November

Please confirm the one you want in writing by Friday 9 October. After that
we release all three.

What we need: the payment and registration features in scope switched on
and working end to end, in Staging, with no other activity there for the
five days.

Anything critical or high we phone through the same day. The written report
follows two business days after we finish. One day of retesting is included
and can be done remotely, in either of your environments, on any day in
the two weeks after the report.

Regards,
Scheduling, Greywall Security
```

## email\_lotbridge\_certification.eml

[Open the file](inputs/email_lotbridge_certification.eml) · email, 1 KB

```
From: Lotbridge Partner Integrations <integrations@lotbridge.com>
To: Kelly Dixon <kelly.dixon@pellmarchbank.com>
Date: Thu, 03 Sep 2026 15:42:10 -0400
Subject: Certification slots, Pell & Marchbank feed (LB-4471)

Hello Kelly,

Slots we can offer for certification of your bidding feed:

  Tue 13 and Wed 14 October (held for you)
  Mon 16 and Tue 17 November
  Tue 1 and Wed 2 December

Certification takes both days. It runs in your production-sized environment,
on the engine version you will go live with, with your tester on the call
and nobody else using the environment.

By noon on the last business day before the slot we need your functional
test summary for the feed, showing the fixes retested and nothing open at
severity 1 or 2. Without it the slot is lost. For October please note that
Monday the 12th is a holiday for both of us.

You can move the October slot free of charge until Friday 2 October. After
that a move costs $2,500.

You asked about the launch credit. The $18,000 is paid if the feed is live
for your 10 November evening sale. If it goes live later, the agreement
carries on as signed and the credit falls away.

Partner Integrations
Lotbridge
```

## environment\_bookings.csv

[Open the file](inputs/environment_bookings.csv) · CSV table, 1 KB

| Environment | From | To | Booked by | Purpose | Status | Note |
|---|---|---|---|---|---|---|
| QA1 | 2026-08-17 | 2026-08-18 | Infrastructure | Storage firmware | Done |   |
| Staging | 2026-08-05 | 2026-08-06 | QA | 4.8 load run 2 | Done |   |
| Staging | 2026-08-11 | 2026-08-11 | QA | 4.8 deployment rehearsal | Done |   |
| Staging | 2026-09-08 | 2026-09-09 | Finance | August archive restore check | Done |   |
| Staging | 2026-09-11 | 2026-09-11 | Infrastructure | Refresh with masked production data | Confirmed | Back by 18:00 |
| QA1 | 2026-09-20 | 2026-09-20 | Infrastructure | Patching (Sunday) | Confirmed |   |
| Staging | 2026-09-28 | 2026-09-30 | Infrastructure | Disaster recovery exercise | Confirmed | Auditors attending. Nothing else can run. Comes back on the trunk build. |
| Staging | 2026-10-13 | 2026-10-14 | Kelly Dixon | Lotbridge certification | Held | See Lotbridge email |
| QA1 | 2026-10-18 | 2026-10-18 | Infrastructure | Patching (Sunday) | Confirmed |   |
| Staging | 2026-11-15 | 2026-11-15 | Infrastructure | Patching (Sunday) | Confirmed |   |
| QA1 | 2026-11-15 | 2026-11-15 | Infrastructure | Patching (Sunday) | Confirmed |   |
| Staging | 2026-12-01 | 2026-12-04 | Finance | Year-end dry run | Confirmed |   |

## qa\_team\_autumn\_2026.xlsx

[Open the file](inputs/qa_team_autumn_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Team**

| Name | Role | Contract h per day | Away | Notes |
|---|---|---|---|---|
| QA lead | Planning, reporting, release sign-off | 7.5 | None | Not a tester on this release |
| Juan Rogers | Senior QA analyst, interfaces | 7.5 | Thu 1 and Fri 2 Oct |   |
| Isabella Cox | QA analyst, finance systems | 7.5 | Mon 21 and Tue 22 Sep |   |
| Tuan Haddad | QA analyst, bidding and screens | 7.5 | Fri 9 Oct, Fri 6 Nov |   |
| Office closed: Mon 12 October, Thu 26 and Fri 27 November, 24 December to 1 January. |   |   |   |   |
| Live saleroom sales: one of the three analysts is on the saleroom floor all day and does nothing else. Two for the evening sale on 10 November. |   |   |   |   |
| Online timed sales need nobody on the floor. |   |   |   |   |

**Sheet: Who can test what**

| Work | Juan Rogers | Isabella Cox | Tuan Haddad | Contractor | Note |
|---|---|---|---|---|---|
| P01 Bidding engine 5 | Yes |   | Yes |   |   |
| P02 Premium tiers | Yes | Yes |   |   | Client invoices |
| P03 Invoice service | Yes | Yes |   |   | Client invoices |
| P04 Card payments | Yes | Yes |   |   | Card data |
| P05 Registration and ID check | Yes |   | Yes | Yes |   |
| P06 Lotbridge feed | Yes |   |   |   | Needs the Lotbridge test harness. Only Juan has used it, and he has to be there for certification. |
| P07 Phone app 5.0 |   |   | Yes | Yes |   |
| P08 Catalogue and search | Yes | Yes | Yes | Yes |   |
| P09 Consignor statements |   | Yes |   |   | Client invoices |
| P10 Bid book |   | Yes | Yes |   |   |
| Load testing | Yes |   | Yes |   | One person per run |
| Regression pack | Yes | Yes | Yes | Yes | 42 hours by hand. The automated part runs overnight. |
| Supporting business users | Yes | Yes | Yes |   |   |
| App 4.x compatibility | Yes |   | Yes | Yes |   |

**Sheet: Contractor quote**

| Agency | Varick Street Testing, quote VS-2291, 3 September 2026 |
|---|---|
| Who | Up to two manual testers, web and phone |
| Rate | \$88 an hour each, billed at 7.5 hours a day |
| Minimum | 20 working days each |
| Start | After ten full business days for background checks, counted from the day after we sign |
| Our conditions | No card data. No client invoices. |
| Quote valid to | 30 October 2026 |

**Sheet: Budget**

| Release 5.0 contingency, uncommitted | 30000 |
|---|---|
| Covers | Contractors, and any vendor charge not already under contract |
| Penetration test | Already under contract, not charged here |
| Approver | Susan Hughes |

## qa\_timesheets\_2026.csv

[Open the file](inputs/qa_timesheets_2026.csv) · CSV table, 27 KB

| Date | Analyst | Release | Item | Activity | Hours |
|---|---|---|---|---|---|
| 2026-02-09 | Isabella Cox | 4.6 | R46-04 | Preparation | 5 |
| 2026-02-09 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-09 | Isabella Cox | 4.6 |   | Training | 1.5 |
| 2026-02-10 | Isabella Cox | 4.6 | R46-02 | Preparation | 6 |
| 2026-02-10 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-10 | Isabella Cox | 4.6 |   | Training | 0.5 |
| 2026-02-10 | Tuan Haddad | 4.6 | R46-01 | Preparation | 5.5 |
| 2026-02-10 | Tuan Haddad | 4.6 |   | Meetings | 1 |
| 2026-02-10 | Tuan Haddad | 4.6 |   | Training | 1 |
| 2026-02-11 | Isabella Cox | 4.6 | R46-02 | Preparation | 1 |
| 2026-02-11 | Isabella Cox | 4.6 | R46-02 | First pass | 4 |
| 2026-02-11 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-11 | Isabella Cox | 4.6 |   | Training | 1.5 |
| 2026-02-11 | Juan Rogers | 4.6 | R46-01 | Preparation | 4.5 |
| 2026-02-11 | Juan Rogers | 4.6 | R46-03 | Preparation | 1 |
| 2026-02-11 | Juan Rogers | 4.6 |   | Meetings | 1 |
| 2026-02-11 | Juan Rogers | 4.6 |   | Production support | 1 |
| 2026-02-11 | Tuan Haddad | 4.6 | R46-01 | Preparation | 1 |
| 2026-02-11 | Tuan Haddad | 4.6 | R46-04 | Preparation | 3 |
| 2026-02-11 | Tuan Haddad | 4.6 | R46-PRF | Script preparation | 2 |
| 2026-02-11 | Tuan Haddad | 4.6 |   | Meetings | 1 |
| 2026-02-11 | Tuan Haddad | 4.6 |   | Training | 0.5 |
| 2026-02-12 | Isabella Cox | 4.6 | R46-02 | First pass | 5.5 |
| 2026-02-12 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-12 | Isabella Cox | 4.6 |   | Production support | 1 |
| 2026-02-12 | Juan Rogers | 4.6 | R46-03 | Preparation | 5 |
| 2026-02-12 | Juan Rogers | 4.6 |   | Meetings | 1 |
| 2026-02-12 | Juan Rogers | 4.6 |   | Admin and mail | 1.5 |
| 2026-02-12 | Tuan Haddad | 4.6 | R46-PRF | Script preparation | 5.5 |
| 2026-02-12 | Tuan Haddad | 4.6 |   | Meetings | 1 |
| 2026-02-12 | Tuan Haddad | 4.6 |   | Production support | 1 |
| 2026-02-13 | Isabella Cox | 4.6 | R46-02 | First pass | 6 |
| 2026-02-13 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-13 | Isabella Cox | 4.6 |   | Admin and mail | 0.5 |
| 2026-02-13 | Juan Rogers | 4.6 | R46-01 | First pass | 5 |
| 2026-02-13 | Juan Rogers | 4.6 |   | Meetings | 1 |
| 2026-02-13 | Juan Rogers | 4.6 |   | Training | 1.5 |
| 2026-02-13 | Tuan Haddad | 4.6 | R46-PRF | Script preparation | 0.5 |
| 2026-02-13 | Tuan Haddad | 4.6 | R46-01 | First pass | 5.5 |
| 2026-02-13 | Tuan Haddad | 4.6 |   | Meetings | 1 |
| 2026-02-13 | Tuan Haddad | 4.6 |   | Training | 0.5 |
| 2026-02-17 | Isabella Cox | 4.6 | R46-02 | First pass | 5.5 |
| 2026-02-17 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-17 | Isabella Cox | 4.6 |   | Admin and mail | 1 |
| 2026-02-17 | Juan Rogers | 4.6 | R46-01 | First pass | 6 |
| 2026-02-17 | Juan Rogers | 4.6 |   | Meetings | 1 |
| 2026-02-17 | Juan Rogers | 4.6 |   | Training | 0.5 |
| 2026-02-17 | Tuan Haddad | 4.6 | R46-01 | First pass | 6 |
| 2026-02-17 | Tuan Haddad | 4.6 |   | Meetings | 1 |
| 2026-02-17 | Tuan Haddad | 4.6 |   | Admin and mail | 0.5 |
| 2026-02-18 | Isabella Cox | 4.6 | R46-02 | First pass | 6 |
| 2026-02-18 | Isabella Cox | 4.6 |   | Meetings | 1 |
| 2026-02-18 | Isabella Cox | 4.6 |   | Training | 0.5 |
| 2026-02-18 | Juan Rogers | 4.6 | R46-01 | First pass | 5 |
| 2026-02-18 | Juan Rogers | 4.6 |   | Meetings | 1 |
| 2026-02-18 | Juan Rogers | 4.6 |   | Production support | 1.5 |
| 2026-02-18 | Tuan Haddad | 4.6 | R46-01 | First pass | 5 |
| 2026-02-18 | Tuan Haddad | 4.6 |   | Meetings | 1 |
| 2026-02-18 | Tuan Haddad | 4.6 |   | Production support | 1.5 |

… (533 more rows in the original file)

## release\_history\_2026.xlsx

[Open the file](inputs/release_history_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Estimates**

| Release | Item | Package | Type | Est. prep h | Est. first pass h |
|---|---|---|---|---|---|
| 4.6 | R46-01 | Autobid ceilings | Real-time | 10 | 28 |
| 4.6 | R46-02 | Invoice PDF rebuild | Finance | 6 | 20 |
| 4.6 | R46-03 | Courier label API | Integration | 6 | 18 |
| 4.6 | R46-04 | Home page and banners | Screens | 8 | 24 |
| 4.6 | R46-REG | Regression pack | Support |   |   |
| 4.6 | R46-UAT | UAT support | Support |   |   |
| 4.6 | R46-REH | Deployment rehearsal | Support |   |   |
| 4.6 | R46-PRF | Load test | Support |   |   |
| 4.7 | R47-01 | Increment table rework | Real-time | 8 | 24 |
| 4.7 | R47-02 | VAT on overseas lots | Finance | 6 | 22 |
| 4.7 | R47-03 | Shipping quotes API | Integration | 8 | 26 |
| 4.7 | R47-04 | Artist pages | Screens | 8 | 30 |
| 4.7 | R47-05 | Watchlist | Screens | 4 | 18 |
| 4.7 | R47-REG | Regression pack | Support |   |   |
| 4.7 | R47-UAT | UAT support | Support |   |   |
| 4.7 | R47-REH | Deployment rehearsal | Support |   |   |
| 4.7 | R47-PRF | Load test | Support |   |   |
| 4.7 | R47-APP | App 4.x compatibility | Support |   |   |
| 4.8 | R48-01 | Video and bid sync | Real-time | 10 | 30 |
| 4.8 | R48-02 | Deposit holds | Finance | 8 | 28 |
| 4.8 | R48-03 | Condition report feed | Integration | 6 | 20 |
| 4.8 | R48-04 | Account dashboard | Screens | 8 | 28 |
| 4.8 | R48-05 | Refund routing | Finance | 4 | 14 |
| 4.8 | R48-REG | Regression pack | Support |   |   |
| 4.8 | R48-UAT | UAT support | Support |   |   |
| 4.8 | R48-REH | Deployment rehearsal | Support |   |   |
| 4.8 | R48-PRF | Load test | Support |   |   |
| Estimates are as signed off at the start of each release. Support items were never estimated. |   |   |   |   |   |
| Actual hours are in the timesheet export, under the same item codes. |   |   |   |   |   |

**Sheet: Releases**

| Release | Testing ran | Went live | Notes |
|---|---|---|---|
| 4.6 | Feb to 13 Mar 2026 | Sun 15 Mar 2026 | QA1 was down for six working days in February after the storage failure. There was no code for waiting time then, so people booked it to whichever package they were on. Regression pack run twice: two fixes were merged on 10 Mar after the first run had started, and one of them broke absentee bids. |
| 4.7 | May to 9 Jun 2026 | Sun 14 Jun 2026 | No outage. App 4.x checked against the changed increment service (R47-APP). |
| 4.8 | Jul to 11 Aug 2026 | Sun 16 Aug 2026 | No outage. Regression pack run once, on the build that shipped. |

**Sheet: Load runs**

| Release | Run | First day | Last day | Where | Result |
|---|---|---|---|---|---|
| 4.6 | 1 | 2026-02-26 | 2026-02-27 | Staging | Fail. Lot page over 6 s at 1,200 connections. Missing index. |
| 4.6 | 2 | 2026-03-09 | 2026-03-10 | Staging | Pass at 1,500. |
| 4.7 | 1 | 2026-05-21 | 2026-05-22 | Staging | Fail. Increment service queueing above 1,300. Connection pool resized. |
| 4.7 | 2 | 2026-06-02 | 2026-06-03 | Staging | Pass at 1,700. |
| 4.8 | 1 | 2026-07-27 | 2026-07-28 | Staging | Fail. Video heartbeat flooding the bid channel at 1,500. Split into two channels. |
| 4.8 | 2 | 2026-08-05 | 2026-08-06 | Staging | Pass at 1,800. |

## sale\_calendar\_autumn\_2026.pdf

[Open the file](inputs/sale_calendar_autumn_2026.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Sale calendar, issue 3
Page 1
Sale calendar, September 2026 to January 2027
Pell & Marchbank Auctioneers, Sale Operations. Issued 2 September 2026 by Jorge Khoury. Online bidders are the highest number we expect connected at
one time.
Sale
Dates
Title
Type
Low
estimate
Online
bidders
Notes
PM2641
Wed 23 Sep 2026
Prints and Multiples
Live, two
sessions
$2.1m
700
PM2644
Thu 8 Oct 2026
Photographs
Live
$3.0m
650
PM2645W
Tue 13 to Wed 21 Oct 2026
Fine Wine Online
Timed
$0.9m
400
Opens 10:00 New York, 15:00 London. Lots
close from 10:00 New York, 15:00 London, on
21 Oct.
PM2647
Thu 15 Oct 2026
Modern Design
Live
$4.2m
800
PM2649W
Tue 27 Oct to Wed 4 Nov
2026
Works on Paper Online
Timed
$1.6m
550
Opens 10:00 New York, 14:00 London, on 27
Oct. Lots close from 10:00 New York, 15:00
London, on 4 Nov. 212 lots, one a minute.
Bidders mainly New York, London, Paris and
Hong Kong.
PM2650
Tue 10 Nov 2026
Modern and Contemporary,
Evening
Live
$31.0m
2,600
18:30. Phones and absentee bids, 24 clerks.
PM2651
Thu 12 Nov 2026
Modern and Contemporary,
Day
Live, two
sessions
$12.4m
1,500
PM2653
Wed 18 Nov 2026
American Art
Live
$6.8m
900
PM2655W
Tue 24 Nov to Thu 3 Dec
2026
Holiday Jewels Online
Timed
$1.1m
600
Opens 10:00 New York, 15:00 London.
PM2657
Tue 8 Dec 2026
Magnificent Jewels
Live
$14.5m
1,400
PM2658
Thu 10 Dec 2026
Watches
Live
$5.9m
1,100
PM2701
Thu 21 Jan 2027
Old Masters
Live
$8.0m
900
Terms
Invoices go out the morning after a sale and are due 30 days from the sale date. Buyers may pay in up to three instalments within the 30 days.

--- page 2 of 2 ---
Sale calendar, issue 3
Page 2
Lending people to IT for acceptance testing
Sale Operations (Jorge Khoury). Four clerks for bidding, bid book and registration. You can have them for two days in a row per release, full days. Not on the
day of a live sale and not on the working day before one.
Client Accounting (Frances King). Three people for premium, invoices and payments. They need three days in a row per release. Not in the first three
business days of a month, when they close the books.
```

## saleroom\_5.0\_dev\_handover\_notes.docx

[Open the file](inputs/saleroom_5.0_dev_handover_notes.docx) · Word document, 38 KB

#### Saleroom 5.0: handover notes for QA

Matthew Foster, Development. 8 September 2026.

##### When you get each package

These are the days the package is in QA1 by close of business, so count on it from the next morning. I have padded them already.

| Package                       | In QA1     |
|-------------------------------|------------|
| P03 Invoice service           | In QA1 now |
| P08 Catalogue and search      | Fri 11 Sep |
| P01 Bidding engine 5          | Thu 17 Sep |
| P02 Premium tiers             | Fri 18 Sep |
| P10 Bid book                  | Thu 24 Sep |
| P09 Consignor statements      | Mon 28 Sep |
| P05 Registration and ID check | Fri 2 Oct  |
| P06 Lotbridge feed            | Mon 5 Oct  |
| P07 Phone app 5.0             | Tue 6 Oct  |
| P04 Card payments to Tessaly  | Fri 9 Oct  |

##### How the code is put together

There is one trunk. A release is cut from trunk, and whatever is merged by then ships in it. P04 to P08 each sit behind a switch, so a package can be in the build and turned off in production. In QA1 I can turn a switch on for single test accounts, so you can work on a package that is off for everyone else, on the same build.

P01, P02, P03, P09 and P10 have no switch. P09 does nothing until someone schedules a statement run.

P05 has a database part as well. Migration 0412 adds a screening status to the bidder table and fills it in for all 61,000 existing accounts. It runs when the build is deployed, whether the P05 switch is on or off. Login and paddle approval both read that table.

##### Package notes

P01. Engine 5 has its own store for lots and bids and does not read the old lots table. It has had no load on it beyond the dev team. For comparison, engine 4 began dropping bids at about 1,900 connections on 12 May. Closing times for timed sales are held as New York clock time and converted on the page to the time in the bidder's own city.

P02. This is the tier table and the screens to edit it. The arithmetic is done by the invoice service at the moment a lot is sold. The 4.8 nightly invoice job cannot read the table.

P04. From the switch, every new payment goes to Tessaly. A refund, or the next instalment on an invoice, goes back to whichever processor took the first payment.

P06. Talks to engine 5 only.

P07. App 5.0 talks to engine 5 only. App 4.x reaches engine 5 through a compatibility layer we wrote in August. I have had it working on my own phone. It is the same idea as the one in 4.7. Nobody has put a figure on testing it.

P10. The old bid book writes to the old lots table. The new one writes to engine 5.

##### Fixes

Most fixes are back with you in a day or two. Load problems take longer because we usually end up changing the design of something.

I will keep two developers on 5.0 fixes through November.

##### If 5.0 is not ready

Nobody has asked for this, so it is on no plan. I could put the new premium rates into the 4.8 invoice job as fixed values and build it as 4.8.3. It would be in QA1 on Wed 30 September. It is finance work, and I would guess 6 hours to test it once through. It comes off the 4.8 line, which has its own slot in QA1, so it does not get in the way of trunk. It is 4.8.3 or 5.0 in production, not both. It does nothing for the engine 4 connection limit. Infrastructure can cap live connections at 1,800 and send everyone else to the video only.

## saleroom\_5.0\_scope\_register.xlsx

[Open the file](inputs/saleroom_5.0_scope_register.xlsx) · Excel workbook, 11 KB

**Sheet: Scope**

| Saleroom 5.0 scope register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Owner: Kelly Dixon. Version 11, 8 September 2026 |   |   |   |   |   |   |   |   |   |
| ID | Package | Type | What it does | Business owner | Priority | Needed by | Source | Est. prep h | Est. first pass h |
| P01 | Bidding engine 5 | Real-time | Replaces engine 4. Live bids, absentee bids and timed-sale closing with two-minute extensions. | Jorge Khoury | Must | 10 Nov | Engine 4 dropped bids in the 12 May evening sale. The board was told it would be replaced before November. | 18 | 50 |
| P02 | Buyer's premium tiers | Finance | New premium: 27% to \$1m, 22% to \$5m, 15% above. Was 26% / 21% / 15%. | Frances King | Must | 10 Nov | Conditions of Sale already printed in the November catalogues. They apply to every lot sold, or closing online, on or after 1 November 2026. | 6 | 18 |
| P03 | Invoice service | Finance | Moves invoicing out of the nightly job into its own service. Back-office change, bidders see nothing. | Frances King | Could | Q1 2027 | Finance housekeeping. Can follow. | 10 | 30 |
| P04 | Card payments to Tessaly | Finance | Replaces Corvane as card processor for invoices, deposits and refunds. | Frances King | Must | 30 Nov | Corvane is closing our account. See their email. | 14 | 40 |
| P05 | Bidder registration and ID check | Integration | ID document upload and sanctions screening when a bidder registers. | Jorge Khoury | Should | 31 Dec | Promised to our bank in the June compliance review for year end. | 10 | 28 |
| P06 | Lotbridge bidding feed | Integration | Lets Lotbridge members bid in our sales from their site. | Kelly Dixon | Must | 10 Nov | Signed partner agreement. Their October certification slot is held for us. | 10 | 30 |
| P07 | Phone app 5.0 (iOS and Android) | Screens | App rebuilt on engine 5, with saved searches. | Kelly Dixon | Should | No date | About 30% of online bids come from the app. | 12 | 56 |
| P08 | Catalogue and search redesign | Screens | New lot pages, filters and search. | Kelly Dixon | Could | Jan 2027 | Marketing will not have the catalogue change in mid-season. Not before 4 January. | 10 | 46 |
| P09 | Consignor statements | Finance | Statements drawn from the invoice ledger, emailed on the 15th. | Frances King | Could | 15 Jan | First run under the new format is Friday 15 January 2027. | 6 | 26 |
| P10 | Phone and absentee bid book | Integration | New screen for clerks to enter phone and commission bids. | Jorge Khoury | Could | Q1 2027 | Clerks can keep the old bid book for now. | 6 | 18 |
|   | Total |   |   |   |   |   |   | 102 | 342 |
|   | Estimates are tester hours for writing the tests and running them through once. Retesting fixes is not in them. |   |   |   |   |   |   |   |   |
|   | Same method as releases 4.6 to 4.8. Types are as used in the release history. |   |   |   |   |   |   |   |   |

**Sheet: Capacity check**

| Saleroom 5.0: does it fit? |   |
|---|---|
| Testing starts | 2026-09-14 |
| Last working day before 25 October | 2026-10-23 |
| Working days (12 October is a holiday) | 29 |
| Testers | 3 |
| Hours per day | 7.5 |
| Hours available | 652.5 |
| All ten packages | 444 |
| Full regression pack | 42 |
| Hours needed | 486 |
| Spare | 166.5 |
| KD 8 Sep: fits, with about four weeks of one tester in hand. |   |

**Sheet: Change log**

| Version | Date | Change |
|---|---|---|
| 7 | 2026-07-21 | P10 split out of P01 at Jorge's request. |
| 8 | 2026-08-04 | P02 rates confirmed by the board. |
| 9 | 2026-08-18 | P04 added after the Corvane letter. |
| 10 | 2026-08-31 | P02 source updated: catalogues have gone to print. |
| 11 | 2026-09-08 | P06 raised from Should to Must. Capacity check added. |
