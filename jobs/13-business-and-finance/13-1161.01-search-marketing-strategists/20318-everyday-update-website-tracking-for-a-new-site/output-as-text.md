# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BBH\_tracking\_plan.xlsx

[Open the file](output/BBH_tracking_plan.xlsx) · Excel workbook, 19 KB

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
| Change log 10/21/2026 | A. Ward. New site, launch 11/2/2026. Quote form, Hose Assembly Builder, site search and credit application events added; phone\_click, file\_download and generate\_lead rebuilt for the new pages. Removed from GTM: Universal Analytics, Hotjar, chat, and the Lamplight page view tag that doubled … |

**Sheet: Reporting Needs**

| What people need to see in GA4 after the new site is up (from the 9/29/2026 sales and marketing meeting) |   |   |   |   |
|---|---|---|---|---|
| # | Who | Need | Break it down by | Where to find it in GA4 after launch |
| 1 | Gregory Diaz, VP Sales | How many quote requests come in from the website | Branch, product line, new or existing customer | generate\_lead by Branch, Product line and Customer type. Product line is the first item on the quote. |
| 2 | Monique Banks, Marketing | Where people give up on the quote form, and which fields give them errors | Form step, field | Funnel: quote\_start, quote\_step\_complete (Form step 1-items), quote\_step\_complete (2-application), generate\_lead. The drop between two steps is where people gave up. Errors: quote\_error by Form step and Error field. |
| 3 | Gregory Diaz, VP Sales | Calls started from the website, including the after-hours line | Branch | phone\_click by Branch. The emergency line is 'After Hours', the header number is 'Toll-Free'. |
| 4 | Homer Cruz, Product Manager | Document downloads | Document type (spec sheet, SDS, catalog, form), product line, file | file\_download by Document type, Product line and File name. Catalogs and forms have no product line and show as (not set). |
| 5 | Homer Cruz, Product Manager | How many people open the Hose Assembly Builder, how many finish an assembly, and how many quote requests come out of it | Hose type | Total users of builder\_open, then builder\_complete, then generate\_lead where Quote source is builder. Hose type is under Product line. Not covered: opens by hose type, because the site does not send a hose type until the assembly is finished. |
| 6 | Homer Cruz, Product Manager | What people search for on the site, and which searches come back with nothing | Search term | view\_search\_results by Search term. For searches with no results, filter Search results count to exactly 0. |
| 7 | Kimberly Fontenot, Credit | How many people leave for the online credit application | Page they left from | credit\_application\_click by Page path. |
| 8 | Wanda Gray, Paid Media | Quote requests and phone clicks keep counting as conversions in Google Ads, and quote requests in LinkedIn, with no gap at launch | Not needed | Nothing to do in GA4. The three Google Ads and LinkedIn conversion tags fire on the same triggers as generate\_lead and phone\_click, with the same conversion IDs as today. |

**Sheet: Events**

| Events |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Event name | Status | What it tells us | Fires when | GTM tag | GTM trigger | Parameters | Key event | Sent to ads | How to test | Added | Last changed | Notes |
| page\_view | Changed | Pages viewed | Every page load | GA4 - Google Tag | Initialization - All Pages | page\_location, page\_title (automatic) | No | No | Load any page, look for exactly one page\_view in DebugView. From staging, every event shows in the dev property G-0RN5VD8HJC. | 2023-04-18 | 2026-11-02 | Counted twice from 3/10/2026 to launch. An agency tag, LDM - GA4 Pageview - All Pages, sent a second one. Tag removed. Halve April to September to compare with later months. |
| generate\_lead | Changed | Quote request sent | Server accepts the quote request and returns a quote number (quoteSuccess) | GA4 - Event - generate\_lead | Event - quoteSuccess | form\_name, page\_location, branch, product\_line, customer\_type, quote\_source | Yes | Google Ads, LinkedIn | Send a test quote for Pasadena, hydraulic hose, existing customer. One generate\_lead with branch Pasadena, product\_line hydraulic-hose, customer\_type existing, quote\_source form. In GTM Preview these fire once each on the same quoteSuccess: Google Ads - Conversion - Quote Request, LinkedIn - … | 2023-04-18 | 2026-11-02 | Put TEST in the company field so inside sales deletes it. The ad tags use their live IDs on staging, so test in a private window that did not come from an ad. product\_line is the first item on the quote. page\_location is now /request-a-quote/, not /thank-you-quote/. |
| quote\_start | New | Visitor started the quote form | First field touched, once per page load (quoteStart) | GA4 - Event - quote\_start | Event - quoteStart | quote\_source | No | No | Open the quote form, type in one field. One quote\_start with quote\_source form. | 2026-11-02 | 2026-11-02 |   |
| quote\_step\_complete | New | Visitor finished step 1 or 2 of the quote form | Next is pressed and the step passes its checks (quoteStepComplete) | GA4 - Event - quote\_step\_complete | Event - quoteStepComplete | form\_step | No | No | Finish steps 1 and 2. Two events: form\_step 1-items, then 2-application. | 2026-11-02 | 2026-11-02 | Step 3 has no event of its own. It ends in generate\_lead. |
| quote\_error | New | A quote form field failed its check | One per field that fails (quoteError) | GA4 - Event - quote\_error | Event - quoteError | form\_step, error\_field | No | No | On step 2 leave Working pressure empty, fill in the rest and press Next. One quote\_error with form\_step 2-application, error\_field working\_pressure. | 2026-11-02 | 2026-11-02 | Sends the name of the field, never what the visitor typed. |
| builder\_open | New | Hose Assembly Builder opened | Builder has loaded, once per page load (builderOpen) | GA4 - Event - builder\_open | Event - builderOpen | none | No | No | Open /hose-builder/. One builder\_open. | 2026-11-02 | 2026-11-02 | The site does not send a hose type here, so opens cannot be split by hose type. |
| builder\_complete | New | Visitor finished an assembly | Finished assembly screen (builderComplete) | GA4 - Event - builder\_complete | Event - builderComplete | product\_line | No | No | Finish a chemical hose assembly. One builder\_complete with product\_line chemical-hose. | 2026-11-02 | 2026-11-02 | product\_line carries the hose type, which uses the same slugs. |
| builder\_add\_to\_quote | New | Visitor sent an assembly to the quote form | Add to quote is pressed (builderSendToQuote) | GA4 - Event - builder\_add\_to\_quote | Event - builderSendToQuote | product\_line | No | No | Press Add to quote on the same assembly. One builder\_add\_to\_quote with product\_line chemical-hose. | 2026-11-02 | 2026-11-02 | Not a quote request. Those are generate\_lead with quote\_source builder. |
| phone\_click | Changed | Visitor tapped or clicked a phone number | Click on a tel: link | GA4 - Event - phone\_click | Click - Tel Link | branch, link\_url | Yes | Google Ads | Click all seven numbers on the Branches page. branch should read Toll-Free (header), Houston, Pasadena, Baytown, Freeport, Beaumont, After Hours (footer). 'Other' means a number is missing from the lookup. Google Ads - Conversion - Phone Click fires once per click. | 2023-04-18 | 2026-11-02 | Lookup rewritten for the new link format (tel:+1...). New Baytown number; Freeport and After Hours added. On the old site those three were not in the lookup, so any clicks on them were reported as Other. |
| email\_click | Live | Visitor clicked an email address | Click on a mailto: link | GA4 - Event - email\_click | Click - Mailto Link | link\_text | No | No | Click a branch email address | 2023-06-06 | 2023-06-06 |   |
| file\_download | Changed | Document opened (PDF or Excel) | Click on a link to /docs/spec/, /docs/sds/, /docs/catalog/ or /docs/forms/ | GA4 - Event - file\_download | Click - Document Link | file\_name, document\_type, product\_line, link\_text | No | No | On the BB-HH-4100 page click the JIC swivel sheet: file\_name BB-FC-JIC-swivel.pdf, document\_type spec sheet, product\_line fittings-couplings. Then the assembly lube safety data sheet (SDS), and the catalog (catalog) and RFQ template (form) in the footer. Exactly one file\_download per click. | 2026-06-02 | 2026-11-02 | Counted twice from 6/2/2026 to launch: GA4's automatic File downloads and our own tag both sent it. Automatic one goes off, see GA4 Settings. Halve June to September to compare with later months. |
| view\_search\_results | Changed | Site search used | Search results are on the page (searchResults) | GA4 - Event - view\_search\_results | Event - searchResults | search\_term, results\_count | No | No | Search for 'camlock': one event, search\_term camlock, results\_count above 0. Search for 'zzzz': results\_count 0. | 2023-04-18 | 2026-11-02 | Was automatic. The new site uses ?kw=, which GA4 does not look for, and the automatic event cannot tell us about empty searches. Automatic one goes off, see GA4 Settings. |
| credit\_application\_click | New | Visitor left for the online credit application | Click on a link to apply.tradelinecredit.com/bbh/ | GA4 - Event - credit\_application\_click | Click - Credit Application | page\_location (automatic) | No | No | Click Apply for Credit in the footer, and the link on /open-an-account/. One event each. | 2026-11-02 | 2026-11-02 | Counts people leaving, not applications finished: we cannot put tags on the vendor's pages. |
| form\_start / form\_submit | Live | Any form touched or sent | Automatic, enhanced measurement | none | none | form\_id, form\_destination | No | No |   | 2023-04-18 | 2023-04-18 | Counts the newsletter box and the search box too. Nobody uses it. It will also pick up the new quote form, so do not use it for quotes: use quote\_start and generate\_lead. |
| scroll | Live | Reached 90% of a page | Automatic, enhanced measurement | none | none | percent\_scrolled | No | No |   | 2023-04-18 | 2023-04-18 |   |
| click | Live | Click to another website | Automatic, enhanced measurement | none | none | link\_url, link\_domain, outbound | No | No |   | 2023-04-18 | 2023-04-18 | Also fires on the credit application link. Use credit\_application\_click for that count. |
| chat\_open | Retired | Visitor opened live chat | Chat widget pushes chat\_open | removed | removed | chat\_agent | No | No |   | 2023-09-14 | 2026-11-02 | Chat vendor contract ends 10/31/2026. Not on the new site. |
| catalog\_request | Retired | Printed catalog requested | Form on /catalog/ | removed | removed | form\_name | No | No |   | 2023-04-18 | 2024-11-01 | Printed catalog dropped 11/2024 |
| video\_play | Retired | Plant tour video played | YouTube trigger | removed | removed | video\_title | No | No |   | 2023-06-06 | 2025-03-03 | Video taken down |

**Sheet: Parameters**

| Parameters |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Parameter | Used on | Example value | Where the value comes from (GTM variable) | Registered in GA4 as | Display name in GA4 | Notes |
| branch | phone\_click, generate\_lead | Pasadena | phone\_click: Lookup - Branch from Phone<br>generate\_lead: Lookup - Branch from Code | Custom dimension, event scope | Branch | Names from the Branches tab. 'Other' means a number or code that is not in the lookup. |
| product\_line | generate\_lead, file\_download, builder\_complete, builder\_add\_to\_quote | hydraulic-hose | generate\_lead: DLV - quote.product\_line<br>file\_download: Lookup - Document Product Line<br>builder events: DLV - builder.hose\_type | Custom dimension, event scope. New, see GA4 Settings | Product line | The site's six slugs. For a document it is the folder the file is in, not the page it was clicked on. Catalogs and forms have none and show as (not set). |
| customer\_type | generate\_lead | existing | DLV - quote.customer\_type | Custom dimension, event scope. New, see GA4 Settings | Customer type | new or existing. (not set) if the visitor skips the question. |
| quote\_source | generate\_lead, quote\_start | builder | DLV - quote.source | Custom dimension, event scope. New, see GA4 Settings | Quote source | form or builder. builder means the quote came out of the Hose Assembly Builder. |
| form\_step | quote\_step\_complete, quote\_error | 2-application | DLV - quote.step and DLV - quote.step\_name, joined in the tag | Custom dimension, event scope. New, see GA4 Settings | Form step | 1-items, 2-application, 3-contact |
| error\_field | quote\_error | working\_pressure | DLV - quote.error\_field | Custom dimension, event scope. New, see GA4 Settings | Error field | Field names only: product\_line, part\_number, quantity, media, working\_pressure, temperature, drawing\_upload, need\_by, full\_name, company, email, phone, branch\_code, customer\_type |
| document\_type | file\_download | spec sheet | Lookup - Document Type | Custom dimension, event scope. New, see GA4 Settings | Document type | spec sheet, SDS, catalog or form |
| results\_count | view\_search\_results | 0 | DLV - search.results\_count | Custom dimension, event scope. New, see GA4 Settings | Search results count | Register as a dimension, not a metric, so you can filter to exactly 0. |
| form\_name | generate\_lead | quote\_request | Typed in the tag | Custom dimension, event scope | Form name |   |
| link\_url | phone\_click | tel:+12815550117 | Click URL (built in) | Built-in dimension (Link URL) |   |   |
| link\_text | email\_click, file\_download | pasadena@buffalobendhose.com | Click Text (built in) | Built-in dimension (Link text) |   | Our own addresses only |
| file\_name | file\_download | BB-HH-4100.pdf | Lookup - Document File Name | Built-in dimension (File name) |   | File name only from launch, so a new version number does not start a new row. Before launch it was the path or the full address: match on the last part. |
| search\_term | view\_search\_results | camlock | DLV - search.term | Built-in dimension (Search term) |   |   |
| chat\_agent | chat\_open | Bot | removed | Archived at launch, see GA4 Settings | Chat agent | Retired 11/2/2026 with chat\_open |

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
| Enhanced measurement | Site search | On. Query parameters: q,s,search,query,keyword | Launch morning, right after Omar publishes: turn Off. | Our own tag now sends view\_search\_results with the number of results. Do not add kw to the parameter list: that would count every search twice. Leave it on until launch, the old site needs it. |
| Enhanced measurement | Form interactions | On |   |   |
| Enhanced measurement | Video engagement | On |   |   |
| Enhanced measurement | File downloads | On | Launch morning, right after Omar publishes: turn Off. | This is the other half of the June doubling. Our own tag covers every document, PDF and Excel, and adds the document type and product line.<br>Also turn it off in the dev property if it is on there, before Omar tests, or he will see every download twice. |
| Key events | generate\_lead | Key event, counted once per event |   |   |
| Key events | phone\_click | Key event, counted once per session |   |   |
| Key events | chat\_open | Key event, counted once per event | Launch morning, right after Omar publishes: unmark as key event. | Chat is gone. Past counts stay in GA4. |
| Custom dimensions | Branch (branch) | Event scope |   |   |
| Custom dimensions | Chat agent (chat\_agent) | Event scope | Launch morning, right after Omar publishes: archive. | Chat is gone. chat\_open history stays; only the split by agent goes. |
| Custom dimensions | Form name (form\_name) | Event scope |   |   |
| Custom dimensions | Product line (product\_line) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter product\_line. | Needs 1, 4 and 5. GA4 does not fill a new dimension in for past dates, so all seven should be there before the first visitor. |
| Custom dimensions | Customer type (customer\_type) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter customer\_type. | Need 1: new or existing customer. |
| Custom dimensions | Quote source (quote\_source) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter quote\_source. | Need 5: quote requests that came out of the builder. |
| Custom dimensions | Form step (form\_step) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter form\_step. | Need 2: where people give up, and where the errors are. |
| Custom dimensions | Error field (error\_field) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter error\_field. | Need 2: which fields give errors. |
| Custom dimensions | Document type (document\_type) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter document\_type. | Need 4: spec sheet, SDS, catalog, form. |
| Custom dimensions | Search results count (results\_count) | Not set up | Before launch, by Friday 10/30: create. Scope Event, event parameter results\_count. | Need 6: filter to exactly 0 for searches that come back with nothing. Create it as a dimension, not a metric. |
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

## GTM-WK7B4NQ\_container\_import.json

[Open the file](output/GTM-WK7B4NQ_container_import.json) · JSON data, 95 KB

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
                "fingerprint": "1792596518612",
                "firingTriggerId": [
                    "109"
                ],
                "parentFolderId": "3",
                "tagFiringOption": "ONCE_PER_EVENT",
                "notes": "W. Gray - primary conversion, bidding runs on this",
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
                "tagId": "33",
                "name": "Google Ads - Conversion - Phone Click",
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
                        "value": "9sTfCNKx3toZENXWn4Yn"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "rdp",
                        "value": "false"
                    }
                ],
                "fingerprint": "1773659315982",
                "firingTriggerId": [
                    "23"
                ],
                "parentFolderId": "3",
                "tagFiringOption": "ONCE_PER_EVENT",
                "notes": "W. Gray - secondary conversion",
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
                "tagId": "52",
                "name": "GA4 - Google Tag",
                "type": "googtag",
                "parameter": [
                    {
                        "type": "TEMPLATE",
                        "key": "tagId",
                        "value": "{{Lookup - GA4 ID by Hostname}}"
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
                                        "value": "send_page_view"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "true"
                                    }
                                ]
                            }
                        ]
                    }
                ],
                "fingerprint": "1772861379713",
                "firingTriggerId": [
                    "2147479573"
                ],
                "parentFolderId": "1",
                "tagFiringOption": "ONCE_PER_EVENT",
                "notes": "Base tag. WH 4/2023, moved to Google Tag 10/2023",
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
                "tagId": "55",
                "name": "GA4 - Event - generate_lead",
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
                                        "value": "form_name"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "quote_request"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "page_location"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{Page URL}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",
                                "map": [
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameter",
                                        "value": "branch"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{Lookup - Branch from Code}}"
                                    }
                                ]
                            },
                            {
                                "type": "MAP",

… (the rest is in the original file)
```
