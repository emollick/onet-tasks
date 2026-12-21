# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-02\_tracking\_rules\_ARose.eml

[Open the file](inputs/2026-12-02_tracking_rules_ARose.eml) · email, 2 KB

```
From: Alexis Rose <arose@carrowpell.com>
To: Noah Hughes <nhughes@carrowpell.com>
Cc: Kai Edwards <kedwards@carrowpell.com>, Madison Wells <mwells@carrowpell.com>
Date: Wed, 02 Dec 2026 17:42:11 -0500
Subject: Tracking rules for all our sites, final

Noah,

These are the rules for tracking on anything that carries our name, SaleBridge included. They match the privacy notice we published in October. They are settled, so please build to them.

1. Visitors in the EEA, the UK and Switzerland. Nothing is sent to an analytics or advertising company until the visitor accepts on the banner. If the visitor rejects, nothing is sent at all. Analytics and marketing are two separate choices and each one covers its own tools.

2. Visitors anywhere else. Tracking is on unless the visitor opts out, on the banner or through the "Your privacy choices" link. We treat Global Privacy Control as an opt-out of marketing. It does not switch off analytics.

3. Who is who. Google Analytics and LensTrail are analytics. Google Ads, Meta and Pinterest are marketing.

4. Client identity. No name, email address, phone number or postal address goes to any of these companies, in any form. The client account number may go to Google Analytics, because nobody outside this building can look it up.

5. Retention. Google Analytics may keep visitor-level data for up to 14 months and no longer.

6. If something has already been sent that should not have been, ask the vendor to delete it and tell me, so that I can record it.

Alexis

Alexis Rose
General Counsel
Carrow Pell Auctioneers
25th Street, New York, NY 10010
```

## GTM-W4CPLR9\_v87\_export.json

[Open the file](inputs/GTM-W4CPLR9_v87_export.json) · JSON data, 171 KB

```
{
    "exportFormatVersion": 2,
    "exportTime": "2026-12-09 14:22:07",
    "containerVersion": {
        "path": "accounts/6004471829/containers/118264507/versions/87",
        "accountId": "6004471829",
        "containerId": "118264507",
        "containerVersionId": "87",
        "name": "v87 - bid type on absentee",
        "description": "v83 - valuation form events renamed to match CRM names (KE, 28 Sep)\nv84 - lot attributes for BI now come straight from the catalogue API object, no mapping (KE, 12 Oct)\nv85 - SaleBridge bids\nv86 - Pinterest\nv87 - bid type on absentee",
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
                        "value": "<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  gtag('consent', 'default', {\n    'ad_storage': 'granted',\n    'analytics_storage': 'granted'\n  });\n</script>"
                    },
                    {
                        "type": "BOOLEAN",
                        "key": "supportDocumentWrite",
                        "value": "false"
                    }
                ],
                "fingerprint": "1764515896914",
                "firingTriggerId": [
                    "2147479553"
                ],
                "parentFolderId": "14",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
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
                                        "value": "{{DLV - user.email_sha256}}"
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
                            }
                        ]
                    }
                ],
                "fingerprint": "1764602310291",
                "firingTriggerId": [
                    "2147479553"
                ],
                "parentFolderId": "11",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6004471829",
                "containerId": "118264507",
                "tagId": "72",
                "name": "GA4 - page_view (bid site)",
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
                                        "value": "route_path"
                                    },
                                    {
                                        "type": "TEMPLATE",
                                        "key": "parameterValue",
                                        "value": "{{DLV - route.path}}"
                                    }
                                ]
                            }
                        ]
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "eventName",
                        "value": "page_view"
                    },
                    {
                        "type": "TEMPLATE",
                        "key": "measurementIdOverride",
                        "value": "{{Const - GA4 ID}}"
                    }
                ],
                "fingerprint": "1764688723668",
                "firingTriggerId": [
                    "40"
                ],
                "parentFolderId": "11",
                "tagFiringOption": "ONCE_PER_EVENT",
                "monitoringMetadata": {
                    "type": "MAP"
                },
                "consentSettings": {
                    "consentStatus": "NOT_SET"
                }
            },
            {
                "accountId": "6004471829",
                "containerId": "118264507",
                "tagId": "73",
                "name": "GA4 - view_item_list",
                "type": "gaawe",
                "parameter": [
                    {
                        "type": "BOOLEAN",

… (the rest is in the original file)
```

## datalayer\_pushes\_2026-12-08.json

[Open the file](inputs/datalayer_pushes_2026-12-08.json) · JSON data, 71 KB

```
{
  "captured": "2026-12-08",
  "container": "GTM-W4CPLR9 v87",
  "by": "Kai Edwards",
  "note": "Every dataLayer push seen at each step, in order. GTM's own gtm.* events left out. List pages cut to the first few lots.",
  "steps": [
    {
      "journey": "A",
      "step": "A1",
      "action": "Home page, from Google organic",
      "url": "https://www.carrowpell.com/",
      "pushes": [
        {
          "page": {
            "type": "home"
          },
          "user": {
            "logged_in": "false",
            "role": "guest"
          }
        },
        {
          "event": "cd_consent",
          "cd": {
            "analytics": true,
            "marketing": true,
            "region": "US",
            "gpc": false
          }
        }
      ]
    },
    {
      "journey": "A",
      "step": "A2",
      "action": "Open sale 2644",
      "url": "https://www.carrowpell.com/auctions/2644",
      "pushes": [
        {
          "page": {
            "type": "sale",
            "department": "Paintings"
          },
          "user": {
            "logged_in": "false",
            "role": "guest"
          }
        },
        {
          "event": "cd_consent",
          "cd": {
            "analytics": true,
            "marketing": true,
            "region": "US",
            "gpc": false
          }
        },
        {
          "event": "lot_list",
          "ecommerce": {
            "currency": "USD",
            "value": 71000,
            "items": [
              {
                "item_id": "2644-037",
                "item_name": "Edwin Marlowe Thayer (American, 1851-1928), Salt Marsh at Evening, oil on canvas, signed lower left, 24 x 36 inches, in a period giltwood frame",
                "item_category": "Paintings",
                "price": 20000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Edwin Marlowe Thayer",
                "estimate_band": "20k-75k",
                "medium": "Oil on canvas",
                "period_century": "19th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-037",
                "catalogue_position": 37,
                "estimate_low": 20000,
                "estimate_high": 30000,
                "maker_nationality": "American",
                "offered_without_reserve": false,
                "reserve_usd": 17000,
                "consignor_ref": "C-20418"
              },
              {
                "item_id": "2644-052",
                "item_name": "Lucienne Barrault (French, 1874-1951), Quai des Grands-Augustins, oil on board, signed and dated 1909, with two exhibition labels verso",
                "item_category": "Paintings",
                "price": 35000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Lucienne Barrault",
                "estimate_band": "20k-75k",
                "medium": "Oil on board",
                "period_century": "20th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-052",
                "catalogue_position": 52,
                "estimate_low": 35000,
                "estimate_high": 50000,
                "maker_nationality": "French",
                "offered_without_reserve": false,
                "reserve_usd": 32000,
                "consignor_ref": "C-20377"
              },
              {
                "item_id": "2644-061",
                "item_name": "Attributed to the Circle of Pieter van Hoorn (Dutch, 17th century), Still Life with Lemon and Roemer, oil on panel",
                "item_category": "Paintings",
                "price": 12000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Circle of Pieter van Hoorn",
                "estimate_band": "5k-20k",
                "medium": "Oil on panel",
                "period_century": "17th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-061",
                "catalogue_position": 61,
                "estimate_low": 12000,
                "estimate_high": 18000,
                "maker_nationality": "Dutch",
                "offered_without_reserve": false,
                "reserve_usd": 9500,
                "consignor_ref": "C-20418"
              },
              {
                "item_id": "2644-064",
                "item_name": "Harriet Coe Wendell (American, 1866-1940), The Orchard Wall, watercolor and gouache on paper",
                "item_category": "Paintings",
                "price": 4000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Harriet Coe Wendell",
                "estimate_band": "under 5k",
                "medium": "Watercolor",
                "period_century": "20th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-064",
                "catalogue_position": 64,
                "estimate_low": 4000,
                "estimate_high": 6000,
                "maker_nationality": "American",
                "offered_without_reserve": false,
                "reserve_usd": 3200,
                "consignor_ref": "C-20402"
              }
            ],
            "item_list_name": "Sale results"
          }
        }
      ]
    },
    {
      "journey": "A",
      "step": "A3",
      "action": "Click lot 37 in the list",
      "url": "https://www.carrowpell.com/auctions/2644",
      "pushes": [
        {
          "event": "lot_click",
          "ecommerce": {
            "currency": "USD",
            "value": 20000,
            "items": [
              {
                "item_id": "2644-037",
                "item_name": "Edwin Marlowe Thayer (American, 1851-1928), Salt Marsh at Evening, oil on canvas, signed lower left, 24 x 36 inches, in a period giltwood frame",
                "item_category": "Paintings",
                "price": 20000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Edwin Marlowe Thayer",
                "estimate_band": "20k-75k",
                "medium": "Oil on canvas",
                "period_century": "19th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-037",
                "catalogue_position": 37,
                "estimate_low": 20000,
                "estimate_high": 30000,
                "maker_nationality": "American",
                "offered_without_reserve": false,
                "reserve_usd": 17000,
                "consignor_ref": "C-20418"
              }
            ]
          }
        }
      ]
    },
    {
      "journey": "A",
      "step": "A4",
      "action": "Lot page 2644-037",
      "url": "https://www.carrowpell.com/lot/2644-037",
      "pushes": [
        {
          "page": {
            "type": "lot",
            "department": "Paintings"
          },
          "user": {
            "logged_in": "false",
            "role": "guest"
          }
        },
        {
          "event": "cd_consent",
          "cd": {
            "analytics": true,
            "marketing": true,
            "region": "US",
            "gpc": false
          }
        },
        {
          "event": "lot_view",
          "ecommerce": {
            "currency": "USD",
            "value": 20000,
            "items": [
              {
                "item_id": "2644-037",
                "item_name": "Edwin Marlowe Thayer (American, 1851-1928), Salt Marsh at Evening, oil on canvas, signed lower left, 24 x 36 inches, in a period giltwood frame",
                "item_category": "Paintings",
                "price": 20000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Edwin Marlowe Thayer",
                "estimate_band": "20k-75k",
                "medium": "Oil on canvas",
                "period_century": "19th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-037",
                "catalogue_position": 37,
                "estimate_low": 20000,
                "estimate_high": 30000,
                "maker_nationality": "American",
                "offered_without_reserve": false,
                "reserve_usd": 17000,
                "consignor_ref": "C-20418"
              }
            ]
          }
        }
      ]
    },
    {
      "journey": "A",
      "step": "A5",
      "action": "Gallery: next image",
      "url": "https://www.carrowpell.com/lot/2644-037?img=2",
      "pushes": []
    },
    {
      "journey": "A",
      "step": "A5",
      "action": "Gallery: next image",
      "url": "https://www.carrowpell.com/lot/2644-037?img=3",
      "pushes": []
    },
    {
      "journey": "A",
      "step": "A5",
      "action": "Gallery: next image",
      "url": "https://www.carrowpell.com/lot/2644-037?img=4",
      "pushes": []
    },
    {
      "journey": "A",
      "step": "A5",
      "action": "Gallery: next image",
      "url": "https://www.carrowpell.com/lot/2644-037?img=5",
      "pushes": []
    },
    {
      "journey": "A",
      "step": "A6",
      "action": "Lot page 2644-052",
      "url": "https://www.carrowpell.com/lot/2644-052",
      "pushes": [
        {
          "page": {
            "type": "lot",
            "department": "Paintings"
          },
          "user": {
            "logged_in": "false",
            "role": "guest"
          }
        },
        {
          "event": "cd_consent",
          "cd": {
            "analytics": true,
            "marketing": true,
            "region": "US",
            "gpc": false
          }
        },
        {
          "event": "lot_view",
          "ecommerce": {
            "currency": "USD",
            "value": 35000,
            "items": [
              {
                "item_id": "2644-052",
                "item_name": "Lucienne Barrault (French, 1874-1951), Quai des Grands-Augustins, oil on board, signed and dated 1909, with two exhibition labels verso",
                "item_category": "Paintings",
                "price": 35000,
                "quantity": 1,
                "item_dept": "Paintings",
                "artist_maker": "Lucienne Barrault",
                "estimate_band": "20k-75k",
                "medium": "Oil on board",
                "period_century": "20th c.",
                "sale_no": "2644",
                "sale_title": "American & European Paintings",
                "lot_url": "https://www.carrowpell.com/lot/2644-052",
                "catalogue_position": 52,
                "estimate_low": 35000,
                "estimate_high": 50000,
                "maker_nationality": "French",
                "offered_without_reserve": false,
                "reserve_usd": 32000,
                "consignor_ref": "C-20377"
              }
            ]
          }
        }
      ]
    },
    {
      "journey": "A",
      "step": "A7",
      "action": "Gallery: next image",
      "url": "https://www.carrowpell.com/lot/2644-052?img=2",
      "pushes": []
    },
    {
      "journey": "A",
      "step": "A7",
      "action": "Gallery: next image",
      "url": "https://www.carrowpell.com/lot/2644-052?img=3",
      "pushes": []
    },
    {
      "journey": "A",
      "step": "A8",
      "action": "Watch lot 52",
      "url": "https://www.carrowpell.com/lot/2644-052?img=3",
      "pushes": [
        {

… (the rest is in the original file)
```

## ga4\_bigquery\_purchase\_events\_nov2026.csv

[Open the file](inputs/ga4_bigquery_purchase_events_nov2026.csv) · CSV table, 38 KB

| event\_date | event\_timestamp | event\_name | user\_pseudo\_id | ga\_session\_id | transaction\_id | value | currency | page\_location | device\_category | country | source | medium | platform |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261102 | 1793629447328104 | purchase | 472091090.1788883920 | 1793628607 | 2629-0115 | 2268.00 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0115/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261102 | 1793653737836383 | purchase | 980700148.1792166880 | 1793653197 | 2629-0133 | 796.62 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0133/paid | mobile | United States | google | organic | WEB |
| 20261103 | 1793730002991965 | purchase | 767975975.1793730002 | 1793729642 | 2629-0114 | 1393.01 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0114/paid | desktop | United States | (direct) | (none) | WEB |
| 20261103 | 1793731301098488 | purchase | 767975975.1793730002 | 1793729642 | 2629-0114 | 1393.01 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0114/paid | desktop | United States | (direct) | (none) | WEB |
| 20261103 | 1793736729083725 | purchase | 1179930412.1789391120 | 1793736549 | 9999-0001 | 1423.31 | USD | https://bid.carrowpell.com/account/invoices/CP-9999-0001/paid | desktop | United States | (direct) | (none) | WEB |
| 20261103 | 1793737904801935 | purchase | 1179930412.1789391120 | 1793737724 | 9999-0002 | 1423.31 | USD | https://bid.carrowpell.com/account/invoices/CP-9999-0002/paid | desktop | United States | (direct) | (none) | WEB |
| 20261103 | 1793740427995943 | purchase | 658318025.1791397320 | 1793740007 | 2629-0182 | 775.50 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0182/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261103 | 1793742684776702 | purchase | 658318025.1791397320 | 1793740007 | 2629-0182 | 775.50 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0182/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261103 | 1793742801278412 | purchase | 239154717.1782948480 | 1793742261 | 2629-0183 | 728.73 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0183/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261103 | 1793743643679211 | purchase | 239154717.1782948480 | 1793742261 | 2629-0183 | 728.73 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0183/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0102 |   | CP-2631-0102 | 1675.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0108 |   | CP-2631-0108 | 6000.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0119 |   | CP-2631-0119 | 500.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0121 |   | CP-2631-0121 | 4250.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0127 |   | CP-2631-0127 | 3700.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0129 |   | CP-2631-0129 | 1100.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0130 |   | CP-2631-0130 | 1300.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0143 |   | CP-2631-0143 | 580.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0147 |   | CP-2631-0147 | 420.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0164 |   | CP-2631-0164 | 760.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0174 |   | CP-2631-0174 | 1950.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0179 |   | CP-2631-0179 | 6000.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0203 |   | CP-2631-0203 | 5000.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793977200000000 | purchase | srv.CP-2631-0221 |   | CP-2631-0221 | 600.00 | USD |   |   |   |   |   | WEB |
| 20261106 | 1793978100139181 | purchase | 1676071723.1793978100 | 1793977740 | 2631-0119 | 715.00 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0119/paid | mobile | United States | google | organic | WEB |
| 20261106 | 1793978340267244 | purchase | 947450312.1791419280 | 1793978220 | 2631-0174 | 2697.00 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0174/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261106 | 1793979780595256 | purchase | 418453426.1793125620 | 1793979360 | 2631-0121 | 5889.77 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0121/paid | desktop | United States | (direct) | (none) | WEB |
| 20261106 | 1793980860129703 | purchase | 151571907.1787539080 | 1793980560 | 2631-0127 | 4662.00 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0127/paid | desktop | United States | google | organic | WEB |
| 20261106 | 1793981280608024 | purchase | 173886607.1782926760 | 1793980620 | 2631-0130 | 1703.00 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0130/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261107 | 1794075595957281 | purchase | 1129975783.1784656980 | 1794075055 | 2631-0164 | 1201.04 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0164/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261107 | 1794075844719610 | purchase | 1129975783.1784656980 | 1794075055 | 2631-0164 | 1201.04 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0164/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261107 | 1794076137404824 | purchase | 1114047946.1787407260 | 1794075537 | 2631-0129 | 1894.01 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0129/paid | mobile | United States | google | organic | WEB |
| 20261107 | 1794088243861379 | purchase | 440877522.1792872420 | 1794088003 | 2631-0179 | 8315.95 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0179/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261107 | 1794094791792066 | purchase | 909599878.1788705000 | 1794093951 | 2631-0102 | 2537.81 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0102/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261108 | 1794154724937877 | purchase | 1918701210.1788707220 | 1794154424 | 2629-0104 | 1284.01 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0104/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261108 | 1794164620069362 | purchase | 1566995803.1794164620 | 1794164320 | 2629-0187 | 9027.50 | USD | https://bid.carrowpell.com/account/invoices/CP-2629-0187/paid | mobile | United States | (direct) | (none) | WEB |
| 20261108 | 1794178317179027 | purchase | 1722442267.1785547620 | 1794178017 | 2631-0221 | 908.09 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0221/paid | mobile | United States | pay.corbelpay.com | referral | WEB |
| 20261108 | 1794184376949687 | purchase | 492112876.1792123500 | 1794183716 | 2631-0108 | 8230.95 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0108/paid | desktop | United States | (direct) | (none) | WEB |
| 20261108 | 1794185568618863 | purchase | 492112876.1792123500 | 1794183716 | 2631-0108 | 8230.95 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0108/paid | desktop | United States | (direct) | (none) | WEB |
| 20261109 | 1794240095974624 | purchase | 1591709421.1782831780 | 1794239435 | 2631-0168 | 8255.00 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0168/paid | desktop | United States | (direct) | (none) | WEB |
| 20261110 | 1794338942999787 | purchase | 165709949.1788905280 | 1794338822 | 2631-0146 | 2217.60 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0146/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261110 | 1794338985661927 | purchase | 165709949.1788905280 | 1794338822 | 2631-0146 | 2217.60 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0146/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261110 | 1794345868730223 | purchase | 756544917.1794345868 | 1794345208 | 2631-0217 | 2023.44 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0217/paid | desktop | United States | google | organic | WEB |
| 20261110 | 1794355021144128 | purchase | 122239997.1790553540 | 1794354301 | 2631-0216 | 5714.20 | USD | https://bid.carrowpell.com/account/invoices/CP-2631-0216/paid | desktop | United States | pay.corbelpay.com | referral | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0104 |   | CP-2632-0104 | 170.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0112 |   | CP-2632-0112 | 1400.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0117 |   | CP-2632-0117 | 650.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0130 |   | CP-2632-0130 | 4000.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0136 |   | CP-2632-0136 | 170.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0146 |   | CP-2632-0146 | 150.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0155 |   | CP-2632-0155 | 1000.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0158 |   | CP-2632-0158 | 170.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0164 |   | CP-2632-0164 | 3400.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0165 |   | CP-2632-0165 | 1600.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0167 |   | CP-2632-0167 | 850.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0183 |   | CP-2632-0183 | 4970.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0200 |   | CP-2632-0200 | 750.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0204 |   | CP-2632-0204 | 1700.00 | USD |   |   |   |   |   | WEB |
| 20261110 | 1794365100000000 | purchase | srv.CP-2632-0223 |   | CP-2632-0223 | 1125.00 | USD |   |   |   |   |   | WEB |

… (184 more rows in the original file)

## ga4\_custom\_definitions\_and\_requests.xlsx

[Open the file](inputs/ga4_custom_definitions_and_requests.xlsx) · Excel workbook, 11 KB

**Sheet: Registered now**

| Custom definitions in GA4 property 412207731, taken 9 December 2026 (MC) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Events and distinct values are from the BigQuery export. 'Used in' was checked against the Reports library and saved explorations. |   |   |   |   |   |   |   |   |   |
| No. | Display name | Parameter | Scope | Created | Events, last 90 days | Last data | Distinct values, 8 Dec | Used in reports | Used in explorations |
| 1 | Page type | page\_type | Event | 2023-05-11 | 611204 | 2026-12-08 | 14 | Landing pages by type; Department dashboard |   |
| 2 | Department | department | Event | 2023-05-11 | 402118 | 2026-12-08 | 11 | Department dashboard | Dept funnel |
| 3 | Site area | site\_area | Event | 2024-02-20 | 611204 | 2026-12-08 | 3 | Department dashboard |   |
| 4 | Signed in | logged\_in | Event | 2023-05-11 | 611204 | 2026-12-08 | 2 |   | Signed-in share |
| 5 | Route path | route\_path | Event | 2023-09-06 | 188340 | 2026-12-08 | 71 | Bidding site screens |   |
| 6 | Registration sale | registration\_sale | Event | 2023-05-11 | 9120 | 2026-12-08 | 9 | Registrations by sale |   |
| 7 | Bid type | bid\_type | Event | 2023-05-11 | 21877 | 2026-12-08 | 3 | Bids by type |   |
| 8 | Sale number | sale\_number | Event | 2023-05-11 | 24602 | 2026-12-08 | 9 | Bids by type; Bids by sale |   |
| 9 | Lot number | lot\_number | Event | 2023-05-11 | 22951 | 2026-12-08 | 318 |   | Lots by bids |
| 10 | Absentee lots | absentee\_lot\_count | Event | 2024-04-03 | 2725 | 2026-12-08 | 17 |   | Absentee depth |
| 11 | Search results count | search\_results\_count | Event | 2023-11-14 | 31406 | 2026-12-08 | 96 |   | Zero-result searches |
| 12 | Filter used | filter\_used | Event | 2023-11-14 | 48833 | 2026-12-08 | 22 | List filters |   |
| 13 | Sort order | sort\_order | Event | 2023-11-14 | 48833 | 2026-12-08 | 6 | List filters |   |
| 14 | Appointment type | appointment\_type | Event | 2024-01-09 | 611 | 2026-12-08 | 4 | Appointments |   |
| 15 | Appointment office | appointment\_office | Event | 2024-01-09 | 611 | 2026-12-08 | 3 | Appointments |   |
| 16 | Shipping quote band | quote\_band | Event | 2024-06-18 | 1904 | 2026-12-08 | 6 |   | Shipping interest |
| 17 | Shipping quote method | quote\_method | Event | 2024-06-18 | 1904 | 2026-12-08 | 4 |   | Shipping interest |
| 18 | Newsletter list | newsletter\_list | Event | 2023-05-11 | 3377 | 2026-12-08 | 12 | Newsletter sign-ups |   |
| 19 | Condition report format | report\_format | Event | 2024-06-18 | 4206 | 2026-12-08 | 2 |   |   |
| 20 | Language chosen | language\_choice | Event | 2024-09-25 | 2210 | 2026-12-08 | 5 |   | Overseas visitors |
| 21 | Currency shown | currency\_display | Event | 2024-09-25 | 5874 | 2026-12-08 | 7 |   | Overseas visitors |
| 22 | Zoom level | zoom\_level | Event | 2023-08-02 | 71650 | 2026-12-08 | 5 |   |   |
| 23 | Calendar sale | calendar\_sale | Event | 2025-03-04 | 840 | 2026-12-08 | 7 | Registrations by sale |   |
| 24 | Valuation department | valuation\_dept | Event | 2023-06-29 | 5460 | 2026-12-08 | 12 |   |   |
| 25 | Lots watched band | watch\_count\_band | Event | 2025-01-21 | 16220 | 2026-12-08 | 4 |   |   |
| 26 | Valuation photo count | photo\_count | Event | 2023-06-29 | 396 | 2026-09-27 | 11 |   | Valuation quality |
| 27 | Enquirer | enquirer | Event | 2025-07-15 | 396 | 2026-09-27 | 29 |   |   |
| 28 | Enquiry ref | enquiry\_ref | Event | 2023-06-29 | 396 | 2026-09-27 | 31 |   |   |
| 29 | Link URL (custom) | link\_url | Event | 2023-05-11 | 60418 | 2026-12-08 | 412 |   |   |
| 30 | Search term (custom) | search\_term | Event | 2023-05-11 | 31406 | 2026-12-08 | 1288 |   |   |
| 31 | Method | method | Event | 2023-05-11 | 40155 | 2026-12-08 | 3 | Sign-in method |   |
| 32 | PDF name | file\_name | Event | 2023-05-11 | 12094 | 2026-12-08 | 38 | Catalogue downloads |   |
| 33 | Scroll depth | percent\_scrolled | Event | 2023-05-11 | 203377 | 2026-12-08 | 1 |   |   |
| 34 | Form ID | form\_id | Event | 2023-07-10 | 14120 | 2026-12-08 | 6 |   |   |
| 35 | Hero slide | hero\_slide | Event | 2023-05-11 | 0 | 2024-03-18 | 0 | Homepage (2023) |   |
| 36 | Hero click text | hero\_click\_text | Event | 2023-05-11 | 0 | 2024-03-18 | 0 |   |   |
| 37 | Video name (old player) | yt\_name | Event | 2023-05-12 | 0 | 2024-07-30 | 0 |   |   |
| 38 | Video seconds (old player) | yt\_seconds | Event | 2023-05-12 | 0 | 2024-07-30 | 0 |   |   |
| 39 | Optimize experiment | exp\_id | Event | 2023-05-11 | 0 | 2023-09-29 | 0 |   |   |
| 40 | Optimize variant | exp\_variant | Event | 2023-05-11 | 0 | 2023-09-29 | 0 |   |   |
| 41 | Client type (UA dim 4) | ua\_dim4 | Event | 2023-05-11 | 0 | 2024-06-30 | 0 |   |   |
| 42 | Catalogue version (UA dim 7) | ua\_dim7 | Event | 2023-05-11 | 0 | 2024-06-30 | 0 |   |   |
| 43 | Paddle (UA dim 9) | ua\_dim9 | Event | 2023-05-11 | 0 | 2024-06-30 | 0 |   |   |
| 44 | App banner | app\_banner | Event | 2023-10-04 | 0 | 2025-02-11 | 0 |   |   |
| 45 | Holiday popup | holiday\_popup | Event | 2023-11-29 | 0 | 2024-01-03 | 0 |   |   |
| 46 | Chat topic | chat\_topic | Event | 2024-02-06 | 0 | 2025-05-30 | 0 |   |   |
| 47 | Chat agent | chat\_agent | Event | 2024-02-06 | 0 | 2025-05-30 | 0 |   |   |
| 48 | Print page | print\_page | Event | 2023-05-11 | 0 | 2024-12-19 | 0 |   |   |
| 49 | Print layout | print\_layout | Event | 2023-05-11 | 0 | 2024-12-19 | 0 |   |   |
| 50 | Lot department | item\_dept | Item | 2023-05-11 | 402118 | 2026-12-08 | 11 | Department dashboard |   |
| 51 | Artist or maker | artist\_maker | Item | 2023-05-11 | 402118 | 2026-12-08 | 1904 |   | Makers viewed |
| 52 | Estimate band | estimate\_band | Item | 2023-06-29 | 402118 | 2026-12-08 | 4 | Lot views by estimate |   |
| 53 | Medium | medium | Item | 2023-06-29 | 402118 | 2026-12-08 | 143 |   | Makers viewed |
| 54 | Period | period\_century | Item | 2023-06-29 | 402118 | 2026-12-08 | 8 |   | Makers viewed |
| 55 | Sale no. (item) | sale\_no | Item | 2023-05-11 | 402118 | 2026-12-08 | 9 | Lot views by sale |   |
| 56 | Sale title (item) | sale\_title | Item | 2023-05-11 | 402118 | 2026-12-08 | 9 | Lot views by sale |   |
| 57 | Lot page URL | lot\_url | Item | 2023-05-11 | 402118 | 2026-12-08 | 2260 |   |   |

… (5 more rows in the original file)

**Sheet: Requests**

| Field requests from departments, closed 4 December 2026 |   |   |   |   |
|---|---|---|---|---|
| Request | From | What they want | Recorded on | Why |
| R01 | Paintings department | Maker's nationality | Each lot | Overseas marketing is planned by school |
| R02 | Paintings department | Style or movement | Each lot | Which schools people look at, not only which artists |
| R03 | Watches department | Reference number | Each lot | Collectors search by reference. We want views by reference |
| R04 | Prints department | Edition number and size, for example 12/75 | Each lot | Low numbers get more attention, we think |
| R05 | Jewelry department | Metal and main stone | Each lot | To plan the spring sale |
| R06 | Brandon Garrett, Consignments | Consignor reference and name | Each lot | So I can send every consignor the views on their lots |
| R07 | Gary Taylor, Saleroom | Reserve, or reserve as a share of the low estimate | Each lot | To see whether high reserves put off online bidders |
| R08 | Gary Taylor, Saleroom | Offered without reserve, yes or no | Each lot | We mark these in the catalogue and want to know if it helps |
| R09 | Madison Wells, Paid search | Live sale or timed sale | Each lot | Budgets are set separately |
| R10 | Gary Taylor, Saleroom | Where the lot can be viewed: 25th Street or Long Island City | Each lot | Staffing for viewing days |
| R11 | Paintings department | Provenance as printed | Each lot | To find out which names draw visitors |
| R12 | Minh Campbell, Data | Full lot title as printed, up to 240 characters | Each lot | Titles are being cut off in GA4 |
| R13 | Gary Taylor, Saleroom | How the winning bid came in: SaleBridge, timed, absentee, phone or room | Each purchase | Compare channels |
| R14 | Adaeze Kennedy, Client Accounts | Payment method | Each payment | Card fees |
| R15 | Adaeze Kennedy, Client Accounts | Invoice number | Each purchase | So my list and yours can be matched |
| R16 | Adaeze Kennedy, Client Accounts | Client account number, as something we can filter a report by | Every event | Look up one client when they call |
| R17 | Brandon Garrett, Consignments | Which department a valuation enquiry is for | Valuation form | Follow-up by department |
| R18 | Madison Wells, Paid search | First-time bidder or repeat bidder | Each visitor | Separate campaigns |
| R19 | Alexis Rose, Legal | What visitors choose on the banner, with the number who reject | Every visitor | Quarterly report to the board |
| R20 | Gary Taylor, Saleroom | Hour and minute a bid is placed | Each bid | Closing-time rush in timed sales |
| R21 | Madison Wells, Paid search | Which catalogue PDF was downloaded | Each download | Remarketing by sale |
| R22 | Minh Campbell, Data | Why an online bid was refused: below increment, limit reached, card expired | Each refused bid | Support tickets |

## ga4\_property\_settings\_2026-12-09.json

[Open the file](inputs/ga4_property_settings_2026-12-09.json) · JSON data, 23 KB

```
{
  "collected": "2026-12-09",
  "property": {
    "name": "properties/412207731",
    "displayName": "Carrow Pell - all sites",
    "propertyType": "PROPERTY_TYPE_ORDINARY",
    "serviceLevel": "GOOGLE_ANALYTICS_STANDARD",
    "timeZone": "America/New_York",
    "currencyCode": "USD",
    "industryCategory": "SHOPPING",
    "createTime": "2023-05-11T15:02:40Z"
  },
  "dataRetentionSettings": {
    "eventDataRetention": "TWO_MONTHS",
    "userDataRetention": "TWO_MONTHS",
    "resetUserDataOnNewActivity": true
  },
  "reportingIdentity": "BLENDED",
  "userProvidedDataCollection": false,
  "dataStreams": [
    {
      "name": "properties/412207731/dataStreams/5527710348",
      "type": "WEB_DATA_STREAM",
      "displayName": "Carrow Pell web",
      "webStreamData": {
        "measurementId": "G-7Q2M4KXR91",
        "defaultUri": "https://www.carrowpell.com"
      },
      "enhancedMeasurementSettings": {
        "streamEnabled": true,
        "pageLoadsEnabled": true,
        "pageChangesEnabled": true,
        "scrollsEnabled": true,
        "outboundClicksEnabled": true,
        "siteSearchEnabled": false,
        "videoEngagementEnabled": false,
        "fileDownloadsEnabled": true,
        "formInteractionsEnabled": true
      },
      "dataRedaction": {
        "emailRedactionEnabled": false,
        "queryParameterRedactionEnabled": false,
        "queryParameterKeys": []
      },
      "googleTag": {
        "crossDomainLinking": [
          {
            "matchType": "CONTAINS",
            "domain": "carrowpell.com"
          }
        ],
        "unwantedReferrals": [],
        "internalTrafficRules": [
          {
            "ruleName": "Office",
            "trafficTypeValue": "internal",
            "conditions": [
              {
                "matchType": "IP_EQUALS",
                "value": "203.0.113.40"
              }
            ]
          }
        ],
        "sessionTimeoutMinutes": 30,
        "engagedSessionSeconds": 10
      },
      "measurementProtocolSecrets": [
        {
          "displayName": "invoice-feed",
          "createTime": "2024-03-05T19:22:10Z"
        }
      ]
    }
  ],
  "dataFilters": [
    {
      "displayName": "Internal Traffic",
      "type": "INTERNAL_TRAFFIC",
      "operation": "EXCLUDE",
      "parameter": {
        "traffic_type": "internal"
      },
      "state": "TESTING"
    }
  ],
  "keyEvents": [
    {
      "eventName": "purchase",
      "countingMethod": "ONCE_PER_EVENT",
      "createTime": "2023-05-11T15:02:41Z"
    },
    {
      "eventName": "sign_up",
      "countingMethod": "ONCE_PER_EVENT",
      "createTime": "2023-05-11T16:10:08Z"
    },
    {
      "eventName": "valuation_request",
      "countingMethod": "ONCE_PER_SESSION",
      "createTime": "2023-06-29T18:44:51Z"
    },
    {
      "eventName": "absentee_bid",
      "countingMethod": "ONCE_PER_EVENT",
      "createTime": "2024-04-03T13:20:30Z"
    }
  ],
  "audiences": [
    {
      "name": "properties/412207731/audiences/31",
      "displayName": "All visitors, 30 days",
      "description": "",
      "membershipDurationDays": 30,
      "adsPersonalizationEnabled": true,
      "createTime": "2023-05-12T14:00:00Z",
      "filterClauses": [
        {
          "clauseType": "INCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "page_view"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        }
      ],
      "activeUsers": 48210,
      "usedIn": []
    },
    {
      "name": "properties/412207731/audiences/44",
      "displayName": "Registered, no bid",
      "description": "",
      "membershipDurationDays": 60,
      "adsPersonalizationEnabled": true,
      "createTime": "2023-10-17T14:31:00Z",
      "filterClauses": [
        {
          "clauseType": "INCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "sign_up"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        },
        {
          "clauseType": "EXCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "bid_placed"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        }
      ],
      "activeUsers": 1904,
      "usedIn": [
        "Google Ads: Winter sales - registered"
      ]
    },
    {
      "name": "properties/412207731/audiences/52",
      "displayName": "Valuation form not sent - Jewelry and Watches",
      "description": "Opened the form, did not send it",
      "membershipDurationDays": 90,
      "adsPersonalizationEnabled": true,
      "createTime": "2025-02-06T19:12:00Z",
      "filterClauses": [
        {
          "clauseType": "INCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "valuation_form_start",
                            "eventParameterFilterExpression": {
                              "andGroup": {
                                "filterExpressions": [
                                  {
                                    "orGroup": {
                                      "filterExpressions": [
                                        {
                                          "dimensionOrMetricFilter": {
                                            "fieldName": "customEvent:valuation_dept",
                                            "inListFilter": {
                                              "values": [
                                                "Jewelry",
                                                "Watches"
                                              ],
                                              "caseSensitive": false
                                            }
                                          }
                                        }
                                      ]
                                    }
                                  }
                                ]
                              }
                            }
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        },
        {
          "clauseType": "EXCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "valuation_request"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        }
      ],
      "activeUsers": 1133,
      "usedIn": [
        "Google Ads: Consign - Jewelry & Watches"
      ]
    },
    {
      "name": "properties/412207731/audiences/57",
      "displayName": "Keen watchers, 5 lots or more",
      "description": "",
      "membershipDurationDays": 30,
      "adsPersonalizationEnabled": true,
      "createTime": "2025-01-21T20:05:00Z",
      "filterClauses": [
        {
          "clauseType": "INCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "add_to_wishlist",
                            "eventParameterFilterExpression": {
                              "andGroup": {
                                "filterExpressions": [
                                  {
                                    "orGroup": {
                                      "filterExpressions": [
                                        {
                                          "dimensionOrMetricFilter": {
                                            "fieldName": "customEvent:watch_count_band",
                                            "inListFilter": {
                                              "values": [
                                                "5-9",
                                                "10+"
                                              ],
                                              "caseSensitive": false
                                            }
                                          }
                                        }
                                      ]
                                    }
                                  }
                                ]
                              }
                            }
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        }
      ],
      "activeUsers": 862,
      "usedIn": [
        "Google Ads: Closing soon"
      ]
    },
    {
      "name": "properties/412207731/audiences/60",
      "displayName": "Purchasers, 12 months",
      "description": "",
      "membershipDurationDays": 365,
      "adsPersonalizationEnabled": true,
      "createTime": "2025-03-18T15:40:00Z",
      "filterClauses": [
        {
          "clauseType": "INCLUDE",
          "simpleFilter": {
            "scope": "AUDIENCE_FILTER_SCOPE_ACROSS_ALL_SESSIONS",
            "filterExpression": {
              "andGroup": {
                "filterExpressions": [
                  {
                    "orGroup": {
                      "filterExpressions": [
                        {
                          "eventFilter": {
                            "eventName": "purchase"
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          }
        }
      ],
      "activeUsers": 2417,
      "usedIn": [
        "Google Ads: exclusion list, all campaigns"
      ]
    }
  ],
  "customDimensions": [
    {
      "name": "properties/412207731/customDimensions/8000100",

… (the rest is in the original file)
```

## google\_ads\_conversion\_actions\_2026-12-09.csv

[Open the file](inputs/google_ads_conversion_actions_2026-12-09.csv) · CSV table, 1 KB

| Conversion actions |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Carrow Pell Auctioneers, 471-882-0936. November 1, 2026 - December 8, 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Conversion action | Source | Category | Action optimization | Count | Click-through window | Value | Status | Last seen | All conv. | All conv. value | Label |
| purchase | Website (Google Analytics (GA4)) | Purchase | Primary | Every | 30 days | Event value | Recording conversions | 2026-12-08 | 74.00 | 187,344.10 |   |
| Invoice paid | Website | Purchase | Primary | Every | 30 days | Tag value, USD | Recording conversions | 2026-12-08 | 71.00 | 180,206.55 | kT4vCNuQ9ZMaELf-hM0o |
| sign\_up | Website (Google Analytics (GA4)) | Sign-up | Primary | Every | 30 days | No value | Recording conversions | 2026-12-08 | 611.00 | 0.00 |   |
| Registered to bid | Website | Sign-up | Primary | Every | 30 days | No value | Recording conversions | 2026-12-08 | 598.00 | 0.00 | Zr8ICLPt6pMaELf-hM0o |
| valuation\_request | Website (Google Analytics (GA4)) | Submit lead form | Primary | One | 90 days | 150.00 USD | No recent conversions | 2026-09-27 | 0.00 | 0.00 |   |
| Valuation enquiry | Website | Submit lead form | Secondary | Every | 30 days | No value | Recording conversions | 2026-12-08 | 143.00 | 0.00 | w1PzCJ2e7pMaELf-hM0o |
| Calls from ads | Calls from ads | Phone call lead | Secondary | One | 30 days | No value | Recording conversions | 2026-12-05 | 22.00 | 0.00 |   |
| Exported by Madison Wells, 9 December 2026. All bidding is Maximize conversion value except the two Consign campaigns, which are Maximize conversions. |   |   |   |   |   |   |   |   |   |   |   |

## hit\_capture\_2026-12-08.csv

[Open the file](inputs/hit_capture_2026-12-08.csv) · CSV table, 99 KB

| seq | journey | step | time | client\_ip | vendor | request\_url | event | tid | cid | sid | sct | \_s | \_fv | \_ss | \_ee |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A | A1 | 09:04:18.243 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 1 | 1 | 1 |   |
| 2 | A | A1 | 09:04:18.649 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 3 | A | A1 | 09:04:18.840 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 4 | A | A1 | 09:04:19.060 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 5 | A | A1 | 09:04:43.200 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | user\_engagement | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 2 |   |   |   |
| 6 | A | A2 | 09:04:43.354 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 3 |   |   |   |
| 7 | A | A2 | 09:04:43.750 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 8 | A | A2 | 09:04:44.003 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 9 | A | A2 | 09:04:44.147 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 10 | A | A2 | 09:04:44.223 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | view\_item\_list | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 4 |   |   |   |
| 11 | A | A2 | 09:04:44.461 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | scroll | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 5 |   |   | 1 |
| 12 | A | A3 | 09:05:13.757 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | select\_item | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 6 |   |   |   |
| 13 | A | A4 | 09:05:41.102 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 7 |   |   |   |
| 14 | A | A4 | 09:05:41.420 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 15 | A | A4 | 09:05:41.498 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 16 | A | A4 | 09:05:41.701 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 17 | A | A4 | 09:05:42.008 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | view\_item | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 8 |   |   |   |
| 18 | A | A4 | 09:05:42.193 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | ViewContent |   |   |   |   |   |   |   |   |
| 19 | A | A4 | 09:05:42.283 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | scroll | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 9 |   |   | 1 |
| 20 | A | A5 | 09:06:00.446 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 10 |   |   | 1 |
| 21 | A | A5 | 09:06:25.551 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 11 |   |   | 1 |
| 22 | A | A5 | 09:06:47.853 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 12 |   |   | 1 |
| 23 | A | A5 | 09:07:04.005 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 13 |   |   | 1 |
| 24 | A | A5 | 09:07:41.391 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | user\_engagement | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 14 |   |   |   |
| 25 | A | A6 | 09:07:41.520 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 15 |   |   |   |
| 26 | A | A6 | 09:07:41.719 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 27 | A | A6 | 09:07:41.913 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 28 | A | A6 | 09:07:42.216 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 29 | A | A6 | 09:07:42.447 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | view\_item | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 16 |   |   |   |
| 30 | A | A6 | 09:07:42.577 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | ViewContent |   |   |   |   |   |   |   |   |
| 31 | A | A7 | 09:08:03.920 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 17 |   |   | 1 |
| 32 | A | A7 | 09:08:15.986 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 18 |   |   | 1 |
| 33 | A | A8 | 09:08:29.267 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | add\_to\_wishlist | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 19 |   |   |   |
| 34 | A | A7 | 09:09:03.368 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | user\_engagement | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 20 |   |   |   |
| 35 | A | A9 | 09:09:03.494 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 21 |   |   |   |
| 36 | A | A9 | 09:09:03.798 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 37 | A | A9 | 09:09:03.854 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 38 | A | A9 | 09:09:03.941 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 39 | A | A9 | 09:09:04.111 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | search | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 22 |   |   |   |
| 40 | A | A9 | 09:09:23.454 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | user\_engagement | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 23 |   |   |   |
| 41 | A | A10 | 09:09:23.535 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 24 |   |   |   |
| 42 | A | A10 | 09:09:23.831 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 43 | A | A10 | 09:09:24.201 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 44 | A | A10 | 09:09:24.306 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 45 | A | A10 | 09:09:24.531 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | view\_item\_list | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 25 |   |   |   |
| 46 | A | A11 | 09:09:59.795 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | file\_download | G-7Q2M4KXR91 | 1417836537.1796738658 | 1796738658 | 1 | 26 |   |   | 1 |
| 47 | B | B1 | 09:21:52.260 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 1 | 1 | 1 |   |
| 48 | B | B1 | 09:21:52.560 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 49 | B | B1 | 09:21:52.923 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |
| 50 | B | B1 | 09:21:53.280 | 198.51.100.23 | pinterest | https://ct.pinterest.com/v3/ | pagevisit |   |   |   |   |   |   |   |   |
| 51 | B | B1 | 09:21:53.497 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | view\_item | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 2 |   |   |   |
| 52 | B | B1 | 09:21:53.568 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | ViewContent |   |   |   |   |   |   |   |   |
| 53 | B | B2 | 09:22:12.885 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 3 |   |   | 1 |
| 54 | B | B2 | 09:22:29.267 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 4 |   |   | 1 |
| 55 | B | B2 | 09:22:59.502 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 5 |   |   | 1 |
| 56 | B | B2 | 09:23:34.756 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | user\_engagement | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 6 |   |   |   |
| 57 | B | B3 | 09:23:34.967 | 198.51.100.23 | ga4 | https://analytics.google.com/g/collect | page\_view | G-7Q2M4KXR91 | 597157122.1796739712 | 1796739712 | 1 | 7 |   |   |   |
| 58 | B | B3 | 09:23:35.339 | 198.51.100.23 | google\_ads | https://www.google.com/rmkt/collect/10884127735/ | remarketing |   |   |   |   |   |   |   |   |
| 59 | B | B3 | 09:23:35.618 | 198.51.100.23 | meta | https://www.facebook.com/tr/ | PageView |   |   |   |   |   |   |   |   |

… (189 more rows and more columns in the original file)

## invoice\_feed\_log\_nov2026.csv

[Open the file](inputs/invoice_feed_log_nov2026.csv) · CSV table, 41 KB

| run\_at\_et | invoice\_no | paid\_at\_et | payload\_timestamp\_micros | payload\_client\_id | payload\_transaction\_id | payload\_value | payload\_currency | http\_status | ms |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-01 02:30 | CP-2629-0118 | 2026-10-31 10:56:02 | 1793368800000000 | srv.CP-2629-0118 | CP-2629-0118 | 2175.00 | USD | 204 | 143 |
| 2026-11-01 02:30 | CP-2629-0131 | 2026-10-31 09:55:43 | 1793368800000000 | srv.CP-2629-0131 | CP-2629-0131 | 10000.00 | USD | 204 | 69 |
| 2026-11-01 02:30 | CP-2629-0134 | 2026-10-31 11:21:18 | 1793368800000000 | srv.CP-2629-0134 | CP-2629-0134 | 800.00 | USD | 204 | 99 |
| 2026-11-01 02:30 | CP-2629-0160 | 2026-10-31 14:19:58 | 1793368800000000 | srv.CP-2629-0160 | CP-2629-0160 | 550.00 | USD | 204 | 132 |
| 2026-11-01 02:30 | CP-2629-0184 | 2026-10-31 17:03:03 | 1793368800000000 | srv.CP-2629-0184 | CP-2629-0184 | 1100.00 | USD | 204 | 156 |
| 2026-11-01 02:30 | CP-2629-0195 | 2026-10-31 15:10:17 | 1793368800000000 | srv.CP-2629-0195 | CP-2629-0195 | 450.00 | USD | 204 | 149 |
| 2026-11-01 02:30 | CP-2629-0197 | 2026-10-31 21:13:00 | 1793368800000000 | srv.CP-2629-0197 | CP-2629-0197 | 950.00 | USD | 204 | 125 |
| 2026-11-01 02:30 | CP-2629-0201 | 2026-10-31 15:19:39 | 1793368800000000 | srv.CP-2629-0201 | CP-2629-0201 | 9300.00 | USD | 204 | 94 |
| 2026-11-03 02:30 | CP-2629-0115 | 2026-11-02 09:24:07 | 1793368800000000 | srv.CP-2629-0115 | CP-2629-0115 | 1800.00 | USD | 204 | 227 |
| 2026-11-03 02:30 | CP-2629-0119 | 2026-11-02 10:12:28 | 1793368800000000 | srv.CP-2629-0119 | CP-2629-0119 | 2500.00 | USD | 204 | 152 |
| 2026-11-03 02:30 | CP-2629-0133 | 2026-11-02 16:08:57 | 1793368800000000 | srv.CP-2629-0133 | CP-2629-0133 | 475.00 | USD | 204 | 148 |
| 2026-11-04 02:30 | CP-2629-0114 | 2026-11-03 13:20:02 | 1793368800000000 | srv.CP-2629-0114 | CP-2629-0114 | 950.00 | USD | 204 | 135 |
| 2026-11-04 02:30 | CP-2629-0182 | 2026-11-03 16:13:47 | 1793368800000000 | srv.CP-2629-0182 | CP-2629-0182 | 425.00 | USD | 204 | 141 |
| 2026-11-04 02:30 | CP-2629-0183 | 2026-11-03 16:53:21 | 1793368800000000 | srv.CP-2629-0183 | CP-2629-0183 | 400.00 | USD | 204 | 99 |
| 2026-11-05 02:30 | CP-2629-0109 | 2026-11-04 15:07:26 | 1793368800000000 | srv.CP-2629-0109 | CP-2629-0109 | 11875.00 | USD | 204 | 114 |
| 2026-11-05 02:30 | CP-2629-0130 | 2026-11-04 20:46:52 | 1793368800000000 | srv.CP-2629-0130 | CP-2629-0130 | 1200.00 | USD | 204 | 172 |
| 2026-11-05 02:30 | CP-2629-0142 | 2026-11-04 18:57:39 | 1793368800000000 | srv.CP-2629-0142 | CP-2629-0142 | 475.00 | USD | 204 | 215 |
| 2026-11-05 02:30 | CP-2629-0170 | 2026-11-04 17:44:11 | 1793368800000000 | srv.CP-2629-0170 | CP-2629-0170 | 10950.00 | USD | 204 | 101 |
| 2026-11-05 02:30 | CP-2629-0174 | 2026-11-04 10:20:28 | 1793368800000000 | srv.CP-2629-0174 | CP-2629-0174 | 11000.00 | USD | 204 | 137 |
| 2026-11-06 02:30 | CP-2629-0176 | 2026-11-05 09:19:06 | 1793368800000000 | srv.CP-2629-0176 | CP-2629-0176 | 8950.00 | USD | 204 | 227 |
| 2026-11-07 02:30 | CP-2629-0129 | 2026-11-06 13:56:26 | 1793368800000000 | srv.CP-2629-0129 | CP-2629-0129 | 7000.00 | USD | 204 | 74 |
| 2026-11-07 02:30 | CP-2629-0191 | 2026-11-06 12:23:00 | 1793368800000000 | srv.CP-2629-0191 | CP-2629-0191 | 7500.00 | USD | 204 | 171 |
| 2026-11-07 02:30 | CP-2629-0204 | 2026-11-06 21:14:50 | 1793368800000000 | srv.CP-2629-0204 | CP-2629-0204 | 11900.00 | USD | 204 | 164 |
| 2026-11-07 02:30 | CP-2631-0119 | 2026-11-06 10:15:00 | 1793977200000000 | srv.CP-2631-0119 | CP-2631-0119 | 500.00 | USD | 204 | 78 |
| 2026-11-07 02:30 | CP-2631-0121 | 2026-11-06 10:43:00 | 1793977200000000 | srv.CP-2631-0121 | CP-2631-0121 | 4250.00 | USD | 204 | 236 |
| 2026-11-07 02:30 | CP-2631-0127 | 2026-11-06 11:01:00 | 1793977200000000 | srv.CP-2631-0127 | CP-2631-0127 | 3700.00 | USD | 204 | 238 |
| 2026-11-07 02:30 | CP-2631-0130 | 2026-11-06 11:08:00 | 1793977200000000 | srv.CP-2631-0130 | CP-2631-0130 | 1300.00 | USD | 204 | 219 |
| 2026-11-07 02:30 | CP-2631-0174 | 2026-11-06 10:19:00 | 1793977200000000 | srv.CP-2631-0174 | CP-2631-0174 | 1950.00 | USD | 204 | 201 |
| 2026-11-08 02:30 | CP-2631-0102 | 2026-11-07 18:39:51 | 1793977200000000 | srv.CP-2631-0102 | CP-2631-0102 | 1675.00 | USD | 204 | 224 |
| 2026-11-08 02:30 | CP-2631-0129 | 2026-11-07 13:28:57 | 1793977200000000 | srv.CP-2631-0129 | CP-2631-0129 | 1100.00 | USD | 204 | 134 |
| 2026-11-08 02:30 | CP-2631-0143 | 2026-11-07 19:19:48 | 1793977200000000 | srv.CP-2631-0143 | CP-2631-0143 | 580.00 | USD | 204 | 178 |
| 2026-11-08 02:30 | CP-2631-0147 | 2026-11-07 14:47:05 | 1793977200000000 | srv.CP-2631-0147 | CP-2631-0147 | 420.00 | USD | 204 | 150 |
| 2026-11-08 02:30 | CP-2631-0164 | 2026-11-07 13:19:55 | 1793977200000000 | srv.CP-2631-0164 | CP-2631-0164 | 760.00 | USD | 204 | 227 |
| 2026-11-08 02:30 | CP-2631-0179 | 2026-11-07 16:50:43 | 1793977200000000 | srv.CP-2631-0179 | CP-2631-0179 | 6000.00 | USD | 204 | 185 |
| 2026-11-08 02:30 | CP-2631-0203 | 2026-11-07 14:24:12 | 1793977200000000 | srv.CP-2631-0203 | CP-2631-0203 | 5000.00 | USD | 204 | 94 |
| 2026-11-09 02:30 | CP-2629-0104 | 2026-11-08 11:18:44 | 1793368800000000 | srv.CP-2629-0104 | CP-2629-0104 | 850.00 | USD | 204 | 136 |
| 2026-11-09 02:30 | CP-2629-0187 | 2026-11-08 14:03:40 | 1793368800000000 | srv.CP-2629-0187 | CP-2629-0187 | 6300.00 | USD | 204 | 182 |
| 2026-11-09 02:30 | CP-2631-0108 | 2026-11-08 19:32:56 | 1793977200000000 | srv.CP-2631-0108 | CP-2631-0108 | 6000.00 | USD | 204 | 128 |
| 2026-11-09 02:30 | CP-2631-0221 | 2026-11-08 17:51:57 | 1793977200000000 | srv.CP-2631-0221 | CP-2631-0221 | 600.00 | USD | 204 | 107 |
| 2026-11-10 02:30 | CP-2631-0168 | 2026-11-09 11:01:35 | 1793977200000000 | srv.CP-2631-0168 | CP-2631-0168 | 6500.00 | USD | 204 | 230 |
| 2026-11-10 02:30 | CP-2631-0173 | 2026-11-09 15:11:37 | 1793977200000000 | srv.CP-2631-0173 | CP-2631-0173 | 1600.00 | USD | 204 | 66 |
| 2026-11-10 02:30 | CP-2631-0193 | 2026-11-09 20:39:48 | 1793977200000000 | srv.CP-2631-0193 | CP-2631-0193 | 2750.00 | USD | 204 | 65 |
| 2026-11-11 02:30 | CP-2631-0118 | 2026-11-10 19:20:10 | 1793977200000000 | srv.CP-2631-0118 | CP-2631-0118 | 11000.00 | USD | 204 | 205 |
| 2026-11-11 02:30 | CP-2631-0146 | 2026-11-10 14:29:02 | 1793977200000000 | srv.CP-2631-0146 | CP-2631-0146 | 1760.00 | USD | 204 | 126 |
| 2026-11-11 02:30 | CP-2631-0187 | 2026-11-10 15:28:53 | 1793977200000000 | srv.CP-2631-0187 | CP-2631-0187 | 225.00 | USD | 204 | 130 |
| 2026-11-11 02:30 | CP-2631-0216 | 2026-11-10 18:57:01 | 1793977200000000 | srv.CP-2631-0216 | CP-2631-0216 | 4420.00 | USD | 204 | 110 |
| 2026-11-11 02:30 | CP-2631-0217 | 2026-11-10 16:24:28 | 1793977200000000 | srv.CP-2631-0217 | CP-2631-0217 | 1475.00 | USD | 204 | 153 |
| 2026-11-11 02:30 | CP-2632-0136 | 2026-11-10 23:14:00 | 1794365100000000 | srv.CP-2632-0136 | CP-2632-0136 | 170.00 | USD | 204 | 100 |
| 2026-11-11 02:30 | CP-2632-0158 | 2026-11-10 23:28:00 | 1794365100000000 | srv.CP-2632-0158 | CP-2632-0158 | 170.00 | USD | 204 | 174 |
| 2026-11-11 02:30 | CP-2632-0167 | 2026-11-10 22:00:00 | 1794365100000000 | srv.CP-2632-0167 | CP-2632-0167 | 850.00 | USD | 204 | 170 |
| 2026-11-11 02:30 | CP-2632-0257 | 2026-11-10 22:28:00 | 1794365100000000 | srv.CP-2632-0257 | CP-2632-0257 | 160.00 | USD | 204 | 212 |
| 2026-11-11 02:30 | CP-2632-0288 | 2026-11-10 23:34:00 | 1794365100000000 | srv.CP-2632-0288 | CP-2632-0288 | 500.00 | USD | 204 | 103 |
| 2026-11-12 02:30 | CP-2629-0101 | 2026-11-11 11:17:21 | 1793368800000000 | srv.CP-2629-0101 | CP-2629-0101 | 1700.00 | USD | 204 | 94 |
| 2026-11-12 02:30 | CP-2629-0198 | 2026-11-11 20:55:11 | 1793368800000000 | srv.CP-2629-0198 | CP-2629-0198 | 7900.00 | USD | 204 | 119 |
| 2026-11-12 02:30 | CP-2629-0200 | 2026-11-11 11:52:54 | 1793368800000000 | srv.CP-2629-0200 | CP-2629-0200 | 4750.00 | USD | 204 | 237 |
| 2026-11-12 02:30 | CP-2629-0203 | 2026-11-11 15:31:26 | 1793368800000000 | srv.CP-2629-0203 | CP-2629-0203 | 350.00 | USD | 204 | 92 |
| 2026-11-12 02:30 | CP-2632-0112 | 2026-11-11 10:11:00 | 1794365100000000 | srv.CP-2632-0112 | CP-2632-0112 | 1400.00 | USD | 204 | 209 |
| 2026-11-12 02:30 | CP-2632-0130 | 2026-11-11 12:00:49 | 1794365100000000 | srv.CP-2632-0130 | CP-2632-0130 | 4000.00 | USD | 204 | 201 |
| 2026-11-12 02:30 | CP-2632-0164 | 2026-11-11 12:40:24 | 1794365100000000 | srv.CP-2632-0164 | CP-2632-0164 | 3400.00 | USD | 204 | 154 |

… (293 more rows in the original file)

## november\_invoices.xlsx

[Open the file](inputs/november_invoices.xlsx) · Excel workbook, 63 KB

**Sheet: Invoices**

| Carrow Pell Auctioneers - Client Accounts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| November 2026 sales, invoices issued. Status as at 8 December 2026, 18:00. Times are New York. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice no. | Sale | Sale title | Paddle | Client account | Issued | Hammer | Buyer's premium | Sales tax | Shipping | Invoice total | Bid channel | Status | Method | Paid | bid\_ga\_client\_id |
| CP-2631-0102 | 2631 | Books &amp; Manuscripts | 102 | A-102692 | 2026-11-06 10:00 | 1675 | 435.5 | 187.31 | 240 | 2537.81 | Online - SaleBridge | Paid | Card | 2026-11-07 18:39 | 1605935211.1793893980 |
| CP-2631-0103 | 2631 | Books &amp; Manuscripts | 103 | A-110196 | 2026-11-06 10:00 | 5325 | 1384.5 | 426.05 | 0 | 7135.55 | Online - SaleBridge | Paid | Card | 2026-11-12 13:38 | 206229560.1793911020 |
| CP-2631-0106 | 2631 | Books &amp; Manuscripts | 106 | A-117180 | 2026-11-06 10:00 | 7500 | 1950 | 600.08 | 65 | 10115.1 | Phone - clerk | Paid | Check | 2026-11-21 13:00 | 265393053.1789393320 |
| CP-2631-0108 | 2631 | Books &amp; Manuscripts | 108 | A-103366 | 2026-11-06 10:00 | 6000 | 1560 | 670.95 | 0 | 8230.95 | Room | Paid | Card | 2026-11-08 19:32 |   |
| CP-2631-0115 | 2631 | Books &amp; Manuscripts | 115 | A-113913 | 2026-11-06 10:00 | 850 | 221 | 95.05 | 240 | 1406.05 | Absentee - web | Paid | ACH | 2026-11-18 12:23 | 784841060.1790994240 |
| CP-2631-0118 | 2631 | Books &amp; Manuscripts | 118 | A-114003 | 2026-11-06 10:00 | 11000 | 2860 | 0 | 85 | 13945 | Absentee - web | Paid | ACH | 2026-11-10 19:20 | 1344635957.1787843820 |
| CP-2631-0119 | 2631 | Books &amp; Manuscripts | 119 | A-103301 | 2026-11-06 10:00 | 500 | 130 | 0 | 85 | 715 | Phone - clerk | Paid | Card | 2026-11-06 10:15 | 1721281333.1789393440 |
| CP-2631-0120 | 2631 | Books &amp; Manuscripts | 120 | A-103255 | 2026-11-06 10:00 | 1300 | 338 | 0 | 120 | 1758 | Absentee - web | Paid | Check | 2026-11-18 15:18 | 259820593.1781819220 |
| CP-2631-0121 | 2631 | Books &amp; Manuscripts | 121 | A-117570 | 2026-11-06 10:00 | 4250 | 1105 | 354.77 | 180 | 5889.77 | Room | Paid | Card | 2026-11-06 10:43 |   |
| CP-2631-0122 | 2631 | Books &amp; Manuscripts | 122 | A-105584 | 2026-11-06 10:00 | 9425 | 2450.5 | 0 | 0 | 11875.5 | Absentee - web | Cancelled |   |   | 980700148.1792166880 |
| CP-2631-0127 | 2631 | Books &amp; Manuscripts | 127 | A-105679 | 2026-11-06 10:00 | 3700 | 962 | 0 | 0 | 4662 | Absentee - web | Paid | Card | 2026-11-06 11:01 | 151571907.1787539080 |
| CP-2631-0129 | 2631 | Books &amp; Manuscripts | 129 | A-111072 | 2026-11-06 10:00 | 1100 | 286 | 123.01 | 385 | 1894.01 | Phone - clerk | Paid | Card | 2026-11-07 13:28 | 1327342366.1789393260 |
| CP-2631-0130 | 2631 | Books &amp; Manuscripts | 130 | A-104427 | 2026-11-06 10:00 | 1300 | 338 | 0 | 65 | 1703 | Absentee - web | Paid | Card | 2026-11-06 11:08 | 173886607.1782926760 |
| CP-2631-0132 | 2631 | Books &amp; Manuscripts | 132 | A-106473 | 2026-11-06 10:00 | 4575 | 1189.5 | 366.05 | 0 | 6130.55 | Absentee - web | Open |   |   | 1994392466.1782102120 |
| CP-2631-0133 | 2631 | Books &amp; Manuscripts | 133 | A-101544 | 2026-11-06 10:00 | 2500 | 650 | 0 | 180 | 3330 | Absentee - web | Paid | Card | 2026-11-12 12:59 | 1093834070.1781061360 |
| CP-2631-0135 | 2631 | Books &amp; Manuscripts | 135 | A-111894 | 2026-11-06 10:00 | 1100 | 286 | 91.82 | 0 | 1477.82 | Room | Paid | Wire | 2026-11-18 12:09 |   |
| CP-2631-0137 | 2631 | Books &amp; Manuscripts | 137 | A-107612 | 2026-11-06 10:00 | 7600 | 1976 | 849.87 | 385 | 10810.9 | Room | Open |   |   |   |
| CP-2631-0140 | 2631 | Books &amp; Manuscripts | 140 | A-105864 | 2026-11-06 10:00 | 7500 | 1950 | 838.69 | 145 | 10433.7 | Phone - clerk | Paid | Wire | 2026-11-28 16:35 | 1721281333.1789393440 |
| CP-2631-0143 | 2631 | Books &amp; Manuscripts | 143 | A-115258 | 2026-11-06 10:00 | 580 | 150.8 | 64.86 | 120 | 915.66 | Phone - clerk | Paid | Check | 2026-11-07 19:19 | 1327747228.1789393380 |
| CP-2631-0145 | 2631 | Books &amp; Manuscripts | 145 | A-102571 | 2026-11-06 10:00 | 2775 | 721.5 | 310.31 | 145 | 3951.81 | Online - SaleBridge | Paid | Card | 2026-11-18 14:01 | 1956622844.1793889240 |
| CP-2631-0146 | 2631 | Books &amp; Manuscripts | 146 | A-110147 | 2026-11-06 10:00 | 1760 | 457.6 | 0 | 0 | 2217.6 | Room | Paid | Card | 2026-11-10 14:29 |   |
| CP-2631-0147 | 2631 | Books &amp; Manuscripts | 147 | A-109122 | 2026-11-06 10:00 | 420 | 109.2 | 33.6 | 85 | 647.8 | Online - SaleBridge | Paid | Wire | 2026-11-07 14:47 | 988085428.1793896500 |
| CP-2631-0164 | 2631 | Books &amp; Manuscripts | 164 | A-109764 | 2026-11-06 10:00 | 760 | 197.6 | 63.44 | 180 | 1201.04 | Online - SaleBridge | Paid | Card | 2026-11-07 13:19 | 545473303.1793891160 |
| CP-2631-0165 | 2631 | Books &amp; Manuscripts | 165 | A-114288 | 2026-11-06 10:00 | 1200 | 312 | 0 | 385 | 1897 | Absentee - web | Paid | Card | 2026-12-03 11:36 | 331509818.1787846100 |
| CP-2631-0168 | 2631 | Books &amp; Manuscripts | 168 | A-117765 | 2026-11-06 10:00 | 6500 | 1690 | 0 | 65 | 8255 | Absentee - web | Paid | Card | 2026-11-09 11:01 | 1591709421.1782831780 |
| CP-2631-0173 | 2631 | Books &amp; Manuscripts | 173 | A-116473 | 2026-11-06 10:00 | 1600 | 416 | 178.92 | 0 | 2194.92 | Phone - clerk | Paid | Check | 2026-11-09 15:11 | 1327342366.1789393260 |
| CP-2631-0174 | 2631 | Books &amp; Manuscripts | 174 | A-103646 | 2026-11-06 10:00 | 1950 | 507 | 0 | 240 | 2697 | Online - SaleBridge | Paid | Card | 2026-11-06 10:19 | 1929080991.1793896800 |
| CP-2631-0178 | 2631 | Books &amp; Manuscripts | 178 | A-107294 | 2026-11-06 10:00 | 5500 | 1430 | 615.04 | 0 | 7545.04 | Absentee - web | Paid | Card | 2026-11-13 21:59 | 157344394.1785880200 |
| CP-2631-0179 | 2631 | Books &amp; Manuscripts | 179 | A-112493 | 2026-11-06 10:00 | 6000 | 1560 | 670.95 | 85 | 8315.95 | Phone - clerk | Paid | Card | 2026-11-07 16:50 | 1327747228.1789393380 |
| CP-2631-0181 | 2631 | Books &amp; Manuscripts | 181 | A-106597 | 2026-11-06 10:00 | 1140 | 296.4 | 0 | 0 | 1436.4 | Room | Paid | Card | 2026-11-12 16:13 |   |
| CP-2631-0182 | 2631 | Books &amp; Manuscripts | 182 | A-112401 | 2026-11-06 10:00 | 970 | 252.2 | 0 | 240 | 1462.2 | Room | Paid | Card | 2026-11-12 19:20 |   |
| CP-2631-0187 | 2631 | Books &amp; Manuscripts | 187 | A-105275 | 2026-11-06 10:00 | 225 | 58.5 | 25.16 | 0 | 308.66 | Room | Paid | ACH | 2026-11-10 15:28 |   |
| CP-2631-0190 | 2631 | Books &amp; Manuscripts | 190 | A-108650 | 2026-11-06 10:00 | 180 | 46.8 | 0 | 0 | 226.8 | Online - SaleBridge | Paid | Card | 2026-11-21 15:59 | 986402439.1793902260 |
| CP-2631-0192 | 2631 | Books &amp; Manuscripts | 192 | A-114452 | 2026-11-06 10:00 | 275 | 71.5 | 30.75 | 0 | 377.25 | Phone - clerk | Paid | Card | 2026-11-18 14:55 | 265393053.1789393320 |
| CP-2631-0193 | 2631 | Books &amp; Manuscripts | 193 | A-109125 | 2026-11-06 10:00 | 2750 | 715 | 307.52 | 180 | 3952.52 | Online - SaleBridge | Paid | Wire | 2026-11-09 20:39 | 321141570.1793913840 |
| CP-2631-0195 | 2631 | Books &amp; Manuscripts | 195 | A-115200 | 2026-11-06 10:00 | 2500 | 650 | 279.56 | 385 | 3814.56 | Online - SaleBridge | Paid | Card | 2026-12-03 19:21 | 738688395.1793917260 |
| CP-2631-0196 | 2631 | Books &amp; Manuscripts | 196 | A-109867 | 2026-11-06 10:00 | 10500 | 2730 | 876.49 | 180 | 14286.5 | Phone - clerk | Paid | Wire | 2026-11-12 20:08 | 1721281333.1789393440 |
| CP-2631-0198 | 2631 | Books &amp; Manuscripts | 198 | A-108285 | 2026-11-06 10:00 | 1400 | 364 | 156.55 | 0 | 1920.55 | Online - SaleBridge | Paid | Check | 2026-11-18 14:44 | 875636994.1793906280 |
| CP-2631-0200 | 2631 | Books &amp; Manuscripts | 200 | A-103134 | 2026-11-06 10:00 | 3250 | 845 | 0 | 120 | 4215 | Absentee - web | Paid | Card | 2026-11-12 18:53 | 637847211.1785261720 |
| CP-2631-0201 | 2631 | Books &amp; Manuscripts | 201 | A-103568 | 2026-11-06 10:00 | 4000 | 1040 | 0 | 0 | 5040 | Phone - clerk | Open |   |   | 1327747228.1789393380 |
| CP-2631-0203 | 2631 | Books &amp; Manuscripts | 203 | A-107589 | 2026-11-06 10:00 | 5000 | 1300 | 0 | 0 | 6300 | Phone - clerk | Paid | Card | 2026-11-07 14:24 | 1327747228.1789393380 |
| CP-2631-0207 | 2631 | Books &amp; Manuscripts | 207 | A-108114 | 2026-11-06 10:00 | 275 | 71.5 | 30.75 | 145 | 522.25 | Room | Open |   |   |   |
| CP-2631-0210 | 2631 | Books &amp; Manuscripts | 210 | A-106121 | 2026-11-06 10:00 | 5350 | 1391 | 0 | 385 | 7126 | Absentee - web | Paid | Card | 2026-11-12 11:26 | 1847540981.1789757820 |
| CP-2631-0215 | 2631 | Books &amp; Manuscripts | 215 | A-115081 | 2026-11-06 10:00 | 4700 | 1222 | 392.33 | 145 | 6459.33 | Online - SaleBridge | Paid | Check | 2026-11-21 10:42 | 245673583.1793926980 |
| CP-2631-0216 | 2631 | Books &amp; Manuscripts | 216 | A-113661 | 2026-11-06 10:00 | 4420 | 1149.2 | 0 | 145 | 5714.2 | Room | Paid | Card | 2026-11-10 18:57 |   |
| CP-2631-0217 | 2631 | Books &amp; Manuscripts | 217 | A-113140 | 2026-11-06 10:00 | 1475 | 383.5 | 164.94 | 0 | 2023.44 | Phone - clerk | Paid | Card | 2026-11-10 16:24 | 265393053.1789393320 |
| CP-2631-0220 | 2631 | Books &amp; Manuscripts | 220 | A-113603 | 2026-11-06 10:00 | 2250 | 585 | 187.82 | 0 | 3022.82 | Absentee - web | Paid | Check | 2026-11-21 18:00 | 124676548.1792594620 |
| CP-2631-0221 | 2631 | Books &amp; Manuscripts | 221 | A-104144 | 2026-11-06 10:00 | 600 | 156 | 67.09 | 85 | 908.09 | Online - SaleBridge | Paid | Card | 2026-11-08 17:51 | 907298619.1793923200 |
| CP-2632-0103 | 2632 | Modern Prints &amp; Multiples Online | 103 | A-109213 | 2026-11-10 21:45 | 1200 | 312 | 134.19 | 85 | 1731.19 | Online - timed | Paid | Card | 2026-11-13 13:13 | 449852446.1787508960 |
| CP-2632-0104 | 2632 | Modern Prints &amp; Multiples Online | 104 | A-116473 | 2026-11-10 21:45 | 170 | 44.2 | 14.19 | 45 | 273.39 | Online - timed | Paid | Card | 2026-11-12 21:38 | 1703573634.1781311980 |
| CP-2632-0107 | 2632 | Modern Prints &amp; Multiples Online | 107 | A-109847 | 2026-11-10 21:45 | 2500 | 650 | 279.56 | 0 | 3429.56 | Online - timed | Paid | Card | 2026-11-14 09:35 | 1684240088.1785180540 |
| CP-2632-0108 | 2632 | Modern Prints &amp; Multiples Online | 108 | A-115772 | 2026-11-10 21:45 | 6600 | 1716 | 738.04 | 0 | 9054.04 | Online - timed | Paid | Card | 2026-11-15 19:42 | 1276015658.1785768060 |
| CP-2632-0112 | 2632 | Modern Prints &amp; Multiples Online | 112 | A-111384 | 2026-11-10 21:45 | 1400 | 364 | 116.87 | 45 | 1925.87 | Online - timed | Paid | Card | 2026-11-11 10:11 | 651478408.1788408780 |
| CP-2632-0114 | 2632 | Modern Prints &amp; Multiples Online | 114 | A-117857 | 2026-11-10 21:45 | 1250 | 325 | 139.78 | 65 | 1779.78 | Online - timed | Paid | Card | 2026-11-14 15:59 | 1039198752.1789167480 |
| CP-2632-0115 | 2632 | Modern Prints &amp; Multiples Online | 115 | A-107570 | 2026-11-10 21:45 | 2230 | 579.8 | 249.37 | 85 | 3144.17 | Online - timed | Paid | ACH | 2026-11-15 14:32 | 1798262523.1790479380 |
| CP-2632-0117 | 2632 | Modern Prints &amp; Multiples Online | 117 | A-109327 | 2026-11-10 21:45 | 650 | 169 | 0 | 160 | 979 | Online - timed | Paid | Card | 2026-11-12 16:39 | 1129728367.1782741660 |
| CP-2632-0124 | 2632 | Modern Prints &amp; Multiples Online | 124 | A-102723 | 2026-11-10 21:45 | 1325 | 344.5 | 148.17 | 85 | 1902.67 | Online - timed | Paid | Card | 2026-11-15 13:00 | 1466235427.1783115760 |

… (311 more rows and more columns in the original file)

**Sheet: Lots**

| Invoice no. | Lot | Hammer | Buyer's premium |
|---|---|---|---|
| CP-2631-0102 | 2631-002 | 325 | 84.5 |
| CP-2631-0102 | 2631-004 | 900 | 234 |
| CP-2631-0102 | 2631-005 | 450 | 117 |
| CP-2631-0103 | 2631-007 | 325 | 84.5 |
| CP-2631-0103 | 2631-009 | 5000 | 1300 |
| CP-2631-0106 | 2631-011 | 7500 | 1950 |
| CP-2631-0108 | 2631-012 | 6000 | 1560 |
| CP-2631-0115 | 2631-013 | 850 | 221 |
| CP-2631-0118 | 2631-014 | 6000 | 1560 |
| CP-2631-0118 | 2631-015 | 750 | 195 |
| CP-2631-0118 | 2631-018 | 4250 | 1105 |
| CP-2631-0119 | 2631-020 | 500 | 130 |
| CP-2631-0120 | 2631-021 | 1300 | 338 |
| CP-2631-0121 | 2631-022 | 4250 | 1105 |
| CP-2631-0122 | 2631-026 | 1500 | 390 |
| CP-2631-0122 | 2631-027 | 425 | 110.5 |
| CP-2631-0122 | 2631-028 | 7500 | 1950 |
| CP-2631-0127 | 2631-030 | 1200 | 312 |
| CP-2631-0127 | 2631-031 | 2500 | 650 |
| CP-2631-0129 | 2631-032 | 1100 | 286 |
| CP-2631-0130 | 2631-033 | 1300 | 338 |
| CP-2631-0132 | 2631-034 | 850 | 221 |
| CP-2631-0132 | 2631-035 | 700 | 182 |
| CP-2631-0132 | 2631-038 | 2750 | 715 |
| CP-2631-0132 | 2631-041 | 275 | 71.5 |
| CP-2631-0133 | 2631-043 | 2500 | 650 |
| CP-2631-0135 | 2631-044 | 1100 | 286 |
| CP-2631-0137 | 2631-046 | 7000 | 1820 |
| CP-2631-0137 | 2631-049 | 600 | 156 |
| CP-2631-0140 | 2631-050 | 7500 | 1950 |
| CP-2631-0143 | 2631-051 | 180 | 46.8 |
| CP-2631-0143 | 2631-053 | 400 | 104 |
| CP-2631-0145 | 2631-054 | 275 | 71.5 |
| CP-2631-0145 | 2631-055 | 2500 | 650 |
| CP-2631-0146 | 2631-056 | 160 | 41.6 |
| CP-2631-0146 | 2631-058 | 1600 | 416 |
| CP-2631-0147 | 2631-059 | 170 | 44.2 |
| CP-2631-0147 | 2631-060 | 250 | 65 |
| CP-2631-0164 | 2631-061 | 600 | 156 |
| CP-2631-0164 | 2631-063 | 160 | 41.6 |
| CP-2631-0165 | 2631-065 | 1200 | 312 |
| CP-2631-0168 | 2631-066 | 6500 | 1690 |
| CP-2631-0173 | 2631-067 | 1600 | 416 |
| CP-2631-0174 | 2631-069 | 650 | 169 |
| CP-2631-0174 | 2631-071 | 1300 | 338 |
| CP-2631-0178 | 2631-072 | 5500 | 1430 |
| CP-2631-0179 | 2631-073 | 6000 | 1560 |
| CP-2631-0181 | 2631-074 | 950 | 247 |
| CP-2631-0181 | 2631-077 | 190 | 49.4 |
| CP-2631-0182 | 2631-079 | 550 | 143 |
| CP-2631-0182 | 2631-081 | 170 | 44.2 |
| CP-2631-0182 | 2631-083 | 250 | 65 |
| CP-2631-0187 | 2631-085 | 225 | 58.5 |
| CP-2631-0190 | 2631-088 | 180 | 46.8 |
| CP-2631-0192 | 2631-089 | 275 | 71.5 |
| CP-2631-0193 | 2631-097 | 2750 | 715 |
| CP-2631-0195 | 2631-098 | 250 | 65 |
| CP-2631-0195 | 2631-102 | 750 | 195 |
| CP-2631-0195 | 2631-103 | 1500 | 390 |

… (555 more rows in the original file)

**Sheet: Notes**

- Buyer's premium is 26% of hammer on every lot.
- Cards are accepted up to \$10,000 per invoice. Anything above goes by wire, ACH or check.
- Live sales are invoiced at 10:00 the next day. Timed sales are invoiced at 21:45 the night they close.
- Cancelled: the sale of every lot on the invoice was rescinded, normally for non-payment. This is decided 30 to 45 days after the sale, sooner if the client tells us. We have no partial cancellations this month.
- Last three columns are copied from the bid record and the registration record. Kai asked for them. Client Accounts does not use them.
- AK, 9 December 2026

## sale\_calendar\_and\_release\_rules.xlsx

[Open the file](inputs/sale_calendar_and_release_rules.xlsx) · Excel workbook, 7 KB

**Sheet: Sales**

| Sale calendar, December 2026 to February 2027 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sale | Title | Type | Bidding opens | Sale day / closes | Second day | Specialist dept |
| 2643 | Fine Jewelry &amp; Watches Online | Timed | 2026-12-01 | 2026-12-14 |   | Jewelry, Watches |
| 2644 | American &amp; European Paintings | Live | 2026-11-30 | 2026-12-15 | 2026-12-16 | Paintings |
| 2645 | Books, Maps &amp; Manuscripts Online | Timed | 2026-12-07 | 2026-12-17 |   | Books |
| 2646 | Estate Silver, Furniture &amp; Decorative Arts | Live | 2026-12-04 | 2026-12-18 |   | Silver, Furniture |
| 2701 | New Year Online: Prints &amp; Multiples | Timed | 2026-12-22 | 2027-01-05 |   | Prints |
| 2702 | Watches Online | Timed | 2027-01-08 | 2027-01-19 |   | Watches |
| 2703 | Americana | Live | 2027-01-08 | 2027-01-21 | 2027-01-22 | Furniture, Paintings |
| 2704 | Photographs Online | Timed | 2027-01-20 | 2027-02-02 |   | Photographs |
| 2705 | Design | Live | 2027-01-27 | 2027-02-11 |   | Design |
| 2706 | Fine Jewelry | Live | 2027-02-03 | 2027-02-24 |   | Jewelry |

**Sheet: Release rules**

| Who | Rule |
|---|---|
| Saleroom (Gary Taylor) | No release to the website, the bidding site, the tags or the invoice feed on the day of a live sale, the day before a live sale, or the day a timed sale closes. I can waive this in writing. |
| Web (Kai Edwards) | Production freeze from Monday 21 December 2026 to Sunday 3 January 2027, both days included. Work on staging carries on. |
| SaleBridge | Client changes go in on Tuesdays and Thursdays, 07:00 to 09:00 New York time. Five clear business days' notice in writing. The day notice is given and the day of the change do not count. |
| SaleBridge | Change desk closed Thursday 24 December 2026 to Sunday 3 January 2027. Those days do not count towards notice. |
| Paid search (Madison Wells) | January campaigns switch on Monday 11 January 2027. Conversion tracking has to be final before then. |

## site\_and\_tracking\_notes\_KE.docx

[Open the file](inputs/site_and_tracking_notes_KE.docx) · Word document, 41 KB

#### Site and tracking notes

Kai Edwards, Web. 9 December 2026. How things are built today. Container GTM-W4CPLR9, version 87.

##### 1. The sites

| **Site**     | **Address**                | **How it works**                                                                                                                                                                                                                                                             |
|--------------|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Catalogue    | www.carrowpell.com         | Server-rendered. Every page is a full page load. The photo gallery on lot pages writes the image number into the address (?img=3) without loading a page, so people can share a photo.                                                                                       |
| Bidding      | bid.carrowpell.com         | Single-page app. One load, then every screen change goes through the router, which updates the address and pushes route_change. The router also pushes route_change once when the app starts, with route.initial set to true.                                                |
| Live room    | carrowpell.salebridge.live | Runs on SaleBridge, who load our container for us. Also a single-page app: lobby, console and lot screens each have their own address. The visitor moves between them. SaleBridge do not push route_change. They push lr_bid for each bid, and user.role is bidder or clerk. |
| Card payment | pay.corbelpay.com          | CorbelPay's own page. We cannot put tags on it. The client comes back to /account/invoices/…/paid.                                                                                                                                                                           |

SaleBridge host about thirty auction houses, each on its own name under salebridge.live. They do not change their page code for us, but they will add a script to our room on request, at their usual change slots.

##### 2. Data layer

Every page on our own sites starts with a page object (type, department) and a user object (logged_in, role, and for signed-in clients account_no and email_sha256, which is the SHA-256 of the lower-cased email). These are the events:

| **Event**                                                                                                                                                                   | **Where and when**                                                   | **Carries**                                                                                         |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| lot_list, lot_click, lot_view, lot_watch                                                                                                                                    | Both our sites. List shown, lot clicked, lot page shown, lot watched | ecommerce.items, see section 3; watch.count_band on lot_watch                                       |
| route_change                                                                                                                                                                | Bidding site, each screen                                            | route.path, route.initial                                                                           |
| reg_start, reg_submit, reg_approved                                                                                                                                         | Registration. Approved fires once                                    | reg.sale_no, reg.step                                                                               |
| bid_confirmed, absentee_confirmed                                                                                                                                           | Bid accepted by the server                                           | bid.lot_id, bid.sale_no, bid.type, bid.amount (US dollars); absentee.max_bid, absentee.lot_count    |
| bid_refused                                                                                                                                                                 | Bid turned down. No tag uses it yet                                  | bid.lot_id, bid.refuse_reason                                                                       |
| lr_bid                                                                                                                                                                      | SaleBridge, each live bid                                            | bid.lot_id, bid.sale_no, bid.amount (US dollars)                                                    |
| consign_start, consign_sent                                                                                                                                                 | Valuation form opened, valuation form sent                           | enquiry.department, name, photo_count, ref                                                          |
| invoice_paid                                                                                                                                                                | The paid page, when it loads                                         | ecommerce: transaction_id (sale and paddle), value (invoice total), currency, items; payment.method |
| site_search, list_filter, newsletter_ok, appointment_sent, shipping_quote, condition_report_request, login_ok, language_switch, currency_switch, zoom_open, add_to_calendar | As named                                                             | See the variables in the container                                                                  |

##### 3. The lot object

ecommerce.items holds the lot object from the catalogue system's API, the same on list pages, lot pages and the bidding site. Since v84 it goes in as the API returns it, less the long texts (essay, provenance, literature). Fields today: item_id, item_name, item_category, price, quantity, item_dept, artist_maker, estimate_band, medium, period_century, sale_no, sale_title, lot_url, catalogue_position, estimate_low, estimate_high, maker_nationality, offered_without_reserve, reserve_usd, consignor_ref.

The catalogue system also holds style or movement (paintings), reference number (watches), edition (prints), metal and main stone (jewelry), and viewing location. I can add or drop fields, or rename them, in about an hour's work.

##### 4. Join live button

The button on sale pages, in the bidding site menu and in the sale-day emails goes to https://www.carrowpell.com/go/live?sale=2644. The web server sends it on:

> location = /go/live {
>
> if (\$arg_sale !\~ "^\[0-9\]{4}\$") { return 302 /auctions; }
>
> return 302 https://carrowpell.salebridge.live/sale/\$arg_sale;
>
> }

It is done this way so that the address can stay in print if we change supplier.

##### 5. Registration and sign-in

After the ID check the client gets an email with a link to finish registration:

> https://bid.carrowpell.com/register/confirm?email=\<address\>&token=\<8 characters\>

The page checks that the two match and moves on to /register/approved. The token is unique on its own for 48 hours.

Staff sign in through our single sign-on, which sets a cookie on .carrowpell.com: cp_role=staff. The four saleroom tablets are signed in as clerks and have cp_role=clerk. Clerks use the tablets to enter bids for clients on the phone. The cookie lasts until sign-out.

##### 6. Office network

Everything at 25th Street goes out through one address, 203.0.113.40: desks, the saleroom tablets and the guest Wi-Fi in the saleroom and viewing rooms. Long Island City is the same, over the link. IT will not be splitting it before the lease review in 2027.

##### 7. Bid records and the invoice feed

Each winning bid is stored with bid_ga_client_id and bid_ga_session_id, read from the \_ga cookies of the device the bid was entered on. SaleBridge send the same two values in their results file. Room bids have none. Each online registration is stored with reg_ga_client_id and reg_ga_session_id in the same way. Clients we register at the desk or by phone have none.

The invoice feed is a small job of mine that posts to GA4 through the Measurement Protocol. It runs at 02:30 every night and takes every invoice marked paid since the last run, by any method. The event is dated with the time the invoice was issued. This is the body:

> {
>
> "client_id": "srv.CP-2631-0119",
>
> "timestamp_micros": 1793977200000000,
>
> "events": \[{
>
> "name": "purchase",
>
> "params": {
>
> "transaction_id": "CP-2631-0119",
>
> "value": 500.00,
>
> "currency": "USD"
>
> }
>
> }\]
>
> }

value is the hammer price. Google has answered 204 to every call since the feed went in, in March 2024. The job can be set off by any change to an invoice (issued, paid, cancelled) and can send any field we hold.

##### 8. Banner

ConsentDock runs the banner on the two sites of our own. It works out the region from the IP address and finishes about 300 ms after Tag Manager loads. Our page events wait for it; Tag Manager does not.

| **Visitor**                              | **What ConsentDock does**                                                                                                                                              |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EEA, UK, Switzerland, no choice made yet | Shows the banner. Does nothing else until a button is pressed                                                                                                          |
| EEA, UK, Switzerland, choice made        | At the press, and on every later page: calls gtag consent update with all four Google signals, then pushes cd_consent with cd.analytics and cd.marketing true or false |
| Anywhere else                            | On every page: the same update and push. Both true unless the visitor has opted out. cd.marketing is false if the browser sends Global Privacy Control                 |

The choice is kept for 12 months in a cookie on .carrowpell.com, cd_choice, for example a1m0. SaleBridge does not have the banner.

##### 9. The walk-through on 8 December

Ten journeys on the live sites with a fresh browser profile each time. Where the visitor is signed in it is a test client. hit_capture_2026-12-08.csv lists every request that left the browser for GA4, Google Ads, Meta, Pinterest and LensTrail. datalayer_pushes_2026-12-08.json lists what the pages pushed at each step. The live room step used SaleBridge's practice session.

| **Journey** | **Visitor**                                                  | **Steps**                                                                                                                                                                                                                                                                   |
|-------------|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A           | Catalogue browse, home connection                            | A1 Home page, from Google organic; A2 Open sale 2644; A3 Click lot 37 in the list; A4 Lot page 2644-037; A5 Gallery: next image (×4); A6 Lot page 2644-052; A7 Gallery: next image (×2); A8 Watch lot 52; A9 Site search; A10 Back to sale 2644; A11 Download catalogue PDF |
| B           | New bidder registers, from a paid click                      | B1 Lot page from Google ad; B2 Gallery: next image (×3); B3 Register to bid; B4 Your details; B5 ID and card check; B6 Submit registration; B7 Click the link in the confirmation email; B8 Approved; B9 My account                                                         |
| C           | Returning bidder, timed sale and absentee, office desk       | C1 Sale 2643, signed in; C2 Lot 2643-214; C3 Bid; C4 Raise bid; C5 Lot 2643-219; C6 Absentee form, sale 2644; C7 Leave two absentee bids; C8 My bids                                                                                                                        |
| D           | Join the live room (practice session of sale 2644)           | D1 Sale 2644 from the newsletter; D2 Click Join live; D3 SaleBridge lobby; D4 Bidding console; D5 Lot 61; D6 Live bid; D7 Live bid; D8 Lot 64                                                                                                                               |
| E           | Pay an invoice by card, office desk                          | E1 My account; E2 Invoices; E3 Test invoice 9999-0004; E4 CorbelPay card page (no tags); E5 Back from CorbelPay: paid; E6 Reload the page; E7 My account                                                                                                                    |
| F           | London visitor, banner left alone, accepts on the third page | F1 Home page; F2 Open sale 2646; F3 Visit us; F4 Accept all on the banner; F5 Lot page 2646-118; F6 Gallery: next image (×2)                                                                                                                                                |
| G           | Client phone on the saleroom guest Wi-Fi                     | G1 Sale 2644; G2 Lot page 2644-037; G3 Absentee form; G4 Leave one absentee bid                                                                                                                                                                                             |
| H           | Valuation enquiry, home connection                           | H1 Sell with us, from Google organic; H2 Valuation form; H3 Send the form; H4 Thank you                                                                                                                                                                                     |
| I           | Paris visitor, rejects at once                               | I1 Home page; I2 Reject all on the banner; I3 Open sale 2644; I4 Lot page 2644-052; I5 Gallery: next image                                                                                                                                                                  |
| J           | US browser sending Global Privacy Control                    | J1 Home page; J2 Lot page 2644-052; J3 Register to bid                                                                                                                                                                                                                      |

Capture columns follow GA4's own request parameters: cid client, sid session, \_ee enhanced measurement, \_fv first visit, \_ss session start, gcs consent signal, tt traffic type, uid user ID, dl page address, dr referrer, ep event parameters. The items column is cut to GA4's 100 characters per value, as sent.
