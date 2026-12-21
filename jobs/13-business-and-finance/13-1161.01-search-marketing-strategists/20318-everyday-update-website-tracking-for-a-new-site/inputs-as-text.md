# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BBH\_tracking\_plan.xlsx

[Open the file](inputs/BBH_tracking_plan.xlsx) · Excel workbook, 14 KB

**Sheet: About**

| Buffalo Bend Hose &amp; Gasket: website tracking plan |   |
|---|---|
| Item | Detail |
| What this is | One row per thing we track on www.buffalobendhose.com. If it isn't in here it shouldn't be in Tag Manager. |
| GTM container | GTM-WK7B4NQ |
| GA4 live property | G-7QK3XW2LTB |
| GA4 dev property | G-0RN5VD8HJC (staging site only) |
| Event names | Lower case with underscores. Use Google's recommended event name when there is one that fits. Say what happened: phone\_click, not click\_phone\_button. |
| Parameter names | Lower case with underscores. One name per idea across every event. Branch is always 'branch' and always carries the name in the 'Report as' column of the Branches tab. |
| Tag names in GTM | Platform - Type - name. Example: GA4 - Event - phone\_click. Triggers: Click / Page / Event - what. Data layer variables: DLV - name. |
| Personal information | No visitor names, emails, phone numbers or company names in any event or parameter, in GA4 or anywhere else. |
| Status values | Live, New, Changed, Retired. Retired rows stay in the sheet with the date. |
| Change log 4/18/2023 | W. Howard. First version, GA4 set up next to Universal Analytics. |
| Change log 2/12/2024 | W. Howard. phone\_click split by branch for K. Fontenot. |
| Change log 8/5/2024 | W. Howard. Universal Analytics is shut off at Google's end. Tags still in GTM, remove when convenient. |
| Change log 1/20/2025 | M. Banks. Hotjar subscription cancelled. |
| Change log 6/2/2026 | M. Banks. PDF click tag added so we can see spec sheet names. |
| Change log 10/12/2026 | M. Banks. Reporting Needs tab added, GA4 Settings tab refreshed from Admin. |

**Sheet: Reporting Needs**

| What people need to see in GA4 after the new site is up (from the 9/29/2026 sales and marketing meeting) |   |   |   |
|---|---|---|---|
| # | Who | Need | Break it down by |
| 1 | Gregory Diaz, VP Sales | How many quote requests come in from the website | Branch, product line, new or existing customer |
| 2 | Monique Banks, Marketing | Where people give up on the quote form, and which fields give them errors | Form step, field |
| 3 | Gregory Diaz, VP Sales | Calls started from the website, including the after-hours line | Branch |
| 4 | Homer Cruz, Product Manager | Document downloads | Document type (spec sheet, SDS, catalog, form), product line, file |
| 5 | Homer Cruz, Product Manager | How many people open the Hose Assembly Builder, how many finish an assembly, and how many quote requests come out of it | Hose type |
| 6 | Homer Cruz, Product Manager | What people search for on the site, and which searches come back with nothing | Search term |
| 7 | Kimberly Fontenot, Credit | How many people leave for the online credit application | Page they left from |
| 8 | Wanda Gray, Paid Media | Quote requests and phone clicks keep counting as conversions in Google Ads, and quote requests in LinkedIn, with no gap at launch | Not needed |

**Sheet: Events**

| Events |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Event name | Status | What it tells us | Fires when | GTM tag | GTM trigger | Parameters | Key event | Sent to ads | How to test | Added | Last changed | Notes |
| page\_view | Live | Pages viewed | Every page load | GA4 - Google Tag | Initialization - All Pages | page\_location, page\_title (automatic) | No | No | Load any page, look for one page\_view in DebugView | 2023-04-18 | 2023-10-09 |   |
| generate\_lead | Live | Quote request sent | Thank-you page loads | GA4 - Event - generate\_lead | Page - Quote Thank You | form\_name, page\_location | Yes | Google Ads, LinkedIn | Send a test quote, land on /thank-you-quote/ | 2023-04-18 | 2026-03-10 | Put TEST in the company field so inside sales deletes it |
| phone\_click | Live | Visitor tapped or clicked a phone number | Click on a tel: link | GA4 - Event - phone\_click | Click - Tel Link | branch, link\_url | Yes | Google Ads | Click each number on the Contact page, check branch | 2023-04-18 | 2024-02-12 |   |
| email\_click | Live | Visitor clicked an email address | Click on a mailto: link | GA4 - Event - email\_click | Click - Mailto Link | link\_text | No | No | Click a branch email address | 2023-06-06 | 2023-06-06 |   |
| file\_download | Live | PDF opened | Click on a link ending in .pdf | GA4 - Event - file\_download PDF | Click - PDF | file\_name, link\_text | No | No | Click a spec sheet | 2026-06-02 | 2026-06-02 | GA4 also sends its own file\_download, see GA4 Settings |
| chat\_open | Live | Visitor opened live chat | Chat widget pushes chat\_open | GA4 - Event - chat\_open | Event - chat\_open | chat\_agent | Yes | No | Open the chat bubble | 2023-09-14 | 2023-09-14 |   |
| view\_search\_results | Live | Site search used | Automatic, enhanced measurement | none | none | search\_term | No | No | Search for 'camlock' | 2023-04-18 | 2023-04-18 |   |
| form\_start / form\_submit | Live | Any form touched or sent | Automatic, enhanced measurement | none | none | form\_id, form\_destination | No | No |   | 2023-04-18 | 2023-04-18 | Counts the newsletter box and the search box too. Nobody uses it. |
| scroll | Live | Reached 90% of a page | Automatic, enhanced measurement | none | none | percent\_scrolled | No | No |   | 2023-04-18 | 2023-04-18 |   |
| click | Live | Click to another website | Automatic, enhanced measurement | none | none | link\_url, link\_domain, outbound | No | No |   | 2023-04-18 | 2023-04-18 |   |
| catalog\_request | Retired | Printed catalog requested | Form on /catalog/ | removed | removed | form\_name | No | No |   | 2023-04-18 | 2024-11-01 | Printed catalog dropped 11/2024 |
| video\_play | Retired | Plant tour video played | YouTube trigger | removed | removed | video\_title | No | No |   | 2023-06-06 | 2025-03-03 | Video taken down |

**Sheet: Parameters**

| Parameters |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Parameter | Used on | Example value | Where the value comes from (GTM variable) | Registered in GA4 as | Display name in GA4 | Notes |
| branch | phone\_click | Pasadena | Lookup - Branch from Phone | Custom dimension, event scope | Branch |   |
| chat\_agent | chat\_open | Bot | DLV - chat\_agent | Custom dimension, event scope | Chat agent |   |
| form\_name | generate\_lead | quote\_request | Typed in the tag | Custom dimension, event scope | Form name |   |
| link\_url | phone\_click | tel:281-555-0117 | Click URL (built in) | Built-in dimension (Link URL) |   |   |
| link\_text | email\_click, file\_download | pasadena@buffalobendhose.com | Click Text (built in) | Built-in dimension (Link text) |   | Our own addresses only |
| file\_name | file\_download | https://www.buffalobendhose.com/wp-content/uploads/BB-HH-4100.pdf | Click URL (built in) | Built-in dimension (File name) |   |   |
| search\_term | view\_search\_results | camlock | Automatic | Built-in dimension (Search term) |   |   |

**Sheet: GA4 Settings**

| GA4 Admin settings, live property G-7QK3XW2LTB |   |   |   |   |
|---|---|---|---|---|
| Section | Setting | Set to now (10/12/2026) | Change for launch | Why |
| Property | Time zone / currency | (GMT-05:00) Chicago / US Dollar |   |   |
| Property | Industry category | Business &amp; Industrial Markets |   |   |
| Data collection | Google signals | Off |   |   |
| Data retention | Event data | 14 months |   |   |
| Data filters | Internal Traffic | Active, Exclude |   |   |
| Data stream | Stream URL | https://www.buffalobendhose.com |   |   |
| Data stream | Define internal traffic | 5 rules, one for each branch office |   |   |
| Data stream | Configure your domains | buffalobendhose.com |   |   |
| Data stream | List unwanted referrals | None |   |   |
| Data stream | Redact data | Email: on. URL query parameters: none |   |   |
| Enhanced measurement | Page views | On (page loads and browser history changes) |   |   |
| Enhanced measurement | Scrolls | On |   |   |
| Enhanced measurement | Outbound clicks | On |   |   |
| Enhanced measurement | Site search | On. Query parameters: q,s,search,query,keyword |   |   |
| Enhanced measurement | Form interactions | On |   |   |
| Enhanced measurement | Video engagement | On |   |   |
| Enhanced measurement | File downloads | On |   |   |
| Key events | generate\_lead | Key event, counted once per event |   |   |
| Key events | phone\_click | Key event, counted once per session |   |   |
| Key events | chat\_open | Key event, counted once per event |   |   |
| Custom dimensions | Branch (branch) | Event scope |   |   |
| Custom dimensions | Chat agent (chat\_agent) | Event scope |   |   |
| Custom dimensions | Form name (form\_name) | Event scope |   |   |
| Custom metrics | None | None |   |   |
| Product links | Google Ads | Linked, account 642-118-9075 |   |   |
| Product links | Search Console | Linked |   |   |

**Sheet: Branches**

| Branches and phone numbers (checked with branch managers 10/8/2026) |   |   |   |   |
|---|---|---|---|---|
| Code | Report as | Address | Phone | Notes |
| HOU | Houston | 8811 Clinton Dr, Houston, TX 77029 | 713-555-0142 | Main office |
| PAS | Pasadena | 2140 Shaver St, Pasadena, TX 77502 | 281-555-0117 |   |
| BAY | Baytown | 5306 Decker Dr, Baytown, TX 77520 | 281-555-0163 | New number since 6/2026. Was 281-555-0129, now disconnected. |
| FRE | Freeport | 1017 W 2nd St, Freeport, TX 77541 | 979-555-0108 | Opened 9/2025 |
| BMT | Beaumont | 3975 Cardinal Dr, Beaumont, TX 77705 | 409-555-0135 |   |
| ANY | No Preference |   |   | Quote form choice only, 'Closest branch / not sure' |
|   | Toll-Free | Inside sales, Houston | 800-555-0199 | In the site header |
|   | After Hours | On-call driver, all branches | 713-555-0186 | 24-hour emergency hose line |

## GA4\_event\_counts\_Jan-Sep\_2026.csv

[Open the file](inputs/GA4_event_counts_Jan-Sep_2026.csv) · CSV table, 4 KB

| # ---------------------------------------- |   |   |   |
|---|---|---|---|
| # Buffalo Bend Hose &amp; Gasket - GA4 live |   |   |   |
| # Explore: Events by month |   |   |   |
| # 20260101-20260930 |   |   |   |
| # ---------------------------------------- |   |   |   |
| Month | Event name | Event count | Total users |
| 202601 | page\_view | 25990 | 7204 |
| 202601 | user\_engagement | 18768 | 5115 |
| 202601 | session\_start | 9120 | 7193 |
| 202601 | scroll | 8599 | 3170 |
| 202601 | first\_visit | 6019 | 5974 |
| 202601 | view\_search\_results | 1422 | 803 |
| 202601 | form\_start | 1088 | 848 |
| 202601 | file\_download | 637 | 374 |
| 202601 | click | 559 | 429 |
| 202601 | form\_submit | 476 | 401 |
| 202601 | phone\_click | 361 | 283 |
| 202601 | generate\_lead | 163 | 144 |
| 202601 | chat\_open | 95 | 81 |
| 202601 | email\_click | 69 | 58 |
| 202602 | page\_view | 26129 | 7144 |
| 202602 | user\_engagement | 18599 | 5072 |
| 202602 | session\_start | 9044 | 7133 |
| 202602 | scroll | 8146 | 3143 |
| 202602 | first\_visit | 5969 | 5924 |
| 202602 | view\_search\_results | 1430 | 796 |
| 202602 | form\_start | 1046 | 841 |
| 202602 | file\_download | 640 | 371 |
| 202602 | click | 559 | 425 |
| 202602 | form\_submit | 475 | 398 |
| 202602 | phone\_click | 330 | 280 |
| 202602 | generate\_lead | 145 | 143 |
| 202602 | chat\_open | 98 | 80 |
| 202602 | email\_click | 71 | 58 |
| 202603 | page\_view | 47840 | 7798 |
| 202603 | user\_engagement | 21010 | 5537 |
| 202603 | session\_start | 9871 | 7787 |
| 202603 | scroll | 9208 | 3431 |
| 202603 | first\_visit | 6515 | 6466 |
| 202603 | view\_search\_results | 1588 | 869 |
| 202603 | form\_start | 1177 | 918 |
| 202603 | file\_download | 689 | 405 |
| 202603 | click | 589 | 464 |
| 202603 | form\_submit | 502 | 434 |
| 202603 | phone\_click | 389 | 306 |
| 202603 | generate\_lead | 159 | 156 |
| 202603 | chat\_open | 96 | 88 |
| 202603 | email\_click | 80 | 63 |
| 202604 | page\_view | 54502 | 7519 |
| 202604 | user\_engagement | 19607 | 5338 |
| 202604 | session\_start | 9518 | 7508 |
| 202604 | scroll | 8960 | 3308 |
| 202604 | first\_visit | 6282 | 6234 |
| 202604 | view\_search\_results | 1509 | 838 |
| 202604 | form\_start | 1110 | 885 |
| 202604 | file\_download | 680 | 390 |
| 202604 | click | 593 | 447 |
| 202604 | form\_submit | 484 | 419 |
| 202604 | phone\_click | 362 | 295 |
| 202604 | generate\_lead | 164 | 150 |

… (73 more rows in the original file)

## GTM-WK7B4NQ\_workspace\_export.json

[Open the file](inputs/GTM-WK7B4NQ_workspace_export.json) · JSON data, 63 KB

```
{
    "exportFormatVersion": 2,
    "exportTime": "2026-10-13 20:22:08",
    "containerVersion": {
        "path": "accounts/4703318826/containers/31846207/versions/0",
        "accountId": "4703318826",
        "containerId": "31846207",
        "containerVersionId": "0",
        "container": {
            "path": "accounts/4703318826/containers/31846207",
            "accountId": "4703318826",
            "containerId": "31846207",
            "name": "www.buffalobendhose.com",
            "publicId": "GTM-WK7B4NQ",
            "usageContext": [
                "WEB"
            ],
            "fingerprint": "1682540911275",
            "tagManagerUrl": "https://tagmanager.google.com/#/container/accounts/4703318826/containers/31846207/workspaces?apiLink=container",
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
                "GTM-WK7B4NQ"
            ]
        },
        "tag": [
            {
                "accountId": "4703318826",
                "containerId": "31846207",
                "tagId": "8",
                "name": "UA - Pageview",
                "type": "ua",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "overrideGaSettings",
                        "value": "false"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "trackType",
                        "value": "TRACK_PAGEVIEW"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "gaSettings",
                        "value": "{{GA Settings}}"
                    }
                ],
                "fingerprint": "1773291037704",
                "firingTriggerId": [
                    "2147479553"
                ],
                "parentFolderId": "2",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "4703318826",
                "containerId": "31846207",
                "tagId": "11",
                "name": "UA - Event - Quote Button",
                "type": "ua",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "nonInteraction",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "overrideGaSettings",
                        "value": "false"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventCategory",
                        "value": "Quote"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "trackType",
                        "value": "TRACK_EVENT"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "gaSettings",
                        "value": "{{GA Settings}}"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventAction",
                        "value": "click"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventLabel",
                        "value": "{{Page Path}}"
                    }
                ],
                "fingerprint": "1773352417417",
                "firingTriggerId": [
                    "24"
                ],
                "parentFolderId": "2",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "4703318826",
                "containerId": "31846207",
                "tagId": "12",
                "name": "UA - Event - Phone Click",
                "type": "ua",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "nonInteraction",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "overrideGaSettings",
                        "value": "false"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventCategory",
                        "value": "Phone"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "trackType",
                        "value": "TRACK_EVENT"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "gaSettings",
                        "value": "{{GA Settings}}"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventAction",
                        "value": "click"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventLabel",
                        "value": "{{Click URL}}"
                    }
                ],
                "fingerprint": "1773413797130",
                "firingTriggerId": [
                    "23"
                ],
                "parentFolderId": "2",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "4703318826",
                "containerId": "31846207",
                "tagId": "13",
                "name": "UA - Event - Quote Submit",
                "type": "ua",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "nonInteraction",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "overrideGaSettings",
                        "value": "false"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventCategory",
                        "value": "Quote"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "trackType",
                        "value": "TRACK_EVENT"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "gaSettings",
                        "value": "{{GA Settings}}"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventAction",
                        "value": "submit"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventLabel",
                        "value": "{{DLV - quote_type}}"
                    }
                ],
                "fingerprint": "1773475176843",
                "firingTriggerId": [
                    "21"
                ],
                "parentFolderId": "2",
                "tagFiringOption": "ONCE_PER_EVENT",
                "paused": true,
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "4703318826",
                "containerId": "31846207",
                "tagId": "30",
                "name": "Google Ads - Conversion Linker",
                "type": "gclidw",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "enableCrossDomain",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "enableUrlPassthrough",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "enableCookieOverrides",
                        "value": "false"
                    }
                ],
                "fingerprint": "1773536556556",
                "firingTriggerId": [
                    "2147479553"
                ],
                "parentFolderId": "3",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "4703318826",
                "containerId": "31846207",
                "tagId": "31",
                "name": "Google Ads - Conversion - Quote Request",
                "type": "awct",
                "parameter": [
                    {
                        "type": "BOOLEAN",
                        "key": "enableNewCustomerReporting",
                        "value": "false"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "enableConversionLinker",
                        "value": "true"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "enableProductReporting",
                        "value": "false"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "conversionCookiePrefix",
                        "value": "_gcl"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "enableShippingData",
                        "value": "false"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "conversionId",
                        "value": "{{Const - Google Ads ID}}"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "conversionLabel",
                        "value": "kR4pCMv7w9IZENXWn4Yn"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "rdp",
                        "value": "false"
                    }
                ],
                "fingerprint": "1773597936269",
                "firingTriggerId": [
                    "21"
                ],
                "parentFolderId": "3",
                "tagFiringOption": "ONCE_PER_EVENT",
                "notes": "W. Gray - primary conversion, bidding runs on this",

… (the rest is in the original file)
```

## New\_site\_data\_layer\_notes.docx

[Open the file](inputs/New_site_data_layer_notes.docx) · Word document, 39 KB

Omar Le, Web Development. October 13, 2026. Matches staging build 0.9.4. Front-end code is frozen for the November 2 launch.

#### Basics

- Staging is https://staging.buffalobendhose.com. Live will be https://www.buffalobendhose.com. Page paths are the same on both.

- Same Tag Manager container as today, GTM-WK7B4NQ, in the head of every page. Nothing from Google is hard-coded in the templates.

- Every page is a normal page load. The quote form and the builder change steps in place and the URL does not change.

- The cookie notice is the same as today's: it informs only, and it does not block or change any tags.

#### What is not coming over from the old site

- /thank-you-quote/. The new form shows its confirmation on the same page. The old address redirects to /request-a-quote/.

- Live chat. The vendor contract ends October 31.

- The btn-quote class, and quote_type in the data layer.

- PDFs under /wp-content/uploads/. They are now under /docs/, see below.

#### Page data, every page

Pushed above the Tag Manager snippet. product_line is there only on product pages.

> dataLayer.push({  
> page: { type: 'product', product_line: 'hydraulic-hose', sku: 'BB-HH-4100' }  
> });

page.type is one of home, product, category, branches, quote, builder, search, account, article.

#### Quote form, /request-a-quote/

Three steps: 1 items, 2 application, 3 contact.

| event             | Pushed when                                                                                      | Carries                                        |
|-------------------|--------------------------------------------------------------------------------------------------|------------------------------------------------|
| quoteStart        | First field touched. Once per page load.                                                         | quote.source                                   |
| quoteStepComplete | Next is pressed and the step passes its checks. Steps 1 and 2 only; step 3 ends in quoteSuccess. | quote.step, quote.step_name                    |
| quoteError        | A field fails its check. One push per field.                                                     | quote.step, quote.step_name, quote.error_field |
| quoteSuccess      | Server has accepted the request and returned a quote number. Once per request.                   | quote.\* and contact.\*, see sample            |

> dataLayer.push({  
> event: 'quoteStepComplete',  
> quote: { step: 1, step_name: 'items' }  
> });
>
> dataLayer.push({  
> event: 'quoteError',  
> quote: { step: 2, step_name: 'application', error_field: 'working_pressure' }  
> });
>
> dataLayer.push({  
> event: 'quoteSuccess',  
> quote: {  
> id: 'Q26-104417',  
> product_line: 'hydraulic-hose', // line of the first item  
> branch_code: 'PAS',  
> customer_type: 'existing', // new \| existing  
> line_count: 3,  
> source: 'form' // form \| builder  
> },  
> contact: {  
> email: 'buyer@example.com',  
> phone: '2815550150',  
> company: 'Example Fabrication'  
> }  
> });

contact.\* is for the CRM connector, which reads it off the page. It is not meant for Google or LinkedIn.

branch_code is HOU, PAS, BAY, FRE, BMT or ANY. ANY is the "Closest branch / not sure" choice.

error_field is the field's name attribute, so you can read the full list off the saved quote page.

#### Hose Assembly Builder, /hose-builder/

| event              | Pushed when                                                                                                | Carries                                  |
|--------------------|------------------------------------------------------------------------------------------------------------|------------------------------------------|
| builderOpen        | Builder has loaded. Once per page load.                                                                    | nothing                                  |
| builderComplete    | Visitor reaches the finished assembly screen.                                                              | builder.hose_type, builder.assembly_code |
| builderSendToQuote | Add to quote is pressed. Opens the quote form with the assembly filled in and quote.source set to builder. | builder.hose_type, builder.assembly_code |

> dataLayer.push({  
> event: 'builderComplete',  
> builder: { hose_type: 'chemical-hose', assembly_code: 'CH-1.5-316CAM-25FT' }  
> });

hose_type uses the product line slugs: hydraulic-hose, industrial-hose or chemical-hose.

#### Site search, /search/

The address is /search/?kw=camlock. One push once the results are on the page:

> dataLayer.push({  
> event: 'searchResults',  
> search: { term: 'camlock', results_count: 38 }  
> });

results_count is 0 when nothing is found.

#### Product line slugs

The same six slugs are used in page data, the quote form, the builder and the document folders.

| Slug               | Shown on site as          |
|--------------------|---------------------------|
| hydraulic-hose     | Hydraulic Hose            |
| industrial-hose    | Industrial Hose           |
| chemical-hose      | Chemical & Composite Hose |
| gaskets            | Gaskets & Sheet           |
| fittings-couplings | Fittings & Couplings      |
| expansion-joints   | Expansion Joints          |

#### Links with no data layer push

These are plain links, so they need click triggers. Many have an icon or a span inside the link.

| Link               | Format                                         | Notes                                                                                                    |
|--------------------|------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| Phone              | tel:+17135550142                               | Always +1 and ten digits, no dashes                                                                      |
| Email              | mailto:pasadena@buffalobendhose.com            | Branches page only                                                                                       |
| Spec sheets        | /docs/spec/{product line}/{file}.pdf?v=3       | Version number on every document link. Opens in a new tab.                                               |
| Safety data sheets | /docs/sds/{product line}/{file}.pdf?v=1        |                                                                                                          |
| Catalogs           | /docs/catalog/{file}.pdf?v=2                   | No product line folder                                                                                   |
| Forms              | /docs/forms/{file}?v=1                         | No product line folder. PDF, plus one .xlsx (the RFQ template).                                          |
| Credit application | https://apply.tradelinecredit.com/bbh/?src=web | Outside vendor. In the footer of every page and on /open-an-account/. We cannot put tags on their pages. |

#### Saved pages

I saved three staging pages as plain HTML: a product page, the branches page and the quote form. Header and footer are the same across the site. The scripts and images are stripped out, so use them for links, names and attributes.

## staging\_branches\_page.html

[Open the file](inputs/staging_branches_page.html) · web page, 7 KB

```
Branches | Buffalo Bend Hose & Gasket 

        800-555-0199   Branches  Open an Account 

     Buffalo Bend Hose & Gasket   Hydraulic  Industrial  Chemical  Gaskets  Fittings  Expansion Joints  Hose Builder  
      Search  

 Branches

 Five counters with stock, crimping and gasket cutting on site.

   Houston

   8811 Clinton Dr, Houston, TX 77029
Monday to Friday 6:30 am to 5:30 pm, Sat 8 to noon

        713-555-0142      houston@buffalobendhose.com 

   Pasadena

   2140 Shaver St, Pasadena, TX 77502
Monday to Friday 7 am to 5 pm

        281-555-0117      pasadena@buffalobendhose.com 

   Baytown

   5306 Decker Dr, Baytown, TX 77520
Monday to Friday 7 am to 5 pm

        281-555-0163      baytown@buffalobendhose.com 

   Freeport

   1017 W 2nd St, Freeport, TX 77541
Monday to Friday 7 am to 5 pm

        979-555-0108      freeport@buffalobendhose.com 

   Beaumont

   3975 Cardinal Dr, Beaumont, TX 77705
Monday to Friday 7 am to 5 pm

        409-555-0135      beaumont@buffalobendhose.com 

        Hose down after hours? 713-555-0186, 24 hours  

        2026 Catalog (PDF)       RFQ Template (Excel)   Apply for Credit  Terms (PDF) 

      Sign up  
   © 2026 Buffalo Bend Hose & Gasket, 8811 Clinton Dr, Houston, TX 77029
```

## staging\_product\_page.html

[Open the file](inputs/staging_product_page.html) · web page, 6 KB

```
BB-HH-4100 Two-Wire Hydraulic Hose | Buffalo Bend Hose & Gasket 

        800-555-0199   Branches  Open an Account 

     Buffalo Bend Hose & Gasket   Hydraulic  Industrial  Chemical  Gaskets  Fittings  Expansion Joints  Hose Builder  
      Search  

  Home  /  Hydraulic Hose  / BB-HH-4100

 BB-HH-4100 Two-Wire Braid Hydraulic Hose

 Two-wire braid hose meeting SAE 100R2 for high-pressure hydraulic lines on cranes, presses and mobile equipment. Cut and crimped to length at all five branches.

  Request a Quote   Build an Assembly 

   Documents

          Spec sheet, BB-HH-4100  

          Crimp chart, BB-HH series  

          Matching JIC swivel fittings  

          Safety data sheet, assembly lube  

   Sizes

      Part number  Inside diameter  Working pressure (psi)  Min. bend radius (in) 

      BB-HH-4100-04  1/4"  5,800  3.9 

      BB-HH-4100-06  3/8"  4,800  5.0 

      BB-HH-4100-08  1/2"  4,000  7.0 

      BB-HH-4100-10  5/8"  3,625  7.9 

      BB-HH-4100-12  3/4"  3,125  9.4 

      BB-HH-4100-16  1"  2,400  11.8 

      BB-HH-4100-20  1-1/4"  1,825  16.5 

      BB-HH-4100-24  1-1/2"  1,300  19.7 

      BB-HH-4100-32  2"  1,175  24.8 

 Need it today?  Call the Houston counter at  713-555-0142  .

        Hose down after hours? 713-555-0186, 24 hours  

        2026 Catalog (PDF)       RFQ Template (Excel)   Apply for Credit  Terms (PDF) 

      Sign up  
   © 2026 Buffalo Bend Hose & Gasket, 8811 Clinton Dr, Houston, TX 77029
```

## staging\_quote\_page.html

[Open the file](inputs/staging_quote_page.html) · web page, 7 KB

```
Request a Quote | Buffalo Bend Hose & Gasket 

        800-555-0199   Branches  Open an Account 

     Buffalo Bend Hose & Gasket   Hydraulic  Industrial  Chemical  Gaskets  Fittings  Expansion Joints  Hose Builder  
      Search  

 Request a Quote

 Most quotes go out the same business day.

    Step 1 of 3: Items 
     Product line   Choose one  Hydraulic Hose  Industrial Hose  Chemical & Composite Hose  Gaskets & Sheet  Fittings & Couplings  Expansion Joints  
     Part number or description  
     Quantity  
      Add another item   Next 

    Step 2 of 3: Application 
     What runs through it  
     Working pressure (psi)  
     Highest temperature (°F)  
     Drawing, if you have one (PDF or DXF, 10 MB)  
     Need by  
      Back   Next 

    Step 3 of 3: Contact 
     Name  
     Company  
     Email  
     Phone  
     Pickup or delivery branch   Choose one  Houston  Pasadena  Baytown  Freeport  Beaumont  Closest branch / not sure  
     Do you already have an account with us?
  Yes   No

      Back   Send Request 

   Got it. Your quote number is   .

   We will call or email you. If it is urgent,  call 800-555-0199 .

        Hose down after hours? 713-555-0186, 24 hours  

        2026 Catalog (PDF)       RFQ Template (Excel)   Apply for Credit  Terms (PDF) 

      Sign up  
   © 2026 Buffalo Bend Hose & Gasket, 8811 Clinton Dr, Houston, TX 77029
```
