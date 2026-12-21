# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HV-CS-07\_written\_replies.docx

[Open the file](inputs/HV-CS-07_written_replies.docx) · Word document, 37 KB

#### Written replies to clients: house standard

HV-CS 07, revision 5, October 2025. Owner: Client Services. Applies to every department that answers clients by email, including the Web Team.

##### Form

- One reply per person, however many times they have written. Head each draft with the ticket number or numbers, the address it goes to, and the subject line.

- No more than 200 words, not counting the greeting and signature. Plain text only. The helpdesk strips formatting and attachments.

- Answer the client's question first. Then say what the client should do now, if anything, and what will happen next.

- Write to the person who wrote to us. A form letter with the name changed is not a reply.

- Do not mention servers, logs, software versions or ticket systems, and do not name colleagues. Refer to departments.

- Sign as: Aaron Rahman, Web Team, Habersham & Vail Auctioneers.

##### Content

- Where our records show what happened, say so plainly, including when the fault was ours. Apologize once, for our own faults only.

- Nothing in a reply may identify another bidder or buyer or disclose a maximum bid other than the client's own (Conditions of Sale, section 10).

- Do not give a date unless the department responsible is bound to it or you control it yourself.

- The Web Team explains what the website did and how to use it. It does not decide the matters in the table below and does not predict the decision.

##### Who decides

| Matter                                                                                               | Decided by                                                              |
|------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Result of a lot, withdrawn or void bids, disputes, release of a lot under review, conduct of bidding | Victoria Hoffman, Director of Auction Operations                        |
| Refunds, payment disputes, invoice corrections                                                       | Yasmin Richardson, Client Accounts                                      |
| Account changes, telephone and absentee bids, paddle approvals                                       | Hannah Herrera, Bids Desk                                               |
| Collection, carriers, dock appointments                                                              | Astrid Hussain, Shipping Desk                                           |
| Personal data, legal claims, regulators, staff conduct                                               | Joyce Mills, General Counsel                                            |
| Website, mailboxes, partner data feeds and access keys                                               | Frances Hunt, Director of Digital Services, with Justin Petrov, Systems |

##### Telephone numbers clients may be given

- Bids Desk: 912-555-0140

- Client Accounts: 912-555-0141

- Shipping Desk: 912-555-0142

- Main switchboard: 912-555-0100

All are answered Monday to Friday, 9:00 a.m. to 5:00 p.m. The office closes on federal holidays. On the evening of a timed sale the Bids Desk line is answered until the last lot closes.

## access\_2026-02-10T2200Z\_2026-02-11T2200Z.log

[Open the file](inputs/access_2026-02-10T2200Z_2026-02-11T2200Z.log) · log, 3.0 MB

```
2026-02-10T22:00:01.161Z web-1 10.20.0.5 p=- req=c8750040 "GET /healthz HTTP/2" 200 in=110 out=2 rt=0.001 "ELB-HealthChecker/2.0"
2026-02-10T22:00:03.157Z web-2 10.20.0.5 p=- req=f08a7ad1 "GET /healthz HTTP/2" 200 in=110 out=2 rt=0.001 "ELB-HealthChecker/2.0"
2026-02-10T22:00:13.295Z web-2 198.51.100.140 p=- req=c11a42df "GET /api/v1/manifests?sale=2614&key=[redacted] HTTP/2" 401 in=874 out=118 rt=0.004 "IslandsFreight-Sync/1.4"
2026-02-10T22:00:14.549Z web-1 73.107.36.146 p=1041 req=f510a6a3 "GET /account/watchlist HTTP/2" 200 in=836 out=22762 rt=0.035 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:00:23.199Z web-2 99.200.134.252 p=1024 req=dccf1ede "GET /consign HTTP/2" 200 in=671 out=30407 rt=0.057 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:00:39.879Z web-1 73.107.36.146 p=1041 req=e8d7ec2d "GET /contact HTTP/2" 200 in=608 out=8782 rt=0.027 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:00:43.017Z web-2 75.4.89.61 p=1316 req=aa3294a9 "GET /sales/2614 HTTP/2" 200 in=891 out=12781 rt=0.094 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:00:57.018Z web-2 75.4.89.61 p=1316 req=2e8b2fb3 "GET / HTTP/2" 200 in=539 out=38810 rt=0.058 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:01:34.251Z web-1 73.107.36.146 p=1041 req=2dac76aa "GET /lots/1 HTTP/2" 200 in=710 out=10392 rt=0.040 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:01:39.251Z web-1 73.107.36.146 p=1041 req=e4e47265 "GET /api/v2/lots/1/state HTTP/2" 200 in=893 out=326 rt=0.067 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:01:40.000Z web-2 68.63.140.9 p=1466 req=bf33f3db "GET /lots/300 HTTP/2" 200 in=388 out=18960 rt=0.039 "Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1"
2026-02-10T22:01:41.144Z web-2 99.200.134.252 p=1024 req=5fd7b825 "GET /sales/upcoming HTTP/2" 200 in=392 out=14693 rt=0.034 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:01:41.675Z web-2 75.4.89.61 p=1316 req=a5d19f6a "GET /account HTTP/2" 200 in=809 out=37026 rt=0.204 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:01:47.684Z web-2 99.10.111.245 p=1030 req=6e3c6bc9 "GET /sales/2614?page=12 HTTP/2" 200 in=570 out=24525 rt=0.085 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:01:49.251Z web-1 73.107.36.146 p=1041 req=a3f0cdfd "GET /api/v2/lots/1/state HTTP/2" 200 in=752 out=357 rt=0.112 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:01:58.535Z web-1 73.107.36.146 p=1041 req=3801f1c8 "GET /lots/1 HTTP/2" 200 in=825 out=27635 rt=0.018 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:01:59.251Z web-1 73.107.36.146 p=1041 req=c6457065 "GET /api/v2/lots/1/state HTTP/2" 200 in=826 out=328 rt=0.028 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:03.535Z web-1 73.107.36.146 p=1041 req=f21c7c26 "GET /api/v2/lots/1/state HTTP/2" 200 in=807 out=310 rt=0.035 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:09.251Z web-1 73.107.36.146 p=1041 req=77c97c57 "GET /api/v2/lots/1/state HTTP/2" 200 in=490 out=358 rt=0.025 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:12.754Z web-2 99.10.111.245 p=1030 req=8adc28d1 "GET /contact HTTP/2" 200 in=771 out=2386 rt=0.084 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:13.535Z web-1 73.107.36.146 p=1041 req=c0af93ea "GET /api/v2/lots/1/state HTTP/2" 200 in=599 out=371 rt=0.050 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:19.077Z web-1 75.74.84.94 p=1189 req=748339d2 "GET /conditions-of-sale HTTP/2" 200 in=534 out=22538 rt=0.107 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:02:23.535Z web-1 73.107.36.146 p=1041 req=ae7ceb4e "GET /api/v2/lots/1/state HTTP/2" 200 in=827 out=377 rt=0.060 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:33.535Z web-1 73.107.36.146 p=1041 req=69235794 "GET /api/v2/lots/1/state HTTP/2" 200 in=714 out=356 rt=0.105 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:02:37.721Z web-1 75.74.84.94 p=1189 req=c7bedd80 "GET / HTTP/2" 200 in=697 out=29278 rt=0.024 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:02:49.648Z web-2 99.10.111.245 p=1030 req=c2e1502c "GET /sales/2614 HTTP/2" 200 in=506 out=1881 rt=0.028 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:03:08.772Z web-1 66.67.243.231 p=1170 req=3353d73f "GET /sales/2614 HTTP/2" 200 in=904 out=36112 rt=0.072 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:03:26.526Z web-2 108.233.70.130 p=1053 req=f234cc76 "GET /lots/264 HTTP/2" 200 in=512 out=18231 rt=0.083 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:03:29.526Z web-2 108.233.70.130 p=1053 req=bc57bcee "GET /api/v2/lots/264/state HTTP/2" 200 in=448 out=335 rt=0.055 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:03:35.699Z web-2 108.233.70.130 p=1053 req=efbf12e4 "GET /api/v2/lots/264/state HTTP/2" 200 in=457 out=336 rt=0.018 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:03:41.179Z web-1 99.160.82.24 p=1438 req=d0910e0b "GET /sales/upcoming HTTP/2" 200 in=718 out=25521 rt=0.171 "Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1"
2026-02-10T22:03:44.163Z web-2 108.233.70.130 p=1053 req=b4d8eb67 "GET /api/v2/lots/264/state HTTP/2" 200 in=850 out=348 rt=0.054 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:03:48.874Z web-2 98.202.97.174 p=1286 req=4e76d758 "GET / HTTP/2" 200 in=838 out=36885 rt=0.039 "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36"
2026-02-10T22:03:52.762Z web-2 108.233.70.130 p=1053 req=14e1de15 "GET /api/v2/lots/264/state HTTP/2" 200 in=883 out=316 rt=0.152 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:03:53.671Z web-1 99.160.82.24 p=1438 req=cbc62480 "GET / HTTP/2" 200 in=418 out=4247 rt=0.075 "Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1"
2026-02-10T22:04:11.000Z web-1 198.51.100.18 p=- req=dc5a050f "POST /account/reset?email=on-file HTTP/2" 202 in=914 out=27364 rt=0.115 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0"
2026-02-10T22:04:17.400Z web-1 40.94.31.17 p=- req=cd522a6a "GET /account/reset/6a334a1a4d125140ac5e814651dbcce8 HTTP/2" 200 in=870 out=9120 rt=0.077 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
2026-02-10T22:04:17.793Z web-1 73.41.10.13 p=- req=23c17a12 "GET /login HTTP/2" 200 in=845 out=24079 rt=0.156 "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36"
2026-02-10T22:04:18.712Z web-2 108.233.70.130 p=1053 req=1f07e19a "GET /api/v2/lots/264/state HTTP/2" 200 in=911 out=361 rt=0.019 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:04:23.469Z web-1 66.67.243.231 p=1170 req=fb583f61 "GET /sales/upcoming HTTP/2" 200 in=791 out=17288 rt=0.047 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"
2026-02-10T22:04:27.088Z web-2 71.150.146.247 p=- req=aa1df077 "GET /consign HTTP/2" 200 in=617 out=9779 rt=0.080 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
2026-02-10T22:04:27.878Z web-1 73.41.10.13 p=- req=2d97e9a1 "GET /sales/2614 HTTP/2" 200 in=600 out=26314 rt=0.021 "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36"
2026-02-10T22:04:31.928Z web-2 108.233.70.130 p=1053 req=40b2f261 "GET /api/v2/lots/264/state HTTP/2" 200 in=415 out=386 rt=0.042 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:04:33.055Z web-2 98.202.97.174 p=1286 req=da31d5b3 "GET /account/watchlist HTTP/2" 200 in=789 out=20662 rt=0.094 "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36"
2026-02-10T22:04:34.061Z web-2 108.233.70.130 p=1053 req=aa920175 "GET /api/v2/lots/264/state HTTP/2" 200 in=660 out=321 rt=0.025 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:04:58.284Z web-2 108.233.70.130 p=1053 req=7f6c455f "GET /api/v2/lots/264/state HTTP/2" 200 in=436 out=372 rt=0.070 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15"
2026-02-10T22:05:13.643Z web-2 98.202.97.174 p=1286 req=cc61a0d0 "GET /lots/1 HTTP/2" 200 in=442 out=3107 rt=0.068 "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36"
2026-02-10T22:05:18.643Z web-2 98.202.97.174 p=1286 req=0b741ec6 "GET /api/v2/lots/1/state HTTP/2" 200 in=938 out=385 rt=0.030 "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36"
2026-02-10T22:05:23.423Z web-1 99.160.82.24 p=1438 req=c869b932 "GET /account/watchlist HTTP/2" 200 in=838 out=41246 rt=0.033 "Mozilla/5.0 (iPhone; CPU iPhone OS 17_6_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1"
2026-02-10T22:05:24.292Z web-1 66.67.243.231 p=1170 req=389b6729 "GET /account HTTP/2" 200 in=832 out=24663 rt=0.048 "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1"

… (the rest is in the original file)
```

## autoresponder\_export.json

[Open the file](inputs/autoresponder_export.json) · JSON data, 2 KB

```
{
  "product": "Deskline Helpdesk",
  "exported": "2026-02-11T17:08:22-05:00",
  "mailbox": "websupport@habershamvail.com",
  "rule": {
    "id": "ar-03",
    "name": "Auto acknowledgement",
    "enabled": true,
    "last_edited": "2023-06-19",
    "last_edited_by": "jpetrov",
    "trigger": "every_inbound_message",
    "conditions": [],
    "schedule": "always",
    "limit_per_sender": null,
    "send": {
      "envelope_from": "websupport@habershamvail.com",
      "header_from": "Habersham & Vail <noreply@habershamvail.com>",
      "reply_to": null,
      "to": "header_from_of_inbound",
      "extra_headers": {},
      "thread_headers": false,
      "quote_original": true,
      "attach_original": true,
      "format": "html",
      "subject": "RE: {{subject}} - request received",
      "body": "Dear Client,\n\nThank you for contacting Habersham & Vail. Your request has been received and will be processed. No further action is needed on your part.\n\nWe resolve all requests within 24 hours.\n\nHabersham & Vail Auctioneers"
    }
  },
  "available": {
    "condition_tests": [
      "header_present",
      "header_equals",
      "header_contains",
      "envelope_sender_is",
      "from_matches",
      "subject_matches",
      "auth_result_is",
      "spam_score_at_least",
      "is_reply_to_our_ticket"
    ],
    "condition_actions": [
      "send",
      "do_not_send"
    ],
    "limit_per_sender": {
      "count": "integer",
      "per_hours": "integer"
    },
    "schedule": [
      "always",
      "office_hours",
      "date_range"
    ],
    "send": {
      "envelope_from": "address or empty",
      "reply_to": "address",
      "to": [
        "header_from_of_inbound",
        "envelope_sender_of_inbound"
      ],
      "extra_headers": "any",
      "format": [
        "text",
        "html"
      ]
    },
    "placeholders": [
      "{{ticket}}",
      "{{subject}}",
      "{{received_at}}"
    ]
  }
}
```

## bid\_ledger\_2614.csv

[Open the file](inputs/bid_ledger_2614.csv) · CSV table, 128 KB

| ledger\_id | ts\_utc | lot | paddle | max\_bid | result | standing\_price | leader | lot\_closes\_utc | node | request\_id |
|---|---|---|---|---|---|---|---|---|---|---|
| 884120 | 2026-01-31T01:22:28.420Z | 108 | 1304 | 500 | accepted | 475 | 1304 | 2026-02-10T23:53:30Z | web-2 | a991b75e |
| 884121 | 2026-01-31T01:57:24.245Z | 17 | 1014 | 200 | accepted | 150 | 1014 | 2026-02-10T23:08:00Z | web-1 | ad757b0e |
| 884122 | 2026-01-31T04:53:46.494Z | 53 | 1261 | 900 | accepted | 325 | 1261 | 2026-02-10T23:26:00Z | web-2 | f3b7abeb |
| 884123 | 2026-01-31T08:36:26.843Z | 367 | 1516 | 325 | accepted | 200 | 1516 | 2026-02-11T02:03:00Z | web-1 | 515c469e |
| 884124 | 2026-01-31T11:34:18.146Z | 156 | 1023 | 550 | accepted | 300 | 1023 | 2026-02-11T00:17:30Z | web-2 | 687cef45 |
| 884125 | 2026-01-31T11:36:49.556Z | 410 | 1598 | 175 | accepted | 90 | 1598 | 2026-02-11T02:24:30Z | web-1 | 00526fde |
| 884126 | 2026-01-31T12:17:21.380Z | 190 | 1521 | 175 | accepted | 60 | 1521 | 2026-02-11T00:34:30Z | web-2 | 8e21d5c9 |
| 884127 | 2026-01-31T12:53:09.579Z | 154 | 1257 | 1000 | accepted | 500 | 1257 | 2026-02-11T00:16:30Z | web-2 | 7cb403a8 |
| 884128 | 2026-01-31T16:44:37.635Z | 142 | 1539 | 175 | accepted | 175 | 1539 | 2026-02-11T00:10:30Z | web-1 | c66171f6 |
| 884129 | 2026-01-31T18:02:01.521Z | 181 | 1009 | 225 | accepted | 90 | 1009 | 2026-02-11T00:30:00Z | web-2 | 7b53a960 |
| 884130 | 2026-01-31T23:27:46.829Z | 122 | 1461 | 225 | accepted | 125 | 1461 | 2026-02-11T00:00:30Z | web-2 | eb2f3ab6 |
| 884131 | 2026-01-31T23:51:36.564Z | 117 | 1327 | 80 | accepted | 40 | 1327 | 2026-02-10T23:58:00Z | web-1 | f008c9ae |
| 884132 | 2026-02-01T01:15:18.620Z | 225 | 1461 | 650 | accepted | 250 | 1461 | 2026-02-11T00:52:00Z | web-2 | 27cb3d78 |
| 884133 | 2026-02-01T02:43:46.422Z | 160 | 1120 | 700 | accepted | 325 | 1120 | 2026-02-11T00:19:30Z | web-2 | cd021e47 |
| 884134 | 2026-02-01T03:57:11.858Z | 23 | 1073 | 125 | accepted | 60 | 1073 | 2026-02-10T23:11:00Z | web-1 | c6cfa208 |
| 884135 | 2026-02-01T03:59:35.091Z | 306 | 1123 | 175 | accepted | 125 | 1123 | 2026-02-11T01:32:30Z | web-2 | 123a45b0 |
| 884136 | 2026-02-01T04:29:15.932Z | 140 | 1162 | 1000 | accepted | 500 | 1162 | 2026-02-11T00:09:30Z | web-2 | 9a557e89 |
| 884137 | 2026-02-01T04:32:44.364Z | 351 | 1329 | 80 | accepted | 60 | 1329 | 2026-02-11T01:55:00Z | web-2 | 60f2400a |
| 884138 | 2026-02-01T05:16:03.958Z | 154 | 1550 | 600 | accepted | 650 | 1257 | 2026-02-11T00:16:30Z | web-1 | 4b825ea5 |
| 884139 | 2026-02-01T05:34:41.624Z | 153 | 1026 | 250 | accepted | 90 | 1026 | 2026-02-11T00:16:00Z | web-2 | 1799d786 |
| 884140 | 2026-02-01T06:09:31.714Z | 379 | 1092 | 225 | accepted | 80 | 1092 | 2026-02-11T02:09:00Z | web-1 | 3bdea691 |
| 884141 | 2026-02-01T07:51:48.023Z | 71 | 1045 | 125 | accepted | 80 | 1045 | 2026-02-10T23:35:00Z | web-1 | 5b30f248 |
| 884142 | 2026-02-01T08:00:38.419Z | 328 | 1434 | 350 | accepted | 150 | 1434 | 2026-02-11T01:43:30Z | web-1 | bfb7d4e2 |
| 884143 | 2026-02-01T08:12:27.941Z | 94 | 1121 | 60 | accepted | 30 | 1121 | 2026-02-10T23:46:30Z | web-1 | 4aeaa1ce |
| 884144 | 2026-02-01T09:45:51.764Z | 338 | 1123 | 350 | accepted | 125 | 1123 | 2026-02-11T01:48:30Z | web-2 | 94e13600 |
| 884145 | 2026-02-01T12:01:08.506Z | 119 | 1630 | 225 | accepted | 150 | 1630 | 2026-02-10T23:59:00Z | web-1 | 4859d1dd |
| 884146 | 2026-02-01T14:01:21.673Z | 381 | 1041 | 600 | accepted | 300 | 1041 | 2026-02-11T02:10:00Z | web-1 | be55e63e |
| 884147 | 2026-02-01T14:43:55.125Z | 41 | 1105 | 650 | accepted | 475 | 1105 | 2026-02-10T23:20:00Z | web-2 | 49a4aab9 |
| 884148 | 2026-02-01T14:49:23.284Z | 360 | 1551 | 150 | accepted | 125 | 1551 | 2026-02-11T01:59:30Z | web-1 | 484ce4ce |
| 884149 | 2026-02-01T15:26:32.149Z | 348 | 1393 | 550 | accepted | 300 | 1393 | 2026-02-11T01:53:30Z | web-2 | f747bf02 |
| 884150 | 2026-02-01T15:49:49.682Z | 325 | 1339 | 175 | accepted | 100 | 1339 | 2026-02-11T01:42:00Z | web-1 | 19bf29a8 |
| 884151 | 2026-02-01T17:26:02.642Z | 88 | 1246 | 175 | accepted | 100 | 1246 | 2026-02-10T23:43:30Z | web-1 | 2eae205c |
| 884152 | 2026-02-01T18:10:00.247Z | 118 | 1213 | 1200 | accepted | 1000 | 1213 | 2026-02-10T23:58:30Z | web-1 | ad7bf229 |
| 884153 | 2026-02-01T18:30:24.913Z | 250 | 1425 | 60 | accepted | 50 | 1425 | 2026-02-11T01:04:30Z | web-1 | e5e70ba0 |
| 884154 | 2026-02-01T18:32:00.919Z | 235 | 1195 | 300 | accepted | 150 | 1195 | 2026-02-11T00:57:00Z | web-1 | a1bc1224 |
| 884155 | 2026-02-01T19:59:32.794Z | 316 | 1162 | 300 | accepted | 200 | 1162 | 2026-02-11T01:37:30Z | web-2 | c2f8a421 |
| 884156 | 2026-02-01T20:38:40.454Z | 288 | 1302 | 150 | accepted | 100 | 1302 | 2026-02-11T01:23:30Z | web-1 | 14ff02df |
| 884157 | 2026-02-01T20:40:10.750Z | 275 | 1524 | 250 | accepted | 100 | 1524 | 2026-02-11T01:17:00Z | web-2 | 7d1d17d8 |
| 884158 | 2026-02-01T21:04:38.799Z | 198 | 1460 | 900 | accepted | 350 | 1460 | 2026-02-11T00:38:30Z | web-2 | 360ebc91 |
| 884159 | 2026-02-01T22:06:24.191Z | 228 | 1491 | 600 | accepted | 200 | 1491 | 2026-02-11T00:53:30Z | web-2 | 8f16d444 |
| 884160 | 2026-02-01T22:21:01.940Z | 154 | 1523 | 1200 | accepted | 1100 | 1523 | 2026-02-11T00:16:30Z | web-2 | a748c4da |
| 884161 | 2026-02-01T23:31:07.153Z | 91 | 1292 | 475 | accepted | 350 | 1292 | 2026-02-10T23:45:00Z | web-1 | a4edf765 |
| 884162 | 2026-02-01T23:32:12.120Z | 51 | 1486 | 200 | accepted | 200 | 1486 | 2026-02-10T23:25:00Z | web-1 | 51475a32 |
| 884163 | 2026-02-01T23:49:20.899Z | 382 | 1162 | 80 | accepted | 40 | 1162 | 2026-02-11T02:10:30Z | web-2 | 9d37732b |
| 884164 | 2026-02-01T23:56:29.864Z | 161 | 1609 | 600 | accepted | 250 | 1609 | 2026-02-11T00:20:00Z | web-1 | 469300cd |
| 884165 | 2026-02-02T00:45:20.479Z | 291 | 1017 | 175 | accepted | 150 | 1017 | 2026-02-11T01:25:00Z | web-2 | 4c3de9eb |
| 884166 | 2026-02-02T01:57:39.489Z | 143 | 1077 | 475 | accepted | 425 | 1077 | 2026-02-11T00:11:00Z | web-1 | 23cac0a7 |
| 884167 | 2026-02-02T02:40:37.869Z | 88 | 1193 | 175 | accepted | 175 | 1246 | 2026-02-10T23:43:30Z | web-1 | 9c1f4362 |
| 884168 | 2026-02-02T04:02:29.114Z | 56 | 1443 | 50 | accepted | 40 | 1443 | 2026-02-10T23:27:30Z | web-1 | 0019b753 |
| 884169 | 2026-02-02T04:19:22.677Z | 180 | 1479 | 80 | accepted | 40 | 1479 | 2026-02-11T00:29:30Z | web-2 | bfbe8afd |
| 884170 | 2026-02-02T04:24:33.504Z | 304 | 1264 | 650 | accepted | 650 | 1264 | 2026-02-11T01:31:30Z | web-1 | 364bf910 |
| 884171 | 2026-02-02T04:24:56.828Z | 63 | 1092 | 1600 | accepted | 1000 | 1092 | 2026-02-10T23:31:00Z | web-1 | f0969219 |
| 884172 | 2026-02-02T04:28:01.435Z | 388 | 1152 | 200 | accepted | 175 | 1152 | 2026-02-11T02:13:30Z | web-1 | 5816af50 |
| 884173 | 2026-02-02T04:32:43.311Z | 57 | 1167 | 400 | accepted | 250 | 1167 | 2026-02-10T23:28:00Z | web-1 | 7494e704 |
| 884174 | 2026-02-02T05:29:33.450Z | 371 | 1351 | 400 | accepted | 350 | 1351 | 2026-02-11T02:05:00Z | web-1 | 06d67864 |
| 884175 | 2026-02-02T05:42:57.274Z | 102 | 1083 | 175 | accepted | 125 | 1083 | 2026-02-10T23:50:30Z | web-1 | 7bd03906 |
| 884176 | 2026-02-02T06:26:42.387Z | 88 | 1295 | 275 | accepted | 200 | 1295 | 2026-02-10T23:43:30Z | web-2 | 62c2b0f6 |
| 884177 | 2026-02-02T08:02:09.507Z | 75 | 1521 | 550 | accepted | 275 | 1521 | 2026-02-10T23:37:00Z | web-2 | 6327b3a2 |
| 884178 | 2026-02-02T09:22:06.512Z | 42 | 1034 | 150 | accepted | 100 | 1034 | 2026-02-10T23:20:30Z | web-1 | 755ca2f9 |

… (1,232 more rows in the original file)

## card\_payments\_2614.csv

[Open the file](inputs/card_payments_2614.csv) · CSV table, 32 KB

| txn\_id | created\_utc | invoice | paddle | type | amount\_usd | brand | last4 | status | response | parent\_txn | idempotency\_key |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ch\_J9EX1TXTSGQ2 | 2026-02-11T11:30:18.952Z | 2614-0206 | 1462 | auth | 298.53 | amex | 5393 | approved | 00 / AVS Y |   | idk-6497ec |
| ch\_7EK36KJ6WVDV | 2026-02-11T11:30:20.352Z | 2614-0206 | 1462 | capture | 298.53 | amex | 5393 | captured | 00 | ch\_J9EX1TXTSGQ2 | idk-6497ec |
| ch\_S26V0NH7CG4A | 2026-02-11T11:41:34.807Z | 2614-0278 | 1605 | auth | 431.21 | visa | 4344 | approved | 00 / AVS Y |   | idk-e95f9c |
| ch\_3B7100YAFAH8 | 2026-02-11T11:41:36.207Z | 2614-0278 | 1605 | capture | 431.21 | visa | 4344 | captured | 00 | ch\_S26V0NH7CG4A | idk-e95f9c |
| ch\_K521ERJ0FSQX | 2026-02-11T11:44:56.345Z | 2614-0271 | 1583 | auth | 1459.48 | discover | 7602 | approved | 00 / AVS Y |   | idk-5fbc71 |
| ch\_NS1TVVC0365Y | 2026-02-11T11:44:57.745Z | 2614-0271 | 1583 | capture | 1459.48 | discover | 7602 | captured | 00 | ch\_K521ERJ0FSQX | idk-5fbc71 |
| ch\_B6AHJ7QG0AJH | 2026-02-11T11:46:17.562Z | 2614-0118 | 1257 | auth | 530.72 | discover | 8562 | approved | 00 / AVS Y |   | idk-f6315b |
| ch\_WETGNB0YB21V | 2026-02-11T11:46:18.962Z | 2614-0118 | 1257 | capture | 530.72 | discover | 8562 | captured | 00 | ch\_B6AHJ7QG0AJH | idk-f6315b |
| ch\_BTM2ND4RH36H | 2026-02-11T11:52:10.628Z | 2614-0018 | 1035 | auth | 265.36 | amex | 5102 | approved | 00 / AVS Y |   | idk-43f6b9 |
| ch\_B5SAC1VEQ0P0 | 2026-02-11T11:52:12.028Z | 2614-0018 | 1035 | capture | 265.36 | amex | 5102 | captured | 00 | ch\_BTM2ND4RH36H | idk-43f6b9 |
| ch\_2XR6DY4XBYNH | 2026-02-11T12:01:20.303Z | 2614-0182 | 1406 | auth | 862.42 | visa | 3437 | approved | 00 / AVS Y |   | idk-ad752f |
| ch\_Q8WSZWBVRK8Y | 2026-02-11T12:01:21.703Z | 2614-0182 | 1406 | capture | 862.42 | visa | 3437 | captured | 00 | ch\_2XR6DY4XBYNH | idk-ad752f |
| ch\_FS79SJ42PMJJ | 2026-02-11T12:04:23.474Z | 2614-0058 | 1120 | auth | 961.93 | mastercard | 5297 | approved | 00 / AVS Y |   | idk-926c72 |
| ch\_TZY678AVS0CV | 2026-02-11T12:04:24.874Z | 2614-0058 | 1120 | capture | 961.93 | mastercard | 5297 | captured | 00 | ch\_FS79SJ42PMJJ | idk-926c72 |
| ch\_JT5HWX9N4M77 | 2026-02-11T12:06:40.914Z | 2614-0081 | 1173 | auth | 238.82 | mastercard | 2811 | approved | 00 / AVS Y |   | idk-4ac214 |
| ch\_09GZ32RX5GC0 | 2026-02-11T12:06:42.314Z | 2614-0081 | 1173 | capture | 238.82 | mastercard | 2811 | captured | 00 | ch\_JT5HWX9N4M77 | idk-4ac214 |
| ch\_XHS4CQE2ABDH | 2026-02-11T12:14:03.268Z | 2614-0287 | 1631 | auth | 331.70 | visa | 6872 | approved | 00 / AVS Y |   | idk-7c900a |
| ch\_PK35CQWYF7YW | 2026-02-11T12:14:04.668Z | 2614-0287 | 1631 | capture | 331.70 | visa | 6872 | captured | 00 | ch\_XHS4CQE2ABDH | idk-7c900a |
| ch\_WVM629AB8ZD5 | 2026-02-11T12:14:15.227Z | 2614-0242 | 1529 | auth | 364.87 | mastercard | 4938 | approved | 00 / AVS Y |   | idk-4c5beb |
| ch\_APCBMK3V2RQQ | 2026-02-11T12:14:16.627Z | 2614-0242 | 1529 | capture | 364.87 | mastercard | 4938 | captured | 00 | ch\_WVM629AB8ZD5 | idk-4c5beb |
| ch\_ZRRFY2SSY53Y | 2026-02-11T12:25:21.231Z | 2614-0009 | 1024 | auth | 199.02 | mastercard | 8821 | approved | 00 / AVS Y |   | idk-bc2b69 |
| ch\_PN0NV8KEA07R | 2026-02-11T12:25:22.631Z | 2614-0009 | 1024 | capture | 199.02 | mastercard | 8821 | captured | 00 | ch\_ZRRFY2SSY53Y | idk-bc2b69 |
| ch\_GSFVJ9J12ETT | 2026-02-11T12:46:22.902Z | 2614-0146 | 1311 | auth | 265.36 | mastercard | 4156 | approved | 00 / AVS Y |   | idk-bc1c81 |
| ch\_R8BXQWD2DDV0 | 2026-02-11T12:46:24.302Z | 2614-0146 | 1311 | capture | 265.36 | mastercard | 4156 | captured | 00 | ch\_GSFVJ9J12ETT | idk-bc1c81 |
| ch\_0D92RGVE842A | 2026-02-11T12:48:13.829Z | 2614-0034 | 1078 | auth | 3350.17 | mastercard | 6607 | approved | 00 / AVS Y |   | idk-5d0309 |
| ch\_SQYJ311F5D8Y | 2026-02-11T12:48:15.229Z | 2614-0034 | 1078 | capture | 3350.17 | mastercard | 6607 | captured | 00 | ch\_0D92RGVE842A | idk-5d0309 |
| ch\_NEF717B2WHSY | 2026-02-11T12:54:23.193Z | 2614-0072 | 1159 | auth | 563.89 | mastercard | 8690 | approved | 00 / AVS Y |   | idk-72b57e |
| ch\_BFQ6S8Z6RKB2 | 2026-02-11T12:54:24.593Z | 2614-0072 | 1159 | capture | 563.89 | mastercard | 8690 | captured | 00 | ch\_NEF717B2WHSY | idk-72b57e |
| ch\_EAF1BF83GASC | 2026-02-11T13:05:47.907Z | 2614-0137 | 1291 | auth | 106.14 | amex | 7553 | approved | 00 / AVS Y |   | idk-52b73b |
| ch\_GP7XJ46JW0GC | 2026-02-11T13:05:49.307Z | 2614-0137 | 1291 | capture | 106.14 | amex | 7553 | captured | 00 | ch\_EAF1BF83GASC | idk-52b73b |
| ch\_SMWHDEVF3AKE | 2026-02-11T13:09:44.011Z | 2614-0107 | 1227 | auth | 1260.46 | visa | 1661 | approved | 00 / AVS Y |   | idk-8e139d |
| ch\_DG9CQF0RY6N2 | 2026-02-11T13:09:45.411Z | 2614-0107 | 1227 | capture | 1260.46 | visa | 1661 | captured | 00 | ch\_SMWHDEVF3AKE | idk-8e139d |
| ch\_H6Z8MY2NSR9M | 2026-02-11T13:11:54.826Z | 2614-0276 | 1600 | auth | 1260.46 | visa | 4244 | approved | 00 / AVS Y |   | idk-58197c |
| ch\_7XBR7PGTYVCT | 2026-02-11T13:11:56.226Z | 2614-0276 | 1600 | capture | 1260.46 | visa | 4244 | captured | 00 | ch\_H6Z8MY2NSR9M | idk-58197c |
| ch\_CC12SKPTA3AY | 2026-02-11T13:19:26.728Z | 2614-0061 | 1129 | auth | 1446.21 | visa | 5663 | approved | 00 / AVS Y |   | idk-4fae50 |
| ch\_T44DE66YDVZG | 2026-02-11T13:19:28.128Z | 2614-0061 | 1129 | capture | 1446.21 | visa | 5663 | captured | 00 | ch\_CC12SKPTA3AY | idk-4fae50 |
| ch\_JM5N1K32BXCF | 2026-02-11T13:29:11.508Z | 2614-0059 | 1121 | auth | 265.36 | visa | 3461 | approved | 00 / AVS Y |   | idk-891933 |
| ch\_84A50JMVNGE1 | 2026-02-11T13:29:12.908Z | 2614-0059 | 1121 | capture | 265.36 | visa | 3461 | captured | 00 | ch\_JM5N1K32BXCF | idk-891933 |
| ch\_6MRNNZMJTGHR | 2026-02-11T13:29:26.435Z | 2614-0286 | 1629 | auth | 132.68 | amex | 4382 | approved | 00 / AVS Y |   | idk-2dfbc9 |
| ch\_VCF2PKGYA008 | 2026-02-11T13:29:27.835Z | 2614-0286 | 1629 | capture | 132.68 | amex | 4382 | captured | 00 | ch\_6MRNNZMJTGHR | idk-2dfbc9 |
| ch\_G7RJGRP6M533 | 2026-02-11T13:29:45.661Z | 2614-0105 | 1223 | auth | 298.53 | amex | 4828 | approved | 00 / AVS Y |   | idk-c5f820 |
| ch\_151XJ98MSJBR | 2026-02-11T13:29:47.061Z | 2614-0105 | 1223 | capture | 298.53 | amex | 4828 | captured | 00 | ch\_G7RJGRP6M533 | idk-c5f820 |
| ch\_HYPPPT29VZ6H | 2026-02-11T13:38:39.560Z | 2614-0155 | 1335 | auth | 92.88 | mastercard | 8527 | approved | 00 / AVS Y |   | idk-06a243 |
| ch\_SYE2X26B3MSV | 2026-02-11T13:38:40.960Z | 2614-0155 | 1335 | capture | 92.88 | mastercard | 8527 | captured | 00 | ch\_HYPPPT29VZ6H | idk-06a243 |
| ch\_PS15K0SGFMKY | 2026-02-11T13:40:59.793Z | 2614-0008 | 1023 | auth | 1194.12 | visa | 8172 | approved | 00 / AVS Y |   | idk-3679bb |
| ch\_BK4KBWDGPHR9 | 2026-02-11T13:41:01.193Z | 2614-0008 | 1023 | capture | 1194.12 | visa | 8172 | captured | 00 | ch\_PS15K0SGFMKY | idk-3679bb |
| ch\_YSV888AABVHE | 2026-02-11T13:50:22.000Z | 2614-0170 | 1375 | auth | 2255.56 | amex | 2008 | approved | 00 / AVS Y |   | idk-9bee5b |
| ch\_GE54HQZCD0KM | 2026-02-11T13:50:23.400Z | 2614-0170 | 1375 | capture | 2255.56 | amex | 2008 | captured | 00 | ch\_YSV888AABVHE | idk-9bee5b |
| ch\_FSAYKS9JA4SG | 2026-02-11T14:00:18.227Z | 2614-0253 | 1548 | auth | 563.89 | visa | 8737 | approved | 00 / AVS Y |   | idk-7a5a46 |
| ch\_D83P51WXP51K | 2026-02-11T14:00:19.627Z | 2614-0253 | 1548 | capture | 563.89 | visa | 8737 | captured | 00 | ch\_FSAYKS9JA4SG | idk-7a5a46 |
| ch\_0SBPSSBJK9P3 | 2026-02-11T14:00:54.227Z | 2614-0253 | 1548 | auth | 563.89 | visa | 8737 | approved | 00 / AVS Y |   | idk-8ea080 |
| ch\_55W1G8WBJBWA | 2026-02-11T14:00:55.627Z | 2614-0253 | 1548 | capture | 563.89 | visa | 8737 | captured | 00 | ch\_0SBPSSBJK9P3 | idk-8ea080 |
| ch\_8WEQWEXS1KWX | 2026-02-11T14:01:57.659Z | 2614-0070 | 1155 | auth | 663.40 | visa | 9534 | approved | 00 / AVS Y |   | idk-1a4186 |
| ch\_P7N1Z4H92JBB | 2026-02-11T14:01:59.059Z | 2614-0070 | 1155 | capture | 663.40 | visa | 9534 | captured | 00 | ch\_8WEQWEXS1KWX | idk-1a4186 |
| ch\_XBN8QP3AT8VR | 2026-02-11T14:10:45.747Z | 2614-0002 | 1009 | auth | 248.00 | visa | 5474 | approved | 00 / AVS Y |   | idk-3827f0 |
| ch\_SB26V8DA8S79 | 2026-02-11T14:10:47.147Z | 2614-0002 | 1009 | capture | 248.00 | visa | 5474 | captured | 00 | ch\_XBN8QP3AT8VR | idk-3827f0 |
| ch\_JG3RSJZDD6XR | 2026-02-11T14:12:08.000Z | 2614-0114 | 1247 | auth | 1061.44 | visa | 6120 | approved | 00 / AVS Y |   | idk-4b8f02 |
| ch\_GWTKVT6B1KSK | 2026-02-11T14:12:09.400Z | 2614-0114 | 1247 | capture | 1061.44 | visa | 6120 | captured | 00 | ch\_JG3RSJZDD6XR | idk-4b8f02 |
| ch\_762RWKX2VP49 | 2026-02-11T14:12:49.000Z | 2614-0114 | 1247 | auth | 1061.44 | visa | 6120 | approved | 00 / AVS Y |   | idk-9075e0 |

… (215 more rows in the original file)

## client\_errors.csv

[Open the file](inputs/client_errors.csv) · CSV table, 51 KB

| ts\_utc | release | message | source | page | paddle | user\_agent |
|---|---|---|---|---|---|---|
| 2026-02-10T22:00:22.490Z | 2026.02.1 | TypeError: Failed to fetch | bid-panel.min.js:1:20377 | /account/watchlist | 1029 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:00:49.332Z | 2026.02.1 | AbortError: The user aborted a request. | search.min.js:1:7715 | /sales/2614 | 1411 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 |
| 2026-02-10T22:01:20.653Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /account/watchlist | 1181 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 |
| 2026-02-10T22:02:46.566Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/276 | 1385 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_7\_9 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:03:36.256Z | 2026.02.1 | AbortError: The user aborted a request. | search.min.js:1:7715 | /account/watchlist | 1328 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:04:05.011Z | 2026.02.1 | Script error. | :0:0 | /sales/2614 | 1403 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:04:49.574Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/34 | 1216 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_7\_9 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:07:07.778Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /account/watchlist | 1135 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 |
| 2026-02-10T22:08:42.004Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /lots/332 | 1468 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:08:55.624Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /lots/22 | 1062 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:09:07.628Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /lots/25 | 1578 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:09:08.029Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /sales/2614 | 1063 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:09:35.715Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/294 | 1437 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:10:03.787Z | 2026.02.1 | AbortError: The user aborted a request. | search.min.js:1:7715 | /account/watchlist | 1469 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:10:34.015Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/393 | 1519 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:11:58.805Z | 2026.02.1 | Script error. | :0:0 | /lots/82 | 1294 | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 |
| 2026-02-10T22:12:41.375Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /account/watchlist | 1085 | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 |
| 2026-02-10T22:13:12.729Z | 2026.02.1 | Script error. | :0:0 | /lots/92 | 1310 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:15:38.531Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/265 | 1519 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:21:48.108Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/106 | 1470 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_6) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6 Safari/605.1.15 |
| 2026-02-10T22:29:55.630Z | 2026.02.1 | NotAllowedError: play() failed because the user didn't interact with the document first. | lot-video.min.js:1:902 | /lots/149 | 1231 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 |
| 2026-02-10T22:36:11.733Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /sales/2614 | 1631 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:36:50.412Z | 2026.02.1 | NotAllowedError: play() failed because the user didn't interact with the document first. | lot-video.min.js:1:902 | /sales/2614 | 1407 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:40:38.106Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/259 | 1108 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:42:14.784Z | 2026.02.1 | AbortError: The user aborted a request. | search.min.js:1:7715 | /sales/2614 | 1206 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 |
| 2026-02-10T22:47:43.238Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/244 | 1437 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:49:50.209Z | 2026.02.1 | Script error. | :0:0 | /lots/45 | 1084 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T22:52:05.394Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/157 | 1108 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-10T22:52:54.785Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/334 | 1253 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:02:24.424Z | 2026.02.1 | TypeError: Failed to fetch | bid-panel.min.js:1:20377 | /lots/419 | 1345 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_6\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:04:11.000Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/44 | 1071 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:05:57.625Z | 2026.02.1 | TypeError: Failed to fetch | bid-panel.min.js:1:20377 | /lots/238 | 1416 | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 |
| 2026-02-10T23:06:11.901Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/326 | 1360 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:11:52.000Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/44 | 1071 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:12:36.714Z | 2026.02.1 | AbortError: The user aborted a request. | search.min.js:1:7715 | /sales/2614 | 1202 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 |
| 2026-02-10T23:16:18.421Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /lots/103 | 1500 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:17:30.000Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/44 | 1071 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:17:32.317Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /sales/2614 | 1494 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:17:41.852Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /account/watchlist | 1243 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:18:04.305Z | 2026.02.1 | TypeError: Load failed | bid-panel.min.js:1:20377 | /sales/2614 | 1357 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T23:20:02.000Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/44 | 1071 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:26:05.413Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/42 | 1360 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:28:19.343Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /account/watchlist | 1063 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T23:29:48.199Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/383 | 1178 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:30:50.961Z | 2026.02.1 | NotAllowedError: play() failed because the user didn't interact with the document first. | lot-video.min.js:1:902 | /lots/60 | 1401 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_6\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:33:49.772Z | 2026.02.1 | Script error. | :0:0 | /account/watchlist | 1366 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T23:38:58.590Z | 2026.02.1 | TypeError: Failed to fetch | bid-panel.min.js:1:20377 | /sales/2614 | 1296 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T23:39:16.721Z | 2026.02.1 | TypeError: Failed to fetch | bid-panel.min.js:1:20377 | /account/watchlist | 1556 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:43:38.000Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/254 | 1108 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:43:45.603Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/189 | 1216 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_7\_9 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:54:14.162Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/257 | 1178 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:57:46.807Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/225 | 1059 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_7\_9 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 |
| 2026-02-10T23:57:47.830Z | 2026.02.1 | NotAllowedError: play() failed because the user didn't interact with the document first. | lot-video.min.js:1:902 | /sales/2614 | 1557 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 |
| 2026-02-10T23:58:17.042Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/365 | 1470 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_6) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6 Safari/605.1.15 |
| 2026-02-11T00:00:12.773Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /lots/410 | 1452 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 |
| 2026-02-11T00:06:24.248Z | 2026.02.1 | ResizeObserver loop completed with undelivered notifications. | vendor.min.js:2:11840 | /sales/2614 | 1095 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 |
| 2026-02-11T00:12:50.446Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/293 | 1140 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_6) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6 Safari/605.1.15 |
| 2026-02-11T00:15:22.240Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/200 | 1437 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |
| 2026-02-11T00:19:43.882Z | 2026.02.1 | SyntaxError: Invalid regular expression: invalid group specifier name | bid-panel.min.js:1:48211 | /lots/229 | 1253 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 |

… (152 more rows in the original file)

## conditions\_of\_sale\_HV-COS-14.pdf

[Open the file](inputs/conditions_of_sale_HV-COS-14.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
HV-COS 14   |   Habersham & Vail Auctioneers, 2180 Louisville Road, Savannah, Georgia 31415
1
Habersham & Vail Auctioneers
Conditions of Sale for Timed Online Auctions
Form HV-COS 14, effective 2 January 2026. Applies to Sale 2614 and every timed online sale until replaced.
1. These Conditions
These Conditions, together with the lot descriptions, form the contract between Habersham & Vail Auctioneers
("the Auctioneer"), acting for its consignors, and each registered bidder. By registering for a sale the bidder
accepts them.
All times given by the Auctioneer are Eastern Time. A "business day" is Monday to Friday, excluding federal
holidays. The gallery and offices keep the same days, 9:00 a.m. to 5:00 p.m.
2. Registration
Every bidder must hold an approved paddle number. The Auctioneer may ask for identification, a bank
reference or a deposit, and may decline or suspend a registration without giving a reason. The paddle holder is
responsible for every bid placed through the paddle holder's account.
Changes to the email address, postal address or payment card on an account are made by the paddle holder
while signed in, or by the Bids Desk after it has called the paddle holder on the telephone number already on
file.
3. How timed bidding works
(a) Lots close one after another at thirty-second intervals from the advertised start. The closing time that
governs is the time kept by the Auctioneer's system.
(b) A bidder enters a maximum bid. The system bids for the bidder, one increment at a time, only as far as is
needed to keep the lead and never above the maximum.
(c) The increments are:
Standing price
Next bid
$0 to $99
$10
$100 to $499
$25
$500 to $999
$50
$1,000 to $2,499
$100
$2,500 to $4,999
$250
$5,000 to $9,999
$500
$10,000 and above
$1,000
(d) All lots in Sale 2614 are offered without reserve.
4. Extended closing
A bid accepted in the last two minutes before a lot closes moves that lot's close to two minutes after the bid.
This repeats for as long as bids continue to arrive in the last two minutes. Other lots are not affected.
5. Ways to bid
Bids may be placed on the website while signed in, by telephone with the Bids Desk, or on a signed absentee
bid form received by the Bids Desk no later than noon on the day of the sale. Telephone bidding must be
arranged by noon on the day of the sale. No bid is accepted by email, text message or social media.

--- page 2 of 3 ---
HV-COS 14   |   Habersham & Vail Auctioneers, 2180 Louisville Road, Savannah, Georgia 31415
2
6. Withdrawing a bid
A bid is a binding offer. The Director of Auction Operations may void a bid that contains an obvious keying
error if the bidder gives written notice of it, at any published address of the Auctioneer, before the lot closes.
7. Tied bids
Where two bidders have entered the same maximum, the maximum received first takes precedence and the lot
stands at that amount.
8. Notices
Outbid notices, reminders and similar messages are a courtesy. They may be delayed or may not arrive, and
their absence does not affect a sale.
9. Errors, platform failure and disputes
(a) A bidder who disputes the result of a lot must say so in writing within three business days after the day the
sale closes.
(b) If a bid reached the Auctioneer's platform before the lot closed but was not recorded, or if there is any
other error or dispute about a result, the Director of Auction Operations may confirm the sale to the
recorded buyer, reopen the lot between the bidders concerned, or cancel the sale. The decision is final and
will be given no later than the fifth business day after the day the sale closes.
(c) While a lot is under review under this section, title does not pass and the lot may not be released, whether
or not it has been paid for.
(d) The Auctioneer does not guarantee uninterrupted access to the website and its liability for any platform
failure is limited to the buyer's premium on the lot concerned.
10. Confidentiality
The identity of bidders and buyers, and the maximum bids they enter, are confidential both during and after a
sale. The website shows paddle numbers and standing prices only.
11. Invoices and payment
(a) A buyer's premium of 24% is added to the hammer price. Georgia sales tax at 7% is charged on the
hammer price and premium, as all lots are delivered at the Savannah gallery, unless a resale certificate is
on file.
(b) Invoices are issued on the night of the sale and are payable within seven days of the sale. The buyer may
pay by card while signed in to the website, by cashier's check, or by wire.
(c) Wires are accepted only to the Auctioneer's client account at Tybee Roads Bank & Trust, account ending
4471. These details do not change during the life of these Conditions. The Auctioneer does not send or
change wire details by email.
12. Collection
Paid lots may be collected from the gallery dock, 2180 Louisville Road, Savannah, by appointment with the
Shipping Desk. The buyer or carrier must show the pickup pass for the invoice. Lots not collected within
fourteen days may be moved to storage at the buyer's expense.
13. Consignors
A consignor may not bid on the consignor's own property, directly or through another person.

--- page 3 of 3 ---
HV-COS 14   |   Habersham & Vail Auctioneers, 2180 Louisville Road, Savannah, Georgia 31415
3
14. Staff bidding
Employees of the Auctioneer may bid for their own collections only by entering a single maximum bid before
the first lot of the sale begins to close. Employees may not bid once closing has begun.
15. Law
These Conditions are governed by the laws of the State of Georgia. Any claim shall be brought in the courts of
Chatham County.
```

## mail\_events.csv

[Open the file](inputs/mail_events.csv) · CSV table, 203 KB

| queued\_utc | message\_id | stream | type | list | from | recipient | subject | status | completed\_utc | attempts | detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-12-04T12:03:11Z | &lt;8d446c06c04d@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | isolberg@northquaymail.com | This week at Habersham &amp; Vail | delivered | 2025-12-04T12:03:16Z | 1 | 250 2.0.0 OK |
| 2025-12-04T12:07:07Z | &lt;c13be802602c@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | This week at Habersham &amp; Vail | delivered | 2025-12-04T12:07:08Z | 1 | 250 2.0.0 OK |
| 2025-12-04T13:40:02Z | &lt;bdecdaac073e@mta.habershamvail.com&gt; | campaign | complaint | Weekly Highlights | news@habershamvail.com | isolberg@northquaymail.com | (feedback loop report) | recorded | 2025-12-04T13:40:07Z | 1 | recipient marked message as spam; address added to account-wide suppression list |
| 2025-12-11T12:06:45Z | &lt;740fe10b4e3f@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | This week at Habersham &amp; Vail | delivered | 2025-12-11T12:06:49Z | 1 | 250 2.0.0 OK |
| 2025-12-18T12:05:17Z | &lt;49fc77ae63dd@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | This week at Habersham &amp; Vail | delivered | 2025-12-18T12:05:19Z | 1 | 250 2.0.0 OK |
| 2026-01-08T12:10:31Z | &lt;b9ffe6383fa9@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | This week at Habersham &amp; Vail | delivered | 2026-01-08T12:10:33Z | 1 | 250 2.0.0 OK |
| 2026-01-14T12:10:36Z | &lt;648b1e0a1c25@mta.habershamvail.com&gt; | campaign | campaign | Gallery Events | news@habershamvail.com | jfarley@uplandcable.net | Preview evening, Winter Estates | delivered | 2026-01-14T12:10:40Z | 1 | 250 2.0.0 OK |
| 2026-01-15T12:14:03Z | &lt;bb5ebcbc8abf@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | This week at Habersham &amp; Vail | delivered | 2026-01-15T12:14:08Z | 1 | 250 2.0.0 OK |
| 2026-01-22T12:14:58Z | &lt;7479737b8549@mta.habershamvail.com&gt; | campaign | campaign | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | This week at Habersham &amp; Vail | delivered | 2026-01-22T12:15:01Z | 1 | 250 2.0.0 OK |
| 2026-01-26T13:51:30Z | &lt;a4063f3309a5@mta.habershamvail.com&gt; | campaign | unsubscribe | Weekly Highlights | news@habershamvail.com | jfarley@uplandcable.net | (one-click unsubscribe) | recorded | 2026-01-26T13:51:33Z | 1 | list-unsubscribe click; removed from Weekly Highlights only |
| 2026-01-28T12:04:38Z | &lt;1b8876501a23@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | msloane@wilmingtonislandmail.com | Sale Alerts: Sale 2614 is now open for bidding | delivered | 2026-01-28T12:04:42Z | 1 | 250 2.0.0 OK |
| 2026-01-28T12:06:15Z | &lt;ca41c405e531@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | jfarley@uplandcable.net | Sale 2614 is now open for bidding | delivered | 2026-01-28T12:06:17Z | 1 | 250 2.0.0 OK |
| 2026-01-28T12:07:33Z | &lt;d91b57045dd3@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | gordon@lytlemarineantiques.com | Sale Alerts: Sale 2614 is now open for bidding | delivered | 2026-01-28T12:07:38Z | 1 | 250 2.0.0 OK |
| 2026-01-28T12:08:06Z | &lt;e65ece7e7fa3@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | rita.b@mobilebaymail.com | Sale Alerts: Sale 2614 is now open for bidding | delivered | 2026-01-28T12:08:09Z | 1 | 250 2.0.0 OK |
| 2026-01-28T12:13:44Z | &lt;9be06df9bfeb@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | lashby@palmbluffmail.com | Sale Alerts: Sale 2614 is now open for bidding | delivered | 2026-01-28T12:13:47Z | 1 | 250 2.0.0 OK |
| 2026-02-04T12:06:52Z | &lt;f7aacc2198ef@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | jfarley@uplandcable.net | One week left: Winter Estates | delivered | 2026-02-04T12:06:55Z | 1 | 250 2.0.0 OK |
| 2026-02-04T12:10:35Z | &lt;d58ff5887324@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | lashby@palmbluffmail.com | Sale Alerts: One week left: Winter Estates | delivered | 2026-02-04T12:10:36Z | 1 | 250 2.0.0 OK |
| 2026-02-04T12:11:59Z | &lt;a1d5978eb120@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | rita.b@mobilebaymail.com | Sale Alerts: One week left: Winter Estates | delivered | 2026-02-04T12:12:03Z | 1 | 250 2.0.0 OK |
| 2026-02-04T12:12:28Z | &lt;c0b06c6537a3@mta.habershamvail.com&gt; | campaign | campaign | Sale Alerts | news@habershamvail.com | nathan@greerandsonsrestoration.com | Sale Alerts: One week left: Winter Estates | delivered | 2026-02-04T12:12:32Z | 1 | 250 2.0.0 OK |
| 2026-02-06T12:09:37Z | &lt;ede580df3044@mta.habershamvail.com&gt; | campaign | campaign | Gallery Events | news@habershamvail.com | jfarley@uplandcable.net | Coffee and catalogues, Saturday 14 February | delivered | 2026-02-06T12:09:38Z | 1 | 250 2.0.0 OK |
| 2026-02-10T05:22:32Z | &lt;51b6bb887fdc@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | sdixon@mobilebaymail.com | You have been outbid on lot 54 | delivered | 2026-02-10T05:22:38Z | 1 | 250 2.0.0 OK |
| 2026-02-10T05:37:34Z | &lt;72d3ae4b01fe@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | ydixon@tidecreek.net | You have been outbid on lot 115 | delivered | 2026-02-10T05:37:37Z | 1 | 250 2.0.0 OK |
| 2026-02-10T05:39:56Z | &lt;94be7fb2c364@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | gshearouse@sandgnatmail.com | You have been outbid on lot 35 | delivered | 2026-02-10T05:39:59Z | 1 | 250 2.0.0 OK |
| 2026-02-10T05:57:30Z | &lt;ff7665eff714@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | glennc45@oldfortmail.com | You have been outbid on lot 357 | delivered | 2026-02-10T05:57:32Z | 1 | 250 2.0.0 OK |
| 2026-02-10T05:58:58Z | &lt;c62c2cf372aa@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | calvin.hagan@tidecreek.net | You have been outbid on lot 67 | delivered | 2026-02-10T05:59:01Z | 1 | 250 2.0.0 OK |
| 2026-02-10T06:09:14Z | &lt;1ebc6bad6b18@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | dorothy.arnett@piedmontpost.net | You have been outbid on lot 21 | delivered | 2026-02-10T06:09:17Z | 1 | 250 2.0.0 OK |
| 2026-02-10T06:10:44Z | &lt;305826938636@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | simone.holt@palmbluffmail.com | You have been outbid on lot 337 | delivered | 2026-02-10T06:10:46Z | 1 | 250 2.0.0 OK |
| 2026-02-10T06:20:36Z | &lt;dacb405d86a8@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | harmoni@uplandcable.net | You have been outbid on lot 10 | delivered | 2026-02-10T06:20:37Z | 1 | 250 2.0.0 OK |
| 2026-02-10T06:36:23Z | &lt;1cc489d8c0ec@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | screvenv@uplandcable.net | You have been outbid on lot 20 | delivered | 2026-02-10T06:36:27Z | 1 | 250 2.0.0 OK |
| 2026-02-10T07:03:22Z | &lt;4d0ddf69fa4a@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | rosalindz77@uplandcable.net | You have been outbid on lot 60 | delivered | 2026-02-10T07:03:26Z | 1 | 250 2.0.0 OK |
| 2026-02-10T07:41:58Z | &lt;d30e504c9f2e@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | loncons@sandgnatmail.com | You have been outbid on lot 47 | delivered | 2026-02-10T07:42:02Z | 1 | 250 2.0.0 OK |
| 2026-02-10T07:49:04Z | &lt;ed99e27df6c2@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | dbowers@northquaymail.com | You have been outbid on lot 384 | delivered | 2026-02-10T07:49:08Z | 1 | 250 2.0.0 OK |
| 2026-02-10T08:10:04Z | &lt;b7c57220cdc2@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | carla.rahn@uplandcable.net | You have been outbid on lot 368 | delivered | 2026-02-10T08:10:10Z | 1 | 250 2.0.0 OK |
| 2026-02-10T08:45:30Z | &lt;de08a09f1cff@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | elained51@uplandcable.net | You have been outbid on lot 203 | delivered | 2026-02-10T08:45:34Z | 1 | 250 2.0.0 OK |
| 2026-02-10T09:32:46Z | &lt;8de19f0463c6@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | flowersj@oldfortmail.com | You have been outbid on lot 299 | delivered | 2026-02-10T09:32:50Z | 1 | 250 2.0.0 OK |
| 2026-02-10T10:32:54Z | &lt;7d47eecb5a42@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | nora.waters@wilmingtonislandmail.com | You have been outbid on lot 197 | delivered | 2026-02-10T10:32:58Z | 1 | 250 2.0.0 OK |
| 2026-02-10T11:58:57Z | &lt;bfe11a4a0ddc@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | gdurden@sandgnatmail.com | You have been outbid on lot 38 | delivered | 2026-02-10T11:58:59Z | 1 | 250 2.0.0 OK |
| 2026-02-10T12:07:54Z | &lt;d599ef9d08cf@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | sylviad45@oldfortmail.com | You have been outbid on lot 6 | delivered | 2026-02-10T12:07:57Z | 1 | 250 2.0.0 OK |
| 2026-02-10T12:22:28Z | &lt;f639c45846f0@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | lorraine.sikes@tidecreek.net | You have been outbid on lot 340 | delivered | 2026-02-10T12:22:32Z | 1 | 250 2.0.0 OK |
| 2026-02-10T12:34:20Z | &lt;ec42791ed8be@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | stellae83@mobilebaymail.com | You have been outbid on lot 43 | delivered | 2026-02-10T12:34:25Z | 1 | 250 2.0.0 OK |
| 2026-02-10T12:37:45Z | &lt;3722b6c3ece9@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | esther.hendrix@wilmingtonislandmail.com | You have been outbid on lot 199 | delivered | 2026-02-10T12:37:47Z | 1 | 250 2.0.0 OK |
| 2026-02-10T13:00:08Z | &lt;b1a014c001b1@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | sblount@piedmontpost.net | You have been outbid on lot 112 | delivered | 2026-02-10T13:00:10Z | 1 | 250 2.0.0 OK |
| 2026-02-10T13:59:58Z | &lt;a6dc352f3c26@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | nmosley@piedmontpost.net | You have been outbid on lot 315 | delivered | 2026-02-10T14:00:03Z | 1 | 250 2.0.0 OK |
| 2026-02-10T14:34:48Z | &lt;c2a9262880b8@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | selman57@wilmingtonislandmail.com | You have been outbid on lot 231 | delivered | 2026-02-10T14:34:52Z | 1 | 250 2.0.0 OK |
| 2026-02-10T14:41:28Z | &lt;7e33a7db1cc4@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | eugene.ames@palmbluffmail.com | You have been outbid on lot 205 | delivered | 2026-02-10T14:41:30Z | 1 | 250 2.0.0 OK |
| 2026-02-10T14:45:27Z | &lt;3a41fdbeb831@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | cdixon@lowgroundmail.net | You have been outbid on lot 307 | delivered | 2026-02-10T14:45:30Z | 1 | 250 2.0.0 OK |
| 2026-02-10T15:08:38Z | &lt;a337a876982d@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | maureen.sapp@piedmontpost.net | You have been outbid on lot 269 | delivered | 2026-02-10T15:08:43Z | 1 | 250 2.0.0 OK |
| 2026-02-10T15:09:53Z | &lt;04abea264fc6@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | emmett.dixon@wilmingtonislandmail.com | You have been outbid on lot 208 | delivered | 2026-02-10T15:09:56Z | 1 | 250 2.0.0 OK |
| 2026-02-10T15:22:46Z | &lt;c8565086f65b@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | minorg@oldfortmail.com | You have been outbid on lot 338 | delivered | 2026-02-10T15:22:51Z | 1 | 250 2.0.0 OK |
| 2026-02-10T16:25:11Z | &lt;8052ef08b2a1@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | joanq83@uplandcable.net | You have been outbid on lot 405 | delivered | 2026-02-10T16:25:14Z | 1 | 250 2.0.0 OK |
| 2026-02-10T16:31:09Z | &lt;e49f552eeb75@mta.habershamvail.com&gt; | transactional | outbid |   | bids@habershamvail.com | lilag61@piedmontpost.net | You have been outbid on lot 29 | delivered | 2026-02-10T16:31:13Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:30Z | &lt;bd2340c78364@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | cchisholm@tidecreek.net | Reminder: lot 41 on your watchlist closes today at 6:20 PM | delivered | 2026-02-10T17:00:35Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:31Z | &lt;ef024f4d2fcb@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | yvette.mccall@lowgroundmail.net | Reminder: lot 298 on your watchlist closes today at 8:28 PM | delivered | 2026-02-10T17:00:35Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:31Z | &lt;c20ed1d626d5@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | dnewsome@mobilebaymail.com | Reminder: lot 70 on your watchlist closes today at 6:34 PM | delivered | 2026-02-10T17:00:36Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:32Z | &lt;690f69c85d8e@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | ruthm78@tidecreek.net | Reminder: lot 142 on your watchlist closes today at 7:10 PM | delivered | 2026-02-10T17:00:35Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:35Z | &lt;223f70f767be@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | rosalindp68@sandgnatmail.com | Reminder: lot 256 on your watchlist closes today at 8:07 PM | delivered | 2026-02-10T17:00:39Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:36Z | &lt;ec0a211829f9@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | neilc61@piedmontpost.net | Reminder: lot 249 on your watchlist closes today at 8:04 PM | delivered | 2026-02-10T17:00:37Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:36Z | &lt;80602be9dd46@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | reubenh77@palmbluffmail.com | Reminder: lot 19 on your watchlist closes today at 6:09 PM | delivered | 2026-02-10T17:00:39Z | 1 | 250 2.0.0 OK |
| 2026-02-10T17:00:37Z | &lt;f15020296d07@mta.habershamvail.com&gt; | transactional | reminder |   | bids@habershamvail.com | olivere@uplandcable.net | Reminder: lot 10 on your watchlist closes today at 6:04 PM | delivered | 2026-02-10T17:00:41Z | 1 | 250 2.0.0 OK |

… (880 more rows in the original file)

## ops\_channel\_2614.txt

[Open the file](inputs/ops_channel_2614.txt) · text, 3 KB

```
#sale-2614-ops   channel export   Tue 10 Feb 2026 16:30 to Wed 11 Feb 2026 17:30   times Eastern

Tue 10 Feb
16:31  Justin Petrov     Both nodes up. Sessions are pinned to a node as usual, so one person stays on one node all evening.
16:40  Hannah Herrera    Bids Desk has four on phones until last lot. 31 absentee forms entered.
17:22  Frances Hunt      Websupport mailbox is not staffed tonight. The automatic acknowledgement is on.
18:00  Justin Petrov     Lot 1 closing.
18:26  Hannah Herrera    Phones steady. A couple of people saying their phone will not let them bid, we took the bids by voice.
19:17  Hannah Herrera    118 finally down. That one ran eighteen minutes over.
20:09  Hannah Herrera    Callers say the page is stuck on "confirming". Is it us?
20:10  Justin Petrov     Looking. web-2 has a write lag. Health check is green on both.
20:13  Justin Petrov     Restarted the web-2 bid worker. Writes are normal from 20:13:40. First slow write I can see was 20:06:12.
20:15  Hannah Herrera    Better here.
21:30  Justin Petrov     Last lot closed. 382 of 420 sold.
21:52  Justin Petrov     Checked the ledger against the lot results and they agree on every lot, so no bids were lost in the web-2 slowdown.
22:41  Yasmin Richardson Invoices going out now.
22:58  Yasmin Richardson Done. 290 invoices.

Wed 11 Feb
08:05  Frances Hunt      Thank you all for last night. Aaron will have the websupport mailbox from tomorrow.
09:20  Yasmin Richardson For any card question I need the invoice number and the gateway transaction number, please.
11:02  Astrid Hussain    Dock list for Friday 13th so far: 10:00 Two Rivers Transport for lot 258. 11:15 walk-in, lots 12 and 40. 14:00 Islands Freight, nine lots.
11:06  Astrid Hussain    Islands say the manifest feed has been dead since Monday and they are working from paper.
14:37  Hannah Herrera    Gallery is closed Saturday for the coffee morning set-up after 2.
17:05  Hannah Herrera    Sale export is in the folder: lots, invoices, bidders as of 5 p.m.
17:12  Justin Petrov     And mine. All my files are in UTC.
         bid_ledger_2614.csv: every bid the ledger holds, since the sale opened on 30 January
         access_..._.log: both nodes, 24 hours from 22:00Z Tuesday. p= is the signed-in paddle, in= and out= are bytes, rt= is seconds, req= is the request number. cts= is the time on the bidder's own device when the bid was sent, in milliseconds
         client_errors.csv: script errors reported by browsers, same 24 hours
         mail_events.csv: what the website's mail service sent. Site messages for 10 and 11 February. Mailing list messages only for people who have written to websupport
         card_payments_2614.csv: from the gateway
         autoresponder_export.json: what is on the websupport mailbox now
17:14  Justin Petrov     Replies from the helpdesk go out by the helpdesk's own mail service, not the website's.
17:16  Frances Hunt      The queue is exported as of 5 p.m. Next timed sale is 2615, Maritime and Coastal, closing from 6:00 p.m. on Tuesday 10 March.
```

## release\_notes.md

[Open the file](inputs/release_notes.md) · text, 3 KB

# bid.habershamvail.com release notes

Newest first. Times are Eastern. Internal.

## 2026.02.2 (Monday 9 February, 07:30)

- PART-19 Partner feed, v1: the access key is no longer read from the query string, because it was being written to proxy logs. Send it as `Authorization: Bearer <key>`. Existing keys are unchanged. Partners were told by post on 12 January.
- SALE-204 Sale 2614 closing schedule loaded, 420 lots.
- WEB-611 Corrected the spelling of "appliqué" in the textile filters.

## 2026.02.1 (Monday 2 February, 07:30)

Theme: lighter lot page on phones. Lot page script down from 212 KB to 171 KB.

- WEB-588 Dropped the number-format library. Bid amounts are now formatted with one lookbehind expression in `bid-panel.js`. Saves 14 KB. Tested on current Chrome, Edge, Firefox and Safari.
- WEB-590 The countdown now runs in the browser from the lot's closing time. The once-a-second call to `/time` has been removed. About 60% fewer requests on sale night.
- WEB-593 Compact countdown header. "Closes Tue, Feb 10, 8:29 PM ET" became "Closes Tue, Feb 10, 8:29 PM" so it fits on one line at 320 px. Reminder emails use the same format.
- WEB-597 "Confirm bid" button replaced by the slide-to-confirm control (pointer and touch), to cut accidental bids.
- SEC-88 Password reset links are now strictly one-time. The link is retired the first time it is opened. It was previously retired when the new password was saved.
- WEB-601 Pickup passes: the button is greyed out for 24 hours after a card payment and then becomes active without further action.

## 2026.01.2 (Monday 19 January, 07:30)

- SEC-85 Sign-in codes are live for all accounts. "Email me a code" on the sign-in page sends a six-digit code, good for ten minutes. A password can be changed from the Account page after signing in this way.
- OPS-140 Bid intake: when the write queue on a node is slow, the node answers 202 in place of 201, holds the bid in memory, and writes it to the ledger when the queue clears. The page shows "Bid received. Confirming..." until the bid is written.
- INF-31 Proxy: request body limit set to 10 MB on all routes.
- CON-72 Consignment form wording: "up to 25 MB per photograph, 20 photographs".

## 2025.12.1 (Monday 8 December, 07:30)

- INV-40 Invoices are now PDFs at `/invoices/<sale>-<number>.pdf`, linked from the invoice email so that buyers' offices can open them. Replaces the invoice page in the account area.
- MAIL-22 One-click unsubscribe header added to the three mailing lists (Weekly Highlights, Sale Alerts, Gallery Events). Each list keeps its own opt-outs.

## sale2614\_export.xlsx

[Open the file](inputs/sale2614_export.xlsx) · Excel workbook, 90 KB

**Sheet: Lots**

| Lot | Title | Department | Consignor | Est. low | Est. high | Opening bid | Scheduled close (ET) | Actual close (ET) | Hammer | Buyer paddle | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Majolica plate, pair, 19th c. | Ceramics | C-20737 | 80 | 125 | 40 | 2026-02-10 18:00 | 2026-02-10 18:00 | 100 | 1439 | Sold |
| 2 | Appliqué quilt, early 20th c. | Rugs &amp; textiles | C-20493 | 650 | 950 | 325 | 2026-02-10 18:00 | 2026-02-10 18:00 | 600 | 1612 | Sold |
| 3 | Chinese export bowl, mid 20th c. | Ceramics | C-20876 | 50 | 80 | 20 | 2026-02-10 18:01 | 2026-02-10 18:01 | 20 | 1549 | Sold |
| 4 | Ironstone tureen, late 19th c. | Ceramics | C-20369 | 750 | 1100 | 375 | 2026-02-10 18:01 | 2026-02-10 18:01 |   |   | No bids |
| 5 | Ironstone tureen, c. 1835 | Ceramics | C-20266 | 80 | 125 | 40 | 2026-02-10 18:02 | 2026-02-10 18:02 | 60 | 1431 | Sold |
| 6 | Silver plate tea service, with losses | Silver | C-20772 | 125 | 200 | 60 | 2026-02-10 18:02 | 2026-02-10 18:02 | 90 | 1532 | Sold |
| 7 | Coverlet, indigo and white, unmarked | Rugs &amp; textiles | C-20330 | 100 | 150 | 50 | 2026-02-10 18:03 | 2026-02-10 18:03 |   |   | No bids |
| 8 | Steel engraving of Forsyth Park, c. 1920 | Works on paper | C-20691 | 80 | 125 | 40 | 2026-02-10 18:03 | 2026-02-10 18:03 | 40 | 1064 | Sold |
| 9 | Kazak runner, c. 1835 | Rugs &amp; textiles | C-20746 | 225 | 350 | 100 | 2026-02-10 18:04 | 2026-02-10 18:04 | 100 | 1323 | Sold |
| 10 | Kazak runner, restored | Rugs &amp; textiles | C-20218 | 700 | 1000 | 350 | 2026-02-10 18:04 | 2026-02-10 18:05 | 650 | 1500 | Sold |
| 11 | Brass sextant, cased, with losses | Maritime | C-20564 | 100 | 150 | 50 | 2026-02-10 18:05 | 2026-02-10 18:06 | 125 | 1223 | Sold |
| 12 | Heriz carpet, mid 20th c. | Rugs &amp; textiles | C-20361 | 80 | 125 | 40 | 2026-02-10 18:05 | 2026-02-10 18:05 | 70 | 1366 | Sold |
| 13 | Stoneware jug, alkaline glaze, early 20th c. | Ceramics | C-20667 | 50 | 80 | 20 | 2026-02-10 18:06 | 2026-02-10 18:07 | 70 | 1524 | Sold |
| 14 | Half hull model, late 19th c. | Maritime | C-20752 | 600 | 900 | 300 | 2026-02-10 18:06 | 2026-02-10 18:06 | 750 | 1487 | Sold |
| 15 | Brass student lamp, mid 20th c. | Lighting | C-20205 | 275 | 400 | 150 | 2026-02-10 18:07 | 2026-02-10 18:07 |   |   | No bids |
| 16 | Cast iron bench, fern pattern, early 20th c. | Garden &amp; architectural | C-20621 | 650 | 950 | 325 | 2026-02-10 18:07 | 2026-02-10 18:08 | 700 | 1460 | Sold |
| 17 | Pine blanket chest, early 20th c. | Furniture | C-20773 | 325 | 475 | 150 | 2026-02-10 18:08 | 2026-02-10 18:09 | 325 | 1548 | Sold |
| 18 | Ironstone tureen, restored | Ceramics | C-20270 | 100 | 150 | 50 | 2026-02-10 18:08 | 2026-02-10 18:08 | 150 | 1043 | Sold |
| 19 | Sterling water pitcher, unmarked | Silver | C-20312 | 200 | 300 | 100 | 2026-02-10 18:09 | 2026-02-10 18:09 | 225 | 1034 | Sold |
| 20 | Ironstone tureen, mid 20th c. | Ceramics | C-20813 | 200 | 275 | 100 | 2026-02-10 18:09 | 2026-02-10 18:09 | 175 | 1489 | Sold |
| 21 | Cypress shutters, set of eight, 19th c. | Garden &amp; architectural | C-20209 | 950 | 1400 | 475 | 2026-02-10 18:10 | 2026-02-10 18:10 | 650 | 1087 | Sold |
| 22 | Cast iron bench, fern pattern, c. 1920 | Garden &amp; architectural | C-20386 | 200 | 300 | 100 | 2026-02-10 18:10 | 2026-02-10 18:10 | 100 | 1503 | Sold |
| 23 | Set of six ladder-back chairs, early 20th c. | Furniture | C-20164 | 125 | 200 | 60 | 2026-02-10 18:11 | 2026-02-10 18:11 | 90 | 1073 | Sold |
| 24 | Cameo brooch, c. 1920 | Jewelry | C-20543 | 700 | 1000 | 350 | 2026-02-10 18:11 | 2026-02-10 18:11 | 900 | 1161 | Sold |
| 25 | Needlepoint panel, 19th c. | Rugs &amp; textiles | C-20626 | 1000 | 1500 | 500 | 2026-02-10 18:12 | 2026-02-10 18:12 | 1000 | 1265 | Sold |
| 26 | Still life with camellias, c. 1850 | Paintings | C-20710 | 500 | 750 | 250 | 2026-02-10 18:12 | 2026-02-10 18:12 | 550 | 1566 | Sold |
| 27 | Seed pearl necklace, mid 20th c. | Jewelry | C-20132 | 2000 | 3000 | 1000 | 2026-02-10 18:13 | 2026-02-10 18:13 | 1000 | 1392 | Sold |
| 28 | Julep cups, set of four, with losses | Silver | C-20527 | 150 | 225 | 80 | 2026-02-10 18:13 | 2026-02-10 18:13 | 150 | 1023 | Sold |
| 29 | Sterling water pitcher, monogrammed | Silver | C-20845 | 700 | 900 | 400 | 2026-02-10 18:14 | 2026-02-10 18:14 | 800 | 1247 | Sold |
| 30 | Rosewood parlor chair, early 20th c. | Furniture | C-20820 | 150 | 225 | 80 | 2026-02-10 18:14 | 2026-02-10 18:14 |   |   | No bids |
| 31 | Wicker porch settee, c. 1920 | Furniture | C-20191 | 650 | 950 | 325 | 2026-02-10 18:15 | 2026-02-10 18:15 | 950 | 1600 | Sold |
| 32 | Majolica plate, pair, c. 1880 | Ceramics | C-20528 | 70 | 100 | 40 | 2026-02-10 18:15 | 2026-02-10 18:15 | 80 | 1314 | Sold |
| 33 | Set of six ladder-back chairs, c. 1850 | Furniture | C-20450 | 175 | 250 | 90 | 2026-02-10 18:16 | 2026-02-10 18:16 |   |   | No bids |
| 34 | Heriz carpet, early 20th c. | Rugs &amp; textiles | C-20840 | 700 | 1100 | 350 | 2026-02-10 18:16 | 2026-02-10 18:18 | 650 | 1406 | Sold |
| 35 | Navigation chart, framed, unmarked | Maritime | C-20463 | 950 | 1400 | 475 | 2026-02-10 18:17 | 2026-02-10 18:17 | 1400 | 1183 | Sold |
| 36 | Diamond cluster ring, restored | Jewelry | C-20290 | 1600 | 2400 | 800 | 2026-02-10 18:17 | 2026-02-10 18:18 | 800 | 1113 | Sold |
| 37 | Brass student lamp, c. 1835 | Lighting | C-20169 | 80 | 100 | 40 | 2026-02-10 18:18 | 2026-02-10 18:18 | 100 | 1121 | Sold |
| 38 | Silver plate tea service, c. 1850 | Silver | C-20248 | 125 | 200 | 60 | 2026-02-10 18:18 | 2026-02-10 18:20 | 175 | 1420 | Sold |
| 39 | Heriz carpet, with losses | Rugs &amp; textiles | C-20488 | 550 | 800 | 275 | 2026-02-10 18:19 | 2026-02-10 18:19 | 275 | 1289 | Sold |
| 40 | Half hull model, early 20th c. | Maritime | C-20142 | 950 | 1400 | 475 | 2026-02-10 18:19 | 2026-02-10 18:19 | 950 | 1331 | Sold |
| 41 | Still life with camellias, unmarked | Paintings | C-20248 | 950 | 1400 | 475 | 2026-02-10 18:20 | 2026-02-10 18:20 | 475 | 1105 | Sold |
| 42 | Still life with camellias, 19th c. | Paintings | C-20776 | 225 | 350 | 100 | 2026-02-10 18:20 | 2026-02-10 18:20 | 100 | 1034 | Sold |
| 43 | Etching, harbor scene, signed in pencil, late 19th c. | Works on paper | C-20716 | 100 | 150 | 50 | 2026-02-10 18:21 | 2026-02-10 18:21 | 80 | 1215 | Sold |
| 44 | Pine work table, two drawers, old surface | Furniture | C-20883 | 250 | 400 | 150 | 2026-02-10 18:21 | 2026-02-10 18:21 | 250 | 1314 | Sold |
| 45 | Portrait of a gentleman, with losses | Paintings | C-20642 | 200 | 275 | 100 | 2026-02-10 18:22 | 2026-02-10 18:22 | 225 | 1029 | Sold |
| 46 | Sterling flatware service, 48 pcs, c. 1850 | Silver | C-20139 | 475 | 700 | 250 | 2026-02-10 18:22 | 2026-02-10 18:22 | 250 | 1180 | Sold |
| 47 | Coverlet, indigo and white, mid 20th c. | Rugs &amp; textiles | C-20735 | 125 | 200 | 60 | 2026-02-10 18:23 | 2026-02-10 18:23 | 100 | 1549 | Sold |
| 48 | Framed survey map, c. 1920 | Works on paper | C-20666 | 80 | 125 | 40 | 2026-02-10 18:23 | 2026-02-10 18:23 | 70 | 1180 | Sold |
| 49 | Bronze table lamp, unmarked | Lighting | C-20326 | 350 | 550 | 175 | 2026-02-10 18:24 | 2026-02-10 18:24 | 300 | 1616 | Sold |
| 50 | Etching, harbor scene, signed in pencil, c. 1850 | Works on paper | C-20657 | 225 | 350 | 100 | 2026-02-10 18:24 | 2026-02-10 18:25 | 150 | 1628 | Sold |
| 51 | Coverlet, indigo and white, with losses | Rugs &amp; textiles | C-20762 | 375 | 550 | 200 | 2026-02-10 18:25 | 2026-02-10 18:25 | 250 | 1474 | Sold |
| 52 | Cameo brooch, gold mount | Jewelry | C-20606 | 250 | 350 | 120 | 2026-02-10 18:25 | 2026-02-10 18:25 | 325 | 1185 | Sold |
| 53 | Blue transferware platter, early 20th c. | Ceramics | C-20846 | 650 | 950 | 325 | 2026-02-10 18:26 | 2026-02-10 18:26 | 900 | 1261 | Sold |
| 54 | Cameo brooch, c. 1835 | Jewelry | C-20111 | 1800 | 2500 | 900 | 2026-02-10 18:26 | 2026-02-10 18:26 | 2500 | 1483 | Sold |
| 55 | Kazak runner, c. 1850 | Rugs &amp; textiles | C-20599 | 850 | 1200 | 425 | 2026-02-10 18:27 | 2026-02-10 18:28 | 1100 | 1545 | Sold |
| 56 | Ship's bell, mid 20th c. | Maritime | C-20494 | 80 | 125 | 40 | 2026-02-10 18:27 | 2026-02-10 18:27 | 80 | 1573 | Sold |
| 57 | Framed survey map, late 19th c. | Works on paper | C-20226 | 475 | 700 | 250 | 2026-02-10 18:28 | 2026-02-10 18:28 | 475 | 1167 | Sold |
| 58 | Chinese export bowl, c. 1850 | Ceramics | C-20174 | 225 | 350 | 100 | 2026-02-10 18:28 | 2026-02-10 18:28 | 325 | 1465 | Sold |
| 59 | Ship's lantern, copper, unmarked | Maritime | C-20438 | 125 | 200 | 60 | 2026-02-10 18:29 | 2026-02-10 18:29 | 60 | 1312 | Sold |

… (361 more rows in the original file)

**Sheet: Invoices**

| Invoice | Paddle | Issued (ET) | Lots | Hammer | Premium 24% | Sales tax 7% | Total | Due | Status 11 Feb 17:00 |
|---|---|---|---|---|---|---|---|---|---|
| 2614-0001 | 1002 | 2026-02-10 22:41 | 270 | 750 | 180 | 65.1 | 995.1 | 2026-02-17 | Open |
| 2614-0002 | 1009 | 2026-02-10 22:41 | 181 | 200 | 48 | 0 | 248 | 2026-02-17 | Paid - card |
| 2614-0003 | 1011 | 2026-02-10 22:41 | 275, 349 | 625 | 150 | 54.25 | 829.25 | 2026-02-17 | Open |
| 2614-0004 | 1012 | 2026-02-10 22:41 | 242, 330 | 2150 | 516 | 186.62 | 2852.62 | 2026-02-17 | Paid - card |
| 2614-0005 | 1014 | 2026-02-10 22:41 | 412 | 550 | 132 | 47.74 | 729.74 | 2026-02-17 | Open |
| 2614-0006 | 1016 | 2026-02-10 22:41 | 411 | 60 | 14.4 | 5.21 | 79.61 | 2026-02-17 | Paid - card |
| 2614-0007 | 1020 | 2026-02-10 22:41 | 174 | 400 | 96 | 34.72 | 530.72 | 2026-02-17 | Open |
| 2614-0008 | 1023 | 2026-02-10 22:41 | 28, 256, 392 | 900 | 216 | 78.12 | 1194.12 | 2026-02-17 | Paid - card |
| 2614-0009 | 1024 | 2026-02-10 22:41 | 204 | 150 | 36 | 13.02 | 199.02 | 2026-02-17 | Paid - card |
| 2614-0010 | 1025 | 2026-02-10 22:41 | 134, 298 | 640 | 153.6 | 0 | 793.6 | 2026-02-17 | Open |
| 2614-0011 | 1026 | 2026-02-10 22:41 | 153 | 150 | 36 | 13.02 | 199.02 | 2026-02-17 | Paid - card |
| 2614-0012 | 1027 | 2026-02-10 22:41 | 118 | 4750 | 1140 | 0 | 5890 | 2026-02-17 | Open |
| 2614-0013 | 1028 | 2026-02-10 22:41 | 368 | 800 | 192 | 69.44 | 1061.44 | 2026-02-17 | Paid - card |
| 2614-0014 | 1029 | 2026-02-10 22:41 | 45, 315 | 295 | 70.8 | 25.61 | 391.41 | 2026-02-17 | Open |
| 2614-0015 | 1030 | 2026-02-10 22:41 | 223 | 250 | 60 | 21.7 | 331.7 | 2026-02-17 | Paid - card |
| 2614-0016 | 1032 | 2026-02-10 22:41 | 339 | 450 | 108 | 39.06 | 597.06 | 2026-02-17 | Open |
| 2614-0017 | 1034 | 2026-02-10 22:41 | 19, 42 | 325 | 78 | 28.21 | 431.21 | 2026-02-17 | Open |
| 2614-0018 | 1035 | 2026-02-10 22:41 | 340 | 200 | 48 | 17.36 | 265.36 | 2026-02-17 | Paid - card |
| 2614-0019 | 1040 | 2026-02-10 22:41 | 245, 272 | 1200 | 288 | 104.16 | 1592.16 | 2026-02-17 | Open |
| 2614-0020 | 1041 | 2026-02-10 22:42 | 381 | 700 | 168 | 60.76 | 928.76 | 2026-02-17 | Open |
| 2614-0021 | 1043 | 2026-02-10 22:42 | 18 | 150 | 36 | 0 | 186 | 2026-02-17 | Paid - card |
| 2614-0022 | 1045 | 2026-02-10 22:42 | 71 | 125 | 30 | 10.85 | 165.85 | 2026-02-17 | Open |
| 2614-0023 | 1047 | 2026-02-10 22:42 | 337 | 250 | 60 | 21.7 | 331.7 | 2026-02-17 | Open |
| 2614-0024 | 1049 | 2026-02-10 22:42 | 147, 312 | 8000 | 1920 | 694.4 | 10614.4 | 2026-02-17 | Open |
| 2614-0025 | 1053 | 2026-02-10 22:42 | 108 | 800 | 192 | 69.44 | 1061.44 | 2026-02-17 | Open |
| 2614-0026 | 1054 | 2026-02-10 22:42 | 81 | 125 | 30 | 10.85 | 165.85 | 2026-02-17 | Open |
| 2614-0027 | 1057 | 2026-02-10 22:42 | 408 | 1000 | 240 | 86.8 | 1326.8 | 2026-02-17 | Open |
| 2614-0028 | 1058 | 2026-02-10 22:42 | 169 | 225 | 54 | 19.53 | 298.53 | 2026-02-17 | Paid - card |
| 2614-0029 | 1061 | 2026-02-10 22:42 | 206, 365 | 1100 | 264 | 95.48 | 1459.48 | 2026-02-17 | Open |
| 2614-0030 | 1064 | 2026-02-10 22:42 | 8, 297 | 130 | 31.2 | 11.28 | 172.48 | 2026-02-17 | Open |
| 2614-0031 | 1070 | 2026-02-10 22:42 | 143, 281 | 1350 | 324 | 0 | 1674 | 2026-02-17 | Open |
| 2614-0032 | 1073 | 2026-02-10 22:42 | 23 | 90 | 21.6 | 7.81 | 119.41 | 2026-02-17 | Open |
| 2614-0033 | 1074 | 2026-02-10 22:42 | 240, 278 | 1950 | 468 | 169.26 | 2587.26 | 2026-02-17 | Paid - card |
| 2614-0034 | 1078 | 2026-02-10 22:42 | 123, 214 | 2525 | 606 | 219.17 | 3350.17 | 2026-02-17 | Paid - card |
| 2614-0035 | 1079 | 2026-02-10 22:42 | 106, 142 | 2325 | 558 | 0 | 2883 | 2026-02-17 | Paid - card |
| 2614-0036 | 1080 | 2026-02-10 22:42 | 304 | 1400 | 336 | 121.52 | 1857.52 | 2026-02-17 | Paid - card |
| 2614-0037 | 1081 | 2026-02-10 22:42 | 135 | 100 | 24 | 8.68 | 132.68 | 2026-02-17 | Open |
| 2614-0038 | 1082 | 2026-02-10 22:42 | 259 | 700 | 168 | 0 | 868 | 2026-02-17 | Open |
| 2614-0039 | 1083 | 2026-02-10 22:43 | 102, 244 | 225 | 54 | 19.53 | 298.53 | 2026-02-17 | Open |
| 2614-0040 | 1087 | 2026-02-10 22:43 | 21 | 650 | 156 | 56.42 | 862.42 | 2026-02-17 | Open |
| 2614-0041 | 1090 | 2026-02-10 22:43 | 352 | 40 | 9.6 | 0 | 49.6 | 2026-02-17 | Open |
| 2614-0042 | 1092 | 2026-02-10 22:43 | 379 | 225 | 54 | 19.53 | 298.53 | 2026-02-17 | Paid - card |
| 2614-0043 | 1093 | 2026-02-10 22:43 | 141 | 1900 | 456 | 164.92 | 2520.92 | 2026-02-17 | Open |
| 2614-0044 | 1094 | 2026-02-10 22:43 | 226 | 50 | 12 | 4.34 | 66.34 | 2026-02-17 | Open |
| 2614-0045 | 1095 | 2026-02-10 22:43 | 230 | 600 | 144 | 52.08 | 796.08 | 2026-02-17 | Open |
| 2614-0046 | 1099 | 2026-02-10 22:43 | 189, 233 | 295 | 70.8 | 25.61 | 391.41 | 2026-02-17 | Paid - card |
| 2614-0047 | 1100 | 2026-02-10 22:43 | 354 | 150 | 36 | 13.02 | 199.02 | 2026-02-17 | Open |
| 2614-0048 | 1101 | 2026-02-10 22:43 | 151, 311 | 175 | 42 | 15.19 | 232.19 | 2026-02-17 | Paid - card |
| 2614-0049 | 1102 | 2026-02-10 22:43 | 85, 99 | 675 | 162 | 58.59 | 895.59 | 2026-02-17 | Paid - card |
| 2614-0050 | 1104 | 2026-02-10 22:43 | 253 | 275 | 66 | 23.87 | 364.87 | 2026-02-17 | Paid - card |
| 2614-0051 | 1105 | 2026-02-10 22:43 | 41 | 475 | 114 | 41.23 | 630.23 | 2026-02-17 | Open |
| 2614-0052 | 1107 | 2026-02-10 22:43 | 286 | 60 | 14.4 | 5.21 | 79.61 | 2026-02-17 | Open |
| 2614-0053 | 1110 | 2026-02-10 22:43 | 219 | 1000 | 240 | 0 | 1240 | 2026-02-17 | Paid - card |
| 2614-0054 | 1113 | 2026-02-10 22:43 | 36 | 800 | 192 | 69.44 | 1061.44 | 2026-02-17 | Paid - card |
| 2614-0055 | 1114 | 2026-02-10 22:43 | 197 | 650 | 156 | 56.42 | 862.42 | 2026-02-17 | Open |
| 2614-0056 | 1115 | 2026-02-10 22:43 | 229 | 100 | 24 | 0 | 124 | 2026-02-17 | Open |
| 2614-0057 | 1119 | 2026-02-10 22:43 | 323 | 200 | 48 | 17.36 | 265.36 | 2026-02-17 | Open |
| 2614-0058 | 1120 | 2026-02-10 22:43 | 160, 199 | 725 | 174 | 62.93 | 961.93 | 2026-02-17 | Paid - card |
| 2614-0059 | 1121 | 2026-02-10 22:44 | 37, 175 | 200 | 48 | 17.36 | 265.36 | 2026-02-17 | Paid - card |

… (231 more rows in the original file)

**Sheet: Bidders**

| Paddle | Name | Email on file | Phone on file | City | State | Reg. type | Status | Registered |
|---|---|---|---|---|---|---|---|---|
| 1001 | Dorothy Kicklighter | kicklighterd@tidecreek.net | 478-555-0143 | Pooler | GA | Online | Approved | 2023-03-07 |
| 1002 | Sylvia Carswell | scarswell@mobilebaymail.com | 706-555-0190 | Pooler | GA | Online | Approved | 2023-03-03 |
| 1003 | Roy Wiggins | roy.wiggins@mobilebaymail.com | 706-555-0184 | Savannah | GA | Online | Approved | 2023-03-09 |
| 1004 | Stella Dasher | stella.dasher@mobilebaymail.com | 706-555-0160 | Atlanta | GA | Trade | Approved | 2023-03-12 |
| 1005 | Oscar Hollis | oscar.hollis@lowgroundmail.net | 803-555-0181 | Charleston | SC | Online | Approved | 2023-03-08 |
| 1006 | Opal Griner | ogriner@oldfortmail.com | 904-555-0152 | Jacksonville | FL | Online | Approved | 2023-03-10 |
| 1007 | Tobias Screven | tobiass74@sandgnatmail.com | 843-555-0159 | Charleston | SC | Online | Approved | 2023-03-11 |
| 1008 | Harriet Shuman | harriets55@piedmontpost.net | 706-555-0131 | Statesboro | GA | Online | Approved | 2023-03-19 |
| 1009 | Dennis Minor | dennis.minor@uplandcable.net | 843-555-0125 | Bluffton | SC | Trade | Approved | 2023-03-19 |
| 1010 | Darlene Newsome | dnewsome@mobilebaymail.com | 706-555-0174 | Savannah | GA | Absentee | Approved | 2023-03-21 |
| 1011 | Keith Parrish | keithp57@tidecreek.net | 478-555-0127 | Pooler | GA | Online | Approved | 2023-03-22 |
| 1012 | Marcus Ellis | mellis@wilmingtonislandmail.com | 706-555-0176 | Pooler | GA | Online | Approved | 2023-03-22 |
| 1013 | Felicia Seckinger | fseckinger@oldfortmail.com | 706-555-0174 | Savannah | GA | Absentee | Approved | 2023-03-25 |
| 1014 | Jerome Zeigler | jzeigler@piedmontpost.net | 478-555-0153 | Atlanta | GA | Online | Approved | 2023-03-28 |
| 1015 | Garrett Arnett | arnettg@wilmingtonislandmail.com | 706-555-0194 | Savannah | GA | Online | Approved | 2023-03-31 |
| 1016 | Wendell Zeigler | wendellz40@sandgnatmail.com | 478-555-0194 | Savannah | GA | Online | Approved | 2023-04-01 |
| 1017 | Clifton Zettler | zettlerc@sandgnatmail.com | 404-555-0177 | Savannah | GA | Online | Approved | 2023-03-28 |
| 1018 | Quentin Bacon | quentinb71@northquaymail.com | 912-555-0122 | Savannah | GA | Online | Approved | 2023-03-30 |
| 1019 | Simone Newsome | newsomes@mobilebaymail.com | 803-555-0155 | Charleston | SC | Online | Approved | 2023-04-03 |
| 1020 | Quentin Neville | quentin.neville@mobilebaymail.com | 912-555-0133 | Savannah | GA | Online | Approved | 2023-04-02 |
| 1021 | Imogen Oglesby | oglesbyi@mobilebaymail.com | 919-555-0139 | Raleigh | NC | Online | Approved | 2023-04-07 |
| 1022 | Wallace Cannon | wallace.cannon@uplandcable.net | 706-555-0181 | Savannah | GA | Online | Approved | 2023-04-11 |
| 1023 | Eugene Minor | eminor@wilmingtonislandmail.com | 404-555-0129 | Atlanta | GA | Online | Approved | 2023-04-11 |
| 1024 | Delia Loncon | dloncon@sandgnatmail.com | 478-555-0178 | Savannah | GA | Online | Approved | 2023-04-09 |
| 1025 | Elaine Mikell | elainem94@oldfortmail.com | 404-555-0191 | Savannah | GA | Trade | Approved | 2023-04-15 |
| 1026 | Opal Platt | opalp61@mobilebaymail.com | 803-555-0184 | Bluffton | SC | Online | Approved | 2023-04-12 |
| 1027 | Gordon Lytle | gordon@lytlemarineantiques.com | 912-555-0109 | Brunswick | GA | Trade | Approved | 2023-04-13 |
| 1028 | Ralph Tootle | ralpht54@lowgroundmail.net | 843-555-0162 | Charleston | SC | Online | Approved | 2023-04-19 |
| 1029 | Sylvia Strickland | sstrickland@wilmingtonislandmail.com | 843-555-0109 | Bluffton | SC | Online | Approved | 2023-04-18 |
| 1030 | Tobias Rahn | tobias.rahn@palmbluffmail.com | 706-555-0144 | Augusta | GA | Online | Approved | 2023-04-20 |
| 1031 | Floyd Crosby | floyd.crosby@tidecreek.net | 912-555-0162 | Atlanta | GA | Absentee | Approved | 2023-04-22 |
| 1032 | Ralph Loncon | rloncon@oldfortmail.com | 912-555-0165 | Savannah | GA | Online | Approved | 2023-04-21 |
| 1033 | Vernon Durden | vdurden@piedmontpost.net | 706-555-0182 | Savannah | GA | Online | Approved | 2023-04-23 |
| 1034 | Darlene Lee | dlee@oldfortmail.com | 912-555-0144 | Tybee Island | GA | Online | Approved | 2023-05-01 |
| 1035 | Cecil Durden | cecil.durden@palmbluffmail.com | 904-555-0125 | Jacksonville | FL | Trade | Approved | 2023-04-27 |
| 1036 | Esther Kicklighter | ekicklighter@palmbluffmail.com | 912-555-0197 | Statesboro | GA | Online | Approved | 2023-04-29 |
| 1037 | Stanley Flowers | stanleyf60@sandgnatmail.com | 912-555-0141 | Savannah | GA | Online | Approved | 2023-05-05 |
| 1038 | Benjamin Tattnall | benjamint47@palmbluffmail.com | 706-555-0100 | Augusta | GA | Online | Approved | 2023-05-04 |
| 1039 | Geneva Drew | geneva.drew@palmbluffmail.com | 706-555-0151 | Pooler | GA | Online | Approved | 2023-05-09 |
| 1040 | Opal Cooper | opalc50@sandgnatmail.com | 912-555-0117 | Atlanta | GA | Online | Approved | 2023-05-05 |
| 1041 | Selma Lariscy | lariscys@northquaymail.com | 478-555-0155 | Augusta | GA | Online | Approved | 2023-05-09 |
| 1042 | Wallace Exley | wallace.exley@tidecreek.net | 904-555-0188 | Jacksonville | FL | Absentee | Approved | 2023-05-12 |
| 1043 | Geneva Minor | minorg@oldfortmail.com | 404-555-0139 | Richmond Hill | GA | Trade | Approved | 2023-05-15 |
| 1044 | Nadine Blount | blountn@uplandcable.net | 706-555-0184 | Savannah | GA | Online | Approved | 2023-05-16 |
| 1045 | Reuben Harmon | reuben.harmon@lowgroundmail.net | 404-555-0182 | Savannah | GA | Online | Approved | 2023-05-16 |
| 1046 | Irene Hardee | hardeei@sandgnatmail.com | 843-555-0157 | Charleston | SC | Online | Approved | 2023-05-19 |
| 1047 | Rosalind Drew | rdrew@lowgroundmail.net | 706-555-0134 | Savannah | GA | Online | Approved | 2023-05-22 |
| 1048 | Trudy Seckinger | trudys84@oldfortmail.com | 706-555-0102 | Savannah | GA | Absentee | Approved | 2023-05-20 |
| 1049 | Leonard Ashby | lashby@palmbluffmail.com | 912-555-0177 | St. Simons Island | GA | Online | Approved | 2023-05-24 |
| 1050 | Patricia Usher | patricia.usher@uplandcable.net | 706-555-0154 | Atlanta | GA | Online | Approved | 2023-05-23 |
| 1051 | Neil Nease | neil.nease@mobilebaymail.com | 706-555-0161 | Richmond Hill | GA | Online | Pending ID | 2023-05-27 |
| 1052 | Yvette Strickland | ystrickland@sandgnatmail.com | 706-555-0120 | Pooler | GA | Online | Approved | 2023-05-24 |
| 1053 | Carla Dasher | dasherc@sandgnatmail.com | 404-555-0109 | Statesboro | GA | Online | Approved | 2023-06-01 |
| 1054 | Yvette Quarterman | yquarterman@wilmingtonislandmail.com | 828-555-0177 | Raleigh | NC | Online | Approved | 2023-06-03 |
| 1055 | Lila Stillwell | lstillwell@lowgroundmail.net | 478-555-0195 | Pooler | GA | Online | Approved | 2023-06-01 |
| 1056 | Greta Hodges | greta.hodges@lowgroundmail.net | 706-555-0166 | Atlanta | GA | Absentee | Approved | 2023-06-01 |
| 1057 | Emmett Waters | waterse@wilmingtonislandmail.com | 404-555-0151 | Macon | GA | Online | Approved | 2023-06-03 |
| 1058 | Cora Loncon | lonconc@uplandcable.net | 843-555-0188 | Bluffton | SC | Online | Approved | 2023-06-08 |
| 1059 | Jerome Crosby | jcrosby@uplandcable.net | 919-555-0125 | Asheville | NC | Trade | Approved | 2023-06-11 |

… (581 more rows in the original file)

## websupport\_queue\_2026-02-11.mbox

[Open the file](inputs/websupport_queue_2026-02-11.mbox) · MBOX file, 329 KB

```
From dana.whitlock@marshwoodarchitects.com Tue Feb 10 22:12:40 2026
Return-Path: <dana.whitlock@marshwoodarchitects.com>
Received: from MW4PR07CU001.outbound.protection.outlook.com (MW4PR07CU001.outbound.protection.outlook.com [40.93.20.14]) by in2.deskline-mx.net with ESMTPS id 1b767d5274 for <websupport@habershamvail.com>; Tue, 10 Feb 2026 17:12:42 -0500
Received: from [10.0.4.11] by MW4PR07CU001.outbound.protection.outlook.com with ESMTPSA; Tue, 10 Feb 2026 17:12:40 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=marshwoodarchitects.com; dkim=pass header.d=marshwoodarchitects.com; dmarc=pass header.from=marshwoodarchitects.com
X-Spam-Score: 0.6
From: "Dana Whitlock" <dana.whitlock@marshwoodarchitects.com>
To: websupport@habershamvail.com
Subject: Password reset link is already used??
Date: Tue, 10 Feb 2026 17:12:39 -0500
Message-ID: <1757905efa749692@marshwoodarchitects.com>
X-Mailer: Microsoft Outlook 16.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7301
X-Deskline-Auto-Ack: sent 2026-02-10T17:12:49-05:00

Good afternoon,

I asked for a password reset just now so I could get in before the sale closes tonight. The email came straight away, I clicked the link, and the page said "This link has already been used." I have only clicked it once. I am at my desk at work and nobody else has my email.

Is it possible somebody has got into my account? Please advise.

Dana Whitlock
Marshwood Architects

From dana.whitlock@marshwoodarchitects.com Tue Feb 10 22:56:08 2026
Return-Path: <dana.whitlock@marshwoodarchitects.com>
Received: from MW4PR07CU001.outbound.protection.outlook.com (MW4PR07CU001.outbound.protection.outlook.com [40.93.20.14]) by in2.deskline-mx.net with ESMTPS id 5c9c5f319e for <websupport@habershamvail.com>; Tue, 10 Feb 2026 17:56:10 -0500
Received: from [10.0.5.72] by MW4PR07CU001.outbound.protection.outlook.com with ESMTPSA; Tue, 10 Feb 2026 17:56:08 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=marshwoodarchitects.com; dkim=pass header.d=marshwoodarchitects.com; dmarc=pass header.from=marshwoodarchitects.com
X-Spam-Score: 0.9
From: "Dana Whitlock" <dana.whitlock@marshwoodarchitects.com>
To: websupport@habershamvail.com
Subject: RE: Password reset link is already used??
Date: Tue, 10 Feb 2026 17:56:07 -0500
Message-ID: <17921e6c8b8e8f4e@marshwoodarchitects.com>
X-Mailer: Microsoft Outlook 16.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7302
X-Deskline-Auto-Ack: sent 2026-02-10T17:56:18-05:00

I have now tried this three times and it is the same every time, "already been used", even when I click within a minute. I even had our office manager watch me do it. I have given up on tonight but I do want to be ready for the March sale and I'd rather not ask for a fourth link just to see the same page.

Dana

From hpinckney@tidecreek.net Tue Feb 10 23:34:22 2026
Return-Path: <hpinckney@tidecreek.net>
Received: from smtp3.tidecreek.net (smtp3.tidecreek.net [192.0.2.83]) by in2.deskline-mx.net with ESMTPS id cc2d6f2efc for <websupport@habershamvail.com>; Tue, 10 Feb 2026 18:34:23 -0500
Received: from [10.0.2.186] by smtp3.tidecreek.net with ESMTPSA; Tue, 10 Feb 2026 18:34:22 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=tidecreek.net; dkim=pass header.d=tidecreek.net; dmarc=pass header.from=tidecreek.net
X-Spam-Score: 0.7
From: "Harold Pinckney" <hpinckney@tidecreek.net>
To: websupport@habershamvail.com
Subject: Bid button
Date: Tue, 10 Feb 2026 18:34:21 -0500
Message-ID: <7bd9e8a1ff297d0e@tidecreek.net>
X-Mailer: iPhone Mail (19H386)
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7303
X-Deskline-Auto-Ack: sent 2026-02-10T18:34:30-05:00

To whom it may concern

I tried for half an hour to bid on lot 44 the pine work table and when I push the place bid button NOTHING happens. The picture and the price come up fine. My granddaughter had me clear the history and turn it off and on and it is still the same. It worked for me at your November sale.

It is an iPhone 7, paid for, and I do not have a computer. Before I bother her again, should I be doing the update on the phone, or should I get that Chrome on it instead? Which one fixes it. I want to be ready for next time.

H. Pinckney
Richmond Hill

From MAILER-DAEMON Tue Feb 10 23:34:41 2026
Return-Path: <>
Received: from smtp1.tidecreek.net (smtp1.tidecreek.net [192.0.2.25]) by in2.deskline-mx.net with ESMTPS id 99fc985000 for <websupport@habershamvail.com>; Tue, 10 Feb 2026 18:34:44 -0500
Received: from [10.0.0.62] by smtp1.tidecreek.net with ESMTPSA; Tue, 10 Feb 2026 18:34:41 -0500
Authentication-Results: in2.deskline-mx.net; spf=none; dkim=none; dmarc=none header.from=tidecreek.net
X-Spam-Score: 0.7
From: "Mail Delivery Subsystem" <mailer-daemon@tidecreek.net>
To: websupport@habershamvail.com
Subject: Undelivered Mail Returned to Sender
Date: Tue, 10 Feb 2026 18:34:40 -0500
Message-ID: <d3881a5058056ed0@tidecreek.net>
Auto-Submitted: auto-replied
X-Failed-Recipients: hpinckney@tidecreek.net
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
X-Deskline-Ticket: WS-7304
X-Deskline-Auto-Ack: sent 2026-02-10T18:34:51-05:00

This is the mail system at host in1.tidecreek.net.

I'm sorry to have to inform you that your message could not be delivered to o=
ne or more recipients.

<hpinckney@tidecreek.net>: host mbox3.tidecreek.net said: 552 5.2.2 Mailbox f=
ull: user has exceeded storage quota (in reply to end of DATA command)

--- Headers of the undelivered message ---
From: Habersham & Vail <noreply@habershamvail.com>
To: hpinckney@tidecreek.net
Subject: RE: Bid button - request received
Return-Path: <websupport@habershamvail.com>

From wkessler@oldfortmail.com Tue Feb 10 23:52:17 2026
Return-Path: <wkessler@oldfortmail.com>
Received: from smtp4.oldfortmail.com (smtp4.oldfortmail.com [192.0.2.171]) by in2.deskline-mx.net with ESMTPS id 256bf84914 for <websupport@habershamvail.com>; Tue, 10 Feb 2026 18:52:18 -0500
Received: from [10.0.0.207] by smtp4.oldfortmail.com with ESMTPSA; Tue, 10 Feb 2026 18:52:17 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=oldfortmail.com; dkim=pass header.d=oldfortmail.com; dmarc=pass header.from=oldfortmail.com
X-Spam-Score: 0.6
From: "Walter Kessler" <wkessler@oldfortmail.com>
To: websupport@habershamvail.com
Subject: Lot 97 shut with time still on the clock
Date: Tue, 10 Feb 2026 18:49:11 -0500
Message-ID: <3501e088d6a34d3e@oldfortmail.com>
User-Agent: Mozilla Thunderbird
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7305
X-Deskline-Auto-Ack: sent 2026-02-10T18:52:25-05:00

Sir or Madam:

Lot 97, the sugar chest. I put in $1,600 with well over two minutes still showing on your countdown. I was looking right at it. It came back "This lot has closed." Then the page changed to Sold at $1,300.

I did not dawdle and I did not imagine it. My wife was sitting next to me and saw the same thing. I would like my bid honored, or I would like to be told why your clock says one thing and your auction does another.

Walter Kessler
Paddle 1097

From colette@draytonhouseinteriors.com Wed Feb 11 00:31:05 2026
Return-Path: <colette@draytonhouseinteriors.com>
Received: from smtp2.draytonhouseinteriors.com (smtp2.draytonhouseinteriors.com [192.0.2.166]) by in2.deskline-mx.net with ESMTPS id c9e580c35e for <websupport@habershamvail.com>; Tue, 10 Feb 2026 19:31:08 -0500
Received: from [10.0.1.45] by smtp2.draytonhouseinteriors.com with ESMTPSA; Tue, 10 Feb 2026 19:31:05 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=draytonhouseinteriors.com; dkim=pass header.d=draytonhouseinteriors.com; dmarc=pass header.from=draytonhouseinteriors.com
X-Spam-Score: 0.6
From: "Colette Drayton" <colette@draytonhouseinteriors.com>
To: websupport@habershamvail.com
Subject: BID on lot 205 - please enter
Date: Tue, 10 Feb 2026 19:31:04 -0500
Message-ID: <0f0b97522634f16f@draytonhouseinteriors.com>
X-Mailer: iPhone Mail (22H124)
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7306
X-Deskline-Auto-Ack: sent 2026-02-10T19:31:17-05:00

Hello! I'm on hotel wifi and the site keeps spinning on me. Please enter $1,600 for me on lot 205, the cypress shutters. Paddle 1218. They close about quarter to eight so please do this right away.

Thank you so much,
Colette Drayton
Drayton House Interiors

From olivia.reyes@wilmingtonislandmail.com Wed Feb 11 00:48:33 2026
Return-Path: <olivia.reyes@wilmingtonislandmail.com>
Received: from smtp3.wilmingtonislandmail.com (smtp3.wilmingtonislandmail.com [192.0.2.41]) by in2.deskline-mx.net with ESMTPS id ec7401f5ce for <websupport@habershamvail.com>; Tue, 10 Feb 2026 19:48:35 -0500
Received: from [10.0.8.118] by smtp3.wilmingtonislandmail.com with ESMTPSA; Tue, 10 Feb 2026 19:48:33 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=wilmingtonislandmail.com; dkim=pass header.d=wilmingtonislandmail.com; dmarc=pass header.from=wilmingtonislandmail.com
X-Spam-Score: 0.9
From: "Olivia Reyes" <olivia.reyes@wilmingtonislandmail.com>
To: websupport@habershamvail.com
Subject: URGENT wrong bid, lot 331
Date: Tue, 10 Feb 2026 19:48:32 -0500
Message-ID: <bac0d757b057c162@wilmingtonislandmail.com>
X-Mailer: iPhone Mail (22H124)
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7307
X-Deskline-Auto-Ack: sent 2026-02-10T19:48:44-05:00

Please help, I have just put in $3,500 on lot 331, the iron garden bench, and I meant $350!! I hit the zero twice. The page won't let me take it off. Can you cancel it before it closes please. Paddle 1481.

Olivia Reyes

From olivia.reyes@wilmingtonislandmail.com Wed Feb 11 01:05:26 2026
Return-Path: <olivia.reyes@wilmingtonislandmail.com>
Received: from smtp4.wilmingtonislandmail.com (smtp4.wilmingtonislandmail.com [192.0.2.75]) by in2.deskline-mx.net with ESMTPS id 784a807546 for <websupport@habershamvail.com>; Tue, 10 Feb 2026 20:05:29 -0500
Received: from [10.0.2.30] by smtp4.wilmingtonislandmail.com with ESMTPSA; Tue, 10 Feb 2026 20:05:26 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=wilmingtonislandmail.com; dkim=pass header.d=wilmingtonislandmail.com; dmarc=pass header.from=wilmingtonislandmail.com
X-Spam-Score: 0.5
From: "Olivia Reyes" <olivia.reyes@wilmingtonislandmail.com>
To: websupport@habershamvail.com
Subject: Re: URGENT wrong bid, lot 331
Date: Tue, 10 Feb 2026 20:05:25 -0500
Message-ID: <8820e3bdfd06f9f6@wilmingtonislandmail.com>
X-Mailer: iPhone Mail (22H124)
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0
X-Deskline-Ticket: WS-7308
X-Deskline-Auto-Ack: sent 2026-02-10T20:05:34-05:00

Never mind my last, I just got the email saying I've been outbid, so no harm done. Phew. Sorry to have bothered you!

Olivia

From rcastellanos@palmbluffmail.com Wed Feb 11 01:22:49 2026
Return-Path: <rcastellanos@palmbluffmail.com>
Received: from smtp4.palmbluffmail.com (smtp4.palmbluffmail.com [192.0.2.227]) by in2.deskline-mx.net with ESMTPS id 2e56a68b41 for <websupport@habershamvail.com>; Tue, 10 Feb 2026 20:22:50 -0500
Received: from [10.0.7.71] by smtp4.palmbluffmail.com with ESMTPSA; Tue, 10 Feb 2026 20:22:49 -0500
Authentication-Results: in2.deskline-mx.net; spf=pass smtp.mailfrom=palmbluffmail.com; dkim=pass header.d=palmbluffmail.com; dmarc=pass header.from=palmbluffmail.com
X-Spam-Score: 0.6
From: "Renee Castellanos" <rcastellanos@palmbluffmail.com>
To: websupport@habershamvail.com
Subject: Lot 258 - bid received but not counted
Date: Tue, 10 Feb 2026 20:22:48 -0500
Message-ID: <de0d0fc58c5050ea@palmbluffmail.com>
X-Mailer: Apple Mail (2.3826.200)
MIME-Version: 1.0
Content-Type: multipart/mixed; boundary="===============0102631350677866544=="
X-Deskline-Ticket: WS-7309
X-Deskline-Auto-Ack: sent 2026-02-10T20:23:03-05:00

--===============0102631350677866544==
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit

Hello,

At 8:07 I bid $2,400 on lot 258, the coin silver ladle. The page said "Bid received. Confirming..." and stayed that way. I have a picture of it, attached. When I refreshed, the lot was closed and it had sold for $1,700 to someone else. That is $700 less than what I bid.

I collect Savannah silver and I have been waiting for one of these for six years, so I am not going to pretend I'm calm about it. Did my bid count or not? If it did not, what are you going to do about it?

Renee Castellanos
Paddle 1422

--===============0102631350677866544==
Content-Type: image/png
Content-Transfer-Encoding: base64
Content-Disposition: attachment; filename="IMG_4471.PNG"
MIME-Version: 1.0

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
23cUQuw+diTlc7zdCwAB/KFqVLZr3ahJ+a9sCpubmxgZGRoY6OnqZb7VlbZJrf5nPgNDOWFibKQ+
/+aD+ypVOiflmEyHpbr1u7a3bdI0v7GJ+syiRSxH9x/UuWXr76f/5OPvl9sqKtsN6NZdSd+wiPDN
+3YLIV698ek/cdyKmXMq/vtbBY5162/4ddGYWT+HhIVWqWirdKKcvXJJs/XGxsXtPe4y8Jseypxm
9RqUsCqqq6tTu5p9QmJiqkd25InKBEAA5yxtbe1Z4yZ0aPrfj9vc8rz/+PmziKionh06pcqzzO7t
/7/0GBv/b6D+/0bd99N/ik+Iz64dCX77duiU/82fODntHUrWRYst/Gl6r3EjP6R1mxMVle3Ue/6v
3burdOcGh74dPHnC4qkz6lSvIedULldh6+/LJs7/pW51eznnwMnjsRp99ZF2HD7Yt3M33X870rW1
tft07iqE0NLSOnH+XKqHfuSJygRAAOesb9u2Vz8PLly/ZtvBfXK6Q9Pmmp0K5Q27CmWMVao7iQ0N
DLIxgIUQj555dRv5XbP6Du0cm9arUUu5yUcIYVumbJUKFe8+epirKiqbv0tpaamPhAoJ/X+DtqJj
Y0fOnDZ73ETltt1ilpZbf18mB2rFJ8Rv2rv7Q9YeGBJ84oJ7W7V7gjs1byVvNd555GCeq0wAn43c
26vWupGjMp2cnOzscujDl2mp9uxDIcSDp4/lhDLsWbL499pwtihkaqqjo5OSknLygvu4OTOb9v52

… (the rest is in the original file)
```
