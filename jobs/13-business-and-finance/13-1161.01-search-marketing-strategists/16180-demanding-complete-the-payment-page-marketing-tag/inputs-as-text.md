# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_POL-DS-014\_positions.eml

[Open the file](inputs/FW_POL-DS-014_positions.eml) · email, 8 KB

```
From: Matthew Gray <mgray@ovfarmfuel.com>
To: Search Marketing Strategy <search-strategy@ovfarmfuel.com>
Cc: Layla Estrada <lestrada@ovfarmfuel.com>
Date: Mon, 13 Jul 2026 08:40:12 -0400
Subject: FW: POL-DS-014 payment page scripts - positions

Positions as received, oldest first. Attachments are on SEC-4417.

Matthew


-----Original Message-----
From: Matthew Gray <mgray@ovfarmfuel.com>
Sent: Tue, 7 Jul 2026 08:52
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: POL-DS-014 payment page scripts - positions

All,

v0.3 of POL-DS-014 is attached. The QSA starts fieldwork on 14 September and will ask for this policy, the script inventory behind it and evidence that it is being followed.

I need each of you to state your position on scripts and tags on our payment pages by end of day Friday. State what you need, why, and what breaks without it.

Graciela: please also capture real browser sessions through the store, autoship and fuel bill pay, with a test card.

Matthew Gray
Manager, Security Governance


-----Original Message-----
From: Jose Carroll <jcarroll@ovfarmfuel.com>
Sent: Tue, 7 Jul 2026 11:20
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

Paid media needs GA4, Google Ads, Microsoft and Meta to stay where they are, payment step included. Smart Bidding learns from what fires in checkout, and if it goes blind going into heating season we pay for it all winter.

On risk: the card number, expiry and CVC are typed into Paybrook's iframes. They come from another domain and the browser will not let our tags read them, so there is nothing on that page for a tag to steal. Also, the PCI council took the script requirements out of SAQ A in January 2025 for exactly this kind of embedded form. I think we are exempt.

If that does not fly, my second ask is that Add payment info survives. Barn & Livestock Equipment and Tanks & Gates both bid on it. They sell maybe 18 orders a quarter between them, so they can't bid on purchases.

ClickWarden also has to stay on every page. It is a fraud tool, same as Kestrel.

Jose


-----Original Message-----
From: Daniel Alvarez <dalvarez@ovfarmfuel.com>
Sent: Wed, 8 Jul 2026 09:05
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

TrailLink brought in 6.1% of online orders last year. Their agreement says the MasterTag goes on every page of the site, and if tracking drops they bill us on an average. So I need the MasterTag in checkout, and the conversion pixel where it is. Schedule B is attached for reference.

Our container only loads it for visitors who came from a TrailLink partner, so most people never see it.

Daniel


-----Original Message-----
From: Amanda Jenkins <ajenkins@ovfarmfuel.com>
Sent: Wed, 8 Jul 2026 10:41
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

Two things from Treasury.

1. Kestrel's script has to run wherever we show Paybrook card fields. Without it the chargeback guarantee is void. Last year that was worth $412,000. They rebuild the file every day, so do not ask them for a fixed version.

2. For the avoidance of doubt on Jose's point: we were confirmed by the acquirer as a Level 1 merchant in April, 7.9 million Visa transactions across stores, fuel and online. We file a Report on Compliance. We do not file an SAQ.

I have attached the Paybrook account config. All four live merchant IDs are settling normally. Prebuy deposits are up 19% on last July.

Support has had to scrub 17 card numbers out of chat transcripts so far this year. I would like that to stop.

Amanda Jenkins
Director, Payments and Treasury Operations


-----Original Message-----
From: Diana Spencer <dspencer@ovfarmfuel.com>
Sent: Wed, 8 Jul 2026 16:33
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

I want chat kept on the payment step. Customers who chat during checkout complete at 41%. Those who don't complete at 14%. We start about 9,480 chats a month, and 212 of those begin on the payment step. Taking away help at the moment someone is about to pay makes no sense to me.

We are also mid-test on trust badges next to the card fields (Splitfoundry, planned through 30 September). I would rather not lose it.

I will support what the committee adopts, but I want to see what it costs us.

Diana Spencer
VP, Digital Commerce


-----Original Message-----
From: Betty Fontenot <bfontenot@ovfarmfuel.com>
Sent: Thu, 9 Jul 2026 09:14
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

From Legal:

- The Consently banner must be present, and must load first, on every page where analytics or advertising tags run. I have no requirement for it on pages where they do not.
- Our privacy notice says: "We do not give advertising partners your name, email address or phone number in readable form. With your consent we may share a coded version of your email address to measure our advertising." The policy has to be consistent with that sentence.
- Keep script approvals and the evidence behind them for three years.
- Farm credit applications (/credit/apply) collect Social Security numbers. I would like the policy to say something about advertising tags and replay there, whether or not your auditor cares.

Betty Fontenot
Associate General Counsel


-----Original Message-----
From: Graciela Gutierrez <ggutierrez@ovfarmfuel.com>
Sent: Thu, 9 Jul 2026 13:50
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

Captures are attached. Both were done on 7 July in a clean Chrome profile, consent accepted, preserve log on, test card. The store one comes in from a Google ad click and runs to order confirmation. The second one is autoship enrollment, then fuel bill pay. I have nothing for the account area, the staging login expired and I was not going to use a customer's.

Routes, templates, backlog and release dates are in the workbook. R26.16 is the last www release before the freeze. I have 30 points for this and scope locks 4 August. Tell me which items you want and I will build those. Do not send me a list of 60 points.

GTM publishes and Paybrook console changes are not part of the release train.

For the CSP I need exact hosts by directive. I will write the header.

Graciela Gutierrez
Manager, Web Engineering


-----Original Message-----
From: Layla Estrada <lestrada@ovfarmfuel.com>
Sent: Thu, 9 Jul 2026 15:27
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

For the record, marketing tags have been kept off payment since February 2025. We added exceptions under SEC-3102 and 13 tags carry them now. Matthew's July scan has no Meta, Pinterest, replay or chat on /checkout/payment, so most of this is already done and I would expect the policy to write down what we do.

Our strategist will draft. They know the container better than anyone.

Layla Estrada
Director, Search and Digital Marketing


-----Original Message-----
From: Tunde Abernathy <tabernathy@ovfarmfuel.com>
Sent: Fri, 10 Jul 2026 10:02
To: POL-DS-014 working group <pol-ds-014@ovfarmfuel.com>
Subject: RE: POL-DS-014 payment page scripts - positions

Committee mechanics. The Technology Policy Committee meets Thursday 30 July. Papers go out on 23 July.

The committee will not adopt a policy the organization is out of compliance with on the day it takes effect. Clauses may have their own effective dates if each date is tied to a named change. Exceptions need an owner and an end date. The covering note is one page. We stop reading at the bottom of it.

Tunde Abernathy
Director, Internal Audit, and Committee Secretary
```

## GTM-N7QX4VB\_v318.json

[Open the file](inputs/GTM-N7QX4VB_v318.json) · JSON data, 117 KB

```
{
    "exportFormatVersion": 2,
    "exportTime": "2026-07-08 13:22:41",
    "containerVersion": {
        "path": "accounts/6001847320/containers/98120447/versions/318",
        "accountId": "6001847320",
        "containerId": "98120447",
        "containerVersionId": "318",
        "name": "v318 - prebuy countdown",
        "container": {
            "path": "accounts/6001847320/containers/98120447",
            "accountId": "6001847320",
            "containerId": "98120447",
            "name": "OVFF - Web",
            "publicId": "GTM-N7QX4VB",
            "usageContext": [
                "WEB"
            ],
            "fingerprint": "1729788335827",
            "tagManagerUrl": "https://tagmanager.google.com/#/container/accounts/6001847320/containers/98120447/workspaces",
            "features": {
                "supportUserPermissions": true,
                "supportEnvironments": true,
                "supportWorkspaces": true,
                "supportGtagConfigs": false,
                "supportBuiltInVariables": true,
                "supportClients": false,
                "supportFolders": true,
                "supportTags": true,
                "supportTemplates": true,
                "supportTriggers": true,
                "supportVariables": true,
                "supportVersions": true,
                "supportZones": true,
                "supportTransformations": false
            },
            "tagIds": [
                "GTM-N7QX4VB"
            ]
        },
        "tag": [
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "101",
                "name": "Google tag - GA4",
                "type": "googtag",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "tagId",
                        "value": "G-4T9ZK1M7RL"
                    }
                ],
                "fingerprint": "1731618941259",
                "firingTriggerId": [
                    "2147479573"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "102",
                "name": "Google tag - Ads",
                "type": "googtag",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "tagId",
                        "value": "AW-10482277613"
                    }
                ],
                "fingerprint": "1730574336545",
                "firingTriggerId": [
                    "2147479573"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "103",
                "name": "Conversion Linker",
                "type": "gclidw",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "enableCookieOverrides",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "enableCrossDomain",
                        "value": "false"
                    }
                ],
                "fingerprint": "1745346281651",
                "firingTriggerId": [
                    "2147479553"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "104",
                "name": "GA4 - view_item",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "view_item"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "measurementIdOverride",
                        "value": "G-4T9ZK1M7RL"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "sendEcommerceData",
                        "value": "true"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "getEcommerceDataFrom",
                        "value": "dataLayer"
                    }
                ],
                "fingerprint": "1780693787139",
                "firingTriggerId": [
                    "16"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "105",
                "name": "GA4 - add_to_cart",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "add_to_cart"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "measurementIdOverride",
                        "value": "G-4T9ZK1M7RL"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "sendEcommerceData",
                        "value": "true"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "getEcommerceDataFrom",
                        "value": "dataLayer"
                    }
                ],
                "fingerprint": "1732378648859",
                "firingTriggerId": [
                    "17"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "106",
                "name": "GA4 - begin_checkout",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "begin_checkout"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "measurementIdOverride",
                        "value": "G-4T9ZK1M7RL"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "sendEcommerceData",
                        "value": "true"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "getEcommerceDataFrom",
                        "value": "dataLayer"
                    }
                ],
                "fingerprint": "1730693855742",
                "firingTriggerId": [
                    "18"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "107",
                "name": "GA4 - add_shipping_info",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "add_shipping_info"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "measurementIdOverride",
                        "value": "G-4T9ZK1M7RL"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "sendEcommerceData",
                        "value": "true"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "getEcommerceDataFrom",
                        "value": "dataLayer"
                    }
                ],
                "fingerprint": "1729076138791",
                "firingTriggerId": [
                    "19"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "108",
                "name": "GA4 - add_payment_info",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "add_payment_info"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "measurementIdOverride",
                        "value": "G-4T9ZK1M7RL"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "sendEcommerceData",
                        "value": "true"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "getEcommerceDataFrom",
                        "value": "dataLayer"
                    }
                ],
                "fingerprint": "1776683044069",
                "firingTriggerId": [
                    "20"
                ],
                "parentFolderId": "201",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6001847320",
                "containerId": "98120447",
                "tagId": "109",
                "name": "GA4 - purchase",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "purchase"
                    },
                    {

… (the rest is in the original file)
```

## HarrowPell\_ROC\_2026\_scoping\_letter.pdf

[Open the file](inputs/HarrowPell_ROC_2026_scoping_letter.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Harrow & Pell Assurance LLC, engagement HP-26-0193. Confidential to client.
Page 1
Harrow & Pell Assurance LLC
PCI Qualified Security Assessor
Albany, New York
22 June 2026
Matthew Gray
Manager, Security Governance
Oriskany Valley Farm & Fuel Cooperative, Inc.
Utica, New York
Engagement HP-26-0193. 2026 Report on Compliance, scope and evidence for client-side scripts
This letter confirms the e-commerce part of the scope we discussed on 16 June. The assessment is a Report
on Compliance for a Level 1 merchant against PCI DSS v4.0.1. Fieldwork runs from Monday 14 September
to Friday 25 September 2026. The draft report follows on 16 October.
What we will test
Requirements 6.4.3 and 11.6.1 are in scope for every payment page operated by, or configured by, the
Cooperative on any of its domains. We apply the term "payment page" as the Standard and the Council's
guidance on embedded and redirected payment pages use it. The Cooperative is responsible for giving us a
complete list. We will sample pages that are not on the list.
For each payment page we observe the page as a customer's browser receives it. We take the same path a
customer takes, with more than one traffic source. We do not rely on the Cooperative's captures alone.
Evidence requests
Ref.
Request
Due
ER-17
List of payment pages, with the form of card entry on each and the party that serves it
28 August
ER-18
Inventory of all scripts loaded and executed on each payment page, with the approval
record and the written business or technical justification for each
28 August
ER-19
The method used to assure the integrity of each script
28 August
ER-20
Records from the change- and tamper-detection mechanism for the three most recent
cycles before fieldwork, run at the frequency the Standard requires, covering the pages
on the ER-17 list
11 September
ER-21
Approved policy and the names of those responsible for approving scripts
28 August
ER-22
Responsibility matrix and current attestations for each payment service provider
28 August
Findings from 2025 carried forward
In the 2025 report we noted that the script inventory for the online store was prepared from a single
monitoring tool, and that ownership of third-party scripts was not recorded. Both were accepted as
improvement opportunities. This year they will be tested.

--- page 2 of 2 ---
Harrow & Pell Assurance LLC, engagement HP-26-0193. Confidential to client.
Page 2
Changes during the assessment
Controls put in place after fieldwork opens cannot be relied on in this year's report. If a change is planned for
a payment page between now and then, tell us the date it goes live.
Any question on this letter should come through the engagement mailbox and quote HP-26-0193.
For Harrow & Pell Assurance LLC
Engagement office
```

## POL-DS-014\_draft\_v0.3.docx

[Open the file](inputs/POL-DS-014_draft_v0.3.docx) · Word document, 38 KB

| Policy no.     | POL-DS-014                                        |
|----------------|---------------------------------------------------|
| Version        | 0.3, 6 July 2026                                  |
| Policy owner   | Matthew Gray, Manager, Security Governance        |
| Drafting       | Security Governance; Search and Digital Marketing |
| Approving body | Technology Policy Committee                       |
| Parent policy  | POL-DS-001 Information Security Policy            |
| Review         | Annual                                            |

#### 1. Purpose

This policy controls the scripts and marketing tags that run in a customer's browser on pages where the Cooperative takes card payments. It supports PCI DSS v4.0.1 requirements 6.4.3 and 11.6.1.

#### 2. Scope

2.1 This policy applies to the Cooperative's payment pages:

- https://www.ovfarmfuel.com/checkout/payment

- https://www.ovfarmfuel.com/billpay

2.2 It applies to employees, agencies and vendors who can add or change scripts on those pages.

#### 3. Definitions

\[TBD. Payment page, script, marketing tag, authorized script, tag container.\]

#### 4. Policy

##### 4.1 Third-party scripts

No third-party script may load on a payment page.

##### 4.2 Integrity

Every script on a payment page must carry a Subresource Integrity hash. A script without one may not load.

##### 4.3 Suppression of marketing tags

Marketing tags must be kept off payment pages by adding the "EX - Payment pages" exception to the tag in Google Tag Manager.

##### 4.4 Authorization

A script delivered through Google Tag Manager is authorized when the container version that contains it is published.

##### 4.5 Inventory

Security Governance keeps the script inventory. It is produced from the PageWatch scan.

##### 4.6 Monitoring

PageWatch scans payment pages monthly. Changes are re-baselined automatically and reviewed at the next scan.

##### 4.7 Customer data in tags

\[TBD. Search and Digital Marketing to draft.\]

##### 4.8 Tag container access

\[TBD. Search and Digital Marketing to draft.\]

##### 4.9 Exceptions

A department head may grant an exception for up to 12 months.

##### 4.10 Removal in an emergency

\[TBD.\]

#### 5. Roles and responsibilities

\[TBD.\]

#### 6. Effective date and transition

This policy takes effect in full on adoption by the Technology Policy Committee.

#### 7. Records

\[TBD. Legal to advise retention.\]

#### Appendix A. Payment pages and authorized scripts

| **Page** | **Script** | **Supplier** | **Owner** | **Justification** | **Integrity method** |
|----------|------------|--------------|-----------|-------------------|----------------------|
| \[TBD\]  |            |              |           |                   |                      |

#### Change log

| **Version** | **Date**    | **By**  | **Change**                              |
|-------------|-------------|---------|-----------------------------------------|
| 0.1         | 11 May 2026 | M. Gray | Outline                                 |
| 0.2         | 8 June 2026 | M. Gray | Section 4 added                         |
| 0.3         | 6 July 2026 | M. Gray | Scope, monitoring; issued for positions |

## TrailLink\_AF-28814\_Schedule\_B.pdf

[Open the file](inputs/TrailLink_AF-28814_Schedule_B.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TrailLink Affiliate Network. Agreement AF-28814, Schedule B, rev. 7 (10 January 2025)
Page 1
Schedule B
Tracking and Technical Requirements
Advertiser: Oriskany Valley Farm & Fuel Cooperative, Inc. (ID 28814). This Schedule forms part of the
Advertiser Agreement AF-28814. Defined terms have the meaning given in the Agreement.
B.1 Tracking components
Tracking consists of (a) the MasterTag, a JavaScript file served from tag.traillink-network.com, (b) the
Conversion Tag, an image or JavaScript call made when a Sale completes, and (c) where enabled, Server
Reporting under B.6.
B.2 Placement of the MasterTag
Advertiser shall place the MasterTag on all pages of the Advertiser Site other than pages on which a
customer enters payment card details. Advertiser may delay loading of the MasterTag until consent has been
given where the law requires it.
B.3 Placement of the Conversion Tag
The Conversion Tag shall fire once for each Sale, on the page that confirms the order, and shall carry the
order reference, the order value excluding tax and shipping, and the click identifier.
B.4 Partner Modules
Network may deliver Partner Modules through the MasterTag. Partner Modules are supplied by third parties
and load in the visitor's browser when the MasterTag runs. Modules enabled for the Advertiser at the date of
this revision are listed in Annex B-1. Advertiser may have any module switched off by written request.
Network will act within five Business Days.
B.5 Click identifier
The click identifier is stored by Advertiser in a first-party cookie named tl_click, set on the root domain of
the Advertiser Site, for 30 days.
B.6 Server Reporting
Advertiser may report Sales by server-to-server call in place of, or as well as, the Conversion Tag.
Integration requires a joint test and is subject to availability of Network's integration team, currently eight to
ten weeks from request.
B.7 Notice of technical change
Advertiser shall give Network not less than ten (10) Business Days' written notice before changing the page,
template or method by which the Conversion Tag is delivered, and shall complete one test Sale with
Network on the day of the change.
B.8 Tracking interruption
If the Conversion Tag fails to record Sales for more than 72 consecutive hours, Network may invoice
commission for the period of interruption at the average daily commission of the preceding 60 days, plus
10%. No charge arises under this clause from the absence of the MasterTag on pages excluded by B.2.

--- page 2 of 2 ---
TrailLink Affiliate Network. Agreement AF-28814, Schedule B, rev. 7 (10 January 2025)
Page 2
B.9 Security
Network maintains reasonable safeguards for the MasterTag. Network does not publish hashes for the
MasterTag and may change it without notice. Network holds no PCI DSS attestation and makes no
statement as to the suitability of the MasterTag or Partner Modules for any particular page.
Annex B-1. Partner Modules enabled for Advertiser 28814
Module
Supplier
Served from
Purpose
Enabled
Voucher Guard
CouponSentry
cdn.couponsentry.io/shield.js
Detects browser coupon
extensions in cart and checkout
and hides their pop-ups
10 January
2025
```

## autoship\_and\_billpay\_2026-07-07.har

[Open the file](inputs/autoship_and_billpay_2026-07-07.har) · HAR file, 338 KB

```
{
 "log": {
  "version": "1.2",
  "creator": {
   "name": "WebInspector",
   "version": "537.36"
  },
  "pages": [
   {
    "startedDateTime": "2026-07-07T15:02:40.181Z",
    "id": "page_1",
    "title": "https://www.ovfarmfuel.com/autoship",
    "pageTimings": {
     "onContentLoad": 886.312,
     "onLoad": 1874.513
    }
   },
   {
    "startedDateTime": "2026-07-07T15:02:50.561Z",
    "id": "page_2",
    "title": "https://www.ovfarmfuel.com/autoship/enroll",
    "pageTimings": {
     "onContentLoad": 1384.332,
     "onLoad": 1933.125
    }
   },
   {
    "startedDateTime": "2026-07-07T15:03:47.079Z",
    "id": "page_3",
    "title": "https://www.ovfarmfuel.com/billpay",
    "pageTimings": {
     "onContentLoad": 670.694,
     "onLoad": 1447.653
    }
   },
   {
    "startedDateTime": "2026-07-07T15:03:56.972Z",
    "id": "page_4",
    "title": "https://secure.paybrook.com/hpp/ovff-billpay?sid=hs_0707_58e1",
    "pageTimings": {
     "onContentLoad": 1336.116,
     "onLoad": 2118.077
    }
   },
   {
    "startedDateTime": "2026-07-07T15:04:35.637Z",
    "id": "page_5",
    "title": "https://www.ovfarmfuel.com/billpay/thanks?ref=BP-5520914",
    "pageTimings": {
     "onContentLoad": 1154.971,
     "onLoad": 1657.237
    }
   }
  ],
  "entries": [
   {
    "_initiator": {
     "type": "other"
    },
    "_priority": "VeryHigh",
    "_resourceType": "document",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://www.ovfarmfuel.com/autoship",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "www.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/html; charset=utf-8"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 36772,
      "mimeType": "text/html"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 13447
    },
    "serverIPAddress": "203.0.113.212",
    "startedDateTime": "2026-07-07T15:02:40.200Z",
    "time": 157.687,
    "timings": {
     "blocked": 4.584,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 126.149,
     "receive": 31.537
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 40
    },
    "_priority": "VeryHigh",
    "_resourceType": "stylesheet",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/base.6612.css",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/css"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 48181,
      "mimeType": "text/css"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 17555
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T15:02:40.228Z",
    "time": 177.263,
    "timings": {
     "blocked": 3.869,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 141.81,
     "receive": 35.453
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 26
    },
    "_priority": "VeryHigh",
    "_resourceType": "stylesheet",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/theme.2031.css",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/css"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 39706,
      "mimeType": "text/css"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 14504
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T15:02:40.260Z",
    "time": 137.831,
    "timings": {
     "blocked": 3.916,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 110.265,
     "receive": 27.566
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 32
    },
    "_priority": "High",
    "_resourceType": "font",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/fonts/sourcesans-600.woff2",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "font/woff2"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 41200,
      "mimeType": "font/woff2"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 15042
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T15:02:40.270Z",
    "time": 53.692,
    "timings": {
     "blocked": 1.807,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 42.953,
     "receive": 10.738
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 9
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://cdn.consently.io/banner.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "cdn.consently.io"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 107256,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 38822
    },
    "serverIPAddress": "203.0.113.7",
    "startedDateTime": "2026-07-07T15:02:40.299Z",
    "time": 104.886,
    "timings": {
     "blocked": 5.555,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 83.909,
     "receive": 20.977
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 14
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "www.googletagmanager.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [
      {
       "name": "id",
       "value": "GTM-N7QX4VB"
      }
     ],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 342110,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 123369
    },
    "serverIPAddress": "203.0.113.22",
    "startedDateTime": "2026-07-07T15:02:40.327Z",
    "time": 69.422,
    "timings": {
     "blocked": 4.358,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 55.538,
     "receive": 13.884
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 17
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://cdn.splitfoundry.com/projects/20991.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "cdn.splitfoundry.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 64149,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 23303
    },
    "serverIPAddress": "203.0.113.166",
    "startedDateTime": "2026-07-07T15:02:40.363Z",
    "time": 50.753,
    "timings": {
     "blocked": 0.742,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 40.602,
     "receive": 10.151
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 46
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/jquery-3.7.1.min.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 63140,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 22940
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T15:02:40.419Z",
    "time": 29.738,
    "timings": {
     "blocked": 0.617,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 23.79,
     "receive": 5.948
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 20
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/site.4410.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 84389,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 30590
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T15:02:40.459Z",
    "time": 153.327,
    "timings": {
     "blocked": 2.494,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 122.662,
     "receive": 30.665
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 730
    },
    "_priority": "Low",
    "_resourceType": "image",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://img.ovfarmfuel.com/catalog/39743_800.webp",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "img.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "image/webp"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 37846,
      "mimeType": "image/webp"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 13834
    },
    "serverIPAddress": "203.0.113.6",
    "startedDateTime": "2026-07-07T15:02:40.468Z",
    "time": 53.758,
    "timings": {
     "blocked": 4.801,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 43.007,
     "receive": 10.752
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 664
    },
    "_priority": "Low",
    "_resourceType": "image",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://img.ovfarmfuel.com/catalog/72175_800.webp",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "img.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "image/webp"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 15:02:40 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 43933,
      "mimeType": "image/webp"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 16025
    },
    "serverIPAddress": "203.0.113.6",
    "startedDateTime": "2026-07-07T15:02:40.503Z",
    "time": 182.342,
    "timings": {
     "blocked": 2.178,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 145.874,
     "receive": 36.468
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/autoship",
     "lineNumber": 692
    },
    "_priority": "Low",
    "_resourceType": "image",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://img.ovfarmfuel.com/catalog/58537_480.webp",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "img.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",

… (the rest is in the original file)
```

## pagewatch\_monthly\_scan\_May-Jul2026.csv

[Open the file](inputs/pagewatch_monthly_scan_May-Jul2026.csv) · CSV table, 24 KB

| run\_utc | monitor | page | navigation | session | dwell\_s | script\_url | sha256 | status | reviewer\_note |
|---|---|---|---|---|---|---|---|---|---|
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.consently.io/banner.js | cd375892c697da9be78d5fe89fd591212d90952b054c6884aa0292c3dc0b6545 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB | 7c736118bb81ecca35b9210564dff46acd3b6f0084a2141720e3b49f30318b05 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.splitfoundry.com/projects/20991.js | 4716bc124b8c92046133e75fbc8a7d06e9e6456743de055ea186c017d0f0e80f | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.ovfarmfuel.com/checkout/runtime.9c1e04.js | 042f3736a430e42afc99d9c5f5c346dbd4aaaf8560acc0607c02973449ac5875 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.ovfarmfuel.com/checkout/vendor.51ab7e.js | 30bab95953620a6938ca0114f3bdb71410839b0ca0bb66dcf304369dcb3cb7e6 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.ovfarmfuel.com/checkout/app.77d0c2.js | 778149271ccce0d590e21a0c3f2e51ecd1747efcde6ebd8035e54fa0d2d099fc | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://browser.faultline-cdn.com/7.4.1/bundle.min.js | 593f2d04aab251f60c9e4b8bbc1e05a34e920980ec08351a18459b2bc7dbf2f6 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://js.paybrook.com/v3/fields.js | 3315f44da4a7aaaf8d84382c7583233f697787f5871294ed49cd41207f7375a0 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.kestrelrisk.com/k/ovff.js | 40dd22a5a28a59da13075177c187902e0c421fdc10648222511798989967efd9 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://h.kestrel-dn.com/tags.js | 033bbfa005c7dd1b48aad94187ed4d1fd4e99464eabd8204bc2b5ae776f11e54 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://www.googletagmanager.com/gtag/js?id=G-4T9ZK1M7RL | c253019f66d22e91c060fe204c43da537868398ec1de40bb5ceb6f788ca9c9ec | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://www.googletagmanager.com/gtag/js?id=AW-10482277613 | 5f00839d37779bfe1e34b35248dacaf1eccc4752482d12d1bfbf8bae812e046b | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://googleads.g.doubleclick.net/pagead/viewthroughconversion/10482277613/ | 845280c46309271f6ec0985318ad7c3231905a23b622266d58e335660ee78b49 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://bat.bing.com/bat.js | 4e93764490d718a6ea4e9f8170405eb8dc1f91325fb5866a4a07f25fcfc276ad | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://bat.bing.com/p/action/187045512.js | 3af45e2f3a7fbe48690d8c7472d5a61dde3928f75d714e6763b0f40daf02f76b | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.reachwell-ads.com/onetag.js | f2ad78107ac441275c16d53b31dfc1088728027a2293350a56ee1c1b84c24cfe | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://sync.adbridge-x.net/b.js | ceacc27922653d8e80408e811945a8ba480a7f69f59315d5ab77b2df8f7f2d89 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.audienceloop.net/t.js | 8c488d2a98c6b9420f73a69f50c47ebc638f7ad3d375655b858270cfe17fc6ad | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://js.clickwarden.com/cw.js | 52cd7c72e0fbacf8c9c2274e327f94bae3a11d809a508c0340a1bf6c63d803b7 | match |   |
| 2026-05-04T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://fp.devicegraph-cdn.net/v3/agent.js | a063dc195ea5eb5d06d95329076852a4227faf9daa3f9af9e47d15666ebc65a0 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://cdn.consently.io/banner.js | cd375892c697da9be78d5fe89fd591212d90952b054c6884aa0292c3dc0b6545 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB | 7c736118bb81ecca35b9210564dff46acd3b6f0084a2141720e3b49f30318b05 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://cdn.splitfoundry.com/projects/20991.js | 4716bc124b8c92046133e75fbc8a7d06e9e6456743de055ea186c017d0f0e80f | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://static.ovfarmfuel.com/cms/jquery-3.7.1.min.js | c2976d6f4b7fda558469b045087fd9664a8c5fea07ca7c6a3eda9926355122fd | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://static.ovfarmfuel.com/cms/site.4410.js | 811b22bd646166f7c9d9a380f511702e6c7dadda05d2ca864e109f95c807f1ab | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://www.googletagmanager.com/gtag/js?id=G-4T9ZK1M7RL | c253019f66d22e91c060fe204c43da537868398ec1de40bb5ceb6f788ca9c9ec | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://www.googletagmanager.com/gtag/js?id=AW-10482277613 | 5f00839d37779bfe1e34b35248dacaf1eccc4752482d12d1bfbf8bae812e046b | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://edge.glassline.io/record/7714.js | 7ee0a6aea916330f53642770fe109e59c0d7d6139f0bc702609029b0124cce4c | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://cdn.ringroute.com/swap.js | 597c28c381ef1feee61f3e9677a628b4cbd41cfb2539c8938062e1df2a882d39 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://googleads.g.doubleclick.net/pagead/viewthroughconversion/10482277613/ | 845280c46309271f6ec0985318ad7c3231905a23b622266d58e335660ee78b49 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://bat.bing.com/bat.js | 4e93764490d718a6ea4e9f8170405eb8dc1f91325fb5866a4a07f25fcfc276ad | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://bat.bing.com/p/action/187045512.js | 3af45e2f3a7fbe48690d8c7472d5a61dde3928f75d714e6763b0f40daf02f76b | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://static.reachwell-ads.com/onetag.js | f2ad78107ac441275c16d53b31dfc1088728027a2293350a56ee1c1b84c24cfe | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://sync.adbridge-x.net/b.js | ceacc27922653d8e80408e811945a8ba480a7f69f59315d5ab77b2df8f7f2d89 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://cdn.audienceloop.net/t.js | 8c488d2a98c6b9420f73a69f50c47ebc638f7ad3d375655b858270cfe17fc6ad | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://js.clickwarden.com/cw.js | 52cd7c72e0fbacf8c9c2274e327f94bae3a11d809a508c0340a1bf6c63d803b7 | match |   |
| 2026-05-04T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://fp.devicegraph-cdn.net/v3/agent.js | a063dc195ea5eb5d06d95329076852a4227faf9daa3f9af9e47d15666ebc65a0 | match |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.consently.io/banner.js | 6e5f6c870c5181902e35082446cca6ca4854abdb0663cf853aacbff906385317 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB | 26fb5f1715f905b53b2b6ef65438832c979c7f9cae8a7b3a94b920909bc4b165 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.splitfoundry.com/projects/20991.js | 1215f49123c87e509c68ba548b4c54e5fbd761d43d8d9b6e5d95af63657c4269 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.ovfarmfuel.com/checkout/runtime.9c1e04.js | 042f3736a430e42afc99d9c5f5c346dbd4aaaf8560acc0607c02973449ac5875 | match |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.ovfarmfuel.com/checkout/vendor.51ab7e.js | 30bab95953620a6938ca0114f3bdb71410839b0ca0bb66dcf304369dcb3cb7e6 | match |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.ovfarmfuel.com/checkout/app.77d0c2.js | 778149271ccce0d590e21a0c3f2e51ecd1747efcde6ebd8035e54fa0d2d099fc | match |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://browser.faultline-cdn.com/7.4.1/bundle.min.js | 593f2d04aab251f60c9e4b8bbc1e05a34e920980ec08351a18459b2bc7dbf2f6 | match |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://js.paybrook.com/v3/fields.js | 3315f44da4a7aaaf8d84382c7583233f697787f5871294ed49cd41207f7375a0 | match |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.kestrelrisk.com/k/ovff.js | cd0dad414cc9b7c8f3edfc7375dbdc8f931be5a6bafa0dedf1cf96391aaab47d | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://h.kestrel-dn.com/tags.js | 737884c3111dc518841ffacdde3e6ad54fec86abcac5d29e7b899c5df4f5674d | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://www.googletagmanager.com/gtag/js?id=G-4T9ZK1M7RL | 23901bea8bb82f3f65cf79ea3fe9ba7aca606f9dc4d2796bdf2ad1b9d6741ac6 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://www.googletagmanager.com/gtag/js?id=AW-10482277613 | ac628b09a20d002908964426158a13f3fd238892b90c456fa9c5add3bf79fefa | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://googleads.g.doubleclick.net/pagead/viewthroughconversion/10482277613/ | 06da4a92a1238e1a71088e63d7ba108391bd7a293c6f9725520be8151a96a99a | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://bat.bing.com/bat.js | bca5a7ed9ef91e7ea4375a1b09d89aee2b33ad831d6e63df2d81d45f6f374249 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://bat.bing.com/p/action/187045512.js | d38611ed78d2b8fc03a1e9c7bbb408869c7144dbccc6399db7a8e1caf3e14e4c | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://static.reachwell-ads.com/onetag.js | 479dfb3af7c63cf84510fde32dcf580d531cc5b35eda60add27640d29e3726ac | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://sync.adbridge-x.net/b.js | 2f112120baf4d942b21d491e309c15cb5a90a4de7dbd0e75b405d5cc6c009c71 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://cdn.audienceloop.net/t.js | b19febda3e3727e081cdcb0bc43c39c73eceb216df7171854955f0dbd46ddce9 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://js.clickwarden.com/cw.js | df3db131a8aec6104d05e6a7043b257d6271e425ce9045e05ef27f910ac29e4a | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-01 | https://www.ovfarmfuel.com/checkout/payment | direct | new session, checkout test token | 10 | https://fp.devicegraph-cdn.net/v3/agent.js | 5bfe5f3bbd9cd27f677e349ade1b1ec69eb18e8380b86f54cbf3a48f3c8114c4 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://cdn.consently.io/banner.js | 6e5f6c870c5181902e35082446cca6ca4854abdb0663cf853aacbff906385317 | re-baselined |   |
| 2026-06-01T05:00:00Z | PW-02 | https://www.ovfarmfuel.com/billpay | direct | new session | 10 | https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB | 26fb5f1715f905b53b2b6ef65438832c979c7f9cae8a7b3a94b920909bc4b165 | re-baselined |   |

… (52 more rows in the original file)

## paid\_search\_Q2\_2026.xlsx

[Open the file](inputs/paid_search_Q2_2026.xlsx) · Excel workbook, 12 KB

**Sheet: Google campaigns**

| Google Ads 418-227-9036 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| OVFF, 1 April to 30 June 2026. USD. |   |   |   |   |   |   |   |   |   |
| Campaign | Type | Bid strategy | Target | Conversion goal used for bidding | Cost | Conversions | Conv. value | Store purchases (all conv.) | Final URL, top by cost |
| Brand - Core | Search | Target impression share | 90% top | Account default (Purchase - Store) | 61204.2 | 6120 | 618114 | 6120 | https://www.ovfarmfuel.com/ |
| PMax - Feed &amp; Pet | Performance Max | Maximize conversion value | tROAS 520% | Account default (Purchase - Store) | 214381 | 9874 | 1,136,217.10 | 9874 | https://www.ovfarmfuel.com/c/pet-food |
| PMax - Farm &amp; Fence | Performance Max | Maximize conversion value | tROAS 480% | Account default (Purchase - Store) | 171922 | 5108 | 842420 | 5108 | https://www.ovfarmfuel.com/c/fencing |
| Shopping - Poultry | Shopping | Maximize conversion value | tROAS 500% | Account default (Purchase - Store) | 58117.1 | 2611 | 294072 | 2611 | https://www.ovfarmfuel.com/c/poultry-feed |
| NB - Livestock Feed | Search | Target CPA | \$48.00 | Account default (Purchase - Store) | 96411.7 | 1986 | 250832 | 1986 | https://www.ovfarmfuel.com/c/livestock-feed |
| NB - Equine | Search | Target CPA | \$52.00 | Account default (Purchase - Store) | 47802.9 | 934 | 121046 | 934 | https://www.ovfarmfuel.com/c/equine |
| NB - Lawn &amp; Garden | Search | Maximize conversion value | tROAS 350% | Account default (Purchase - Store) | 88940.1 | 1877 | 318452 | 1877 | https://www.ovfarmfuel.com/c/lawn-garden |
| NB - Pet Food | Search | Target CPA | \$34.00 | Account default (Purchase - Store) | 72655.3 | 2093 | 160221 | 2093 | https://www.ovfarmfuel.com/c/pet-food |
| NB - Workwear | Search | Target CPA | \$30.00 | Account default (Purchase - Store) | 39270.8 | 1244 | 137462 | 1244 | https://www.ovfarmfuel.com/c/workwear |
| NB - Stoves &amp; Pellets | Search | Maximize conversion value | tROAS 600% | Account default (Purchase - Store) | 28614.7 | 402 | 176208 | 402 | https://www.ovfarmfuel.com/c/stoves-pellets |
| DSA - Catalog | Search (DSA) | Maximize conversion value | none | Account default (Purchase - Store) | 24388.2 | 611 | 79430.9 | 611 | https://www.ovfarmfuel.com/ |
| NB - Barn &amp; Livestock Equipment | Search | Target CPA | \$65.00 | Campaign: Add payment info | 36744.1 | 571 | 0 | 11 | https://www.ovfarmfuel.com/c/barn-equipment |
| Shopping - Tanks &amp; Gates | Shopping | Maximize conversions | none | Campaign: Add payment info | 18263.5 | 304 | 0 | 7 | https://www.ovfarmfuel.com/c/tanks-gates |
| NB - Autoship Feed | Search | Target CPA | \$55.00 | Campaign: Autoship enrollment | 52318.4 | 961 | 63762.3 | 0 | https://www.ovfarmfuel.com/autoship |
| NB - Autoship Pet | Search | Target CPA | \$42.00 | Campaign: Autoship enrollment | 44907.2 | 1083 | 58319.6 | 0 | https://www.ovfarmfuel.com/autoship |
| PMax - Autoship | Performance Max | Maximize conversions | tCPA \$50.00 | Campaign: Autoship enrollment | 63740.9 | 1240 | 79211.2 | 0 | https://www.ovfarmfuel.com/autoship |
| Fuel - Propane Prebuy 2026 | Search | Target CPA | \$60.00 | Campaign: Prebuy deposit | 31486.7 | 548 | 137000 | 0 | https://offers.ovfarmfuel.com/prebuy-2026 |
| Fuel - Oil Prebuy 2026 | Search | Target CPA | \$60.00 | Campaign: Prebuy deposit | 22915.4 | 371 | 92750 | 0 | https://offers.ovfarmfuel.com/prebuy-2026?fuel=oil |
| Fuel - Propane Delivery | Search | Target CPA | \$70.00 | Campaign: Fuel quote request | 68330.2 | 992 | 0 | 0 | https://www.ovfarmfuel.com/fuel/propane |
| Fuel - Heating Oil Delivery | Search | Target CPA | \$70.00 | Campaign: Fuel quote request | 54102.7 | 744 | 0 | 0 | https://www.ovfarmfuel.com/fuel/heating-oil |
| Fuel - HVAC Service | Search | Maximize conversions | none | Campaign: Fuel quote request | 21740.3 | 263 | 0 | 0 | https://www.ovfarmfuel.com/hvac |
| Fuel - No Heat, call only | Call | Manual CPC |   | Campaign: Calls from ads | 9415.8 | 388 | 0 | 0 | tel |
| Brand - Fuel | Search | Manual CPC |   | Campaign: Fuel quote request | 17226.9 | 811 | 0 | 0 | https://www.ovfarmfuel.com/fuel |
| Demand Gen - Chick Days | Demand Gen | Maximize clicks |   | Account default (Purchase - Store) | 41250 | 420 | 31122.9 | 420 | https://offers.ovfarmfuel.com/chick-days |
| YouTube - Our Farms | Video | Target CPM |   | Account default (Purchase - Store) | 26000 | 0 | 0 | 0 | https://www.ovfarmfuel.com/membership |

**Sheet: Google conversions**

| Google Ads 418-227-9036 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| OVFF, 1 April to 30 June 2026. USD. |   |   |   |   |   |   |   |   |
| Conversion action | Source | Goal category | Optimization | In account default goals | Send to | Conversions | Value | Status |
| Purchase - Store | Website | Purchases | Primary | Yes | AW-10482277613/dQw7CK3h9ZgaEO2\_4oYn | 33280 | 4,165,599.05 | Active. Enhanced conversions: on, Google Tag Manager |
| Autoship enrollment | Website | Subscribe | Primary | No | AW-10482277613/m1TzCPbr\_psaEO2\_4oYn | 3284 | 201293 | Active |
| Prebuy deposit | Website | Subscribe | Primary | No | AW-10482277613/r8VbCNe0yJ8aEO2\_4oYn | 919 | 229750 | Active since 1 June 2026. Season closes 31 August |
| Add payment info | Website | Begin checkout | Primary | No | AW-10482277613/Yk0jCJ-Wg50aEO2\_4oYn | 875 | 0 | Active |
| Fuel quote request | Website | Submit lead form | Primary | No | AW-10482277613/hB2fCIyD85saEO2\_4oYn | 2810 | 0 | Active |
| Calls from ads | Call from ads | Phone call leads | Primary | No |   | 388 | 0 | Active |
| Website call click | Website | Contact | Secondary | No | AW-10482277613/tN5eCMq71JoaEO2\_4oYn | 4120 | 0 | Active |
| purchase (GA4 import) | Google Analytics | Purchases | Secondary | No |   | 30102 | 3,902,118.40 | Active. Reporting only |
| begin\_checkout (GA4 import) | Google Analytics | Begin checkout | Secondary | No |   | 54018 | 0 | Active. Reporting only |

**Sheet: Microsoft campaigns**

| Microsoft Advertising, account F119K2TT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| OVFF, 1 April to 30 June 2026. USD. |   |   |   |   |   |   |   |
| Campaign | Type | Bid strategy | Target | Goal | Cost | Conversions | Revenue |
| Shopping - All | Shopping | Maximize conversion value | tROAS 600% | Purchase | 38112.5 | 1719 | 238611 |
| NB - Feed | Search | Target CPA | \$40.00 | Purchase | 19480 | 471 | 58806.4 |
| Brand - Core | Search | Manual CPC |   | Purchase | 8204.77 | 846 | 86377.1 |
| NB - Autoship | Search | Target CPA | \$50.00 | Autoship | 9866.31 | 188 | 12027.9 |
| Fuel - Delivery | Search | Target CPA | \$65.00 | Fuel quote | 14205.6 | 221 | 0 |

**Sheet: Microsoft goals**

| OVFF, 1 April to 30 June 2026. USD. |   |   |   |   |
|---|---|---|---|---|
| Goal | Type | Rule | Included in bidding | Conversions |
| Purchase | Event (UET) | action = purchase | Yes | 3036 |
| Autoship | Event (UET) | action = autoship | Yes | 188 |
| Fuel quote | Event (UET) | action = fuel\_quote | Yes | 221 |

**Sheet: GA4 events**

| OVFF, 1 April to 30 June 2026. USD. |   |
|---|---|
| Event | Count |
| page\_view | 8120447 |
| view\_item | 2988104 |
| add\_to\_cart | 301877 |
| begin\_checkout | 146904 |
| add\_shipping\_info | 107688 |
| add\_payment\_info | 99132 |
| purchase | 81406 |
| autoship\_enroll | 7860 |
| prebuy\_deposit | 1386 |
| fuel\_quote\_start | 11904 |
| generate\_lead | 5240 |
| billpay\_complete | 88204 |
| chat\_started | 28440 |
| site\_search | 402118 |

## paybrook\_account\_config\_2026-07-08.json

[Open the file](inputs/paybrook_account_config_2026-07-08.json) · JSON data, 3 KB

```
{
  "export": {
    "generated": "2026-07-08T14:40:19Z",
    "account": "acct_ovff_004118",
    "environment": "live",
    "exported_by": "treasury-ops"
  },
  "merchant_ids": [
    {
      "mid": "…7728",
      "label": "OVFF Store Online"
    },
    {
      "mid": "…7729",
      "label": "OVFF Fuel Bill Pay"
    },
    {
      "mid": "…7730",
      "label": "OVFF Autoship"
    },
    {
      "mid": "…7731",
      "label": "OVFF Prebuy Deposits"
    },
    {
      "mid": "…7733",
      "label": "OVFF Field Day (closed)"
    }
  ],
  "fields": {
    "sdk": {
      "url": "https://js.paybrook.com/v3/fields.js",
      "channel": "evergreen",
      "versioned_urls": false,
      "integrity_hash_published": false
    },
    "frame_host": "fields.paybrook.com",
    "api_host": "api.paybrook.com",
    "three_ds": {
      "enabled": true,
      "method_host": "3ds.paybrook.com",
      "challenge": "frame"
    },
    "profiles": [
      {
        "id": "ovff",
        "mid": "…7728",
        "allowed_origins": [
          "https://www.ovfarmfuel.com"
        ],
        "save_card": true,
        "last_tokenized": "2026-07-08T14:38:55Z"
      },
      {
        "id": "ovff-sub",
        "mid": "…7730",
        "allowed_origins": [
          "https://www.ovfarmfuel.com"
        ],
        "save_card": true,
        "last_tokenized": "2026-07-08T14:31:02Z"
      },
      {
        "id": "ovff-prebuy",
        "mid": "…7731",
        "allowed_origins": [
          "https://offers.ovfarmfuel.com"
        ],
        "save_card": false,
        "last_tokenized": "2026-07-08T14:22:47Z"
      },
      {
        "id": "ovff-fieldday",
        "mid": "…7733",
        "allowed_origins": [
          "https://offers.ovfarmfuel.com"
        ],
        "save_card": false,
        "status": "disabled",
        "last_tokenized": "2025-09-13T20:10:31Z"
      }
    ]
  },
  "hosted_pages": [
    {
      "id": "ovff-billpay",
      "url": "https://secure.paybrook.com/hpp/ovff-billpay",
      "mid": "…7729",
      "status": "live",
      "return_url": "https://www.ovfarmfuel.com/billpay/thanks",
      "cancel_url": "https://www.ovfarmfuel.com/billpay",
      "theme": {
        "logo": "themes/ovff/logo.png",
        "accent": "#35523A",
        "tag_container_id": "GTM-N7QX4VB",
        "custom_css": null
      },
      "updated": "2023-10-19T15:07:44Z"
    },
    {
      "id": "ovff-deposit",
      "url": "https://secure.paybrook.com/hpp/ovff-deposit",
      "mid": "…7731",
      "status": "ready",
      "return_url": null,
      "cancel_url": null,
      "theme": {
        "logo": "themes/ovff/logo.png",
        "accent": "#35523A",
        "tag_container_id": null,
        "custom_css": null
      },
      "updated": "2025-11-04T18:22:10Z"
    }
  ],
  "webhooks": [
    {
      "event": "payment.succeeded",
      "url": "https://www.ovfarmfuel.com/api/hooks/paybrook"
    },
    {
      "event": "token.updated",
      "url": "https://www.ovfarmfuel.com/api/hooks/paybrook"
    }
  ],
  "risk": {
    "provider": "kestrel",
    "required_on": [
      "fields"
    ],
    "liability_shift": true
  }
}
```

## store\_checkout\_2026-07-07.har

[Open the file](inputs/store_checkout_2026-07-07.har) · HAR file, 385 KB

```
{
 "log": {
  "version": "1.2",
  "creator": {
   "name": "WebInspector",
   "version": "537.36"
  },
  "pages": [
   {
    "startedDateTime": "2026-07-07T14:11:03.082Z",
    "id": "page_1",
    "title": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
    "pageTimings": {
     "onContentLoad": 1093.467,
     "onLoad": 2004.134
    }
   },
   {
    "startedDateTime": "2026-07-07T14:11:13.847Z",
    "id": "page_2",
    "title": "https://www.ovfarmfuel.com/p/layer-pellets-16-50lb",
    "pageTimings": {
     "onContentLoad": 1032.009,
     "onLoad": 1696.524
    }
   },
   {
    "startedDateTime": "2026-07-07T14:11:24.331Z",
    "id": "page_3",
    "title": "https://www.ovfarmfuel.com/cart",
    "pageTimings": {
     "onContentLoad": 1117.45,
     "onLoad": 1779.144
    }
   },
   {
    "startedDateTime": "2026-07-07T14:11:34.625Z",
    "id": "page_4",
    "title": "https://www.ovfarmfuel.com/checkout/contact",
    "pageTimings": {
     "onContentLoad": 905.526,
     "onLoad": 1410.628
    }
   }
  ],
  "entries": [
   {
    "_initiator": {
     "type": "other"
    },
    "_priority": "VeryHigh",
    "_resourceType": "document",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "www.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      }
     ],
     "queryString": [
      {
       "name": "utm_source",
       "value": "google"
      },
      {
       "name": "utm_medium",
       "value": "cpc"
      },
      {
       "name": "gclid",
       "value": "EAIaIQobChMI7t_capture0707"
      }
     ],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/html; charset=utf-8"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 57172,
      "mimeType": "text/html"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 20791
    },
    "serverIPAddress": "203.0.113.212",
    "startedDateTime": "2026-07-07T14:11:03.139Z",
    "time": 83.341,
    "timings": {
     "blocked": 2.174,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 66.673,
     "receive": 16.668
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 9
    },
    "_priority": "VeryHigh",
    "_resourceType": "stylesheet",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/base.6612.css",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/css"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 83297,
      "mimeType": "text/css"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 30196
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T14:11:03.156Z",
    "time": 32.93,
    "timings": {
     "blocked": 1.811,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 26.344,
     "receive": 6.586
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 59
    },
    "_priority": "VeryHigh",
    "_resourceType": "stylesheet",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/theme.2031.css",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/css"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 20011,
      "mimeType": "text/css"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 7413
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T14:11:03.164Z",
    "time": 105.198,
    "timings": {
     "blocked": 5.323,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 84.159,
     "receive": 21.04
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 29
    },
    "_priority": "High",
    "_resourceType": "font",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/fonts/sourcesans-600.woff2",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "font/woff2"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 41200,
      "mimeType": "font/woff2"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 15042
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T14:11:03.193Z",
    "time": 59.809,
    "timings": {
     "blocked": 5.257,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 47.847,
     "receive": 11.962
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 9
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://cdn.consently.io/banner.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "cdn.consently.io"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 55261,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 20103
    },
    "serverIPAddress": "203.0.113.7",
    "startedDateTime": "2026-07-07T14:11:03.237Z",
    "time": 82.949,
    "timings": {
     "blocked": 4.424,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 66.359,
     "receive": 16.59
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 14
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://www.googletagmanager.com/gtm.js?id=GTM-N7QX4VB",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "www.googletagmanager.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [
      {
       "name": "id",
       "value": "GTM-N7QX4VB"
      }
     ],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 342110,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 123369
    },
    "serverIPAddress": "203.0.113.22",
    "startedDateTime": "2026-07-07T14:11:03.263Z",
    "time": 138.772,
    "timings": {
     "blocked": 2.406,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 111.018,
     "receive": 27.754
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 17
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://cdn.splitfoundry.com/projects/20991.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "cdn.splitfoundry.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 78220,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 28369
    },
    "serverIPAddress": "203.0.113.166",
    "startedDateTime": "2026-07-07T14:11:03.268Z",
    "time": 81.092,
    "timings": {
     "blocked": 4.287,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 64.873,
     "receive": 16.218
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 25
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/jquery-3.7.1.min.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 71469,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 25938
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T14:11:03.278Z",
    "time": 48.796,
    "timings": {
     "blocked": 1.414,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 39.036,
     "receive": 9.759
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 45
    },
    "_priority": "Low",
    "_resourceType": "script",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://static.ovfarmfuel.com/cms/site.4410.js",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "static.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "text/javascript"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 24501,
      "mimeType": "text/javascript"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 9030
    },
    "serverIPAddress": "203.0.113.249",
    "startedDateTime": "2026-07-07T14:11:03.328Z",
    "time": 81.39,
    "timings": {
     "blocked": 2.886,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 65.112,
     "receive": 16.278
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 251
    },
    "_priority": "Low",
    "_resourceType": "image",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://img.ovfarmfuel.com/catalog/87626_240.webp",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "img.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "image/webp"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 43974,
      "mimeType": "image/webp"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 16040
    },
    "serverIPAddress": "203.0.113.6",
    "startedDateTime": "2026-07-07T14:11:03.382Z",
    "time": 127.459,
    "timings": {
     "blocked": 1.336,
     "dns": -1,
     "ssl": -1,
     "connect": -1,
     "send": 0.2,
     "wait": 101.967,
     "receive": 25.492
    }
   },
   {
    "_initiator": {
     "type": "parser",
     "url": "https://www.ovfarmfuel.com/c/poultry-feed?utm_source=google&utm_medium=cpc&gclid=EAIaIQobChMI7t_capture0707",
     "lineNumber": 221
    },
    "_priority": "Low",
    "_resourceType": "image",
    "cache": {},
    "pageref": "page_1",
    "request": {
     "method": "GET",
     "url": "https://img.ovfarmfuel.com/catalog/61993_800.webp",
     "httpVersion": "h2",
     "headers": [
      {
       "name": ":authority",
       "value": "img.ovfarmfuel.com"
      },
      {
       "name": "accept",
       "value": "*/*"
      },
      {
       "name": "user-agent",
       "value": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
      },
      {
       "name": "referer",
       "value": "https://www.ovfarmfuel.com/"
      }
     ],
     "queryString": [],
     "cookies": [],
     "headersSize": -1,
     "bodySize": 0
    },
    "response": {
     "status": 200,
     "statusText": "",
     "httpVersion": "h2",
     "headers": [
      {
       "name": "content-type",
       "value": "image/webp"
      },
      {
       "name": "date",
       "value": "Tue, 07 Jul 2026 14:11:03 GMT"
      }
     ],
     "cookies": [],
     "content": {
      "size": 46188,
      "mimeType": "image/webp"
     },
     "redirectURL": "",
     "headersSize": -1,
     "bodySize": -1,
     "_transferSize": 16837
    },
    "serverIPAddress": "203.0.113.6",
    "startedDateTime": "2026-07-07T14:11:03.425Z",
    "time": 84.048,

… (the rest is in the original file)
```

## web\_platform\_routes\_and\_backlog.xlsx

[Open the file](inputs/web_platform_routes_and_backlog.xlsx) · Excel workbook, 14 KB

**Sheet: Routes**

| www.ovfarmfuel.com route inventory, 8 July 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Maintained by Web Engineering. Covers the www platform. Views are June 2026. |   |   |   |   |   |   |   |   |
| ID | Route | Template | Arrives by | Form fields we render | Third-party frames | Owner | June views | Notes |
| R001 | / | storefront | document | site search, email sign-up |   | Web Eng | 412806 |   |
| R002 | /c/{category} | storefront | document | filters |   | Web Eng | 688214 |   |
| R003 | /p/{sku} | storefront | document | qty, store picker |   | Web Eng | 1204377 |   |
| R004 | /search | storefront | document | site search |   | Web Eng | 151090 |   |
| R005 | /cart | storefront | document | qty, promo code |   | Web Eng | 92148 |   |
| R006 | /checkout/contact | checkout-app | document | email, phone, name |   | Web Eng | 49307 | App shell loads here |
| R007 | /checkout/delivery | checkout-app | client route | street address, delivery date |   | Web Eng | 36251 | Address lookup |
| R008 | /checkout/payment | checkout-app | client route | billing address, co-op member no. | fields.paybrook.com (3) | Web Eng | 33042 |   |
| R009 | /checkout/confirmation | checkout-app | client route |   |   | Web Eng | 27094 | Query: order, email |
| R010 | /autoship | cms-page | document |   |   | Digital Mktg | 19871 |   |
| R011 | /autoship/enroll | cms-page | document | product, interval; delivery address | fields.paybrook.com (3), on step 2 | Digital Mktg | 9352 | step 2 sets ?step=2 in place; success shown inline |
| R012 | /autoship/manage | account | document | skip, reschedule |   | Web Eng | 22417 |   |
| R013 | /autoship/welcome | cms-page | document |   |   | Digital Mktg | 2618 | Built 2025, reached from the welcome email only |
| R014 | /account | account | document |   |   | Web Eng | 71230 |   |
| R015 | /account/login | account | document | email, password |   | Web Eng | 90415 |   |
| R016 | /account/orders | account | document |   |   | Web Eng | 40288 |   |
| R017 | /account/addresses | account | document | street address |   | Web Eng | 7719 |   |
| R018 | /account/wallet | account | document | nickname, set as default | fields.paybrook.com (3) | Web Eng | 6904 | Saved payment methods. No order is placed here |
| R019 | /account/preferences | account | document | email opt-ins |   | Web Eng | 3120 |   |
| R020 | /account/fuel | account | document | tank, meter reading |   | Fuel Div | 28846 |   |
| R021 | /billpay | cms-page | document | fuel account no., amount |   | Fuel Div | 34120 | Submit posts to /billpay/start, 303 to Paybrook hosted page |
| R022 | /billpay/thanks | cms-page | document |   |   | Fuel Div | 29417 | Paybrook return URL |
| R023 | /fuel | cms-page | document |   |   | Fuel Div | 31877 |   |
| R024 | /fuel/propane | cms-page | document |   |   | Fuel Div | 18204 |   |
| R025 | /fuel/heating-oil | cms-page | document |   |   | Fuel Div | 12611 |   |
| R026 | /fuel/quote | cms-page | document | name, phone, address, tank size |   | Fuel Div | 4390 |   |
| R027 | /fuel/quote/thanks | cms-page | document |   |   | Fuel Div | 1755 |   |
| R028 | /fuel/budget-plan | cms-page | document | fuel account no. |   | Fuel Div | 2986 |   |
| R029 | /hvac | cms-page | document |   |   | Fuel Div | 5033 |   |
| R030 | /gift-cards | storefront | document | amount, message |   | Web Eng | 6612 | Purchase goes through cart |
| R031 | /gift-cards/balance | storefront | document | OVFF gift card no., PIN |   | Web Eng | 8127 | Closed-loop card, no network brand |
| R032 | /credit/apply | cms-page | document | name, DOB, SSN, farm income |   | Credit Dept | 1204 | Posts to Upstate AgriLend; farm account application |
| R033 | /stores | storefront | document | ZIP |   | Web Eng | 66310 |   |
| R034 | /stores/{store} | storefront | document |   |   | Web Eng | 92745 |   |
| R035 | /events | cms-page | document |   |   | Digital Mktg | 7420 |   |
| R036 | /events/register | cms-page | document | name, email, headcount |   | Digital Mktg | 1877 | Free events only |
| R037 | /guides/{slug} | cms-page | document |   |   | Digital Mktg | 118530 |   |
| R038 | /returns | cms-page | document |   |   | Web Eng | 9904 |   |
| R039 | /returns/start | account | document | order no., reason |   | Web Eng | 4108 | Refunds to original tender, no card entry |
| R040 | /shipping | cms-page | document |   |   | Web Eng | 6233 |   |
| R041 | /membership | cms-page | document |   |   | Member Svcs | 8870 |   |
| R042 | /membership/join | cms-page | document | name, address, member type |   | Member Svcs | 1342 | \$10 share is billed at register |
| R043 | /privacy | cms-page | document |   |   | Legal | 2217 |   |
| R044 | /accessibility | cms-page | document |   |   | Legal | 811 |   |
| R045 | /careers | cms-page | document |   |   | HR | 14008 | Links out to ATS |
| R046 | /contact | cms-page | document | name, email, message |   | Support | 10266 |   |

**Sheet: Templates**

| Template | Shared head (Consently, GTM, Splitfoundry) | Other scripts in template | Notes |
|---|---|---|---|
| storefront | Yes | static.ovfarmfuel.com/cms/jquery, site |   |
| cms-page | Yes | static.ovfarmfuel.com/cms/jquery, site; autoship-enroll.js, Paybrook fields.js and Kestrel ovff.js on /autoship/enroll | Server-rendered |
| account | Yes | static.ovfarmfuel.com/cms/jquery, site; Paybrook fields.js and Kestrel ovff.js on /account/wallet | Server-rendered, login required |
| checkout-app | Yes | static.ovfarmfuel.com/checkout/runtime, vendor, app; Faultline bundle; app.js adds Google Places at delivery, Paybrook fields.js and Kestrel ovff.js at payment | React app |

**Sheet: DataLayer**

| Event | Keys | Pushed when | Since |
|---|---|---|---|
| view\_item | item\_id, item\_name, price | Product page ready | R24.02 |
| add\_to\_cart | ecommerce.items | Add button | R24.02 |
| begin\_checkout | ecommerce.value, items | /checkout/contact ready | R24.02 |
| add\_shipping\_info | ecommerce.value, items, shipping\_tier | Continue pressed on /checkout/delivery, address accepted | R24.02 |
| add\_payment\_info | ecommerce.value, items | Card fields ready on /checkout/payment | R24.02 |
| purchase | ecommerce.transaction\_id, value, tax, shipping, items; user\_data.sha256\_email\_address | /checkout/confirmation ready | R24.02; user\_data added R26.09 |
| autoship\_success | autoship.subscription\_id, first\_value | Subscription created | R25.03 |
| paybrook.deposit.success | deposit.reference | Paybrook frame on offers page reports success | offers site, not our code |
| chat\_started | page\_template | Tandem callback | R25.07 |

**Sheet: Backlog**

| Open items touching tags, checkout and payment |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Item | Summary | Asked for by | Points | Earliest release | Depends on | Notes |
| WEB-3290 | Server-side tagging endpoint (first-party collection host, Google and Meta conversions sent from server) | L. Estrada | 34 | R27.02 |   | Needs hosting approval |
| WEB-3297 | Tandem Chat launcher on /checkout/payment from a self-hosted, pinned bundle | D. Spencer | 8 | R26.16 | WEB-3301 | Vendor permits self-hosting; we take on updates |
| WEB-3299 | Server-rendered tests in checkout, so Splitfoundry is not needed in the browser there | D. Spencer | 13 | R26.16 |   | Covers checkout templates only |
| WEB-3301 | Load /checkout/payment as its own document | Web Eng | 5 | R26.16 |   | Session state already held server-side |
| WEB-3302 | Load /checkout/confirmation as its own document; page rebuilds the purchase push from the order service | Web Eng | 8 | R26.16 | WEB-3301 | Same purchase keys as today. Page can be reloaded or bookmarked by the customer |
| WEB-3303 | Per-template switch for the shared head (Consently, GTM, Splitfoundry) | Web Eng | 3 | R26.16 | WEB-3301 for checkout | Today every www template gets all three. Works on any www template that is its own document |
| WEB-3304 | Autoship: card step becomes its own document and template; success goes to /autoship/welcome and autoship\_success is pushed there | Web Eng | 5 | R26.16 |   |   |
| WEB-3305 | Content-Security-Policy response header per template, with violation reports to SIEM | InfoSec | 3 | R26.16 |   | www templates only. Needs the host list |
| WEB-3306 | Drop email from the confirmation URL | Support | 2 | R26.16 |   | Confirmation email template reads it today; that part is done |
| WEB-3308 | Prebuy deposit page rebuilt on www | Fuel Div | 13 | R26.16 |   | Would take over from the offers page |
| WEB-3309 | Stop duplicate page\_view on client route changes | L. Estrada | 2 | R26.16 |   |   |
| WEB-3310 | Remove stand-alone Faultline script from checkout-app | Web Eng | 1 | R26.16 |   | Same library has been inside vendor.js since R26.04 |
| WEB-3311 | Build step writes integrity attributes for static.ovfarmfuel.com bundles | Web Eng | 2 | R26.16 |   |   |
| WEB-3315 | Wallet: show card art | Web Eng | 3 | R27.01 |   |   |
| WEB-3317 | Replace Google Places with USPS address API | Web Eng | 8 | R27.01 |   |   |

**Sheet: Releases**

| Release | Scope lock | Live | Notes |
|---|---|---|---|
| R26.15 | 2026-07-14 | 2026-07-28 | Scope closed |
| R26.16 | 2026-08-04 | 2026-08-18 | 30 points held for SEC-4417 and related items. The rest is committed to fuel budget-plan work |
| Change freeze |   | 2026-09-01 | Heating season. No www releases 1 Sept 2026 to 4 Jan 2027, security hotfixes excepted |
| R27.01 | 2027-01-05 | 2027-01-19 |   |
| R27.02 | 2027-02-09 | 2027-02-23 |   |

## web\_vendor\_register\_and\_GTM\_access.xlsx

[Open the file](inputs/web_vendor_register_and_GTM_access.xlsx) · Excel workbook, 9 KB

**Sheet: Vendors**

| Web vendor register, as of 8 July 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Vendor | Service | Hosts | Owner | Contract | Start | End | Status | Data terms signed | PCI AOC on file | Last security review | Notes |
| Google Tag Manager | Tag container | www.googletagmanager.com | L. Estrada | Google terms | 2019-03-04 |   | Active | Yes | n/a | 2025-02-11 |   |
| Google Analytics 4 | Web analytics | www.googletagmanager.com, www.google-analytics.com | L. Estrada | Google terms | 2021-09-01 |   | Active | Yes | n/a | 2025-02-11 |   |
| Google Ads | Paid search and shopping | www.googletagmanager.com, googleads.g.doubleclick.net, www.googleadservices.com | J. Carroll | Google terms | 2014-05-01 |   | Active | Yes | n/a | 2025-02-11 | Enhanced conversions terms accepted 2024 |
| Google Places | Address lookup | maps.googleapis.com | G. Gutierrez | GMP-2022 | 2022-06-01 |   | Active | Yes | n/a | 2025-03-03 | Delivery step |
| Microsoft Advertising | Paid search and shopping | bat.bing.com | J. Carroll | MSA terms | 2016-02-01 |   | Active | Yes | n/a | 2025-02-11 |   |
| Meta Pixel | Paid social | connect.facebook.net, www.facebook.com | J. Carroll | Meta terms | 2017-08-01 |   | Active | Yes | n/a | 2025-02-11 |   |
| Pinterest | Paid social | s.pinimg.com, ct.pinterest.com | J. Carroll | Pinterest terms | 2023-04-01 |   | Active | Yes | n/a | 2025-02-11 |   |
| Reachwell | Display retargeting | static.reachwell-ads.com | J. Carroll | MK-24-117 | 2024-09-15 | 2026-09-14 | Active | Yes | No |   | Security questionnaire sent Oct 2024, not returned |
| TrailLink | Affiliate network | tag.traillink-network.com, track.traillink-network.com | D. Alvarez | AF-28814 | 2022-01-10 | 2027-01-09 | Active | Yes | No | 2024-01-22 | Schedule B governs tags |
| Glassline | Session replay | edge.glassline.io, in.glassline.io | D. Spencer | DC-25-031 | 2025-04-01 | 2027-03-31 | Active | Yes | No | 2025-03-28 | Masks password inputs; other masking set per project |
| Splitfoundry | A/B testing | cdn.splitfoundry.com | D. Spencer | DC-23-088 | 2023-07-01 | 2027-06-30 | Active | Yes | No | 2023-06-20 | Loads in head before paint |
| Tandem Chat | Live chat | widget.tandemchat.com | D. Spencer | CS-24-009 | 2024-02-01 | 2027-01-31 | Active | Yes | No | 2024-01-30 |   |
| Listwell | Email capture pop-up | forms.listwell.io | L. Estrada | MK-25-014 | 2025-01-20 | 2027-01-19 | Active | Yes | No | 2025-01-15 |   |
| HeatTile | Heatmaps | cdn.heattile.io | L. Estrada | MK-22-066 | 2022-12-01 | 2024-11-30 | Terminated | Lapsed | No | 2022-11-18 | Vendor wound up Q1 2025, account closed |
| RingRoute | Call tracking, number swap | cdn.ringroute.com | J. Carroll | MK-23-052 | 2023-05-01 | 2027-04-30 | Active | Yes | No | 2023-04-27 |   |
| ClickWarden | Invalid ad click detection | js.clickwarden.com | J. Carroll | Card purchase | 2025-11-03 |   | Active | No | No |   | Monthly, on J. Carroll's purchasing card |
| TrueCrop Reviews | Product reviews | cdn.truecropreviews.com | D. Spencer | DC-22-041 | 2022-03-01 | 2027-02-28 | Active | Yes | No | 2024-02-15 | Product pages |
| Consently | Consent banner | cdn.consently.io | B. Fontenot | LG-24-006 | 2024-05-01 | 2027-04-30 | Active | Yes | n/a | 2024-04-22 |   |
| Farm Network Audio | CTV and audio image pixel | px.farmnetaudio.com | J. Carroll | IO-26-0410 | 2026-04-01 | 2026-09-30 | Active | Yes | No | 2026-03-26 | Image only |
| Faultline | Browser error monitoring | browser.faultline-cdn.com | G. Gutierrez | WE-23-019 | 2023-02-01 | 2027-01-31 | Active | Yes | No | 2025-03-03 |   |
| Paybrook | Payment processor, card fields and hosted pages | js.paybrook.com, fields.paybrook.com, api.paybrook.com, 3ds.paybrook.com, secure.paybrook.com | A. Jenkins | TR-22-003 | 2022-07-01 | 2027-06-30 | Active | Yes | Yes, Mar 2026 | 2026-03-12 | AOC covers scripts Paybrook serves. Merchant-configured content on hosted pages is merchant's, matrix row 14 |
| Kestrel Risk | Card fraud screening | cdn.kestrelrisk.com, h.kestrel-dn.com, collect.kestrelrisk.com | A. Jenkins | TR-24-011 | 2024-03-01 | 2027-02-28 | Active | Yes | Yes, Jan 2026 | 2026-01-29 | Script regenerated daily by vendor, no hash published. Vendor sends a signed change log on request |
| PageForge | Landing page builder, offers.ovfarmfuel.com | offers.ovfarmfuel.com | L. Estrada | MK-25-040 | 2025-08-01 | 2026-07-31 | Active, renewing | Yes | No | 2025-07-24 | Growth plan: page-level script box, redirects and custom domain. Response headers are set by PageForge and cannot be changed on this plan |
| Northgate Media | Paid search agency | n/a | J. Carroll | MK-23-010 | 2023-01-01 | 2025-12-31 | Ended | n/a | n/a |   | Work brought in-house January 2026 |
| Upstate AgriLend | Farm account lender | n/a | Credit Dept | CR-20-002 | 2020-02-01 | 2028-01-31 | Active | Yes | n/a | 2025-06-10 | Receives /credit/apply |

**Sheet: GTM users**

| GTM-N7QX4VB, container permissions, 8 July 2026 |   |   |   |   |
|---|---|---|---|---|
| User | Organization | Permission | 2-Step Verification | Last published |
| Layla Estrada | OVFF Search and Digital Marketing | Publish | On | 2026-05-20 |
| Search Marketing Strategist | OVFF Search and Digital Marketing | Publish | On | 2026-06-30 |
| Jose Carroll | OVFF Paid Media | Publish | On | 2026-07-01 |
| Daniel Alvarez | OVFF Partnerships | Publish | Off | 2024-03-14 |
| Diana Spencer | OVFF Digital Commerce | Approve | On |   |
| Graciela Gutierrez | OVFF Web Engineering | Publish | On | 2025-02-19 |
| Northgate Media, user 1 | Northgate Media | Publish | On | 2025-12-11 |
| Northgate Media, user 2 | Northgate Media | Publish | Off | 2025-08-06 |
| Northgate Media, user 3 | Northgate Media | Edit | Off |   |
| Splitfoundry support | Splitfoundry | Publish | Unknown | 2023-07-12 |
| Listwell onboarding | Listwell | Edit | Unknown |   |
| PageWatch service account | OVFF InfoSec | Read | n/a |   |
| Matthew Gray | OVFF InfoSec | Read | On |   |
