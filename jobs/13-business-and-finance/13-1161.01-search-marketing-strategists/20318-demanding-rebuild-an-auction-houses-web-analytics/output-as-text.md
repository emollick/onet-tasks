# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GTM-W4CPLR9\_rebuild\_import.json

[Open the file](output/GTM-W4CPLR9_rebuild_import.json) · JSON data, 337 KB

```
{
    "exportFormatVersion": 2,
    "exportTime": "2026-12-12 12:00:00",
    "containerVersion": {
        "path": "accounts/6004471829/containers/118264507/versions/0",
        "accountId": "6004471829",
        "containerId": "118264507",
        "containerVersionId": "0",
        "name": "v88 - one rebuild: consent, single count, no client identity",
        "description": "v83 - valuation form events renamed to match CRM names (KE, 28 Sep)\nv84 - lot attributes for BI now come straight from the catalogue API object, no mapping (KE, 12 Oct)\nv85 - SaleBridge bids\nv86 - Pinterest\nv87 - bid type on absentee\nv88 - rebuild. Consent gates on every tag, one page_view per screen, sale money from the invoice feed only, lot fields by allow-list, valuation_request restored, staff and clerks out",
        "container": {
            "path": "accounts/6004471829/containers/118264507",
            "accountId": "6004471829",
            "containerId": "118264507",
            "name": "carrowpell.com (all sites)",
            "publicId": "GTM-W4CPLR9",
            "usageContext": [
                "WEB"
            ],
            "fingerprint": "1765222927118",
            "tagManagerUrl": "https://tagmanager.google.com/#/container/accounts/6004471829/containers/118264507/workspaces?apiLink=container",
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
                "GTM-W4CPLR9"
            ]
        },
        "tag": [
            {
                "accountId": "6004471829",
                "containerId": "118264507",
                "tagId": "70",
                "name": "Consent - defaults",
                "type": "html",
                "priority": {
                    "type": "INTEGER",
                    "value": "100"
                },
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "html",
                        "value": "<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  // Everything is off until ConsentDock reports. It reports on every page outside the EEA, UK and Switzerland.\n  gtag('consent', 'default', {\n    'ad_storage': 'denied',\n    'ad_user_data': 'denied',\n    'ad_personalization': 'denied',\n    'analytics_storage': 'denied'\n  });\n</script>"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "supportDocumentWrite",
                        "value": "false"
                    }
                ],
                "fingerprint": "1797120000000",
                "firingTriggerId": [
                    "2147479572"
                ],
                "parentFolderId": "14",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_NEEDED"
                }
            },
            {
                "accountId": "6004471829",
                "containerId": "118264507",
                "tagId": "71",
                "name": "GA4 - Google tag",
                "type": "googtag",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "tagId",
                        "value": "{{Const - GA4 ID}}"
                    },
                    {
                        "type": "LIST",
                        "key": "configSettingsTable",
                        "list": [
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "user_id"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{DLV - user.account_no}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "send_page_view"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "true"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "user_properties"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{JS - user properties}}"
                                    }
                                ]
                            }
                        ]
                    },
                    {
                        "type": "LIST",
                        "key": "eventSettingsTable",
                        "list": [
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "page_type"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{DLV - page.type}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "department"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{DLV - page.department}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "site_area"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{RegEx - site area}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "logged_in"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{DLV - user.logged_in}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "route_path"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{JS - route path}}"
                                    }
                                ]
                            }
                        ]
                    }
                ],
                "fingerprint": "1797120000000",
                "firingTriggerId": [
                    "111"
                ],
                "parentFolderId": "11",
                "tagFiringOption": "ONCE_PER_LOAD",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NEEDED",
                    "consentType": {
                        "type": "LIST",
                        "list": [
                            {
                                "type": "TEMPLATE",
                                "value": "analytics_storage"
                            }
                        ]
                    }
                },
                "blockingTriggerId": [
                    "114",
                    "116",
                    "117"
                ]
            },
            {
                "accountId": "6004471829",
                "containerId": "118264507",
                "tagId": "72",
                "name": "GA4 - page_view (bidding site, after first screen)",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "sendEcommerceData",
                        "value": "false"
                    },
                    {
                        "type": "LIST",
                        "key": "eventSettingsTable",
                        "list": [
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",

… (the rest is in the original file)
```

## Web\_tracking\_memo\_NHughes.docx

[Open the file](output/Web_tracking_memo_NHughes.docx) · Word document, 39 KB

**Memo**

To: Noah Hughes From: Search marketing Date: 13 December 2026

Subject: Web tracking: what was wrong, and one rebuild on Thursday 7 January 2027

The November gap is explained to the cent. The rebuild goes live on **Thursday 7 January 2027, 07:00 to 09:00**, four days before the January campaigns. From then on GA4 counts each new invoice once, at hammer plus premium. I need your approval by Wednesday 16 December.

**One thing cannot wait.** Since 12 October every lot page has carried the reserve price and consignor reference in its code, where any bidder can read them. We also sent them to Google and Meta. Sale 2643 closes on Monday and sale 2644 starts on Tuesday. Kai needs about an hour to take them out. Sunday 13 December is the last day Gary's rules allow before the 19th, unless he waives them.

#### What was wrong

| **November sales**                                                                 | **Purchases** | **US dollars**   |
|------------------------------------------------------------------------------------|---------------|------------------|
| **Client Accounts: invoices issued**                                               | **368**       | **4,849,809.30** |
| Never sent: 37 unpaid and 9 cancelled                                              | -46           | -1,046,228.40    |
| Sent after payment, more than 72 hours after the invoice date, so GA4 dropped them | -172          | -3,048,248.70    |
| Buyer's premium left out of 38 invoices                                            | 0             | -83,647.20       |
| Sales tax and shipping added to card payments                                      | 0             | 27,659.70        |
| Counted more than once: 54 from both website and feed, 24 page reloads             | 78            | 241,867.17       |
| Not November sales: 12 from October, 3 test invoices                               | 15            | 25,394.55        |
| **GA4 November export**                                                            | **243**       | **966,606.42**   |

Only 150 of the 368 invoices reached GA4, and 3 of those were counted once at the right amount. The rest of the setup had problems too:

- **Privacy.** Visitors in London and Paris were tracked before they made a choice, and the Paris visitor after refusing. Global Privacy Control was ignored. Clients' email addresses went to GA4, Google Ads, Meta, Pinterest and LensTrail through the registration link. GA4 also had hashed emails and the names of people asking for valuations.

- **Google Ads.** Card-paid sales and registrations were counted twice. Valuation requests have not registered since 27 September, because the event was renamed to 44 characters and GA4 allows 40. The two Consign campaigns have been bidding without them.

- **Visits.** Kai's ten journeys recorded 76 page views and should give 40. Joining the live room started a new visitor, so none of the 67 SaleBridge wins can be tied to a visit to our sites. Phone bids, \$733,546.80, were credited to the four saleroom tablets.

#### What I decided, and why

| **Choice**                          | **Decision and reason**                                                                                                                                                                                                              |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sales**                           | The invoice feed reports every sale when the invoice is issued, then payments and cancellations separately. The website stops reporting sales, because it only sees card payers.                                                     |
| **Consent**                         | No tag runs until a visitor's choice allows it. I ruled out Google's "cookieless" mode, which still sends data after a refusal.                                                                                                      |
| **Invoices of clients who refused** | Held back and listed. So are invoices of EEA, UK and Swiss clients with no acceptance on record. GA4 plus that list equals Client Accounts.                                                                                          |
| **Who gets the credit**             | The device the client bid on or registered on, never a saleroom tablet. Clients we registered at the desk or by phone show as having no online source.                                                                               |
| **Live room**                       | Join live buttons link straight to the room, so the visit carries over. /go/live stays for print and email. SaleBridge adds one script of ours, which also brings the banner.                                                        |
| **Staff**                           | Recognised by sign-in. The office address cannot be used: clients on the saleroom Wi-Fi share it. Staff who are not signed in still count.                                                                                           |
| **Google Ads**                      | Conversions come from GA4 only, one per sale, registration and valuation request.                                                                                                                                                    |
| **Field requests**                  | 17 of 22 are met. Not recorded: consignor, reserve, provenance, full lot title and banner refusals. Each has a reason and another way to the answer. GA4's ten custom lot fields are now full, so the next one must replace another. |

#### Release date

7 January is the only SaleBridge slot before 11 January that breaks nobody's rule. 22 December falls in Kai's freeze and 5 January is the day sale 2701 closes. SaleBridge must have written notice by **Monday 21 December**; the text is in the workbook. If a consent or identity check fails, we pause the tags concerned. We do not go back to the old setup.

**January budget.** Registrations and valuation requests can be proved on 7 and 8 January, so the campaigns can start on the 11th. Sale value is first proved on 20 January, when the invoices of sale 2702 are checked against Client Accounts. Please hold any increase based on sale value until then.

#### What I need you to approve

1.  The release on 7 January, and the notice to SaleBridge.

2.  Four changes ahead of it, as exceptions to your one-date rule: reserves and consignor references off the pages (13 December); email addresses out of the registration link (19 December); GA4 retention up from 2 to 14 months; and a working valuation conversion in Google Ads.

3.  A sale counted at hammer plus premium on the invoice date, whether or not it is paid yet.

4.  Deletion requests to Google, Meta, Pinterest and LensTrail under Alexis's rule 6. They are permanent, and they erase the GA4 visitor history of clients who have signed in.

5.  Alexis's agreement to the wait. Until 7 January the present setup goes on breaking her rules 1, 2 and 4.

#### What we can't get back

- **November, and everything up to 7 January.** GA4 accepts nothing older than 72 hours and cannot remove duplicates. Use Client Accounts' figures for those months. Sale 2701 falls before the change as well.

- **Valuation requests from 28 September to 7 January.** They cannot be put back into GA4 or Google Ads. Views of the thank-you page give the number.

- **Visitor-level detail in GA4 older than two months.** GA4 has already deleted it. Our BigQuery copy keeps what was exported. This is why retention should change now.

- **What has already been sent.** We can ask for deletion but not confirm it. The reserves have been public for two months.

## Web\_tracking\_workbook.xlsx

[Open the file](output/Web_tracking_workbook.xlsx) · Excel workbook, 160 KB

**Sheet: Start here**

| Web tracking rebuild: workbook |   |   |
|---|---|---|
| Prepared for Noah Hughes. Release: Thursday 7 January 2027, 07:00-09:00 New York. Data as supplied on 8 and 9 December 2026. |   |   |
| Sheet | What it holds | Who needs it |
| 1 Gap summary | Why 368 invoices and \$4,849,809.30 became 243 purchases and \$966,606.42, and the 15 purchases that are not November sales | Noah Hughes, Adaeze Kennedy |
| 2 Gap by invoice | All 368 invoices with the reason for each and the sums to the cent | Adaeze Kennedy, Minh Campbell |
| 3 Changes | Every change outside the container, with the exact setting or code, owner, date and check | Everyone named on it |
| 4 Release plan | Why 7 January, day-by-day plan, go/no-go rules, and the notice to SaleBridge | Kai Edwards, Gary Taylor, Madison Wells |
| 5 Invoice feed | Field list, visitor ID rules, consent rules and example messages | Kai Edwards |
| 6 Events &amp; fields | Every event and field after the release | Kai Edwards, Minh Campbell |
| 7 Lot fields | The 18 lot fields, and where each sits in GA4 | Kai Edwards |
| 8 GA4 definitions | The final custom definitions: 26 + 3 event, 6 + 4 item, 1 user. 30 archived | Minh Campbell |
| 9 Field requests | An answer to each of the 22 requests | Everyone who asked |
| 10 Test sheet | Expected counts for journeys A to J, plus 14 extra checks | Kai Edwards |
| 11 Test steps | The same, step by step, with a column for results | Kai Edwards |
| 12 Container changes | What changed inside the import file | Kai Edwards |
| Assumptions |   |   |
| •  Minh administers GA4 and BigQuery, Madison administers Google Ads and the Meta and Pinterest accounts, and Kai administers everything else. The files do not say this outright. Reassign a row if it is wrong. |   |   |
| •  A sale is worth hammer plus buyer's premium, on the day the invoice is issued. That is the figure Client Accounts and the meeting notes use. |   |   |
| •  SaleBridge counts New York business days. Christmas and New Year fall inside their own closed days. |   |   |
| •  The test sheet was produced by running the import file in a simulator against Kai's recorded page data, with the changes on sheet 3 applied. The same simulator, given version 87, reproduced all his captured requests step by step (automatic engagement hits left out). It has not been run in … |   |   |

**Sheet: 1 Gap summary**

| November: from 368 invoices to 243 GA4 purchases |   |   |   |
|---|---|---|---|
| Dollar figures are hammer plus premium unless stated. Every count and amount is a formula on sheet 2 or on the list below. Brackets mean less in GA4 than in Client Accounts. |   |   |   |
| Step | Purchases | US dollars | What happened |
| Client Accounts: invoices issued for November sales | 368 | 4,849,809.30 | 368 invoices from six sales, 5 to 23 November. |
| Never sent: cancelled | -9 | -79600.5 | The feed waits for payment. |
| Never sent: unpaid on 8 December | -37 | -966628 | The feed waits for payment. These sales happened and are missing. |
| Sent too late: paid by wire, ACH or check | -161 | -3,012,275.70 | The feed dates the sale at the invoice and sends it after payment. GA4 drops anything more than 72 hours old, yet answers 204. The oldest one that got in was 64.5 hours old; the youngest one dropped was 76.75. |
| Sent too late: card, paid in December | -7 | -18068.4 | Same cause. The card page record is in December's export. |
| Sent too late: card, and no paid page record | -4 | -17904.6 | Same cause, and the client's paid page was never recorded. Cause not in the files. |
| Premium left out | 0 | -83647.2 | Invoices GA4 has from the feed alone. The feed sends hammer, without the 26% premium. |
| Tax and shipping added | 0 | 27659.7 | Invoices recorded by the paid page. It sends the invoice total. |
| Same sale counted twice | 54 | 149180 | In GA4 from both the paid page and the feed. One calls it 2631-0102, the other CP-2631-0102, so GA4 cannot match them. |
| Paid page reloaded | 24 | 92687.2 | The purchase fires each time the page loads. |
| October sale paid in November | 12 | 22297.9 | Sale 2629. Card payments recorded on the day of payment, 3 of them twice. |
| Test invoices | 3 | 3096.62 | 9999-0001 to 9999-0003. |
| GA4 purchases explained | 243 | 966606 |   |
| GA4 November export | 243 | 966606 | Counted from the export file. GA4's own reports may show fewer, because they drop a repeat of the same number by the same visitor. |
| Unexplained | 0 | 0 |   |
| The same November under the new setup: 368 purchases worth \$4,849,809.30 on the invoice dates, then 9 refunds worth \$79,600.50 as the cancellations came in. Invoices held back by the privacy rules would be listed beside it; the files do not show client countries, so that number cannot be given for … |   |   |   |
| Three views of the same 368 invoices |   |   |   |
| In GA4 at least once | 150 | 755332 | 150 of 368 invoices. |
| In GA4 once and for the right amount | 3 | 8807.4 | Card payments with no tax and no shipping, recorded once, from the paid page only. |
| Sent by the feed and dropped by GA4 for age | 230 | 3,210,246.90 | Out of 322 sent. Some of these still appear from the paid page. |
| The 15 purchases in the export that are not November sales |   |   |   |
| Purchase as GA4 has it | US dollars | Type | Recorded (New York) |
| 2629-0115 | 2268 | October sale 2629 | 2026-11-02 09:24 |
| 2629-0133 | 796.62 | October sale 2629 | 2026-11-02 16:08 |
| 2629-0114 | 1393.01 | October sale 2629 | 2026-11-03 13:20 |
| 2629-0114 | 1393.01 | October sale 2629 | 2026-11-03 13:41 |
| 9999-0001 | 1423.31 | Test invoice | 2026-11-03 15:12 |
| 9999-0002 | 1423.31 | Test invoice | 2026-11-03 15:31 |
| 2629-0182 | 775.5 | October sale 2629 | 2026-11-03 16:13 |
| 2629-0182 | 775.5 | October sale 2629 | 2026-11-03 16:51 |
| 2629-0183 | 728.73 | October sale 2629 | 2026-11-03 16:53 |
| 2629-0183 | 728.73 | October sale 2629 | 2026-11-03 17:07 |
| 2629-0104 | 1284.01 | October sale 2629 | 2026-11-08 11:18 |
| 2629-0187 | 9027.5 | October sale 2629 | 2026-11-08 14:03 |
| 2629-0101 | 2477.1 | October sale 2629 | 2026-11-11 11:17 |
| 2629-0203 | 650.22 | October sale 2629 | 2026-11-11 15:31 |
| 9999-0003 | 250 | Test invoice | 2026-11-16 11:05 |

**Sheet: 2 Gap by invoice**

| November gap, invoice by invoice |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gap = GA4 value less hammer plus premium, and equals the five columns after it. Hours after issue over 72 means GA4 dropped the feed's message. Filter on Reason. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Feed value in GA4" is 0 when the feed did not send the invoice or GA4 dropped it. "Paid page value" is the invoice total the website sent each time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Sale | Bid channel | Status | Method | Issued | Paid | Hammer | Premium | Hammer + premium | Sales tax | Shipping | Feed sent | Hours after issue | Feed value in GA4 | Paid page records |
| CP-2631-0102 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-07 18:39 | 1675 | 435.5 | 2110.5 | 187.31 | 240 | 2026-11-08 02:30 | 40.5 | 1675 | 1 |
| CP-2631-0103 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-12 13:38 | 5325 | 1384.5 | 6709.5 | 426.05 | 0 | 2026-11-13 02:30 | 160.5 | 0 | 0 |
| CP-2631-0106 | 2631 | Phone - clerk | Paid | Check | 2026-11-06 10:00 | 2026-11-21 13:00 | 7500 | 1950 | 9450 | 600.08 | 65 | 2026-11-22 02:30 | 376.5 | 0 | 0 |
| CP-2631-0108 | 2631 | Room | Paid | Card | 2026-11-06 10:00 | 2026-11-08 19:32 | 6000 | 1560 | 7560 | 670.95 | 0 | 2026-11-09 02:30 | 64.5 | 6000 | 2 |
| CP-2631-0115 | 2631 | Absentee - web | Paid | ACH | 2026-11-06 10:00 | 2026-11-18 12:23 | 850 | 221 | 1071 | 95.05 | 240 | 2026-11-19 02:30 | 304.5 | 0 | 0 |
| CP-2631-0118 | 2631 | Absentee - web | Paid | ACH | 2026-11-06 10:00 | 2026-11-10 19:20 | 11000 | 2860 | 13860 | 0 | 85 | 2026-11-11 02:30 | 112.5 | 0 | 0 |
| CP-2631-0119 | 2631 | Phone - clerk | Paid | Card | 2026-11-06 10:00 | 2026-11-06 10:15 | 500 | 130 | 630 | 0 | 85 | 2026-11-07 02:30 | 16.5 | 500 | 1 |
| CP-2631-0120 | 2631 | Absentee - web | Paid | Check | 2026-11-06 10:00 | 2026-11-18 15:18 | 1300 | 338 | 1638 | 0 | 120 | 2026-11-19 02:30 | 304.5 | 0 | 0 |
| CP-2631-0121 | 2631 | Room | Paid | Card | 2026-11-06 10:00 | 2026-11-06 10:43 | 4250 | 1105 | 5355 | 354.77 | 180 | 2026-11-07 02:30 | 16.5 | 4250 | 1 |
| CP-2631-0122 | 2631 | Absentee - web | Cancelled |   | 2026-11-06 10:00 |   | 9425 | 2450.5 | 11875.5 | 0 | 0 |   |   | 0 | 0 |
| CP-2631-0127 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-06 11:01 | 3700 | 962 | 4662 | 0 | 0 | 2026-11-07 02:30 | 16.5 | 3700 | 1 |
| CP-2631-0129 | 2631 | Phone - clerk | Paid | Card | 2026-11-06 10:00 | 2026-11-07 13:28 | 1100 | 286 | 1386 | 123.01 | 385 | 2026-11-08 02:30 | 40.5 | 1100 | 1 |
| CP-2631-0130 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-06 11:08 | 1300 | 338 | 1638 | 0 | 65 | 2026-11-07 02:30 | 16.5 | 1300 | 1 |
| CP-2631-0132 | 2631 | Absentee - web | Open |   | 2026-11-06 10:00 |   | 4575 | 1189.5 | 5764.5 | 366.05 | 0 |   |   | 0 | 0 |
| CP-2631-0133 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-12 12:59 | 2500 | 650 | 3150 | 0 | 180 | 2026-11-13 02:30 | 160.5 | 0 | 2 |
| CP-2631-0135 | 2631 | Room | Paid | Wire | 2026-11-06 10:00 | 2026-11-18 12:09 | 1100 | 286 | 1386 | 91.82 | 0 | 2026-11-19 02:30 | 304.5 | 0 | 0 |
| CP-2631-0137 | 2631 | Room | Open |   | 2026-11-06 10:00 |   | 7600 | 1976 | 9576 | 849.87 | 385 |   |   | 0 | 0 |
| CP-2631-0140 | 2631 | Phone - clerk | Paid | Wire | 2026-11-06 10:00 | 2026-11-28 16:35 | 7500 | 1950 | 9450 | 838.69 | 145 | 2026-11-29 02:30 | 544.5 | 0 | 0 |
| CP-2631-0143 | 2631 | Phone - clerk | Paid | Check | 2026-11-06 10:00 | 2026-11-07 19:19 | 580 | 150.8 | 730.8 | 64.86 | 120 | 2026-11-08 02:30 | 40.5 | 580 | 0 |
| CP-2631-0145 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-18 14:01 | 2775 | 721.5 | 3496.5 | 310.31 | 145 | 2026-11-19 02:30 | 304.5 | 0 | 1 |
| CP-2631-0146 | 2631 | Room | Paid | Card | 2026-11-06 10:00 | 2026-11-10 14:29 | 1760 | 457.6 | 2217.6 | 0 | 0 | 2026-11-11 02:30 | 112.5 | 0 | 2 |
| CP-2631-0147 | 2631 | Online - SaleBridge | Paid | Wire | 2026-11-06 10:00 | 2026-11-07 14:47 | 420 | 109.2 | 529.2 | 33.6 | 85 | 2026-11-08 02:30 | 40.5 | 420 | 0 |
| CP-2631-0164 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-07 13:19 | 760 | 197.6 | 957.6 | 63.44 | 180 | 2026-11-08 02:30 | 40.5 | 760 | 2 |
| CP-2631-0165 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-12-03 11:36 | 1200 | 312 | 1512 | 0 | 385 | 2026-12-04 02:30 | 664.5 | 0 | 0 |
| CP-2631-0168 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-09 11:01 | 6500 | 1690 | 8190 | 0 | 65 | 2026-11-10 02:30 | 88.5 | 0 | 1 |
| CP-2631-0173 | 2631 | Phone - clerk | Paid | Check | 2026-11-06 10:00 | 2026-11-09 15:11 | 1600 | 416 | 2016 | 178.92 | 0 | 2026-11-10 02:30 | 88.5 | 0 | 0 |
| CP-2631-0174 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-06 10:19 | 1950 | 507 | 2457 | 0 | 240 | 2026-11-07 02:30 | 16.5 | 1950 | 1 |
| CP-2631-0178 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-13 21:59 | 5500 | 1430 | 6930 | 615.04 | 0 | 2026-11-14 02:30 | 184.5 | 0 | 0 |
| CP-2631-0179 | 2631 | Phone - clerk | Paid | Card | 2026-11-06 10:00 | 2026-11-07 16:50 | 6000 | 1560 | 7560 | 670.95 | 85 | 2026-11-08 02:30 | 40.5 | 6000 | 1 |
| CP-2631-0181 | 2631 | Room | Paid | Card | 2026-11-06 10:00 | 2026-11-12 16:13 | 1140 | 296.4 | 1436.4 | 0 | 0 | 2026-11-13 02:30 | 160.5 | 0 | 1 |
| CP-2631-0182 | 2631 | Room | Paid | Card | 2026-11-06 10:00 | 2026-11-12 19:20 | 970 | 252.2 | 1222.2 | 0 | 240 | 2026-11-13 02:30 | 160.5 | 0 | 1 |
| CP-2631-0187 | 2631 | Room | Paid | ACH | 2026-11-06 10:00 | 2026-11-10 15:28 | 225 | 58.5 | 283.5 | 25.16 | 0 | 2026-11-11 02:30 | 112.5 | 0 | 0 |
| CP-2631-0190 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-21 15:59 | 180 | 46.8 | 226.8 | 0 | 0 | 2026-11-22 02:30 | 376.5 | 0 | 2 |
| CP-2631-0192 | 2631 | Phone - clerk | Paid | Card | 2026-11-06 10:00 | 2026-11-18 14:55 | 275 | 71.5 | 346.5 | 30.75 | 0 | 2026-11-19 02:30 | 304.5 | 0 | 1 |
| CP-2631-0193 | 2631 | Online - SaleBridge | Paid | Wire | 2026-11-06 10:00 | 2026-11-09 20:39 | 2750 | 715 | 3465 | 307.52 | 180 | 2026-11-10 02:30 | 88.5 | 0 | 0 |
| CP-2631-0195 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-12-03 19:21 | 2500 | 650 | 3150 | 279.56 | 385 | 2026-12-04 02:30 | 664.5 | 0 | 0 |
| CP-2631-0196 | 2631 | Phone - clerk | Paid | Wire | 2026-11-06 10:00 | 2026-11-12 20:08 | 10500 | 2730 | 13230 | 876.49 | 180 | 2026-11-13 02:30 | 160.5 | 0 | 0 |
| CP-2631-0198 | 2631 | Online - SaleBridge | Paid | Check | 2026-11-06 10:00 | 2026-11-18 14:44 | 1400 | 364 | 1764 | 156.55 | 0 | 2026-11-19 02:30 | 304.5 | 0 | 0 |
| CP-2631-0200 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-12 18:53 | 3250 | 845 | 4095 | 0 | 120 | 2026-11-13 02:30 | 160.5 | 0 | 1 |
| CP-2631-0201 | 2631 | Phone - clerk | Open |   | 2026-11-06 10:00 |   | 4000 | 1040 | 5040 | 0 | 0 |   |   | 0 | 0 |
| CP-2631-0203 | 2631 | Phone - clerk | Paid | Card | 2026-11-06 10:00 | 2026-11-07 14:24 | 5000 | 1300 | 6300 | 0 | 0 | 2026-11-08 02:30 | 40.5 | 5000 | 0 |
| CP-2631-0207 | 2631 | Room | Open |   | 2026-11-06 10:00 |   | 275 | 71.5 | 346.5 | 30.75 | 145 |   |   | 0 | 0 |
| CP-2631-0210 | 2631 | Absentee - web | Paid | Card | 2026-11-06 10:00 | 2026-11-12 11:26 | 5350 | 1391 | 6741 | 0 | 385 | 2026-11-13 02:30 | 160.5 | 0 | 1 |
| CP-2631-0215 | 2631 | Online - SaleBridge | Paid | Check | 2026-11-06 10:00 | 2026-11-21 10:42 | 4700 | 1222 | 5922 | 392.33 | 145 | 2026-11-22 02:30 | 376.5 | 0 | 0 |
| CP-2631-0216 | 2631 | Room | Paid | Card | 2026-11-06 10:00 | 2026-11-10 18:57 | 4420 | 1149.2 | 5569.2 | 0 | 145 | 2026-11-11 02:30 | 112.5 | 0 | 1 |
| CP-2631-0217 | 2631 | Phone - clerk | Paid | Card | 2026-11-06 10:00 | 2026-11-10 16:24 | 1475 | 383.5 | 1858.5 | 164.94 | 0 | 2026-11-11 02:30 | 112.5 | 0 | 1 |
| CP-2631-0220 | 2631 | Absentee - web | Paid | Check | 2026-11-06 10:00 | 2026-11-21 18:00 | 2250 | 585 | 2835 | 187.82 | 0 | 2026-11-22 02:30 | 376.5 | 0 | 0 |
| CP-2631-0221 | 2631 | Online - SaleBridge | Paid | Card | 2026-11-06 10:00 | 2026-11-08 17:51 | 600 | 156 | 756 | 67.09 | 85 | 2026-11-09 02:30 | 64.5 | 600 | 1 |
| CP-2632-0103 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-13 13:13 | 1200 | 312 | 1512 | 134.19 | 85 | 2026-11-14 02:30 | 76.75 | 0 | 1 |
| CP-2632-0104 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-12 21:38 | 170 | 44.2 | 214.2 | 14.19 | 45 | 2026-11-13 02:30 | 52.75 | 170 | 1 |
| CP-2632-0107 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-14 09:35 | 2500 | 650 | 3150 | 279.56 | 0 | 2026-11-15 02:30 | 100.75 | 0 | 1 |
| CP-2632-0108 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-15 19:42 | 6600 | 1716 | 8316 | 738.04 | 0 | 2026-11-16 02:30 | 124.75 | 0 | 2 |
| CP-2632-0112 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-11 10:11 | 1400 | 364 | 1764 | 116.87 | 45 | 2026-11-12 02:30 | 28.75 | 1400 | 1 |
| CP-2632-0114 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-14 15:59 | 1250 | 325 | 1575 | 139.78 | 65 | 2026-11-15 02:30 | 100.75 | 0 | 1 |
| CP-2632-0115 | 2632 | Online - timed | Paid | ACH | 2026-11-10 21:45 | 2026-11-15 14:32 | 2230 | 579.8 | 2809.8 | 249.37 | 85 | 2026-11-16 02:30 | 124.75 | 0 | 0 |
| CP-2632-0117 | 2632 | Online - timed | Paid | Card | 2026-11-10 21:45 | 2026-11-12 16:39 | 650 | 169 | 819 | 0 | 160 | 2026-11-13 02:30 | 52.75 | 650 | 1 |

… (313 more rows and more columns in the original file)

**Sheet: 3 Changes**

| Every change outside the container |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| W = our sites and tools, G = GA4, A = advertising accounts, F = invoice feed, S = SaleBridge, L = deletion requests. Everything dated 7 January goes live in the same window as the container. |   |   |   |   |   |   |
| No. | Where | Change | Exactly what to do | Owner | When | Done when |
| Do first: four changes that should not wait for 7 January |   |   |   |   |   |   |
| W1 | Our sites | Take reserve\_usd and consignor\_ref out of every page and every response a browser receives. | In the catalogue API response used by www and bid, remove these two keys before ecommerce.items is written, on list pages, lot pages and the bidding site. Also remove them from any JSON the bidding site fetches. Nothing else in the lot object changes in this step. No tag uses either field. | Kai Edwards | Sunday 13 December if at all possible. Gary's rule then blocks 14 to 18 December unless he waives it in writing. Next open day: Saturday 19 December. | View source of /lot/2644-037 and run dataLayer in the console on www and bid: no reserve\_usd, no consignor\_ref. Same in the Network tab. |
| W6 | Registration email and /register/confirm | Take the email address out of the link. | Link in the email: https://bid.carrowpell.com/register/confirm?token=&lt;8 characters&gt;. The page looks the client up by token. At the very top of &lt;head&gt;, above the Tag Manager snippet:<br>&lt;script&gt;window.cpConfirm = location.search; history.replaceState(null, "", … | Kai Edwards | Saturday 19 December, with W1 if that was not done by then | B7: no request from any vendor contains email= or token=. |
| G1 | GA4 retention | Keep visitor-level data for 14 months, with no extension. | Admin &gt; Data collection and modification &gt; Data retention. Event data retention: 14 months. User data retention: 14 months. "Reset user data on new activity": OFF. It is on today, and would keep a returning visitor's data past the 14 months in Alexis's rule 5. | Minh Campbell | On your approval. Every week of delay loses a week of visitor-level history. | Page shows 14 months, 14 months, reset off. The change takes about 24 hours. |
| A1 | Google Ads | Give the two Consign campaigns a working conversion until the release. | Goals &gt; Conversions &gt; Summary &gt; "Valuation enquiry" (label w1PzCJ2e7pMaELf-hM0o) &gt; Edit &gt; Action optimization: Primary. Reversed by A5 on 7 January. | Madison Wells | On your approval | "Valuation enquiry" shows Primary. The GA4 action valuation\_request has had no conversions since 27 September. |
| GA4 settings (property 412207731, stream G-7Q2M4KXR91) |   |   |   |   |   |   |
| G2 | GA4 enhanced measurement | Stop automatic page views on address changes, and automatic form events. | Admin &gt; Data streams &gt; Carrow Pell web &gt; Enhanced measurement &gt; gear. Page views: ON, and under "Show advanced settings" untick "Page changes based on browser history events". Form interactions: OFF. Leave as they are: Scrolls ON, Outbound clicks ON, File downloads ON, Site search OFF, … | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Journey A step A5 gives no page\_view. Journey H gives no form\_start or form\_submit. |
| G3 | GA4 redaction | Strip email addresses and sign-in tokens from anything GA4 receives. | Data streams &gt; Carrow Pell web &gt; Redact data. Email: ON. URL query parameters: ON, keys: email, token. | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Use the test box on that page with https://bid.carrowpell.com/register/confirm?email=a%40b.com&amp;token=12345678. Both values read (redacted). |
| G4 | GA4 cross-domain | Treat the live room as part of our site. | Data streams &gt; Configure tag settings &gt; Configure your domains &gt; Add condition. Match type: exactly matches. Domain: carrowpell.salebridge.live. Keep the existing condition "contains carrowpell.com". Do not enter salebridge.live on its own: about thirty other auction houses sit under it. | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Journey D: the address at D3 carries \_gl, and D1 to D8 show one client ID and one session ID. |
| G5 | GA4 unwanted referrals | Stop the card page taking the credit for visits. | Configure tag settings &gt; Show more &gt; List unwanted referrals. Match type: exactly matches. Domain: pay.corbelpay.com. | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Journey E stays one session. In November pay.corbelpay.com was the source of 96 of the 151 purchases recorded by the website. |
| G6 | GA4 internal traffic | Remove the office address rule. Staff are now recognised by sign-in. | Configure tag settings &gt; Define internal traffic &gt; delete the rule "Office" (203.0.113.40). Then Admin &gt; Data filters &gt; "Internal Traffic" &gt; state: Inactive. Never set it to Active with the old rule: the guest Wi-Fi in the saleroom uses the same address, so clients like journey G … | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Journeys C, E and G from 25th Street arrive with no traffic type (tt empty). |
| G7 | GA4 test traffic | Keep test runs out of the reports. | Admin &gt; Data filters &gt; Create filter &gt; Developer traffic. Name: Developer traffic. Operation: Exclude. State: Active. | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | A test run in Tag Manager preview shows in DebugView and not in Realtime or reports. |
| G8 | GA4 reports | Point three reports at fields we keep, and delete one dead report. | Department dashboard: replace "Lot department" with built-in "Item category" (same values). Catalogue downloads: replace "PDF name" with built-in "File name". Sign-in method: replace "Method" (custom) with built-in "Method". Delete "Homepage (2023)", which has had no data since March 2024. | Minh Campbell | Mon 4 Jan 2027, before G9 | Each report shows December figures. |
| G9 | GA4 custom definitions: archive | Archive 30 custom dimensions and 1 custom metric. | Admin &gt; Custom definitions. Archive every row marked "Archive" on sheet 8. Do L1 first: the enquirer field must still be registered when its data is deleted. GA4 asks for up to 48 hours before a freed slot can be used again, hence the three-day gap. | Minh Campbell | Mon 4 Jan 2027 | Event-scoped 26, item-scoped 6, user-scoped 0. |
| G10 | GA4 custom definitions: add | Register 8 new custom dimensions. | Admin &gt; Custom definitions &gt; Create. Create every row marked "New" on sheet 8, with the name, scope and parameter exactly as written there. | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Event-scoped 29 of 50, item-scoped 10 of 10, user-scoped 1 of 25. |
| G11 | GA4 audience: Registered, no bid | Replace it. An absentee bidder is in it today because only bid\_placed is excluded. | GA4 does not allow conditions to be edited, so create a new audience "Registered, no bid (2027)". Include: event sign\_up, across all sessions. Exclude, permanently when: event bid\_placed OR event absentee\_bid. Membership 60 days. Then Madison swaps it into "Winter sales - registered" and Minh … | Minh Campbell, then Madison Wells | Thu 7 Jan 2027, 07:00-09:00 | New audience in use in the campaign. Old one archived. |
| G12 | GA4 audience: Valuation form not sent | Replace it. People who sent the form since 28 September are still in it, because the event it excludes stopped recording. | Create "Valuation form not sent - Jewelry and Watches (2027)". Include: event valuation\_form\_start where Valuation department is one of Jewelry, Watches. Exclude, permanently when: event valuation\_request OR event page\_view where Page path contains /sell/thanks. Membership 90 days. Then Madison … | Minh Campbell, then Madison Wells | Thu 7 Jan 2027, 07:00-09:00 | The thank-you page was recorded all along, so the new audience clears past senders too. |
| G13 | GA4 audiences: add | Give Paid search the groups it asked for (R18, R21). | Create "First-time bidders" (user property Bidder status = first-time, 60 days), "Repeat bidders" (Bidder status = repeat, 180 days), and one per January sale: "Catalogue PDF 2702", "Catalogue PDF 2703", "Catalogue PDF 2704" (event file\_download where File name contains CP-2702-catalogue, and so … | Minh Campbell | Thu 7 Jan 2027, 07:00-09:00 | Audiences listed and shared with Google Ads 471-882-0936. |
| G14 | GA4: leave alone | These are right and stay as they are. | Key events purchase, sign\_up, valuation\_request (once per session) and absentee\_bid. Time zone and currency. BigQuery daily export. User-provided data collection: OFF. Audiences 31, 57 and 60. Audience 57 depends on "Lots watched band" and G12 on "Valuation department", so do not archive either, … | Minh Campbell | No action | None. |
| Google Ads (471-882-0936) |   |   |   |   |   |   |
| A2 | Google Ads | Count each sale once, from GA4. | "Invoice paid" (website tag): Primary &gt; Secondary. "purchase" (GA4) stays Primary, count Every, 30 days, event value. The website tag is gone from the container, so "Invoice paid" will go quiet. | Madison Wells | Thu 7 Jan 2027, 07:00-09:00 | One Primary action in the Purchase category. From 1 November to 8 December the two counted the same sales as 145 conversions and \$367,550.65. |
| A3 | Google Ads | Count each registration once, from GA4. | "Registered to bid" (website tag): Primary &gt; Secondary. "sign\_up" (GA4) stays Primary; change Count from Every to One. | Madison Wells | Thu 7 Jan 2027, 07:00-09:00 | One Primary action in the Sign-up category. Today 611 and 598 are both counted. |
| A4 | Google Ads | Use the GA4 valuation lead. | "valuation\_request" (GA4): no setting changes. Primary, One, 90 days, 150.00 USD. The event name is restored in the container. | Madison Wells | Thu 7 Jan 2027, 07:00-09:00 | Status changes to "Recording conversions" within 48 hours of the first form sent. |
| A5 | Google Ads | Undo A1. | "Valuation enquiry" (website tag): Primary &gt; Secondary. | Madison Wells | Thu 7 Jan 2027, 07:00-09:00 | One Primary action in the Submit lead form category. |
| A6 | Google Ads, Meta, Pinterest | Confirm that no tool is collecting emails from our forms. | Google Ads: Goals &gt; Settings &gt; Enhanced conversions: off for web and for leads. Meta Events Manager &gt; pixel 418820057316294 &gt; Settings &gt; Automatic advanced matching: OFF. Pinterest tag 2614470039158 &gt; Automatic enhanced match: OFF. No customer lists uploaded to any of the three. | Madison Wells | Before 7 January | Screenshots to Alexis. Her rule 4 covers hashed emails as well. |
| A7 | Google Ads | Note for bidding, no setting to change. | Cancelled invoices reduce revenue in GA4 but not in Google Ads. In November that was 1.6% of value. "Purchasers, 12 months" is the exclusion list for all campaigns and will grow, because buyers who pay by wire, ACH or check will now be in it. | Madison Wells | No action | None. |
| Our sites |   |   |   |   |   |   |
| W2 | Our sites: lot object | Send the lot fields on sheet 7, and no others. | Build ecommerce.items from a fixed list of fields, not from whatever the API returns. Field names, values and sources are on sheet 7. Drop item\_dept, lot\_url, catalogue\_position, estimate\_low and estimate\_high. The container also works from a fixed list, so a field added by mistake will not be sent. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | Sheet 7 matches dataLayer on a painting, a watch, a print and a jewel. |
| W3 | Our sites: user object | Remove the hashed email. Add bidder status. | user = { logged\_in, role, account\_no, bidder\_status }. Delete email\_sha256 everywhere. bidder\_status is "first-time" for a signed-in client with no bid in any earlier sale, by any channel, and "repeat" otherwise. Leave it out for visitors who are not signed in. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | No email\_sha256 in dataLayer. GA4 uid is the account number, for example A-118204. |
| W4 | Bidding site: route\_change | Send the whole page object on every screen. | dataLayer.push({event:'route\_change', route:{path:'/sales/2644/absentee', initial:false}, page:{type:'absentee', department:'Paintings'}}). Where a screen has no department, push department: undefined so the last one is cleared. Today the absentee form for a paintings sale is reported under Watches … | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | C6 shows department Paintings. C8 shows none. |
| W5 | Our sites: page events | Hold page events until a choice exists. | Today page events wait for ConsentDock to finish. Make them wait for the cd\_consent push instead, then send them in order. A London visitor who accepts while on a lot page will then have the lot view counted. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | London test: open a lot page, accept there. One page\_view, then one view\_item. |
| W7 | Valuation form | Stop putting the enquirer's name in the page data. | dataLayer.push({event:'consign\_sent', enquiry:{department:'Jewelry', photo\_count:3}}). Remove name and ref. Both stay in the CRM. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | H3 carries valuation\_dept and photo\_count only. |
| W8 | Join live buttons (sale pages, bidding menu) | Link straight to the live room so the visit can be carried over. | Keep the room's address in one setting, LIVE\_ROOM\_URL = https://carrowpell.salebridge.live. Render: &lt;a class="join-live" href="{LIVE\_ROOM\_URL}/sale/2644"&gt;Join live&lt;/a&gt;. Add once per page:<br>&lt;script&gt;<br>\["mousedown","touchstart","keydown"\].forEach(function (type) … | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | D2 to D3: the address opened is carrowpell.salebridge.live/sale/2644?cd=...&amp;\_gl=... |
| W9 | /go/live | Keep the address for print and email, and stop it dropping what follows the ?. | In http { }:<br>map \$cookie\_cd\_choice \$cd\_ok { default ""; "\~^a\[01\]m\[01\]\$" \$cookie\_cd\_choice; }<br>map \$cookie\_cp\_role \$role\_ok { default ""; staff staff; clerk clerk; }<br>In server { }:<br>location = /go/live {<br>if (\$arg\_sale !\~ "^\[0-9\]{4}\$") { return 302 /auctions; }<br>return 302 … | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | The email link opens the room with its utm\_ values in the address. A visitor who joins from an email on a new device still starts as a new visitor; the campaign is credited. |
| W10 | www.carrowpell.com/js/live-room.js | Host the script SaleBridge will add to our room. | (function () {<br>var q = new URLSearchParams(location.search);<br>function keep(name, value, ok, days) {<br>if (ok.test(value \|\| "")) {<br>document.cookie = name + "=" + value + "; path=/; max-age=" + days \* 86400 + "; secure; samesite=lax";<br>}<br>}<br>keep("cd\_choice", q.get("cd"), … | Kai Edwards | File live on Thu 7 Jan 2027, 07:00-09:00, before S1 | The room shows the banner to a London visitor and the "Your privacy choices" link to everyone. |
| W11 | Bidding site: bid\_refused | Use three fixed reasons. | bid.refuse\_reason is one of: below\_increment, limit\_reached, card\_expired. Keep bid.lot\_id. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | A bid below the increment gives one bid\_refused with refuse\_reason below\_increment. |
| W12 | LensTrail | Mask text on the page as well as what is typed. | In LensTrail, site LT-30718: mask all text and all inputs, on every page. "Mask all inputs" does not cover names and addresses printed on account and invoice screens. Record B9 and E3 on staging and watch them back. If any name, email, phone or postal address can be read, pause the tag "LensTrail - … | Kai Edwards | By Wed 6 Jan 2027 | Two replays watched by Kai and Alexis. |
| W13 | Our sites and the live room | Reload the page when a visitor withdraws consent. | When ConsentDock reports analytics or marketing going from true to false, call location.reload(). The container silences tools already running; the reload removes them. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | After opting out, the Network tab shows no vendor requests. |
| W14 | Bid and registration records | Store the choice with the visitor's IDs, and stop storing the tablets' IDs. | With every online bid, absentee bid and registration store: cd\_region, cd\_analytics, cd\_marketing (from the last cd\_consent push). If cd\_analytics is false, store no GA IDs. If cp\_role is clerk, store no GA IDs: in November 44 phone invoices (\$733,546.80) carry the IDs of the four tablets. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | A test bid with analytics refused has empty GA fields. So has a bid entered on a tablet. |
| W15 | Our own server | Count banner choices for the board (R19). | At each press of the banner add one to a daily counter on our own server: date, region, analytics yes/no, marketing yes/no. Also count banners shown. No cookie, no visitor ID, nothing to any vendor. Monthly CSV to Alexis. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | Journeys F and I each add one to the right counter. |
| W16 | ConsentDock | Add the live room as a third site. | Add carrowpell.salebridge.live with the same regions, texts, four Google signals and cd\_consent push as www. Cookie cd\_choice: this host only, 12 months. | Kai Edwards | By Wed 6 Jan 2027 | The site is listed in ConsentDock. |
| W17 | Tag Manager GTM-W4CPLR9 | Import and publish the container. | Admin &gt; Import container &gt; GTM-W4CPLR9\_rebuild\_import.json &gt; new workspace "Rebuild 7 Jan" &gt; Overwrite. Preview on staging. The container looks for the live host names, so on the test machine point www and bid.carrowpell.com at the staging server in the hosts file; otherwise bidding … | Kai Edwards | Import now, publish Thu 7 Jan 2027, 07:00-09:00 | 40 tags (2 of them paused), 36 triggers, 63 variables. |
| W18 | Staff | Staff are left out only where they have signed in. | Ask everyone at 25th Street and Long Island City to sign in once through single sign-on on each device and browser they use, and to stay signed in. A colleague browsing without signing in counts as a visitor. | Noah Hughes | Week of 4 January 2027 | Notice sent. |
| Invoice feed (details and examples on sheet 5) |   |   |   |   |   |   |
| F1 | Invoice feed | Send each sale once, when the invoice is issued. Send payments and cancellations as their own events. | Issued: purchase. Paid: invoice\_payment. Cancelled: refund. Send at once and repeat at 02:30 for anything not confirmed. Never later than 72 hours after the event time: GA4 drops it and still answers 204. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | Sheet 5, part 1. |
| F2 | Invoice feed | Send hammer plus premium, with tax and shipping beside it. | value = hammer + buyer's premium. tax and shipping go in their own fields. transaction\_id = invoice number as Client Accounts prints it, for example CP-2631-0119. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | Sheet 5, part 2. |
| F3 | Invoice feed | Credit the client's own device, never a tablet. | Pick client\_id by the rules on sheet 5, part 3. user\_id = client account number. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | Sheet 5, part 3. |
| F4 | Invoice feed | Respect the visitor's choice. | Hold back invoices of clients who refused analytics, and of EEA, UK and Swiss clients with no acceptance on record. Rules on sheet 5, part 4. Write held invoices to a list so that GA4 plus the list equals Client Accounts. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | Sheet 5, part 4. |
| F5 | Invoice feed | Keep test invoices out. | Any invoice in sale 9999 is sent with "debug\_mode": 1 in params. G7 then removes it from the reports. In November 3 test purchases (\$3,096.62) were counted. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | A 9999 invoice shows in DebugView only. |
| F6 | Invoice feed | Change over cleanly. | The old job runs for the last time at 02:30 on 7 January. The new job takes invoices issued from 07:00 on 7 January and sends payments and cancellations only for invoices it has sent itself. The first full sale is 2702, which closes on 19 January. | Kai Edwards | Thu 7 Jan 2027, 07:00-09:00 | No invoice appears in both jobs' logs. |
| F7 | Invoice feed | Check every day that GA4 matches Client Accounts. | Each morning compare the invoices issued two days earlier with purchase events in the BigQuery export, by invoice number and value. Email any difference to Minh and Adaeze. The 204 reply proves nothing. While building, post the same body to https://www.google-analytics.com/debug/mp/collect, which … | Kai Edwards (job), Minh Campbell (check) | From 8 Jan 2027. First real test: Wed 20 January, after sale 2702 | Difference is \$0.00 after adding the held list. |
| SaleBridge |   |   |   |   |   |   |
| S1 | SaleBridge, our room only | Add one script to every page of the room, above the Tag Manager snippet. | &lt;script src="https://www.carrowpell.com/js/live-room.js"&gt;&lt;/script&gt;<br>No change to their page code, to lr\_bid, to user.role or to the results file. The notice to send is on sheet 4. | Kai Edwards (notice), SaleBridge (change) | Notice in writing by Mon 21 Dec 2026, planned for Wed 16 Dec. Change Thu 7 Jan 2027, 07:00-09:00 | Journey D in the practice session, plus a London visitor: banner shown, nothing sent before acceptance. |
| Deletion requests under rule 6. File each one, tell Alexis the date and the answer |   |   |   |   |   |   |
| L1 | GA4: names of people asking for valuations | Delete the text of one parameter. | Admin &gt; Data deletion requests &gt; Schedule. Delete selected parameters on all events: enquirer. Start 15 July 2025, end 27 September 2026. After that date the event name was too long for GA4 and the event was discarded. | Minh Campbell | On your approval, and before G9 | Request shows Completed. |
| L2 | GA4: email addresses in page addresses | Delete matching text only. | Data deletion requests &gt; selected parameters on all events: page\_location, page\_referrer. Only where the text contains: email= . Start 11 May 2023, end 7 January 2027. Do not file it without the text match: that would erase every page address we have. | Minh Campbell | Fri 8 Jan 2027, when nothing new is arriving | Request shows Completed. Search in an exploration for email= returns nothing. |
| L3 | GA4: hashed emails used as the user ID | Delete by user. | Google Analytics User Deletion API, one request per user\_id. Kai makes the list by hashing the emails of registered clients the way the site does. This also deletes the visitor-level history of every client who has signed in. Totals in standard reports stay. | Kai Edwards (list), Minh Campbell (requests) | Fri 8 Jan 2027 | Count of requests sent equals count of IDs in the export. |

… (4 more rows in the original file)

**Sheet: 4 Release plan**

| Release: Thursday 7 January 2027, 07:00-09:00 New York |   |   |   |
|---|---|---|---|
| The only SaleBridge slot before the January campaigns start that breaks nobody's rule. |   |   |   |
| SaleBridge slot | Can we use it? | Why | Rule |
| Tue 15 December | No | Live sale 2644 that day, and no time for notice | Saleroom, SaleBridge |
| Thu 17 December | No | Timed sale 2645 closes that day, live sale 2646 is the next day, and no time for notice | Saleroom, SaleBridge |
| Tue 22 December | No | Production freeze, 21 December to 3 January | Web |
| Thu 24, Tue 29, Thu 31 December | No | Change desk closed, and production freeze | SaleBridge, Web |
| Tue 5 January | No | Timed sale 2701 closes that day | Saleroom |
| Thu 7 January | Yes | No sale that day or the next. The next sale day is 19 January. Freeze over. Campaigns start four days later | None broken |
| Tue 12 January | Too late | Campaigns start Monday 11 January | Paid search |
| Notice. Five clear business days are needed, not counting the day of notice, the day of the change, or 24 December to 3 January. Notice on Monday 21 December leaves 22 and 23 December and 4, 5 and 6 January: exactly five. Monday 21 December is therefore the last day. Plan to send it on Wednesday 16 … |   |   |   |
| Date | Owner | What happens | Go / no-go |
| Sun 13 Dec | Kai Edwards | W1: reserve and consignor reference off the pages | If missed, Gary waives 14 to 18 December in writing, or Saturday 19 December |
| Wed 16 Dec | Noah Hughes | Approve the memo |   |
| Wed 16 Dec | Kai Edwards | Send the SaleBridge notice below. Import the container into a new workspace. Start on staging | Last day for the notice: Mon 21 December |
| Wed 16 Dec | Minh Campbell, Madison Wells | G1 and L1. A1 and the first letters under L5 |   |
| Sat 19 Dec | Kai Edwards | W6: email address out of the confirmation link. W1 too, if it was missed | Last open day before the freeze is Sunday 20 December |
| 21 Dec to 3 Jan | Kai Edwards | Production freeze. Staging work carries on |   |
| Mon 4 Jan | Minh Campbell | G8, then G9 |   |
| Wed 6 Jan, 15:00 | Kai Edwards, Alexis Rose | All of sheets 10 and 11 pass on staging, except journey D. LensTrail replays watched (W12) | Any failure on consent or identity stops the release |
| Thu 7 Jan, 02:30 | Kai Edwards | Old invoice job runs for the last time |   |
| Thu 7 Jan, 07:00 | Everyone named for 7 January | In this order: feed switched over; sites and /js/live-room.js deployed; SaleBridge script live; GA4 settings (G2 to G7, G10 to G13); container published as version 88; Google Ads (A2 to A5) |   |
| Thu 7 Jan, 09:00 to 12:00 | Kai Edwards | Journeys A to J and the extra checks on the live sites, in Tag Manager preview so that G7 keeps them out of the reports | Do not go back to version 87: it breaks Alexis's rules. If a check fails, pause the tag concerned and publish. If consent fails, pause every tag |
| Fri 8 Jan | Minh Campbell, Madison Wells | First full day of data. Sign-ups and valuation requests arriving in Google Ads. L2 to L6 filed | Madison confirms to Noah that the 11 January start stands |
| Mon 11 Jan | Madison Wells | January campaigns on |   |
| Tue 19 Jan, 21:45 | Kai Edwards | Sale 2702 closes and its invoices go out: first real use of the new feed |   |
| Wed 20 Jan | Adaeze Kennedy, Minh Campbell | Client Accounts' list for sale 2702 against GA4, invoice by invoice | They must agree to the cent, held invoices included, before spend is raised on sale value |
| Notice to SaleBridge, ready to send |   |   |   |
| To: SaleBridge change desk |   |   |   |
| Subject: Change to our room, carrowpell.salebridge.live, Thursday 7 January 2027, 07:00-09:00 New York |   |   |   |
| This is our written notice of one client change, for the Thursday slot on 7 January 2027. |   |   |   |
| Please add this line to the &lt;head&gt; of every page of our room, above the Google Tag Manager snippet you already load for us: |   |   |   |
| &lt;script src="https://www.carrowpell.com/js/live-room.js"&gt;&lt;/script&gt; |   |   |   |
| The script shows our privacy banner and remembers the visitor's choice. It affects our room only. |   |   |   |
| Please change nothing else. In particular keep lr\_bid, user.role and the bid\_ga\_client\_id and bid\_ga\_session\_id columns of the results file as they are. |   |   |   |
| Please open a practice session of sale 2703 from 07:00 on the day so that we can test, and confirm by reply that the slot is booked. |   |   |   |

**Sheet: 5 Invoice feed**

| Invoice feed: what Kai builds |   |   |   |
|---|---|---|---|
| Endpoint as today: https://www.google-analytics.com/mp/collect?measurement\_id=G-7Q2M4KXR91&amp;api\_secret=(the existing secret "invoice-feed"). One message per event. |   |   |   |
| 1. When to send |   |   |   |
| Invoice change | Event | timestamp\_micros | Notes |
| Issued | purchase | Time the invoice was issued | All invoices, all bid channels, paid or not |
| Paid | invoice\_payment | Time it was marked paid | Any method |
| Cancelled | refund | Time it was cancelled | Full value and all lots, same transaction\_id |
| Send at once. At 02:30 repeat anything that failed. If a message is still unsent 48 hours after its time, email Kai and Minh. After 72 hours it is lost. |   |   |   |
| 2. Fields |   |   |   |
| Field | Value | Events | Notes |
| client\_id | See part 3 | All |   |
| user\_id | Client account number, for example A-113913 | All | Never an email, hashed or not |
| consent | See part 4 | All |   |
| session\_id | bid\_ga\_session\_id | purchase | Only where part 3 says so |
| engagement\_time\_msec | 1 | All |   |
| transaction\_id | Invoice number with CP- | All | Same on purchase, payment and refund |
| value | Hammer + premium | purchase, refund |   |
| value | Invoice total, including tax and shipping | invoice\_payment | Not counted as revenue by GA4 |
| currency | USD | All | Always sent with value |
| tax | Sales tax | purchase |   |
| shipping | Shipping | purchase |   |
| bid\_channel | salebridge, timed, absentee, phone, room | purchase | From Bid channel on the invoice |
| payment\_method | card, ach, wire, check | invoice\_payment |   |
| items | One entry per lot, fields as sheet 7, price = lot hammer + lot premium, quantity 1 | purchase, refund | Prices add up to value |
| debug\_mode | 1 | All, sale 9999 only | Test invoices |
| 3. Which visitor gets the credit |   |   |   |
| Bid channel | client\_id | session\_id | November, for scale |
| Online - timed, Absentee - web | bid\_ga\_client\_id | bid\_ga\_session\_id | 214 invoices, \$2,127,006.00 |
| Online - SaleBridge | bid\_ga\_client\_id, if the same ID is also stored on this client's registration or on an earlier bid on our own site. Otherwise reg\_ga\_client\_id | bid\_ga\_session\_id with the first, none with the second | 67 invoices, \$1,150,266.60. None of the 67 live room IDs was known to our own sites |
| Phone - clerk | reg\_ga\_client\_id. Never the bid ID: it belongs to a tablet | None | 24 invoices, \$422,578.80 |
| Room | reg\_ga\_client\_id | None | 18 invoices, \$494,052.30 |
| Any, when the above is empty | acct. followed by the account number, for example acct.A-103301 | None | 45 invoices, \$655,905.60. Clients registered at the desk or by phone. They have no online source, and GA4 will say so |
| GA4 can only tie a sale to the exact visit when the visit is recent. For older bids it uses the visitor's history instead. Read sale value by first user source or in the attribution reports, not by session source. |   |   |   |
| 4. Privacy choice |   |   |   |
| Last choice stored with a bid or registration (W14) | Send to GA4? | consent | Why |
| Analytics refused | No. Write to the held list | - | Rules 1 and 2 |
| None stored, client's address in the EEA, the UK or Switzerland | No. Write to the held list | - | Rule 1. This covers every such client until a bid or registration with an acceptance is stored |
| Analytics allowed, marketing refused (includes Global Privacy Control) | Yes | "ad\_user\_data": "DENIED", "ad\_personalization": "DENIED" | Rule 2 |
| Analytics and marketing allowed | Yes | "ad\_user\_data": "GRANTED", "ad\_personalization": "GRANTED" | Rules 1 and 2 |
| None stored, client's address anywhere else | Yes | "ad\_user\_data": "GRANTED", "ad\_personalization": "GRANTED" | Rule 2: on unless they opt out |
| Held list columns: invoice number, issue date, value, reason. GA4 plus the held list equals Client Accounts. Once an invoice is held, its payment and refund are held too. |   |   |   |
| 5. Examples, from a real November invoice (CP-2631-0115, absentee bid) |   |   |   |
| Issued: purchase |   |   |   |
| {<br>"client\_id": "784841060.1790994240",<br>"user\_id": "A-113913",<br>"timestamp\_micros": 1793977200000000,<br>"consent": {<br>"ad\_user\_data": "GRANTED",<br>"ad\_personalization": "GRANTED"<br>},<br>"events": \[<br>{<br>"name": "purchase",<br>"params": {<br>"session\_id": … |   |   |   |
| Paid: invoice\_payment |   |   |   |
| {<br>"client\_id": "784841060.1790994240",<br>"user\_id": "A-113913",<br>"timestamp\_micros": 1795022582000000,<br>"consent": {<br>"ad\_user\_data": "GRANTED",<br>"ad\_personalization": "GRANTED"<br>},<br>"events": \[<br>{<br>"name": "invoice\_payment",<br>"params": {<br>"engagement\_time\_msec": … |   |   |   |
| Cancelled: refund (this invoice was not cancelled; time shown is made up) |   |   |   |
| {<br>"client\_id": "784841060.1790994240",<br>"user\_id": "A-113913",<br>"timestamp\_micros": 1796918400000000,<br>"consent": {<br>"ad\_user\_data": "GRANTED",<br>"ad\_personalization": "GRANTED"<br>},<br>"events": \[<br>{<br>"name": "refund",<br>"params": {<br>"engagement\_time\_msec": … |   |   |   |

**Sheet: 6 Events &amp; fields**

| Events and fields after the release |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Part A lists every GA4 event. Part B lists every field and where it comes from. "Custom dimension" means it is registered on sheet 8; "Built in" means GA4 has the field already and nothing is registered. |   |   |   |   |   |   |   |
| A. Events |   |   |   |   |   |   |   |
| Event | Sent by | Fires on | Where | Own fields | Key event | Status | Notes |
| page\_view | Container | cd\_consent with analytics on (first screen of each page load); route\_change with initial false (bidding site); path change (live room) | All three sites | route\_path (bidding site) |   | Changed | One per page or screen. Gallery images no longer count. |
| view\_item\_list | Container | lot\_list | www, bid | items, value, currency, item\_list\_name |   | Changed | Lot fields by fixed list. |
| select\_item | Container | lot\_click | www, bid | items, value, currency |   | Changed | Lot fields by fixed list. |
| view\_item | Container | lot\_view | www, bid | items, value, currency |   | Changed | Lot fields by fixed list. |
| add\_to\_wishlist | Container | lot\_watch | www, bid | watch\_count\_band, items, value, currency |   | Changed | Audience 57 uses watch\_count\_band. |
| search | Container | site\_search | www | search\_term, search\_results\_count |   | Kept |   |
| list\_filter | Container | list\_filter | www, bid | filter\_used, sort\_order |   | Kept |   |
| file\_download | GA4 enhanced measurement | Click on a PDF | www | file\_name, file\_extension, link\_url |   | Kept | Answers R21. |
| scroll | GA4 enhanced measurement | 90% of a page | All | percent\_scrolled |   | Kept |   |
| click | GA4 enhanced measurement | Click to another site | All | link\_url, link\_domain, outbound |   | Kept | The live room is now one of our domains, so Join live is not an outbound click. |
| image\_zoom | Container | zoom\_open | www, bid | zoom\_level |   | Kept |   |
| condition\_report\_request | Container | condition\_report\_request | www, bid | lot\_number, report\_format |   | Changed | lot\_number now comes from the lot on the page. It used the last lot bid on, so it was usually empty. |
| add\_to\_calendar | Container | add\_to\_calendar | www, bid | calendar\_sale |   | Kept |   |
| shipping\_quote | Container | shipping\_quote | www, bid | quote\_band, quote\_method |   | Kept |   |
| appointment\_request | Container | appointment\_sent | www | appointment\_type, appointment\_office |   | Kept |   |
| newsletter\_signup | Container | newsletter\_ok | www, bid | newsletter\_list |   | Kept |   |
| phone\_click | Container | Click on a tel: link | All | link\_url |   | Kept |   |
| language\_switch | Container | language\_switch | www, bid | language\_choice |   | Kept |   |
| currency\_switch | Container | currency\_switch | www, bid | currency\_display |   | Kept |   |
| login | Container | login\_ok | www, bid | method, bidder\_status (user) |   | Changed |   |
| registration\_start | Container | reg\_start | bid | registration\_sale |   | Kept |   |
| registration\_submit | Container | reg\_submit | bid | registration\_sale |   | Kept |   |
| sign\_up | Container | reg\_approved | bid | registration\_sale, method, bidder\_status (user) | Yes | Changed | The only registration count in Google Ads. |
| bid\_placed | Container | bid\_confirmed (bid); lr\_bid (live room) | bid, live room | bid\_type, sale\_number, lot\_number, value, currency, bidder\_status (user) |   | Changed | Currency added. |
| bid\_refused | Container | bid\_refused | bid | refuse\_reason, lot\_number, sale\_number |   | New | R22. |
| absentee\_bid | Container | absentee\_confirmed | bid | sale\_number, absentee\_lot\_count, value, currency, bid\_type, bidder\_status (user) | Yes | Changed | One event per form sent, with the number of lots. bid\_type added: version 87 was named for it but the tag never had it. |
| join\_live | Container | Click on a Join live link | www, bid | sale\_number |   | Changed | Works with the direct link and with /go/live. |
| valuation\_form\_start | Container | consign\_start | www | valuation\_dept |   | Kept | Audience 52 and its replacement use it. |
| valuation\_request | Container | consign\_sent | www | valuation\_dept, photo\_count | Yes | Restored | Replaces consignment\_valuation\_request\_form\_submitted, which is 44 characters. GA4 drops event names over 40. |
| purchase | Invoice feed | Invoice issued | Server | transaction\_id, value, currency, tax, shipping, bid\_channel, items | Yes | Moved | Every invoice, once. No longer sent by the website. |
| invoice\_payment | Invoice feed | Invoice marked paid, any method | Server | transaction\_id, value, currency, payment\_method |   | New | Not revenue. value is the amount paid. |
| refund | Invoice feed | Invoice cancelled | Server | transaction\_id, value, currency, items |   | New | Full amount of the original purchase, dated the day it is cancelled. |
| first\_visit, session\_start, user\_engagement | GA4, automatic |   | All |   |   | Kept | Sent by GA4 itself once analytics is allowed. |
| Events that stop |   |   |   |   |   |   |   |
| form\_start, form\_submit | GA4 enhanced measurement, switched off by G2. registration\_submit and valuation\_request cover the same forms. |   |   |   |   |   |   |
| consignment\_valuation\_request\_form\_submitted | Renamed valuation\_request. |   |   |   |   |   |   |
| purchase from the website | Removed. It missed every client who does not pay by card, counted reloads and included tax and shipping. |   |   |   |   |   |   |
| B. Fields on every event the container sends |   |   |   |   |   |   |   |
| Event | GA4 field | Data layer key or source |   | Values |   | Status | Example and GA4 home |
| All from the container | page\_type | page.type |   | Text, as today |   | Kept | lot. Custom dimension |
| All from the container | department | page.department |   | Text, as today. undefined where a screen has none |   | Kept | Paintings. Custom dimension |
| All from the container | site\_area | Container, from the address |   | catalogue, bidding, live |   | Kept | bidding. Custom dimension |
| All from the container | logged\_in | user.logged\_in |   | true, false |   | Kept | true. Custom dimension |
| All from the container | user\_id | user.account\_no |   | Client account number. Absent when not signed in |   | Changed | A-118204. GA4 User-ID. Do not register |
| All from the container | page\_location | Container, from the address |   | Address without email, token, img, cd, role |   | Changed | https://www.carrowpell.com/lot/2644-037. Built in |
| C. Fields on particular events |   |   |   |   |   |   |   |
| Event | GA4 field | Data layer key or source |   | Values |   | Status | Example and GA4 home |
| page\_view | route\_path | Container, page path on bid.carrowpell.com |   | Text |   | Kept | /sales/2643/lot/214. Custom dimension |
| page\_view, login, sign\_up, bid\_placed, absentee\_bid | bidder\_status (user property) | user.bidder\_status |   | first-time, repeat |   | New | repeat. Custom dimension, user scope |
| view\_item\_list, select\_item, view\_item, add\_to\_wishlist | value, currency, items | ecommerce |   | Number, USD, lot objects (sheet 7) |   | Changed | 20000, USD. Built in |
| view\_item\_list | item\_list\_name | ecommerce.item\_list\_name |   | Text |   | Kept | Sale results. Built in |
| add\_to\_wishlist | watch\_count\_band | watch.count\_band |   | 1-4, 5-9, 10+ |   | Kept | 5-9. Custom dimension |
| search | search\_term | search.term |   | Text |   | Kept | tonalist landscape. Built in |
| search | search\_results\_count | search.results |   | Whole number |   | Kept | 23. Custom dimension |
| list\_filter | filter\_used | list.filter |   | Text, as today |   | Kept | maker. Custom dimension |
| list\_filter | sort\_order | list.sort |   | Text, as today |   | Kept | lot\_asc. Custom dimension |

… (36 more rows in the original file)

**Sheet: 7 Lot fields**

| The lot object: ecommerce.items |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The same 18 fields on list pages, lot pages, the bidding site and the invoice feed. Ten use custom slots, which is GA4's limit for lots on the standard plan. The other eight use built-in lot fields, which are free. The next request for a custom lot field will have to replace one of the ten. |   |   |   |   |   |   |   |
| Field | Meaning | Source | Values | Example | Where it sits in GA4 | Status | Request |
| item\_id | Sale and lot | As today | Sale-lot | 2644-037 | Built in: Item ID | Kept |   |
| item\_name | Title | As today | First 100 characters | Edwin Marlowe Thayer (American, 1851-1928), Salt Marsh at Evening... | Built in: Item name | Kept | R12 |
| item\_category | Department | As today | Department name | Paintings | Built in: Item category | Kept | Replaces item\_dept |
| item\_category2 | Live or timed sale | Sale calendar, Type | Live, Timed | Live | Built in: Item category 2 | New | R09 |
| item\_variant | Watches: reference number. Prints: edition number and size | Catalogue system | Text. Leave out for other departments | Ref. 4107; 12/75 | Built in: Item variant | New | R03, R04 |
| location\_id | Where the lot can be viewed | Catalogue system, viewing location | 25th Street, Long Island City | 25th Street | Built in: Item location ID | New | R10 |
| price | Low estimate. On a purchase: hammer + premium for the lot | As today | Number, USD | 20000 | Built in: Item price | Kept |   |
| quantity | Always 1 | As today | 1 | 1 | Built in: Item quantity | Kept |   |
| artist\_maker | Artist or maker | As today | Text | Edwin Marlowe Thayer | Custom, item scope | Kept |   |
| estimate\_band | Estimate band | As today | As today | 20k-75k | Custom, item scope | Kept |   |
| medium | Medium | As today | Text | Oil on canvas | Custom, item scope | Kept |   |
| period\_century | Period | As today | Text | 19th c. | Custom, item scope | Kept |   |
| sale\_no | Sale number | As today | Sale number | 2644 | Custom, item scope | Kept |   |
| sale\_title | Sale title | As today | Text | American &amp; European Paintings | Custom, item scope | Kept |   |
| maker\_nationality | Maker's nationality | As today, now registered in GA4 | Text | American | Custom, item scope | New | R01 |
| style\_movement | Style or movement (paintings) | Catalogue system | Text. Leave out for other departments | Tonalism | Custom, item scope | New | R02 |
| metal\_main\_stone | Metal and main stone (jewelry) | Catalogue system, the two joined with " / " | Text. Leave out for other departments | 18k gold / sapphire | Custom, item scope | New | R05 |
| offered\_without\_reserve | Offered without reserve | As today, now registered in GA4 | true, false in the data layer; yes, no in GA4 | no | Custom, item scope | New | R08 |
| Not allowed on any page |   |   |   |   |   |   |   |
| reserve\_usd, the reserve in any other form, consignor\_ref, consignor name, provenance. Anything in the data layer can be read by every visitor, whether or not a tag sends it. |   |   |   |   |   |   |   |

**Sheet: 8 GA4 definitions**

| Final GA4 custom definitions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limits on standard GA4: 50 event-scoped, 10 item-scoped, 25 user-scoped. After the change: 29, 10 and 1. Do the rows marked Archive on 4 January (G9) and the rows marked New on 7 January (G10). |   |   |   |   |   |   |   |
| No. | Display name | Parameter | Scope | Action | Used in reports | Used in explorations | Reason or note |
| 1 | Page type | page\_type | Event | Keep | Landing pages by type; Department dashboard |   |   |
| 2 | Department | department | Event | Keep | Department dashboard | Dept funnel |   |
| 3 | Site area | site\_area | Event | Keep | Department dashboard |   |   |
| 4 | Signed in | logged\_in | Event | Keep |   | Signed-in share |   |
| 5 | Route path | route\_path | Event | Keep | Bidding site screens |   | Now on the first screen as well. |
| 6 | Registration sale | registration\_sale | Event | Keep | Registrations by sale |   |   |
| 7 | Bid type | bid\_type | Event | Keep | Bids by type |   | Now on absentee\_bid too. |
| 8 | Sale number | sale\_number | Event | Keep | Bids by type; Bids by sale |   |   |
| 9 | Lot number | lot\_number | Event | Keep |   | Lots by bids | Now right on condition report requests. |
| 10 | Absentee lots | absentee\_lot\_count | Event | Keep |   | Absentee depth |   |
| 11 | Search results count | search\_results\_count | Event | Keep |   | Zero-result searches |   |
| 12 | Filter used | filter\_used | Event | Keep | List filters |   |   |
| 13 | Sort order | sort\_order | Event | Keep | List filters |   |   |
| 14 | Appointment type | appointment\_type | Event | Keep | Appointments |   |   |
| 15 | Appointment office | appointment\_office | Event | Keep | Appointments |   |   |
| 16 | Shipping quote band | quote\_band | Event | Keep |   | Shipping interest |   |
| 17 | Shipping quote method | quote\_method | Event | Keep |   | Shipping interest |   |
| 18 | Newsletter list | newsletter\_list | Event | Keep | Newsletter sign-ups |   |   |
| 19 | Condition report format | report\_format | Event | Keep |   |   |   |
| 20 | Language chosen | language\_choice | Event | Keep |   | Overseas visitors |   |
| 21 | Currency shown | currency\_display | Event | Keep |   | Overseas visitors |   |
| 22 | Zoom level | zoom\_level | Event | Keep |   |   |   |
| 23 | Calendar sale | calendar\_sale | Event | Keep | Registrations by sale |   |   |
| 24 | Valuation department | valuation\_dept | Event | Keep |   |   | Audience 52 and its replacement use it, and R17 asks for it. The list said "not used" because audiences were not checked. |
| 25 | Lots watched band | watch\_count\_band | Event | Keep |   |   | Audience 57 (Closing soon campaign) uses it. Not shown as used, for the same reason. |
| 26 | Valuation photo count | photo\_count | Event | Keep |   | Valuation quality | Data returns with valuation\_request. |
| 27 | Enquirer | enquirer | Event | Archive |   |   | A client's name. Not allowed (rule 4). Delete its data first (L1). |
| 28 | Enquiry ref | enquiry\_ref | Event | Archive |   |   | Not used anywhere. No longer sent. |
| 29 | Link URL (custom) | link\_url | Event | Archive |   |   | Built-in field "Link URL" holds the same. |
| 30 | Search term (custom) | search\_term | Event | Archive |   |   | Built-in field "Search term" holds the same. |
| 31 | Method | method | Event | Archive | Sign-in method |   | Built-in field "Method" holds the same. Sign-in method report moves (G8). |
| 32 | PDF name | file\_name | Event | Archive | Catalogue downloads |   | Built-in field "File name" holds the same. Catalogue downloads report moves (G8). |
| 33 | Scroll depth | percent\_scrolled | Event | Archive |   |   | Built-in field "Percent scrolled" holds the same. |
| 34 | Form ID | form\_id | Event | Archive |   |   | Built-in, and form events are switched off (G2). |
| 35 | Hero slide | hero\_slide | Event | Archive | Homepage (2023) |   | No data since March 2024. Report "Homepage (2023)" is deleted (G8). |
| 36 | Hero click text | hero\_click\_text | Event | Archive |   |   | No data since March 2024. |
| 37 | Video name (old player) | yt\_name | Event | Archive |   |   | No data since July 2024. |
| 38 | Video seconds (old player) | yt\_seconds | Event | Archive |   |   | No data since July 2024. |
| 39 | Optimize experiment | exp\_id | Event | Archive |   |   | No data since September 2023. |
| 40 | Optimize variant | exp\_variant | Event | Archive |   |   | No data since September 2023. |
| 41 | Client type (UA dim 4) | ua\_dim4 | Event | Archive |   |   | No data since June 2024. |
| 42 | Catalogue version (UA dim 7) | ua\_dim7 | Event | Archive |   |   | No data since June 2024. |
| 43 | Paddle (UA dim 9) | ua\_dim9 | Event | Archive |   |   | No data since June 2024. |
| 44 | App banner | app\_banner | Event | Archive |   |   | No data since February 2025. |
| 45 | Holiday popup | holiday\_popup | Event | Archive |   |   | No data since January 2024. |
| 46 | Chat topic | chat\_topic | Event | Archive |   |   | No data since May 2025. |
| 47 | Chat agent | chat\_agent | Event | Archive |   |   | No data since May 2025. |
| 48 | Print page | print\_page | Event | Archive |   |   | No data since December 2024. |
| 49 | Print layout | print\_layout | Event | Archive |   |   | No data since December 2024. |
| 50 | Lot department | item\_dept | Item | Archive | Department dashboard |   | Same value as built-in "Item category". Department dashboard moves (G8). Frees a lot slot. |
| 51 | Artist or maker | artist\_maker | Item | Keep |   | Makers viewed |   |
| 52 | Estimate band | estimate\_band | Item | Keep | Lot views by estimate |   |   |
| 53 | Medium | medium | Item | Keep |   | Makers viewed |   |
| 54 | Period | period\_century | Item | Keep |   | Makers viewed |   |
| 55 | Sale no. (item) | sale\_no | Item | Keep | Lot views by sale |   |   |
| 56 | Sale title (item) | sale\_title | Item | Keep | Lot views by sale |   |   |
| 57 | Lot page URL | lot\_url | Item | Archive |   |   | Item ID identifies the lot page. Not used. Frees a lot slot. |

… (19 more rows in the original file)

**Sheet: 9 Field requests**

| An answer to each field request |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 17 of the 22 are recorded from 7 January, 5 are not. All 5 have another way to the answer. Nothing can be filled in for earlier dates. |   |   |   |   |   |   |
| Request | From | What they want | Answer | What is recorded | Where to find it, or the other way | Reason or note |
| R01 | Paintings department | Maker's nationality (each lot) | Yes | maker\_nationality, on every lot. Custom dimension "Maker nationality". | Reports and explorations, next to Item ID or Artist or maker. | The catalogue already sends it. It was never registered in GA4, so nobody could see it. |
| R02 | Paintings department | Style or movement (each lot) | Yes | style\_movement, on every painting. Custom dimension "Style or movement". | As above. | Kai adds it from the catalogue system. |
| R03 | Watches department | Reference number (each lot) | Yes | item\_variant holds the reference number on watches. Built-in field "Item variant". | Filter Item category = Watches, then read Item variant. | GA4 allows 10 custom lot fields and all 10 are in use. Built-in fields cost no slot, so this one uses a built-in field. |
| R04 | Prints department | Edition number and size, for example 12/75 (each lot) | Yes | item\_variant holds the edition on prints, for example 12/75. Built-in field "Item variant". | Filter Item category = Prints, then read Item variant. | Shares a field with R03. No lot is both a watch and a print. |
| R05 | Jewelry department | Metal and main stone (each lot) | Yes | metal\_main\_stone, on every jewel, for example 18k gold / sapphire. Custom dimension "Metal and main stone". | Reports and explorations. | One field for the two values. |
| R06 | Brandon Garrett, Consignments | Consignor reference and name (each lot) | No | Not recorded. | Brandon gets the result another way: Minh exports views by Item ID each week, and Consignments matches lot to consignor in the catalogue system. | A consignor's name may not go to these companies (rule 4). The reference goes out on public pages, where anyone can read it next to the lot. It has been there since 12 October and comes out now (W1). |
| R07 | Gary Taylor, Saleroom | Reserve, or reserve as a share of the low estimate (each lot) | No | Not recorded, as an amount or as a share. | Gary gets the answer another way: Minh exports views and online bidders by Item ID after each sale, and the Saleroom matches them to reserves on its own system. | Anything in the page can be read by any bidder before the sale. A share of the low estimate gives the reserve away too, because the estimate is printed. It is in the page today and comes out now (W1). |
| R08 | Gary Taylor, Saleroom | Offered without reserve, yes or no (each lot) | Yes | offered\_without\_reserve, yes or no. Custom dimension "Offered without reserve". | Reports and explorations. | Printed in the catalogue, so it is not secret. Already sent, never registered. |
| R09 | Madison Wells, Paid search | Live sale or timed sale (each lot) | Yes | item\_category2 holds Live or Timed. Built-in field "Item category 2". | Reports, explorations and audiences. | From the sale calendar. |
| R10 | Gary Taylor, Saleroom | Where the lot can be viewed: 25th Street or Long Island City (each lot) | Yes | location\_id holds 25th Street or Long Island City. Built-in field "Item location ID". | Explorations. | From the catalogue system. |
| R11 | Paintings department | Provenance as printed (each lot) | No | Not recorded. | Paintings can sort lots by views (Item ID) and read the provenance beside them in the catalogue. | GA4 keeps 100 characters per field, and provenance runs longer. It can also name private owners who are clients, which rule 4 rules out. |
| R12 | Minh Campbell, Data | Full lot title as printed, up to 240 characters (each lot) | No | item\_name keeps the first 100 characters. | Minh joins the full title in BigQuery from a nightly catalogue file with two columns: Item ID and full title. | 100 characters is GA4's limit for a lot field on every plan. The title is complete in our own copy of the data. |
| R13 | Gary Taylor, Saleroom | How the winning bid came in: SaleBridge, timed, absentee, phone or room (each purchase) | Yes | bid\_channel on purchase: salebridge, timed, absentee, phone, room. Custom dimension "Winning bid channel". | Reports and explorations. | From the bid record, through the invoice feed. |
| R14 | Adaeze Kennedy, Client Accounts | Payment method (each payment) | Yes | payment\_method on invoice\_payment: card, ach, wire, check. Custom dimension "Payment method". | Event invoice\_payment, with Event value as the amount paid. | From the invoice feed, so it covers every method. The website only ever sees cards. |
| R15 | Adaeze Kennedy, Client Accounts | Invoice number (each purchase) | Yes | transaction\_id, written as Client Accounts prints it: CP-2631-0119. Built-in field "Transaction ID". | Reports &gt; Monetization &gt; Transactions. | Today the website drops the CP- and the feed keeps it. |
| R16 | Adaeze Kennedy, Client Accounts | Client account number, as something we can filter a report by (every event) | Yes, as a lookup | user\_id on every event from a signed-in client and on every invoice. | Explore &gt; User explorer, search for A-118204. Or BigQuery, field user\_id. | Not as a report filter. GA4 folds long lists of values into "(other)", so most clients would vanish from the report, and Google advises against registering user IDs as a dimension. Covers visits from 7 January, kept 14 months. |
| R17 | Brandon Garrett, Consignments | Which department a valuation enquiry is for (valuation form) | Yes | valuation\_dept on valuation\_form\_start and valuation\_request. Custom dimension "Valuation department". | Reports and explorations. | It existed but stopped reaching GA4 for sent forms on 28 September. Restored. |
| R18 | Madison Wells, Paid search | First-time bidder or repeat bidder (each visitor) | Yes | bidder\_status, first-time or repeat, stored on the visitor. Custom dimension "Bidder status", user scope. | Audiences "First-time bidders" and "Repeat bidders" (G13). | Known only once a visitor has signed in. Everyone else has no value. |
| R19 | Alexis Rose, Legal | What visitors choose on the banner, with the number who reject (every visitor) | No | Not recorded in GA4. | Kai counts choices on our own server by day and region, including rejections (W15). Alexis gets a monthly file. | Her own rule 1: when a visitor rejects, nothing is sent. GA4 can never show the number who reject. |
| R20 | Gary Taylor, Saleroom | Hour and minute a bid is placed (each bid) | Yes | No new field. GA4 stamps the time of every event. | Explorations: bid\_placed by Hour and Minute, New York time, filtered by Sale number. BigQuery has it to the microsecond. | Already there. |
| R21 | Madison Wells, Paid search | Which catalogue PDF was downloaded (each download) | Yes | file\_name on file\_download, for example /files/catalogues/CP-2703-catalogue.pdf. Built-in field "File name". | Audiences "Catalogue PDF 2702" and so on (G13). | Already there. A custom copy of the same field is archived. |
| R22 | Minh Campbell, Data | Why an online bid was refused: below increment, limit reached, card expired (each refused bid) | Yes | New event bid\_refused with refuse\_reason: below\_increment, limit\_reached, card\_expired. Custom dimension "Refusal reason". | Reports and explorations. | The site already pushed it. No tag used it. Bidding site only: SaleBridge does not push refusals. |

**Sheet: 10 Test sheet**

| Expected counts per journey once the new setup is live |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Repeat Kai's ten journeys of 8 December with a fresh browser profile each. Totals are formulas on sheet 11. A journey passes only if every count matches, zeros included. |   |   |   |   |   |   |   |   |   |   |   |
| GA4 events |   |   |   |   |   |   |   |   |   |   |   |
| Event | A<br>Browse | B<br>Register | C<br>Bid | D<br>Live room | E<br>Pay | F<br>London | G<br>Guest Wi-Fi | H<br>Valuation | I<br>Paris | J<br>GPC | Note |
| page\_view | 6 | 7 | 5 | 5 | 6 | 2 | 3 | 3 | 0 | 3 | One per page or screen |
| view\_item\_list | 2 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |   |
| select\_item | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| view\_item | 2 | 1 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |   |
| add\_to\_wishlist | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| search | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| file\_download | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| scroll | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | If the tester scrolls to the foot of the page at A2 and A4, as on 8 December. One more for each other page scrolled to the foot |
| registration\_start | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |   |
| registration\_submit | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| sign\_up | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| bid\_placed | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | C: timed. D: live |
| absentee\_bid | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | One per form sent. C carries 2 lots, G carries 1 |
| join\_live | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | On the click, before the live room opens |
| valuation\_form\_start | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |   |
| valuation\_request | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |   |
| invoice\_payment (from the feed) | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | Sent by the feed, not the browser. Test invoice, so DebugView only |
| form\_start, form\_submit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Switched off |
| purchase | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Never from a browser. Opening the test invoice for E sends one from the feed, seen in DebugView only |
| refund | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Feed only |
| bid\_refused | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | See extra check 9 |
| first\_visit | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | Automatic. Marked \_fv=1 on the first page\_view, not a separate request. F: at F4 |
| session\_start | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | Automatic, marked \_ss=1. D is 1: the live room no longer starts a second visitor and session |
| user\_engagement | any | any | any | any | any | after F4 | any | any | 0 | any | Automatic, sent on leaving a page. The number depends on timing, so do not count it. I must be 0 |
| Other vendors. Zero means it must not fire |   |   |   |   |   |   |   |   |   |   |   |
| Request | A | B | C | D | E | F | G | H | I | J | Note |
| Google Ads remarketing | 6 | 3 | 1 | 2 | 3 | 2 | 3 | 3 | 0 | 0 | One per page load with marketing allowed |
| Meta PageView | 6 | 3 | 1 | 2 | 3 | 2 | 3 | 3 | 0 | 0 | One per page load with marketing allowed |
| Meta ViewContent | 2 | 1 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | Lot pages. contents holds id, quantity and price only |
| Meta CompleteRegistration | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | At B8 |
| Pinterest page visit | 6 | 3 | 1 | 2 | 3 | 2 | 3 | 3 | 0 | 0 | One per page load with marketing allowed |
| LensTrail replay | 0 | 2 | 1 | 0 | 3 | 0 | 1 | 0 | 0 | 1 | Bidding site only, one per page load with analytics allowed |
| Google Ads conversion | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | None. All conversions come from GA4 |
| For comparison: what Kai captured on 8 December, version 87 |   |   |   |   |   |   |   |   |   |   |   |
| Request | A | B | C | D | E | F | G | H | I | J | What the difference is |
| page\_view | 12 | 16 | 10 | 5 | 12 | 6 | 4 | 3 | 4 | 4 | Counted twice on the bidding site, once per gallery image, and before consent in F and I |
| purchase | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | Once more on the reload |
| valuation\_request | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Sent under a name GA4 discards |
| form\_start, form\_submit | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |   |
| Google Ads, all | 6 | 4 | 1 | 2 | 5 | 4 | 3 | 4 | 3 | 3 | F, I and J broke rules 1 and 2 |
| Meta, all | 8 | 5 | 3 | 2 | 3 | 5 | 4 | 3 | 4 | 4 | The same |
| Pinterest, all | 6 | 3 | 1 | 2 | 3 | 4 | 3 | 3 | 3 | 3 | The same |
| LensTrail | 0 | 2 | 1 | 0 | 3 | 0 | 1 | 0 | 0 | 1 |   |
| Extra checks: things the ten journeys do not cover |   |   |   |   |   |   |   |   |   |   |   |
| Check | Do this |   |   |   |   |   |   |   |   |   | Pass |
| 1. Staff | Sign in through single sign-on, walk journey A |   |   |   |   |   |   |   |   |   | No request to any of the five vendors |
| 2. Saleroom tablet | Signed in as clerk, enter a phone bid, then open the live room |   |   |   |   |   |   |   |   |   | No request to any vendor. The bid record has no GA IDs |
| 3. US visitor opts out of everything | Use "Your privacy choices", refuse both, then walk A1 to A4 |   |   |   |   |   |   |   |   |   | Nothing after the page reloads |
| 4. US visitor opts out, then joins live | As 3, then Join live |   |   |   |   |   |   |   |   |   | Nothing in the live room |
| 5. London visitor in the live room | Open carrowpell.salebridge.live/sale/2703 in a fresh profile |   |   |   |   |   |   |   |   |   | Banner shown. Nothing sent until accepted |
| 6. Analytics yes, marketing no, from Paris | Accept analytics only, then walk I3 to I5 |   |   |   |   |   |   |   |   |   | GA4: 3 page\_view (the page where the choice is made, I3, I4), 1 view\_item\_list, 1 view\_item. Google Ads, Meta, Pinterest: 0 |
| 7. London visitor accepts on a lot page | Open a lot page, then accept |   |   |   |   |   |   |   |   |   | 1 page\_view, then 1 view\_item |
| 8. Old confirmation link | Open a link that still carries ?email= |   |   |   |   |   |   |   |   |   | No email= in any request |
| 9. Refused bid | Bid below the increment |   |   |   |   |   |   |   |   |   | 1 bid\_refused with reason, lot and sale. 0 bid\_placed |
| 10. Condition report | On lot 2703-001, ask for a report without having bid |   |   |   |   |   |   |   |   |   | 1 condition\_report\_request with lot\_number 2703-001 |

… (the rest is in the original file)
