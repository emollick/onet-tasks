# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-2026-0143\_ticket\_export.pdf

[Open the file](inputs/SEC-2026-0143_ticket_export.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Soldier Creek Foods Service Management - record export 08/20/2026 09:10 Central
Page 1
SEC-2026-0143
Vendor payments sent to changed bank account / possible mailbox compromise
Opened
08/19/2026 08:35
Opened by
Maria Wong, Controller
State
In progress
Priority
2 - High
Assigned to
Selam Schmidt, Security Operations
Category
Security / Account compromise
Related
INC0094417
Location
Topeka HQ
Description
Prairie Star Packaging AR called at 8:10 this morning asking about invoices we show as paid in the 8/18 ACH batch. They
have not received the money and say they did not change banks. The vendor record was changed 8/14 from an email that
came from Angela Kowalski. Angela says she did not send it and cannot find it in her Sent Items. A second vendor,
Verdigris Valley Cold Storage, was changed 8/17 the same way.
Work notes
Time (Central)
By
Work note
08/19 08:50
Selam Schmidt
Taken by Security Operations. Asked Maria for bank change list and ACH
batches for August.
08/19 09:05
Maria Wong
Treasury has pulled both vendors out of the 8/19 batch before release. Both
vendor records are locked.
08/19 09:24
Maria Wong
Recall request sent to our bank for the 8/18 payments to Prairie Star. No answer
yet. Verdigris had nothing in the 8/18 batch.
08/19 10:12
Mark OBrien
Reset password for akowalski and revoked sign-in sessions. User is on a new
password set in person.
08/19 10:16
Mark OBrien
Found an inbox rule named "." on akowalski that Angela did not create. Took a
screenshot and removed it. Did not move any mail back out of RSS Feeds.
08/19 11:30
Mark OBrien
Angela remembers opening a Prairie Star statement link last week and signing in
with her Authenticator prompt. The page went blank afterward and she moved
on.
08/19 13:47
Mark OBrien
Entra ID Protection shows unfamiliar sign-in properties for awood on 8/13. Reset
password and revoked sign-in sessions. Austin says he opened a Q3 accrual link
that came from Angela.
08/19 16:30
Selam Schmidt
No further account changes until logs are exported. Requested sign-in, audit,
mail trace, URL click, mailbox item list and sensitive data scan exports.
08/20 08:45
Mark OBrien
Exports complete and saved to the case folder. Sign-in and audit logs run 08/10
00:00 UTC to 08/20 13:00 UTC. Sign-in log covers every user and station
account that received either message. Shared mailboxes have no direct sign-in.
Item lists are for akowalski and awood and include Recoverable Items. Sensitive
data scan covers both mailboxes and the HR-Payroll and AccountsPayable sites,
one row per person per attachment or file. Anything with no hits is not listed.
08/20 08:52
Maria Wong
Bank still has not answered on the recall.

--- page 2 of 2 ---
Soldier Creek Foods Service Management - record export 08/20/2026 09:10 Central
Page 2
INC0094417
Suspicious email from Prairie Star
Opened
08/11/2026 09:52
Opened by
Ronald Garcia, Purchasing
State
Closed
Priority
4 - Low
Assigned to
Mark OBrien, Service Desk
Category
Email / Spam
Closed
08/11/2026 11:20
Close code
Resolved - user advised
Description
Got an email this morning from Prairie Star with a link to an updated remittance statement. I clicked it and it took me to a
Microsoft sign-in page. The address did not look right so I closed it and did not sign in. The sender is prairiestar-pkg.com,
with a dash. Their real one has no dash.
Work notes
Time (Central)
By
Work note
08/11 10:41
Mark OBrien
Confirmed sender domain is not the vendor's. Blocked sender on rgarcia
mailbox.
08/11 11:20
Mark OBrien
User advised to delete the message. User did not enter a password. Closing.
```

## ap\_bank\_changes\_and\_ach\_aug2026.xlsx

[Open the file](inputs/ap_bank_changes_and_ach_aug2026.xlsx) · Excel workbook, 13 KB

**Sheet: Bank changes**

| Vendor master bank changes, 08/01/2026 - 08/20/2026. Times are Central. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Change no. | Entered (Central) | Vendor no. | Vendor | Old acct (last 4) | New acct (last 4) | Requested by | Source | Entered by | Callback verified |
| BC-26-071 | 2026-08-04 09:18 | V-10226 | Republican Valley Egg | 7719 | 3350 | A. Kowalski | Vendor form rec'd by mail 8/3 | APCLK2 | Y - 8/4 RVE main line |
| BC-26-072 | 2026-08-05 14:02 | V-20295 | Auburn Road Electric | 0943 | 6127 | R. Garcia | Vendor form, new bank | APCLK2 | Y - 8/5 number on file |
| BC-26-073 | 2026-08-10 10:44 | V-10455 | Pottawatomie Pest Control | 5582 | 1906 | A. Kowalski | Vendor form by mail | APCLK1 | Y - 8/10 number on file |
| BC-26-074 | 2026-08-12 13:27 | V-10620 | Cedar Vale Lab Services | 8810 | 8836 | A. Kowalski | Corrects keying error, voided check | APCLK2 | Y - 8/12 number on file |
| BC-26-075 | 2026-08-14 10:31 | V-10388 | Prairie Star Packaging | 4471 | 9026 | A. Kowalski | Email A. Kowalski 8/14 9:22 AM, form attached | APCLK2 | Per A. Kowalski email 8/14 10:09 AM |
| BC-26-076 | 2026-08-17 11:20 | V-10712 | Verdigris Valley Cold Storage | 2208 | 3185 | A. Kowalski | Email A. Kowalski 8/17 10:40 AM, form attached | APCLK2 | Not recorded |
| BC-26-077 | 2026-08-18 15:06 | V-10533 | Lyon County Scale | 6604 | 2297 | R. Garcia | Vendor form by mail | APCLK1 | Y - 8/18 number on file |

**Sheet: ACH payments**

| ACH batches 08/01/2026 - 08/20/2026, as of 08/20/2026 8:30 AM Central |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Payment date | Batch | Vendor no. | Vendor | Invoice | Amount (USD) | Paid to acct (last 4) | Status |
| 2026-08-04 | ACH-0804 | V-10045 | Neosho River Flour Mills | SI56445 | 24837.9 | 3551 | Settled |
| 2026-08-04 | ACH-0804 | V-10061 | Tallgrass Dairy Ingredients | INV-74646 | 7027.8 | 8082 | Settled |
| 2026-08-04 | ACH-0804 | V-10133 | Wakarusa Refrigeration Service | INV-67323 | 24581.4 | 4163 | Settled |
| 2026-08-04 | ACH-0804 | V-10204 | Cottonwood Sanitation Supply | SI29673 | 36741.2 | 9017 | Settled |
| 2026-08-04 | ACH-0804 | V-10204 | Cottonwood Sanitation Supply | SI29705 | 15843.9 | 9017 | Settled |
| 2026-08-04 | ACH-0804 | V-10226 | Republican Valley Egg | 24017 | 26023.2 | 7719 | Settled |
| 2026-08-04 | ACH-0804 | V-10317 | Kanza Label &amp; Film | INV-33173 | 18821.2 | 8532 | Settled |
| 2026-08-04 | ACH-0804 | V-10401 | Saline County Propane | 23789 | 29851.7 | 4952 | Settled |
| 2026-08-04 | ACH-0804 | V-10455 | Pottawatomie Pest Control | 88347 | 9700.27 | 5582 | Settled |
| 2026-08-04 | ACH-0804 | V-10480 | Marais des Cygnes Spice | 86240 | 19181.1 | 6565 | Settled |
| 2026-08-04 | ACH-0804 | V-10480 | Marais des Cygnes Spice | SI85446 | 32048.4 | 6565 | Settled |
| 2026-08-04 | ACH-0804 | V-10533 | Lyon County Scale | INV-28433 | 32634.2 | 6604 | Settled |
| 2026-08-04 | ACH-0804 | V-10664 | Arkansas River Pallet | 33404 | 21034.1 | 6054 | Settled |
| 2026-08-04 | ACH-0804 | V-10712 | Verdigris Valley Cold Storage | 53090 | 22501.8 | 2208 | Settled |
| 2026-08-04 | ACH-0804 | V-10712 | Verdigris Valley Cold Storage | INV-23080 | 19254 | 2208 | Settled |
| 2026-08-06 | ACH-0806 | V-10045 | Neosho River Flour Mills | 65502 | 38093.6 | 3551 | Settled |
| 2026-08-06 | ACH-0806 | V-10061 | Tallgrass Dairy Ingredients | 59118 | 1259.13 | 8082 | Settled |
| 2026-08-06 | ACH-0806 | V-10061 | Tallgrass Dairy Ingredients | 92350 | 20888.6 | 8082 | Settled |
| 2026-08-06 | ACH-0806 | V-10119 | Big Blue Corrugated | INV-64215 | 4188.09 | 9481 | Settled |
| 2026-08-06 | ACH-0806 | V-10133 | Wakarusa Refrigeration Service | 37621 | 13082 | 4163 | Settled |
| 2026-08-06 | ACH-0806 | V-10133 | Wakarusa Refrigeration Service | INV-33751 | 35315.9 | 4163 | Settled |
| 2026-08-06 | ACH-0806 | V-10170 | Smoky Hill Motor Freight | 25329 | 32972.5 | 2787 | Settled |
| 2026-08-06 | ACH-0806 | V-10170 | Smoky Hill Motor Freight | 37743 | 25154.4 | 2787 | Settled |
| 2026-08-06 | ACH-0806 | V-10204 | Cottonwood Sanitation Supply | SI37898 | 5879.68 | 9017 | Settled |
| 2026-08-06 | ACH-0806 | V-10226 | Republican Valley Egg | INV-47076 | 11102.5 | 3350 | Settled |
| 2026-08-06 | ACH-0806 | V-10290 | Osage Plains Produce | 46267 | 13855.8 | 5386 | Settled |
| 2026-08-06 | ACH-0806 | V-10388 | Prairie Star Packaging | INV-27470 | 19146.3 | 4471 | Settled |
| 2026-08-06 | ACH-0806 | V-10388 | Prairie Star Packaging | INV-91648 | 18225.8 | 4471 | Settled |
| 2026-08-06 | ACH-0806 | V-10455 | Pottawatomie Pest Control | 97595 | 25673 | 5582 | Settled |
| 2026-08-06 | ACH-0806 | V-10480 | Marais des Cygnes Spice | SI41604 | 24954.4 | 6565 | Settled |
| 2026-08-06 | ACH-0806 | V-10480 | Marais des Cygnes Spice | SI90565 | 14373.3 | 6565 | Settled |
| 2026-08-06 | ACH-0806 | V-10533 | Lyon County Scale | SI52292 | 33985 | 6604 | Settled |
| 2026-08-06 | ACH-0806 | V-10569 | High Plains Vegetable Oil | INV-69163 | 2375.38 | 3279 | Settled |
| 2026-08-06 | ACH-0806 | V-10569 | High Plains Vegetable Oil | SI61462 | 12019.7 | 3279 | Settled |
| 2026-08-06 | ACH-0806 | V-10620 | Cedar Vale Lab Services | 59343 | 27707 | 8810 | Settled |
| 2026-08-06 | ACH-0806 | V-10664 | Arkansas River Pallet | INV-76998 | 7995.31 | 6054 | Settled |
| 2026-08-11 | ACH-0811 | V-10045 | Neosho River Flour Mills | 22097 | 11614.6 | 3551 | Settled |
| 2026-08-11 | ACH-0811 | V-10119 | Big Blue Corrugated | INV-27170 | 36701.4 | 9481 | Settled |
| 2026-08-11 | ACH-0811 | V-10133 | Wakarusa Refrigeration Service | INV-35418 | 21212 | 4163 | Settled |
| 2026-08-11 | ACH-0811 | V-10170 | Smoky Hill Motor Freight | 50100 | 33199.3 | 2787 | Settled |
| 2026-08-11 | ACH-0811 | V-10170 | Smoky Hill Motor Freight | 72929 | 5234.83 | 2787 | Settled |
| 2026-08-11 | ACH-0811 | V-10226 | Republican Valley Egg | INV-94145 | 37248.5 | 3350 | Settled |
| 2026-08-11 | ACH-0811 | V-10251 | Chisholm Conveyor &amp; Belt | INV-23892 | 36171.8 | 3463 | Settled |
| 2026-08-11 | ACH-0811 | V-10251 | Chisholm Conveyor &amp; Belt | INV-34455 | 7488.78 | 3463 | Settled |
| 2026-08-11 | ACH-0811 | V-10290 | Osage Plains Produce | 88842 | 23591.1 | 5386 | Settled |
| 2026-08-11 | ACH-0811 | V-10317 | Kanza Label &amp; Film | 29453 | 16515.7 | 8532 | Settled |
| 2026-08-11 | ACH-0811 | V-10342 | Delaware Street Uniform | 66980 | 38221.1 | 6633 | Settled |
| 2026-08-11 | ACH-0811 | V-10388 | Prairie Star Packaging | INV-59060 | 33336.9 | 4471 | Settled |
| 2026-08-11 | ACH-0811 | V-10388 | Prairie Star Packaging | INV-91698 | 20610.4 | 4471 | Settled |
| 2026-08-11 | ACH-0811 | V-10401 | Saline County Propane | 26058 | 25704.4 | 4952 | Settled |
| 2026-08-11 | ACH-0811 | V-10455 | Pottawatomie Pest Control | SI91468 | 7210.25 | 1906 | Settled |
| 2026-08-11 | ACH-0811 | V-10480 | Marais des Cygnes Spice | 86739 | 33112.8 | 6565 | Settled |
| 2026-08-11 | ACH-0811 | V-10533 | Lyon County Scale | SI53972 | 34271.5 | 6604 | Settled |
| 2026-08-11 | ACH-0811 | V-10569 | High Plains Vegetable Oil | INV-41926 | 24351.3 | 3279 | Settled |
| 2026-08-11 | ACH-0811 | V-10569 | High Plains Vegetable Oil | INV-72627 | 10953.9 | 3279 | Settled |
| 2026-08-11 | ACH-0811 | V-10712 | Verdigris Valley Cold Storage | INV-90693 | 24537.3 | 2208 | Settled |
| 2026-08-13 | ACH-0813 | V-10045 | Neosho River Flour Mills | INV-55025 | 24217.1 | 3551 | Settled |
| 2026-08-13 | ACH-0813 | V-10061 | Tallgrass Dairy Ingredients | INV-20639 | 18966.3 | 8082 | Settled |

… (60 more rows in the original file)

## defender\_mail\_trace\_and\_clicks.xlsx

[Open the file](inputs/defender_mail_trace_and_clicks.xlsx) · Excel workbook, 70 KB

**Sheet: Message trace**

| Received (UTC) | Message ID | Network message ID | Sender | Recipient | Subject | Direction | Status | Detection | Sender IP | Size (bytes) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-08-10 12:37 | &lt;CH3PR14MB8467FBD0DDAAAB0691C0893C03E1@CH3PR14MB8467.namprd14.prod.outlook.com&gt; | e36009e8-108d-4c7e-bcc5-5a8af0fb4f0b | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | Missed punch E33515, 8/10 | Intra-org | Delivered |   |   | 31744 |
| 2026-08-10 12:49 | &lt;DM6PR12MB9126C8B8A0D431887BA02F20F04B@DM6PR12MB9126.namprd12.prod.outlook.com&gt; | 85a438fc-ea27-47d9-9f02-b24c08149257 | emporia.qa@soldiercreekfoods.com | emporia.shipping@soldiercreekfoods.com | Work order 71243 | Intra-org | Delivered |   |   | 200704 |
| 2026-08-10 12:49 | &lt;CH3PR14MB2111E13595761EB222BB5C3C8F81@CH3PR14MB2111.namprd14.prod.outlook.com&gt; | 9117e0ca-0003-4fc6-8828-978a8164f66b | awood@soldiercreekfoods.com | topeka.qa@soldiercreekfoods.com | RE: Direct deposit change form, E29813 | Intra-org | Delivered |   |   | 25600 |
| 2026-08-10 13:00 | &lt;8f38faf63d11d0860815.7311882720@hpvegoil.com&gt; | 8c0609e9-7c66-4c79-8166-f2a4f5cbc546 | ar@hpvegoil.com | salina.shipping@soldiercreekfoods.com | Ship notice PO 4506131 | Inbound | Delivered |   | 198.19.27.4 | 379904 |
| 2026-08-10 13:11 | &lt;BN8PR08MB26837B156F3CE184B724D64AF4F8@BN8PR08MB2683.namprd08.prod.outlook.com&gt; | a9601604-7865-4344-8ff3-9ca07b9a904c | salina.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | Address change form, E30481 | Intra-org | Delivered |   |   | 2245632 |
| 2026-08-10 13:21 | &lt;PH0PR12MB19215B2E26BC1B01EC42F203C619@PH0PR12MB1921.namprd12.prod.outlook.com&gt; | df08711e-8f72-4b1e-9062-ecf0ade8e2dc | emporia.shipping@soldiercreekfoods.com | salina.receiving@soldiercreekfoods.com | PO 4505660 received short | Intra-org | Delivered |   |   | 145408 |
| 2026-08-10 13:31 | &lt;9da8f52b4e39ac65351c.4722077877@prairiestarpkg.com&gt; | a07eb911-708d-4631-8596-1a9e14fb0ab5 | accounting@prairiestarpkg.com | fleet@soldiercreekfoods.com | Delivery appointment PO 4503536 | Inbound | Delivered |   | 198.19.77.10 | 360448 |
| 2026-08-10 13:37 | &lt;PH0PR08MB71158A998FEA80F045461A921648@PH0PR08MB7115.namprd08.prod.outlook.com&gt; | 90c80043-440b-4a8a-9694-e64f8705ea81 | salina.maintenance@soldiercreekfoods.com | dwoods@soldiercreekfoods.com | PO 4507484 received short | Intra-org | Delivered |   |   | 266240 |
| 2026-08-10 13:52 | &lt;DM6PR14MB118629498B2525EBE4492686D10E@DM6PR14MB1186.namprd14.prod.outlook.com&gt; | f8ae42c6-a9b9-4510-bf49-dba533b950e3 | dwoods@soldiercreekfoods.com | fleet@soldiercreekfoods.com | Dock schedule 8/10 | Intra-org | Delivered |   |   | 117760 |
| 2026-08-10 13:53 | &lt;d74dec4a5e3cd88587a1.6635251403@smokyhillfreight.com&gt; | c0a93f69-dd03-458e-b051-d9fdeceab55e | billing@smokyhillfreight.com | emporia.shipping@soldiercreekfoods.com | Delivery appointment PO 4507758 | Inbound | Delivered |   | 198.19.98.151 | 71680 |
| 2026-08-10 13:54 | &lt;SJ0PR14MB39515ECFA6DD12339DD5670E3B6A@SJ0PR14MB3951.namprd14.prod.outlook.com&gt; | 72baa747-4d73-4602-b312-8bd458f1c1c0 | freight-claims@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | Freight claim 3747 - short shipment | Intra-org | Delivered |   |   | 64512 |
| 2026-08-10 14:23 | &lt;519962cdd5a98cb66700.6853935777@verdigriscold.com&gt; | 9089f225-1162-44d1-8454-6fdf90713775 | ar@verdigriscold.com | fleet@soldiercreekfoods.com | Ship notice PO 4505686 | Inbound | Delivered |   | 198.19.158.35 | 106496 |
| 2026-08-10 14:23 | &lt;7629c74d370dd883e239.5803876734@kanzalabel.com&gt; | cc1aa882-ff43-46d8-b6a6-967050881114 | ar@kanzalabel.com | salina.maintenance@soldiercreekfoods.com | Delivery appointment PO 4507136 | Inbound | Delivered |   | 198.19.10.187 | 241664 |
| 2026-08-10 14:23 | &lt;PH0PR14MB5540E0538562B6BF5BF321DD0CAC@PH0PR14MB5540.namprd14.prod.outlook.com&gt; | cfe13d52-9f89-4aa8-82fb-4167411720e0 | payroll-help@soldiercreekfoods.com | awood@soldiercreekfoods.com | Garnishment order 26-LM-2979, E33328 | Intra-org | Delivered |   |   | 2560000 |
| 2026-08-10 14:27 | &lt;DM6PR14MB5554949437CD5DFEFABCE90A3FB5@DM6PR14MB5554.namprd14.prod.outlook.com&gt; | 3cee5891-60b1-4a51-b7e3-656fe7639033 | emporia.qa@soldiercreekfoods.com | topeka.maintenance@soldiercreekfoods.com | Count sheet, cooler 1 | Intra-org | Delivered |   |   | 208896 |
| 2026-08-10 14:29 | &lt;SJ0PR14MB5515799C8D41782B4A4CF42754AF@SJ0PR14MB5515.namprd14.prod.outlook.com&gt; | e17bcc52-c51b-4847-a404-8d0d6f95ceab | dwoods@soldiercreekfoods.com | awood@soldiercreekfoods.com | Pay stub access, E22717 | Intra-org | Delivered |   |   | 83968 |
| 2026-08-10 14:40 | &lt;702b698e2a780142d869.6693441158@rvegg.com&gt; | 0069feef-3b67-4430-8d5d-6f0fe775b064 | billing@rvegg.com | akowalski@soldiercreekfoods.com | Invoice INV-83143 - Republican Valley Egg | Inbound | Delivered |   | 198.19.104.207 | 902144 |
| 2026-08-10 15:07 | &lt;07fead8c75d8c9887dad.5200506491@tallgrassdairy.com&gt; | 56774d1a-eb98-4dce-9e02-bf920b8a0ee5 | invoices@tallgrassdairy.com | akowalski@soldiercreekfoods.com | Invoice SI74690 - Tallgrass Dairy Ingredients | Inbound | Delivered |   | 198.19.75.55 | 2001920 |
| 2026-08-10 15:16 | &lt;BN8PR14MB417936C4F3BD34DD972EDAD994FD@BN8PR14MB4179.namprd14.prod.outlook.com&gt; | 32f12ba3-47b5-4c63-a0e0-bc57076338e3 | rgarcia@soldiercreekfoods.com | emporia.qa@soldiercreekfoods.com | PO 4508826 received short | Intra-org | Delivered |   |   | 143360 |
| 2026-08-10 15:30 | &lt;DM6PR12MB62191EA155BCF5CF2C61D9E5F51A@DM6PR12MB6219.namprd12.prod.outlook.com&gt; | fed0945e-baba-47a4-8226-bd658bde1a06 | emporia.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | Termination final pay, E26313 | Intra-org | Delivered |   |   | 200704 |
| 2026-08-10 15:55 | &lt;2de03de843025a4d04cb.5017201662@prairiestarpkg.com&gt; | 4d496a5b-6904-49af-8373-2e7d52612a6c | invoices@prairiestarpkg.com | topeka.maintenance@soldiercreekfoods.com | Delivery appointment PO 4508262 | Inbound | Delivered |   | 198.19.77.57 | 39936 |
| 2026-08-10 15:58 | &lt;PH0PR12MB34336073FB8E6835680E4D029C6D@PH0PR12MB3433.namprd12.prod.outlook.com&gt; | 1ccc4c40-5b44-4491-95ef-40f128ac07c5 | topeka.qa@soldiercreekfoods.com | emporia.shipping@soldiercreekfoods.com | Dock schedule 8/10 | Intra-org | Delivered |   |   | 155648 |
| 2026-08-10 16:10 | &lt;SJ0PR14MB81095312A4FC294B25E5BE7FD2AF@SJ0PR14MB8109.namprd14.prod.outlook.com&gt; | db143bed-941d-427e-87ba-f6e7c996ebc1 | mwong@soldiercreekfoods.com | awood@soldiercreekfoods.com | PP16 register sign-off | Intra-org | Delivered |   |   | 25600 |
| 2026-08-10 16:12 | &lt;DM6PR14MB5492CAE5FD37B34D23A23EF648CB@DM6PR14MB5492.namprd14.prod.outlook.com&gt; | fe2e5f91-1f23-46c2-9f33-0ee6b6fd35e8 | topeka.receiving@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | Receiver needed for PO 4509397 | Intra-org | Delivered |   |   | 24576 |
| 2026-08-10 16:18 | &lt;CH3PR12MB9398DA19C648511D28D1803F2695@CH3PR12MB9398.namprd12.prod.outlook.com&gt; | 5e1d8faf-c0b3-442a-8be0-e09d05764296 | topeka.maintenance@soldiercreekfoods.com | ap-invoices@soldiercreekfoods.com | Count sheet, cooler 6 | Intra-org | Delivered |   |   | 156672 |
| 2026-08-10 16:36 | &lt;SJ0PR08MB989762A4285E540E59E861AC236D@SJ0PR08MB9897.namprd08.prod.outlook.com&gt; | 22225bfe-7906-4bb3-8dc3-a17baf569193 | salina.maintenance@soldiercreekfoods.com | dwoods@soldiercreekfoods.com | Count sheet, cooler 1 | Intra-org | Delivered |   |   | 217088 |
| 2026-08-10 16:57 | &lt;DM6PR08MB98237FA91E94AAC807DCD2C31EF1@DM6PR08MB9823.namprd08.prod.outlook.com&gt; | 4c7674cb-49eb-4885-863f-e6e380854352 | emporia.receiving@soldiercreekfoods.com | salina.receiving@soldiercreekfoods.com | Downtime log line 7 | Intra-org | Delivered |   |   | 186368 |
| 2026-08-10 17:33 | &lt;cd2149e4e9486c82d814.2214822589@tallgrassdairy.com&gt; | c980f801-5152-4db7-974a-81df45efb155 | billing@tallgrassdairy.com | coldstorage@soldiercreekfoods.com | Order acknowledgment PO 4509203 | Inbound | Delivered |   | 198.19.75.178 | 284672 |
| 2026-08-10 17:37 | &lt;6e80c6dfb3b228a4c165.9146088377@smokyhillfreight.com&gt; | 755053a3-910f-4919-a251-19172c86e601 | billing@smokyhillfreight.com | akowalski@soldiercreekfoods.com | Invoice INV-91831 - Smoky Hill Motor Freight | Inbound | Delivered |   | 198.19.98.151 | 1437696 |
| 2026-08-10 17:49 | &lt;DM6PR08MB534897B3915042AB93B514CDFA56@DM6PR08MB5348.namprd08.prod.outlook.com&gt; | 170b7f09-067c-45a8-8491-bbf25f94b11a | emporia.maintenance@soldiercreekfoods.com | topeka.qa@soldiercreekfoods.com | Downtime log line 3 | Intra-org | Delivered |   |   | 237568 |
| 2026-08-10 17:58 | &lt;b44569f11c50fdba477f.4211645930@mdcspice.com&gt; | 840ea595-ae80-4b48-8592-8051319016f9 | accounting@mdcspice.com | salina.receiving@soldiercreekfoods.com | Delivery appointment PO 4503691 | Inbound | Delivered |   | 198.19.5.88 | 366592 |
| 2026-08-10 18:29 | &lt;PH0PR14MB98979FA5350466BCE7C74653AC87@PH0PR14MB9897.namprd14.prod.outlook.com&gt; | 12d5fca1-93f4-4b86-8777-4dad463032a3 | topeka.qa@soldiercreekfoods.com | salina.receiving@soldiercreekfoods.com | PO 4504132 received short | Intra-org | Delivered |   |   | 267264 |
| 2026-08-10 18:38 | &lt;a8e77c35779ee6835426.2396224628@cedarvalelab.com&gt; | 98f0447e-fdf4-4fba-b47a-b25b5a47aed0 | accounting@cedarvalelab.com | akowalski@soldiercreekfoods.com | Invoice 95897 - Cedar Vale Lab Services | Inbound | Delivered |   | 198.19.3.236 | 2138112 |
| 2026-08-10 18:40 | &lt;BN8PR14MB93000E421FD6FB06FC9BEB498416@BN8PR14MB9300.namprd14.prod.outlook.com&gt; | 8f5aa9ad-6a93-4117-b79f-d722592cfdbe | salina.maintenance@soldiercreekfoods.com | freight-claims@soldiercreekfoods.com | Hold tag 11066 | Intra-org | Delivered |   |   | 281600 |
| 2026-08-10 18:42 | &lt;DM6PR14MB765566C65859E998B98968D6A7C8@DM6PR14MB7655.namprd14.prod.outlook.com&gt; | a63d0133-c733-4090-8330-0710d19deaeb | salina.shipping@soldiercreekfoods.com | coldstorage@soldiercreekfoods.com | Downtime log line 7 | Intra-org | Delivered |   |   | 55296 |
| 2026-08-10 19:00 | &lt;SJ0PR12MB194848C4BFD386D0FDC9DCFC57A2@SJ0PR12MB1948.namprd12.prod.outlook.com&gt; | 5eac5dad-7244-4e73-a012-1a985a4a104f | topeka.receiving@soldiercreekfoods.com | topeka.maintenance@soldiercreekfoods.com | Downtime log line 9 | Intra-org | Delivered |   |   | 122880 |
| 2026-08-10 19:19 | &lt;BN8PR14MB279224C59A31987BA5025D21E908@BN8PR14MB2792.namprd14.prod.outlook.com&gt; | 29a4e734-cb5c-40cf-b075-3f1d1608b8b5 | akowalski@soldiercreekfoods.com | mwong@soldiercreekfoods.com | RE: Invoice 21602 - Neosho River Flour Mills | Intra-org | Delivered |   |   | 66560 |
| 2026-08-10 19:27 | &lt;361bd888fd931d8ccae6.3105353606@arkriverpallet.com&gt; | a7d04774-8ae2-4c7b-83fc-fdee1bd5a0db | invoices@arkriverpallet.com | salina.qa@soldiercreekfoods.com | Delivery appointment PO 4506166 | Inbound | Delivered |   | 198.19.77.57 | 281600 |
| 2026-08-10 19:29 | &lt;SJ0PR14MB7408BC43CD74AE5AD12FD9CCFBA7@SJ0PR14MB7408.namprd14.prod.outlook.com&gt; | 576d1b31-4db5-457a-a616-74f9f15caa61 | salina.scale@soldiercreekfoods.com | purchasing@soldiercreekfoods.com | Hold tag 11159 | Intra-org | Delivered |   |   | 164864 |
| 2026-08-10 19:45 | &lt;BN8PR14MB96981756691F8BF2D86F9E761997@BN8PR14MB9698.namprd14.prod.outlook.com&gt; | 2a0eb69a-3308-4c6a-8003-7aece9300bee | emporia.qa@soldiercreekfoods.com | purchasing@soldiercreekfoods.com | Work order 70774 | Intra-org | Delivered |   |   | 276480 |
| 2026-08-10 19:48 | &lt;PH0PR12MB75274878DE66D4130664B5B85B84@PH0PR12MB7527.namprd12.prod.outlook.com&gt; | 54b57fc4-0533-4f0d-bfdb-60a9aa9126bb | emporia.shipping@soldiercreekfoods.com | ap-invoices@soldiercreekfoods.com | Hold tag 11055 | Intra-org | Delivered |   |   | 214016 |
| 2026-08-10 19:49 | &lt;a9e61e56bf30fa960cb0.5177484811@prairiestarpkg.com&gt; | 088d6cd8-6e35-441d-a921-2f75e313c7d5 | accounting@prairiestarpkg.com | emporia.maintenance@soldiercreekfoods.com | Delivery appointment PO 4505834 | Inbound | Delivered |   | 198.19.77.10 | 155648 |
| 2026-08-10 20:03 | &lt;SJ0PR08MB4142978B65BA7DBF5BF11A521516@SJ0PR08MB4142.namprd08.prod.outlook.com&gt; | e92a1384-409f-4728-9b70-d677b4f46689 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | Address change form, E29737 | Intra-org | Delivered |   |   | 168960 |
| 2026-08-10 20:35 | &lt;eb7233b9ce237188b30c.8389702309@prairiestarpkg.com&gt; | af755920-763c-4139-bd27-6e61a30d2efa | ar@prairiestarpkg.com | ap-invoices@soldiercreekfoods.com | Delivery appointment PO 4506802 | Inbound | Delivered |   | 198.19.77.154 | 301056 |
| 2026-08-10 20:36 | &lt;3fd7200c3a4056effa7c.8633744478@smokyhillfreight.com&gt; | b8bf457d-6c9a-49cc-aa0b-70c3d99634d7 | billing@smokyhillfreight.com | akowalski@soldiercreekfoods.com | Invoice INV-26268 - Smoky Hill Motor Freight | Inbound | Delivered |   | 198.19.98.151 | 497664 |
| 2026-08-10 20:49 | &lt;0e71c81e98f557b8e0b3.9035113108@salinepropane.com&gt; | 68bec38d-6502-4332-943c-b4d18801879b | ar@salinepropane.com | coldstorage@soldiercreekfoods.com | Order acknowledgment PO 4503733 | Inbound | Delivered |   | 198.19.158.35 | 394240 |
| 2026-08-10 20:54 | &lt;cb48779c5cdb8cd251d3.2578153415@cottonwoodsan.com&gt; | e1ed2044-d599-4820-a3b3-a23f52b645ea | billing@cottonwoodsan.com | topeka.qa@soldiercreekfoods.com | Delivery appointment PO 4502760 | Inbound | Delivered |   | 198.19.191.94 | 107520 |
| 2026-08-10 21:03 | &lt;ac506b39d72c808707cf.2243865101@neoshoflour.com&gt; | 618aff33-88d0-4ede-ba26-0706a8560f44 | billing@neoshoflour.com | akowalski@soldiercreekfoods.com | Invoice 84591 - Neosho River Flour Mills | Inbound | Delivered |   | 198.19.169.122 | 1517568 |
| 2026-08-10 21:07 | &lt;ecf1b8a36b072a05489d.6966928590@rvegg.com&gt; | fbf2e899-084f-4bf3-9b52-8ce8a2ef4981 | ar@rvegg.com | dwoods@soldiercreekfoods.com | Order acknowledgment PO 4502786 | Inbound | Delivered |   | 198.19.104.181 | 348160 |
| 2026-08-10 21:13 | &lt;32f5fb88e645c31944d3.6700181299@hpvegoil.com&gt; | 0e16fa6b-f823-455d-b6d0-ecfb4c0ed934 | accounting@hpvegoil.com | emporia.qa@soldiercreekfoods.com | Delivery appointment PO 4506448 | Inbound | Delivered |   | 198.19.27.110 | 195584 |
| 2026-08-10 21:13 | &lt;3f1b82b0cf1ea61327ec.4417710177@delstuniform.com&gt; | 840b1f78-534b-43eb-a4fe-5721c8ac731f | invoices@delstuniform.com | salina.maintenance@soldiercreekfoods.com | Delivery appointment PO 4506406 | Inbound | Delivered |   | 198.19.73.103 | 238592 |
| 2026-08-10 21:17 | &lt;ab379187c8155f429000.1896635642@neoshoflour.com&gt; | f31ffd70-61c8-4481-b736-3d9934c6f330 | invoices@neoshoflour.com | topeka.qa@soldiercreekfoods.com | Order acknowledgment PO 4503730 | Inbound | Delivered |   | 198.19.169.249 | 206848 |
| 2026-08-10 21:23 | &lt;cd7005dde57b32f87468.6357315160@pottpest.com&gt; | a7e818e4-1f45-49a7-b5b5-497d40169002 | billing@pottpest.com | topeka.receiving@soldiercreekfoods.com | Ship notice PO 4509570 | Inbound | Delivered |   | 198.19.64.67 | 207872 |
| 2026-08-10 21:33 | &lt;PH0PR12MB9913328D3D53381E738CED46514D@PH0PR12MB9913.namprd12.prod.outlook.com&gt; | 22fd0dce-3876-4f4e-a5d3-98cf95287c73 | salina.shipping@soldiercreekfoods.com | topeka.receiving@soldiercreekfoods.com | Count sheet, cooler 6 | Intra-org | Delivered |   |   | 69632 |
| 2026-08-10 21:51 | &lt;DM6PR14MB74473D6C50B57DB2775BBEE2D21F@DM6PR14MB7447.namprd14.prod.outlook.com&gt; | bfa5bcb2-64d6-43ae-8bae-7597c1994bd9 | topeka.qa@soldiercreekfoods.com | fleet@soldiercreekfoods.com | Work order 70676 | Intra-org | Delivered |   |   | 286720 |
| 2026-08-10 22:12 | &lt;DM6PR08MB5336433D2FE352E6AF4B5B9F1DFA@DM6PR08MB5336.namprd08.prod.outlook.com&gt; | d3e23eb0-3fc8-4d6e-a859-079323c6d538 | emporia.shipping@soldiercreekfoods.com | fleet@soldiercreekfoods.com | Downtime log line 7 | Intra-org | Delivered |   |   | 224256 |
| 2026-08-10 22:13 | &lt;SJ0PR12MB4047BE9510A1C324994A373FFF89@SJ0PR12MB4047.namprd12.prod.outlook.com&gt; | e90146c1-8642-42b3-9885-72c67d04973e | akowalski@soldiercreekfoods.com | invoices@bigbluecorr.com | RE: PO 4502369 price variance, Big Blue Corrugated | Outbound | Delivered |   |   | 14336 |
| 2026-08-10 22:15 | &lt;2baf6a2e4b98d70cff60.3703419084@mdcspice.com&gt; | 3ad05316-c210-4d1c-9c63-94ba921c853a | invoices@mdcspice.com | emporia.shipping@soldiercreekfoods.com | Delivery appointment PO 4502789 | Inbound | Delivered |   | 198.19.5.135 | 185344 |
| 2026-08-10 22:25 | &lt;5b7d9aa7bf846ce7937b.2779564097@kanzalabel.com&gt; | 2b15bae2-9d81-447a-94de-721038b84343 | accounting@kanzalabel.com | costacct@soldiercreekfoods.com | Ship notice PO 4502682 | Inbound | Delivered |   | 198.19.10.43 | 84992 |

… (458 more rows in the original file)

**Sheet: URL clicks**

| Timestamp (UTC) | Account | Workload | URL | Action | Clicked through | Client IP | Network message ID |
|---|---|---|---|---|---|---|---|
| 2026-08-10 16:50 | topeka.qa@soldiercreekfoods.com | Teams | https://www.osageplainsproduce.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | 91d28157-80fc-4419-b46f-d284f7ea0b8a |
| 2026-08-10 17:14 | akowalski@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/890298 | ClickAllowed | TRUE | 192.0.2.18 | e675694b-8fc9-497d-89a4-f44a6ea54133 |
| 2026-08-10 19:29 | mwong@soldiercreekfoods.com | Email | https://portal.neoshoflour.com/invoice/38110 | ClickAllowed | TRUE | 192.0.2.18 | 9712508d-ad68-4d41-afea-b29a7100af0a |
| 2026-08-10 20:45 | topeka.maintenance@soldiercreekfoods.com | Teams | https://portal.cedarvalelab.com/invoice/56894 | ClickAllowed | TRUE | 192.0.2.18 | 1f42e049-ab90-43a1-a3c8-7d2eb06f3ed3 |
| 2026-08-11 12:49 | awood@soldiercreekfoods.com | Email | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.18 | f343bbaf-8d0e-4ccf-b116-5ca3a17b3f5d |
| 2026-08-11 13:51 | emporia.maintenance@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/711697 | ClickAllowed | TRUE | 192.0.2.50 | abd3cdb3-4c35-4c9e-bd90-d8d074a9371f |
| 2026-08-11 13:58 | akowalski@soldiercreekfoods.com | Email | https://docs-remit-view.com/s/10388/statement?d=0811 | ClickAllowed | TRUE | 192.0.2.18 | 6d5cbb81-4b68-4ad6-ac49-3b2fa61a2304 |
| 2026-08-11 14:05 | rgarcia@soldiercreekfoods.com | Email | https://docs-remit-view.com/s/10388/statement?d=0811 | ClickAllowed | TRUE | 192.0.2.18 | 2fbd84b2-2ed4-45ac-94f7-950983e26049 |
| 2026-08-11 14:20 | dwoods@soldiercreekfoods.com | Email | https://docs-remit-view.com/s/10388/statement?d=0811 | ClickAllowed | TRUE | 192.0.2.50 | 39cdd4b2-bbae-4426-ad85-c82c6ee8a9de |
| 2026-08-11 16:13 | topeka.receiving@soldiercreekfoods.com | Teams | https://www.lyonscale.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | 1e6595f7-80ab-41b1-ab23-9fb4ab99be97 |
| 2026-08-11 17:48 | topeka.receiving@soldiercreekfoods.com | Email | https://docs-remit-view.com/s/10388/statement?d=0811 | ClickBlocked | FALSE | 192.0.2.18 | 97b1a880-8c30-4662-9246-75e95e43f20b |
| 2026-08-11 18:13 | topeka.shipping@soldiercreekfoods.com | Teams | https://www.smokyhillfreight.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | 3a5ffcd2-8963-4874-933c-72edafbf5b4a |
| 2026-08-11 21:50 | topeka.maintenance@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/181435 | ClickAllowed | TRUE | 192.0.2.18 | 16788ede-d84e-4be7-bb22-01fda0223208 |
| 2026-08-12 12:52 | rgarcia@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/442506 | ClickAllowed | TRUE | 192.0.2.18 | 50b3aad4-2379-4fe9-9898-36d87d1d056e |
| 2026-08-12 14:03 | topeka.maintenance@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/223514 | ClickAllowed | TRUE | 192.0.2.18 | 07c0704d-52ea-4f2e-b26b-31a43061992e |
| 2026-08-12 15:29 | rgarcia@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/432953 | ClickAllowed | TRUE | 192.0.2.18 | b3333c69-cfcd-4f2c-b256-3b73ec1ce8dd |
| 2026-08-13 14:02 | emporia.shipping@soldiercreekfoods.com | Email | https://www.smokyhillfreight.com/docs/coa | ClickAllowed | TRUE | 192.0.2.50 | 56468428-c920-48d8-bae5-100700dd7681 |
| 2026-08-13 14:12 | awood@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/496939 | ClickAllowed | TRUE | 192.0.2.18 | 4974c642-a688-4fa6-a19e-b16ee44a2c12 |
| 2026-08-13 15:31 | awood@soldiercreekfoods.com | Email | https://scf-docshare.com/AccountsPayable/Q3-accrual-support | ClickAllowed | TRUE | 192.0.2.18 | f37b59e7-248e-497e-86e5-51c26f5aaa43 |
| 2026-08-13 15:44 | rgarcia@soldiercreekfoods.com | Email | https://portal.pottpest.com/invoice/52832 | ClickAllowed | TRUE | 192.0.2.18 | fd7481c7-34a6-4437-a143-b9c8b8408df6 |
| 2026-08-13 15:47 | salina.shipping@soldiercreekfoods.com | Email | https://scf-docshare.com/AccountsPayable/Q3-accrual-support | ClickAllowed | TRUE | 192.0.2.82 | f37b59e7-248e-497e-86e5-51c26f5aaa43 |
| 2026-08-13 16:10 | emporia.maintenance@soldiercreekfoods.com | Email | https://scf-docshare.com/AccountsPayable/Q3-accrual-support | ClickAllowed | TRUE | 192.0.2.50 | f37b59e7-248e-497e-86e5-51c26f5aaa43 |
| 2026-08-13 16:36 | emporia.qa@soldiercreekfoods.com | Email | https://portal.wakarusarefrig.com/invoice/88343 | ClickAllowed | TRUE | 192.0.2.50 | 6b176e60-2ec5-435f-9105-6ecf6589d444 |
| 2026-08-13 16:40 | emporia.qa@soldiercreekfoods.com | Email | https://portal.smokyhillfreight.com/invoice/33095 | ClickAllowed | TRUE | 192.0.2.50 | aed8c3a6-ee29-4c9e-8b27-d05293038b69 |
| 2026-08-13 20:43 | topeka.shipping@soldiercreekfoods.com | Teams | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.18 | b8cf9cfb-9100-4a7e-bfef-2171a783ff31 |
| 2026-08-13 22:16 | topeka.qa@soldiercreekfoods.com | Email | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.18 | 0b67e889-a4a8-4a41-9a98-7e3f6dab1440 |
| 2026-08-14 12:40 | mwong@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/729906 | ClickAllowed | TRUE | 192.0.2.18 | ddb93cd0-5649-4064-ba9e-f694e0cba1f4 |
| 2026-08-14 13:57 | emporia.maintenance@soldiercreekfoods.com | Email | https://portal.salinepropane.com/invoice/53712 | ClickAllowed | TRUE | 192.0.2.50 | 03a7b93e-2507-4b36-9547-df6eb87787ec |
| 2026-08-14 13:59 | emporia.qa@soldiercreekfoods.com | Teams | https://www.cottonwoodsan.com/docs/coa | ClickAllowed | TRUE | 192.0.2.50 | c95df775-f8f9-4fc9-99b1-7b291627bd30 |
| 2026-08-14 16:26 | akowalski@soldiercreekfoods.com | Email | https://www.lyonscale.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | 0d24b102-21da-473f-afab-d34d8ff1f354 |
| 2026-08-14 19:02 | mwong@soldiercreekfoods.com | Email | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.18 | 348e0fe1-e711-46b2-808c-e79f4931692b |
| 2026-08-14 21:22 | rgarcia@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/387228 | ClickAllowed | TRUE | 192.0.2.18 | d3a2ce99-0c3a-47bf-be4e-0e4c81553487 |
| 2026-08-17 12:43 | dwoods@soldiercreekfoods.com | Teams | https://portal.cottonwoodsan.com/invoice/89192 | ClickAllowed | TRUE | 192.0.2.50 | a020af10-791e-4cd4-8611-91385e8ab5a7 |
| 2026-08-17 13:39 | dwoods@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/428837 | ClickAllowed | TRUE | 192.0.2.50 | 47f72a2d-a414-4b39-9f4c-cea9e1ac928e |
| 2026-08-17 14:04 | emporia.maintenance@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/884449 | ClickAllowed | TRUE | 192.0.2.50 | 8dba8d9a-00aa-4e39-b73e-6bc1fafa349d |
| 2026-08-17 14:08 | emporia.shipping@soldiercreekfoods.com | Teams | https://www.cedarvalelab.com/docs/coa | ClickAllowed | TRUE | 192.0.2.50 | 83d82eae-be8b-4856-8502-cdc1a653caa9 |
| 2026-08-17 14:46 | rgarcia@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/804998 | ClickAllowed | TRUE | 192.0.2.18 | db49f393-0f38-49e8-9a43-e4524b34a186 |
| 2026-08-17 14:59 | topeka.receiving@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/419307 | ClickAllowed | TRUE | 192.0.2.18 | 3cb6bf94-8a30-4619-85f0-62513724f6d5 |
| 2026-08-17 15:18 | emporia.receiving@soldiercreekfoods.com | Teams | https://www.smokyhillfreight.com/docs/coa | ClickAllowed | TRUE | 192.0.2.50 | 9db82e96-6b6c-46c7-b108-8279aa4ca58f |
| 2026-08-17 15:32 | emporia.shipping@soldiercreekfoods.com | Teams | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.50 | b3065ab1-b30c-49bc-953a-a6ed0bf9dbfc |
| 2026-08-17 16:46 | topeka.qa@soldiercreekfoods.com | Email | https://www.osageplainsproduce.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | a8797f3d-3636-4824-92e5-c276e8616975 |
| 2026-08-17 18:53 | emporia.qa@soldiercreekfoods.com | Teams | https://www.hpvegoil.com/docs/coa | ClickAllowed | TRUE | 192.0.2.50 | b3f4ef84-e200-403c-8641-1ab84ee2fa65 |
| 2026-08-17 20:47 | emporia.receiving@soldiercreekfoods.com | Email | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.50 | d56c6ab8-b496-41fb-b349-ffbdf7c8ec38 |
| 2026-08-17 21:08 | emporia.qa@soldiercreekfoods.com | Email | https://portal.bigbluecorr.com/invoice/29027 | ClickAllowed | TRUE | 192.0.2.50 | 6cdb4b67-89d8-4847-b0c3-1f643bd5dd72 |
| 2026-08-17 22:34 | topeka.receiving@soldiercreekfoods.com | Teams | https://www.wakarusarefrig.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | d945a40e-24dc-4d4b-aa4d-f96d7a59d774 |
| 2026-08-18 12:48 | topeka.maintenance@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/727610 | ClickAllowed | TRUE | 192.0.2.18 | 14d93751-f948-4525-9cc1-f2828e6bb4f9 |
| 2026-08-18 13:34 | topeka.shipping@soldiercreekfoods.com | Teams | https://portal.rvegg.com/invoice/29996 | ClickAllowed | TRUE | 192.0.2.18 | 49d521e4-b8a5-4c68-b358-595f9d279cf8 |
| 2026-08-18 13:36 | emporia.shipping@soldiercreekfoods.com | Email | https://www.chisholmconveyor.com/docs/coa | ClickAllowed | TRUE | 192.0.2.50 | 545b2512-8fe7-47bf-8809-94f01aeec206 |
| 2026-08-18 15:18 | mwong@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/446220 | ClickAllowed | TRUE | 192.0.2.18 | 5d32731d-7fbe-4a2d-8951-6e0051bf5862 |
| 2026-08-18 16:26 | awood@soldiercreekfoods.com | Teams | https://portal.pottpest.com/invoice/52560 | ClickAllowed | TRUE | 192.0.2.18 | 2fda37cb-5707-4449-a9eb-89bc5a971442 |
| 2026-08-18 16:27 | topeka.maintenance@soldiercreekfoods.com | Email | https://www.pottpest.com/docs/coa | ClickAllowed | TRUE | 192.0.2.18 | 1ed064d7-39cf-45fa-91d8-c5271478ea6f |
| 2026-08-18 17:02 | topeka.maintenance@soldiercreekfoods.com | Teams | https://portal.neoshoflour.com/invoice/53214 | ClickAllowed | TRUE | 192.0.2.18 | 2205ee56-f6bc-4326-9488-69923febd46e |
| 2026-08-18 17:12 | rgarcia@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/380239 | ClickAllowed | TRUE | 192.0.2.18 | 3855063d-8e30-40f2-86a4-dc32dc937e5b |
| 2026-08-18 17:34 | rgarcia@soldiercreekfoods.com | Email | https://track.smokyhillfreight.com/load/449202 | ClickAllowed | TRUE | 192.0.2.18 | 15455d08-fb4f-4a7a-8c7a-38f99cee6556 |
| 2026-08-18 18:55 | topeka.shipping@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/416112 | ClickAllowed | TRUE | 192.0.2.18 | 79a84c17-0325-4677-b423-0447e6321bb7 |
| 2026-08-18 19:13 | emporia.receiving@soldiercreekfoods.com | Teams | https://track.smokyhillfreight.com/load/581270 | ClickAllowed | TRUE | 192.0.2.50 | 48aa06b6-1f13-46d2-80e7-deb421162fff |
| 2026-08-18 20:54 | dwoods@soldiercreekfoods.com | Teams | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.50 | fe9e21e3-fcd6-46f5-bbe4-e9d12e87be33 |
| 2026-08-18 21:35 | akowalski@soldiercreekfoods.com | Teams | https://portal.wakarusarefrig.com/invoice/87286 | ClickAllowed | TRUE | 192.0.2.18 | 3a8f76b6-6608-4543-99cd-cc6020d48894 |
| 2026-08-19 13:26 | dwoods@soldiercreekfoods.com | Email | https://soldiercreekfoods.sharepoint.com/sites/Operations/SitePages/Schedule.aspx | ClickAllowed | TRUE | 192.0.2.50 | 2e225dbd-bcf6-45f2-a0e7-5f3736228f35 |

… (6 more rows in the original file)

## entra\_conditional\_access\_export.json

[Open the file](inputs/entra_conditional_access_export.json) · JSON data, 9 KB

```
{
  "exportedDateTime": "2026-08-20T12:40:00Z",
  "tenant": "soldiercreekfoods.onmicrosoft.com",
  "conditionalAccessPolicies": [
    {
      "id": "c044754a-fb8b-4b51-b06b-001fc563a034",
      "displayName": "CA001 - Require MFA - All users",
      "state": "enabled",
      "createdDateTime": "2023-02-14T16:20:00Z",
      "modifiedDateTime": "2025-05-06T19:02:00Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "applications": {
          "includeApplications": [
            "All"
          ]
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeGroups": [
            "f29879f2-2376-47e4-9b36-04b8e96e4558",
            "1d532c42-e7bb-4590-b44f-2b91bf05b7c4",
            "99337f84-8c01-4cf1-a742-45e841341adc"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "mfa"
        ],
        "authenticationStrength": null
      }
    },
    {
      "id": "0258bb60-08fa-4c4c-ad01-ae975a427ad2",
      "displayName": "CA002 - Block legacy authentication",
      "state": "enabled",
      "createdDateTime": "2023-02-14T16:41:00Z",
      "modifiedDateTime": "2023-02-14T16:41:00Z",
      "conditions": {
        "clientAppTypes": [
          "exchangeActiveSync",
          "other"
        ],
        "applications": {
          "includeApplications": [
            "All"
          ]
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeGroups": [
            "f29879f2-2376-47e4-9b36-04b8e96e4558"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "block"
        ]
      }
    },
    {
      "id": "10e14604-b312-4490-9294-cbaa59045144",
      "displayName": "CA003 - Require compliant device - Office 365",
      "state": "enabledForReportingButNotEnforced",
      "createdDateTime": "2025-11-03T21:15:00Z",
      "modifiedDateTime": "2025-11-03T21:15:00Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "applications": {
          "includeApplications": [
            "Office365"
          ]
        },
        "users": {
          "includeUsers": [
            "All"
          ],
          "excludeGroups": [
            "f29879f2-2376-47e4-9b36-04b8e96e4558",
            "99337f84-8c01-4cf1-a742-45e841341adc"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "compliantDevice"
        ]
      }
    },
    {
      "id": "463728c9-503a-4e99-a6b3-aaa519a840c2",
      "displayName": "CA004 - Station accounts - Plant networks only",
      "state": "enabled",
      "createdDateTime": "2024-06-18T14:05:00Z",
      "modifiedDateTime": "2025-01-22T15:30:00Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "applications": {
          "includeApplications": [
            "All"
          ]
        },
        "users": {
          "includeGroups": [
            "99337f84-8c01-4cf1-a742-45e841341adc"
          ]
        },
        "locations": {
          "includeLocations": [
            "All"
          ],
          "excludeLocations": [
            "1cae3196-5525-41e6-a18e-bd03dd0bfc23"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "block"
        ]
      }
    },
    {
      "id": "4c9a7ff1-aabe-459d-96bc-82855bc87d85",
      "displayName": "CA005 - Admins - Phishing-resistant MFA",
      "state": "enabled",
      "createdDateTime": "2025-04-09T18:00:00Z",
      "modifiedDateTime": "2025-04-09T18:00:00Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "applications": {
          "includeApplications": [
            "All"
          ]
        },
        "users": {
          "includeGroups": [
            "8b850dc9-b760-4f80-b2c1-7cbf67713d7b"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [],
        "authenticationStrength": {
          "displayName": "Phishing-resistant MFA"
        }
      }
    },
    {
      "id": "67441f8b-9fbb-4523-836a-c6b12b4f261e",
      "displayName": "CA006 - Block high-risk sign-ins - Admins",
      "state": "enabled",
      "createdDateTime": "2025-04-09T18:12:00Z",
      "modifiedDateTime": "2025-04-09T18:12:00Z",
      "conditions": {
        "clientAppTypes": [
          "all"
        ],
        "signInRiskLevels": [
          "high"
        ],
        "applications": {
          "includeApplications": [
            "All"
          ]
        },
        "users": {
          "includeGroups": [
            "8b850dc9-b760-4f80-b2c1-7cbf67713d7b"
          ]
        }
      },
      "grantControls": {
        "operator": "OR",
        "builtInControls": [
          "block"
        ]
      }
    }
  ],
  "namedLocations": [
    {
      "id": "1cae3196-5525-41e6-a18e-bd03dd0bfc23",
      "displayName": "SCF plant and office egress",
      "isTrusted": true,
      "ipRanges": [
        {
          "cidrAddress": "192.0.2.16/29",
          "note": "Topeka HQ and plant"
        },
        {
          "cidrAddress": "192.0.2.48/29",
          "note": "Emporia plant"
        },
        {
          "cidrAddress": "192.0.2.80/29",
          "note": "Salina plant"
        }
      ]
    }
  ],
  "groups": [
    {
      "id": "f29879f2-2376-47e4-9b36-04b8e96e4558",
      "displayName": "CA-Exclude-BreakGlass",
      "description": "Emergency access accounts",
      "members": [
        {
          "userPrincipalName": "bg-admin1@soldiercreekfoods.onmicrosoft.com",
          "addedDateTime": "2023-02-14T16:10:00Z"
        },
        {
          "userPrincipalName": "bg-admin2@soldiercreekfoods.onmicrosoft.com",
          "addedDateTime": "2023-02-14T16:10:00Z"
        }
      ]
    },
    {
      "id": "1d532c42-e7bb-4590-b44f-2b91bf05b7c4",
      "displayName": "CA-Exclude-MFA-Temp",
      "description": "Temporary MFA exclusion, 48 hours max. Service desk removes the user when the new phone is set up.",
      "members": [
        {
          "userPrincipalName": "awood@soldiercreekfoods.com",
          "addedDateTime": "2026-03-18T15:22:00Z",
          "addedBy": "mobrien@soldiercreekfoods.com",
          "note": "INC0088306 replacement phone"
        }
      ]
    },
    {
      "id": "99337f84-8c01-4cf1-a742-45e841341adc",
      "displayName": "GRP-Station-Accounts",
      "description": "Shared plant floor logons",
      "members": [
        {
          "userPrincipalName": "topeka.receiving@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "topeka.shipping@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "topeka.maintenance@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "topeka.qa@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "emporia.receiving@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "emporia.shipping@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "emporia.maintenance@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "emporia.qa@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "salina.receiving@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "salina.shipping@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "salina.maintenance@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "salina.qa@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        },
        {
          "userPrincipalName": "salina.scale@soldiercreekfoods.com",
          "addedDateTime": "2024-06-18T14:00:00Z"
        }
      ]
    },
    {
      "id": "8b850dc9-b760-4f80-b2c1-7cbf67713d7b",
      "displayName": "GRP-Tenant-Admins",
      "description": "Holders of privileged roles",
      "members": [
        {
          "userPrincipalName": "adm-sschmidt@soldiercreekfoods.com",
          "addedDateTime": "2025-04-09T17:50:00Z"
        },
        {
          "userPrincipalName": "adm-kharris@soldiercreekfoods.com",
          "addedDateTime": "2025-04-09T17:50:00Z"
        },
        {
          "userPrincipalName": "adm-mobrien@soldiercreekfoods.com",
          "addedDateTime": "2025-04-09T17:50:00Z"
        }
      ]
    }
  ]
}
```

## entra\_signins\_0810-0820.csv

[Open the file](inputs/entra_signins_0810-0820.csv) · CSV table, 461 KB

| Date (UTC) | Request ID | Sign-in type | User | Username | Application | Resource | Client app | User agent | IP address | ASN | Location | Status | Error code | Failure reason | Authentication requirement |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-08-10T12:44:23Z | 2305696f-cc79-4aff-b195-d42366b0cd37 | Interactive | Salina Maintenance Desk | salina.maintenance@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T12:48:21Z | 6230c37e-580b-466f-9d5a-8c37a325ab5f | Non-interactive | Salina QA Desk | salina.qa@soldiercreekfoods.com | Microsoft Outlook | Office 365 Exchange Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T12:56:36Z | 5387272e-4bd3-4c13-9649-63028367f17d | Non-interactive | Topeka Shipping Desk | topeka.shipping@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:02:15Z | 13863fc6-688e-4aea-9022-0bd5f57783a0 | Non-interactive | Topeka Shipping Desk | topeka.shipping@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:08:32Z | 01a4e61f-f177-4f7d-b888-32d1a905ef69 | Non-interactive | Salina QA Desk | salina.qa@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:09:50Z | 73b87de1-0b62-4b28-a9e9-1ec59a7b467a | Non-interactive | Maria Wong | mwong@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T13:11:25Z | f06ea570-b75e-4cb3-9a73-b75439f6f095 | Interactive | Ronald Garcia | rgarcia@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T13:22:10Z | 619b7c83-68ae-4bb7-9456-d2bcc298b75b | Non-interactive | Daniel Woods | dwoods@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T13:22:22Z | d8029aa0-a71d-44ae-ad6f-1fb2dc6cb1ce | Non-interactive | Salina Maintenance Desk | salina.maintenance@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:25:30Z | 5734af4f-2cc7-4cc4-8a03-7b5d9c8e0c96 | Interactive | Topeka Maintenance Desk | topeka.maintenance@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:27:11Z | ae49c700-ddbd-42a0-99ee-90b1258935ee | Interactive | Emporia QA Desk | emporia.qa@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:31:37Z | c6e7a558-4094-4629-97a8-b445ba3f9780 | Non-interactive | Emporia QA Desk | emporia.qa@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:39:39Z | 04697e59-494f-4cb6-b162-44ede48dd01f | Non-interactive | Topeka Shipping Desk | topeka.shipping@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T13:42:41Z | 347152ef-3eba-4cdc-b3dd-116d99b3b80b | Non-interactive | Salina Receiving Desk | salina.receiving@soldiercreekfoods.com | Microsoft Outlook | Office 365 Exchange Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:05:47Z | 5f816e84-cd9c-423c-b688-450b71af4fb3 | Non-interactive | Angela Kowalski | akowalski@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:07:06Z | fc61c3e2-6c5b-40f7-af30-d340028f97a0 | Non-interactive | Austin Wood | awood@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:09:02Z | b929b649-5ec5-4b38-a2d7-44baead07746 | Interactive | Salina Shipping Desk | salina.shipping@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:12:44Z | 142b1188-3eb6-410e-b10f-8ef2e379719d | Non-interactive | Maria Wong | mwong@soldiercreekfoods.com | Outlook Mobile | Office 365 Exchange Online | Mobile Apps and Desktop clients | Outlook-iOS/5.2631.1 | 198.18.33.160 | 64498 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:14:33Z | 6214391a-aa17-4b8c-931a-56c65dfcdc42 | Non-interactive | Emporia QA Desk | emporia.qa@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:16:54Z | 0207f1d3-01b4-4975-9873-6fc12cc22cfe | Interactive | Emporia Maintenance Desk | emporia.maintenance@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:17:47Z | 5710b7ca-ad68-47bf-884b-fca8a251fa13 | Interactive | Daniel Woods | dwoods@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:30:09Z | 8b719ff9-db0c-420e-b78b-cf0e53e18c07 | Non-interactive | Ronald Garcia | rgarcia@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:35:46Z | 5f6903ca-cec9-45cd-ac21-76d95830e28e | Interactive | Emporia Shipping Desk | emporia.shipping@soldiercreekfoods.com | Microsoft Outlook | Office 365 Exchange Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:37:44Z | 3fae02ef-68e8-4c36-b10e-aaad99da44ee | Non-interactive | Salina Shipping Desk | salina.shipping@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:39:16Z | 08ecbad3-20f1-4adb-995e-e654b84f61b2 | Interactive | Ronald Garcia | rgarcia@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:41:29Z | d42ddee6-a6c2-443e-8a22-8fad4e97bdfe | Non-interactive | Emporia Receiving Desk | emporia.receiving@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:44:31Z | e3c9aba0-99b7-4cbd-9d6f-22eb578ac673 | Non-interactive | Topeka Receiving Desk | topeka.receiving@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:51:45Z | ad1f8e6e-3f44-4e34-916b-a11be89ef722 | Non-interactive | Emporia Receiving Desk | emporia.receiving@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T14:52:41Z | fc4a9fb9-a77f-4f8d-b90b-452b72b1ef75 | Non-interactive | Ronald Garcia | rgarcia@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:55:47Z | 607aaf10-00d9-44b4-83d8-d2177701b982 | Non-interactive | Ronald Garcia | rgarcia@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T14:56:51Z | 50bf5fa9-8f5d-44c2-96d2-d9ba4ca0f1e7 | Non-interactive | Salina Maintenance Desk | salina.maintenance@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T15:30:26Z | e8af1256-a5a5-4cc7-82ee-a2aee435f138 | Non-interactive | Salina Receiving Desk | salina.receiving@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T15:31:09Z | 0a413711-b3a7-4014-8bea-82581f8db66a | Interactive | Topeka Maintenance Desk | topeka.maintenance@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T15:32:45Z | 0021dd2f-bf52-4d06-b726-241c9b488540 | Non-interactive | Daniel Woods | dwoods@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T15:33:04Z | ab95eb7b-39aa-4df9-b4f8-f4df87e32960 | Non-interactive | Emporia QA Desk | emporia.qa@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T15:53:25Z | 265403d3-337a-45ab-8863-8914b2196e07 | Non-interactive | Austin Wood | awood@soldiercreekfoods.com | Microsoft Outlook | Office 365 Exchange Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:01:48Z | 6ba33802-547b-4abb-912c-b1fb83a73dec | Non-interactive | Austin Wood | awood@soldiercreekfoods.com | Outlook Mobile | Office 365 Exchange Online | Mobile Apps and Desktop clients | Outlook-iOS/5.2631.1 | 198.18.61.23 | 64498 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:02:06Z | 9aa0cf6e-c811-4706-83e1-3ffb63db6ce4 | Non-interactive | Ronald Garcia | rgarcia@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T16:28:22Z | 3275c6a2-1521-4591-8e43-fabffcdf458c | Non-interactive | Salina Receiving Desk | salina.receiving@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:33:40Z | b192efaa-d400-44a1-b08a-73fc2a57e7ba | Non-interactive | Emporia Receiving Desk | emporia.receiving@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:37:45Z | c61504da-c989-494e-aa8d-962811e7601f | Non-interactive | Emporia Maintenance Desk | emporia.maintenance@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:42:47Z | 50ed805a-1a57-449c-9d82-41802571cab2 | Interactive | Emporia Receiving Desk | emporia.receiving@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:43:36Z | 585cae89-af28-4271-8241-85761997a557 | Interactive | Salina QA Desk | salina.qa@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T16:52:35Z | 120d425f-918f-4cc9-a808-3b2708577c71 | Non-interactive | Topeka Receiving Desk | topeka.receiving@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T17:07:03Z | 44d78bfc-f40b-4044-a773-fe83a702f5c1 | Non-interactive | Joshua Nichols | jnichols@soldiercreekfoods.com | Microsoft Teams | Microsoft Teams Services | Mobile Apps and Desktop clients | Teams/26198.1204 (Windows) | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T17:07:10Z | a9012642-f066-4fe2-9720-8a34b937a2b2 | Non-interactive | Maria Wong | mwong@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.18 | 64496 | Topeka, Kansas, US | Success | 0 |   | multiFactorAuthentication |
| 2026-08-10T17:15:18Z | 54c57e38-1b64-4b0c-ad01-6b7a220afcdc | Interactive | Salina Shipping Desk | salina.shipping@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T17:17:00Z | 52a81484-51d9-4aa9-a514-7cfe57c7c3a1 | Non-interactive | Salina Scale Desk | salina.scale@soldiercreekfoods.com | Office 365 SharePoint Online | Office 365 SharePoint Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T17:23:26Z | ddc70533-f72a-4902-b9d2-7dc64a5d7e7b | Non-interactive | Emporia Shipping Desk | emporia.shipping@soldiercreekfoods.com | Microsoft Office | Office 365 SharePoint Online | Mobile Apps and Desktop clients | Microsoft Office/16.0 (Windows NT 10.0; Microsoft Outlook 16.0.19929; Pro) | 192.0.2.50 | 64496 | Emporia, Kansas, US | Success | 0 |   | singleFactorAuthentication |
| 2026-08-10T17:27:33Z | 4b9d1fdf-16bc-48f5-8d55-1b46bc327c82 | Interactive | Salina Scale Desk | salina.scale@soldiercreekfoods.com | One Outlook Web | Office 365 Exchange Online | Browser | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0 | 192.0.2.82 | 64496 | Salina, Kansas, US | Success | 0 |   | singleFactorAuthentication |

… (the rest is in the original file)

## mailbox\_item\_inventory.xlsx

[Open the file](inputs/mailbox_item_inventory.xlsx) · Excel workbook, 89 KB

**Sheet: akowalski**

| InternetMessageId | Folder | Subject | From | To | Received / sent (UTC) | Size (KB) | Attachments |
|---|---|---|---|---|---|---|---|
| &lt;5450f7eeebd1a733f4bf.8254059384@cottonwoodsan.com&gt; | \\Inbox | Invoice SI97424 - Cottonwood Sanitation Supply | invoices@cottonwoodsan.com | akowalski@soldiercreekfoods.com | 2026-06-01 15:15 | 350 | SI97424.pdf |
| &lt;4db88783617f45e6fa36.4189882215@salinepropane.com&gt; | \\Inbox | Invoice SI77099 - Saline County Propane | invoices@salinepropane.com | akowalski@soldiercreekfoods.com | 2026-06-01 16:40 | 2157 | SI77099.pdf |
| &lt;a520b391fc6f57dc6f95.4021217111@bigbluecorr.com&gt; | \\Inbox | Invoice 57092 - Big Blue Corrugated | accounting@bigbluecorr.com | akowalski@soldiercreekfoods.com | 2026-06-01 16:41 | 1379 | 57092.pdf |
| &lt;691a242f893b790e6686.5154909207@pottpest.com&gt; | \\Inbox | Invoice INV-31459 - Pottawatomie Pest Control | invoices@pottpest.com | akowalski@soldiercreekfoods.com | 2026-06-01 20:16 | 1137 | INV-31459.pdf |
| &lt;1070e8c79d4e848c5ab5.7582084797@hpvegoil.com&gt; | \\Inbox | Invoice INV-23507 - High Plains Vegetable Oil | invoices@hpvegoil.com | akowalski@soldiercreekfoods.com | 2026-06-01 20:19 | 875 | INV-23507.pdf |
| &lt;SJ0PR08MB34021FB3A9D8B3EA9D60B9267826@SJ0PR08MB3402.namprd08.prod.outlook.com&gt; | \\Inbox | PO 4502743 price variance, Republican Valley Egg | purchasing@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-01 22:32 | 41 |   |
| &lt;SJ0PR08MB8885EF4D4807C951AB780C39FADD@SJ0PR08MB8885.namprd08.prod.outlook.com&gt; | \\Inbox | PO 4507806 price variance, Lyon County Scale | purchasing@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-02 13:49 | 52 |   |
| &lt;e5f67f6f9ae417ddf197.4854160173@tallgrassdairy.com&gt; | \\Inbox | Invoice SI56435 - Tallgrass Dairy Ingredients | invoices@tallgrassdairy.com | akowalski@soldiercreekfoods.com | 2026-06-02 15:24 | 438 | SI56435.pdf |
| &lt;CH3PR12MB5088F9F815C27151EF1E698DB529@CH3PR12MB5088.namprd12.prod.outlook.com&gt; | \\Inbox | Use tax on PO 4504142 | costacct@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-02 16:24 | 1490 | Check Run 0602.xlsx |
| &lt;a345da25977b72fd0085.7313120107@delstuniform.com&gt; | \\Inbox | Invoice INV-43111 - Delaware Street Uniform | ar@delstuniform.com | akowalski@soldiercreekfoods.com | 2026-06-02 19:34 | 1941 | INV-43111.pdf |
| &lt;ecbdf1ca8b5f37a61a5e.7784919111@smokyhillfreight.com&gt; | \\Inbox | Invoice 51313 - Smoky Hill Motor Freight | invoices@smokyhillfreight.com | akowalski@soldiercreekfoods.com | 2026-06-02 20:17 | 1105 | 51313.pdf |
| &lt;f76b1a5678edbf5210ad.9998761029@pottpest.com&gt; | \\Inbox | Invoice SI76988 - Pottawatomie Pest Control | billing@pottpest.com | akowalski@soldiercreekfoods.com | 2026-06-02 20:55 | 2535 | SI76988.pdf |
| &lt;064ad6b2808bfb49bae9.5375910929@lyonscale.com&gt; | \\Inbox | Invoice 90170 - Lyon County Scale | billing@lyonscale.com | akowalski@soldiercreekfoods.com | 2026-06-02 21:55 | 112 | 90170.pdf |
| &lt;27917aa52944dcfb06fd.7567384330@salinepropane.com&gt; | \\Inbox | Invoice SI72108 - Saline County Propane | invoices@salinepropane.com | akowalski@soldiercreekfoods.com | 2026-06-02 22:03 | 971 | SI72108.pdf |
| &lt;PH0PR08MB52834F0569EA157E45B992F86DC5@PH0PR08MB5283.namprd08.prod.outlook.com&gt; | \\Inbox | Freight claim 3180 - short shipment | freight-claims@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-03 13:33 | 29 |   |
| &lt;BN8PR12MB4072BEA150F0F708CF48E59142EA@BN8PR12MB4072.namprd12.prod.outlook.com&gt; | \\Inbox | Freight claim 3626 - short shipment | freight-claims@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-03 14:38 | 37 |   |
| &lt;DM6PR14MB4693A7C2A1C020CA3011216B0F21@DM6PR14MB4693.namprd14.prod.outlook.com&gt; | \\Inbox | Duplicate payment review | treasury@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-03 14:46 | 1402 | Check Run 0603.xlsx |
| &lt;CH3PR08MB9880D33CF94E5809DA8765E77A13@CH3PR08MB9880.namprd08.prod.outlook.com&gt; | \\Inbox | GL coding question, cost center 603 | mwong@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-03 18:53 | 539 | Check Run 0603.xlsx |
| &lt;afc3d5442db5094df6ff.9783174338@bigbluecorr.com&gt; | \\Inbox | Invoice 40704 - Big Blue Corrugated | ar@bigbluecorr.com | akowalski@soldiercreekfoods.com | 2026-06-03 19:49 | 651 | 40704.pdf |
| &lt;DM6PR14MB78148152748C92A89BF7F69FE6F2@DM6PR14MB7814.namprd14.prod.outlook.com&gt; | \\Inbox | Duplicate payment review | treasury@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-04 15:02 | 46 |   |
| &lt;CH3PR14MB3625C6456B542A64B239F4A73869@CH3PR14MB3625.namprd14.prod.outlook.com&gt; | \\Inbox | Duplicate payment review | mwong@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-04 15:31 | 1934 | Check Run 0604.xlsx |
| &lt;SJ0PR12MB39354DC4350097DA079773621AAD@SJ0PR12MB3935.namprd12.prod.outlook.com&gt; | \\Inbox | Freight claim 3716 - short shipment | freight-claims@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-04 15:39 | 78 |   |
| &lt;4b85e7a04f83d210cf77.6001311017@prairiestarpkg.com&gt; | \\Inbox | Past due: SI43881 | billing@prairiestarpkg.com | akowalski@soldiercreekfoods.com | 2026-06-04 16:42 | 28 |   |
| &lt;d2c82c5880e3dc7ef0b4.5969318576@mdcspice.com&gt; | \\Inbox | Past due: 89503 | billing@mdcspice.com | akowalski@soldiercreekfoods.com | 2026-06-04 18:54 | 88 |   |
| &lt;61f0f81656a2db10f64a.5245057354@hpvegoil.com&gt; | \\Inbox | Invoice 63427 - High Plains Vegetable Oil | invoices@hpvegoil.com | akowalski@soldiercreekfoods.com | 2026-06-04 22:07 | 1306 | 63427.pdf |
| &lt;6b545c222f59dc0aa9c1.4118828487@prairiestarpkg.com&gt; | \\Inbox | Invoice INV-25121 - Prairie Star Packaging | accounting@prairiestarpkg.com | akowalski@soldiercreekfoods.com | 2026-06-05 15:00 | 1711 | INV-25121.pdf |
| &lt;83b52fc2cdd2ea37b04a.8146262383@arkriverpallet.com&gt; | \\Inbox | Invoice SI32732 - Arkansas River Pallet | billing@arkriverpallet.com | akowalski@soldiercreekfoods.com | 2026-06-05 15:13 | 433 | SI32732.pdf |
| &lt;CH3PR14MB7845FB48EF081D3664B892173A4F@CH3PR14MB7845.namprd14.prod.outlook.com&gt; | \\Inbox | Receiver needed for PO 4506415 | topeka.receiving@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-05 15:15 | 16 |   |
| &lt;247f84312a17e8071bf1.9349355353@prairiestarpkg.com&gt; | \\Inbox | Invoice INV-51147 - Prairie Star Packaging | invoices@prairiestarpkg.com | akowalski@soldiercreekfoods.com | 2026-06-05 20:02 | 1835 | INV-51147.pdf |
| &lt;bf447929f95e991e8efd.8186071600@lyonscale.com&gt; | \\Inbox | Invoice 36764 - Lyon County Scale | billing@lyonscale.com | akowalski@soldiercreekfoods.com | 2026-06-08 12:45 | 893 | 36764.pdf |
| &lt;4189928531dd1cf1d3aa.6657885087@bigbluecorr.com&gt; | \\Inbox | Invoice SI78718 - Big Blue Corrugated | invoices@bigbluecorr.com | akowalski@soldiercreekfoods.com | 2026-06-08 14:59 | 1588 | SI78718.pdf |
| &lt;PH0PR12MB656666176B4BE5694F45975CBA65@PH0PR12MB6566.namprd12.prod.outlook.com&gt; | \\Inbox | PO 4508207 price variance, Kanza Label &amp; Film | rgarcia@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-08 17:26 | 84 |   |
| &lt;1b4f581dfdcc2fd8d981.1447071074@mdcspice.com&gt; | \\Inbox | Invoice SI64575 - Marais des Cygnes Spice | billing@mdcspice.com | akowalski@soldiercreekfoods.com | 2026-06-08 21:27 | 1493 | SI64575.pdf |
| &lt;441b5471049ebc2755b7.8275896246@salinepropane.com&gt; | \\Inbox | Invoice 29896 - Saline County Propane | invoices@salinepropane.com | akowalski@soldiercreekfoods.com | 2026-06-08 22:25 | 679 | 29896.pdf |
| &lt;2a7aa1c998001dfe790e.4049067851@kanzalabel.com&gt; | \\Inbox | Invoice SI88257 - Kanza Label &amp; Film | ar@kanzalabel.com | akowalski@soldiercreekfoods.com | 2026-06-09 15:44 | 1519 | SI88257.pdf |
| &lt;CH3PR08MB4209BAC733D5CF3FCD906AD6BCBC@CH3PR08MB4209.namprd08.prod.outlook.com&gt; | \\Inbox | Freight claim 3863 - short shipment | freight-claims@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-09 20:25 | 37 |   |
| &lt;346b147560bc5bb3f479.8569266066@rvegg.com&gt; | \\Inbox | Invoice INV-74073 - Republican Valley Egg | invoices@rvegg.com | akowalski@soldiercreekfoods.com | 2026-06-09 22:22 | 256 | INV-74073.pdf |
| &lt;e3dca40ec56b51060c8a.1415837606@cottonwoodsan.com&gt; | \\Inbox | Invoice 80486 - Cottonwood Sanitation Supply | ar@cottonwoodsan.com | akowalski@soldiercreekfoods.com | 2026-06-09 22:23 | 2276 | 80486.pdf |
| &lt;bbdaba09ac79ea6c17e9.2040826965@kanzalabel.com&gt; | \\Inbox | Invoice SI86042 - Kanza Label &amp; Film | invoices@kanzalabel.com | akowalski@soldiercreekfoods.com | 2026-06-10 13:04 | 1915 | SI86042.pdf |
| &lt;BN8PR12MB55602451E8C29F3BCBA63EA19F03@BN8PR12MB5560.namprd12.prod.outlook.com&gt; | \\Inbox | PO 4503078 price variance, Cedar Vale Lab Services | purchasing@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-10 14:12 | 48 |   |
| &lt;cff066e5b2773eda3fa6.9255085797@lyonscale.com&gt; | \\Inbox | Invoice 82739 - Lyon County Scale | ar@lyonscale.com | akowalski@soldiercreekfoods.com | 2026-06-10 15:16 | 209 | 82739.pdf |
| &lt;PH0PR08MB14584E0912BB43C885AF000434FB@PH0PR08MB1458.namprd08.prod.outlook.com&gt; | \\Inbox | Freight claim 3332 - short shipment | freight-claims@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-10 15:22 | 75 |   |
| &lt;ed3208992a900f61bcbd.6579792978@delstuniform.com&gt; | \\Inbox | Invoice SI75761 - Delaware Street Uniform | invoices@delstuniform.com | akowalski@soldiercreekfoods.com | 2026-06-10 15:50 | 1070 | SI75761.pdf |
| &lt;8b8192e1dad60cc26cfd.7391078230@chisholmconveyor.com&gt; | \\Inbox | Invoice 83247 - Chisholm Conveyor &amp; Belt | invoices@chisholmconveyor.com | akowalski@soldiercreekfoods.com | 2026-06-10 17:25 | 1913 | 83247.pdf |
| &lt;d137b6ec8e31cb75be92.2737931977@delstuniform.com&gt; | \\Inbox | Past due: INV-44207 | accounting@delstuniform.com | akowalski@soldiercreekfoods.com | 2026-06-10 18:08 | 16 |   |
| &lt;9ea9b1a0d4df3c5aa7d6.6378698998@chisholmconveyor.com&gt; | \\Inbox | Invoice INV-90760 - Chisholm Conveyor &amp; Belt | invoices@chisholmconveyor.com | akowalski@soldiercreekfoods.com | 2026-06-10 18:40 | 758 | INV-90760.pdf |
| &lt;DM6PR14MB8974AB387695643553D26123006A@DM6PR14MB8974.namprd14.prod.outlook.com&gt; | \\Inbox | PO 4502628 price variance, Tallgrass Dairy Ingredients | rgarcia@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-11 14:16 | 76 |   |
| &lt;d73a942f14872f09b89b.2001599520@rvegg.com&gt; | \\Inbox | Past due: SI49563 | billing@rvegg.com | akowalski@soldiercreekfoods.com | 2026-06-11 15:27 | 59 |   |
| &lt;2b9a474760e333ed11c3.8131456175@hpvegoil.com&gt; | \\Inbox | Invoice INV-49526 - High Plains Vegetable Oil | invoices@hpvegoil.com | akowalski@soldiercreekfoods.com | 2026-06-11 16:10 | 707 | INV-49526.pdf |
| &lt;BN8PR08MB7210C5633739D7B36CE82395BC08@BN8PR08MB7210.namprd08.prod.outlook.com&gt; | \\Inbox | Receiver needed for PO 4502146 | emporia.receiving@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-11 18:44 | 51 |   |
| &lt;DM6PR12MB66013EEA16C57D0BBFF3AC0F6D90@DM6PR12MB6601.namprd12.prod.outlook.com&gt; | \\Inbox | Use tax on PO 4506503 | mwong@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-11 20:37 | 30 |   |
| &lt;be928d5b27cab2149e55.4446294706@tallgrassdairy.com&gt; | \\Inbox | Invoice INV-78565 - Tallgrass Dairy Ingredients | billing@tallgrassdairy.com | akowalski@soldiercreekfoods.com | 2026-06-12 14:51 | 1726 | INV-78565.pdf |
| &lt;SJ0PR14MB1561AEF959CBF2B83B7EF502823B@SJ0PR14MB1561.namprd14.prod.outlook.com&gt; | \\Inbox | Use tax on PO 4507178 | treasury@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-12 14:53 | 391 | Check Run 0612.xlsx |
| &lt;DM6PR12MB16287AEBF5811FD053AB6D0B8276@DM6PR12MB1628.namprd12.prod.outlook.com&gt; | \\Inbox | Accrual cutoff reminder | mwong@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-12 15:15 | 377 | Check Run 0612.xlsx |
| &lt;3020a32978a8c0cabf40.2206274426@tallgrassdairy.com&gt; | \\Inbox | Invoice 63399 - Tallgrass Dairy Ingredients | billing@tallgrassdairy.com | akowalski@soldiercreekfoods.com | 2026-06-12 15:39 | 2405 | 63399.pdf |
| &lt;2bcc66d065084882c0f5.7523590634@cedarvalelab.com&gt; | \\Inbox | Invoice 76435 - Cedar Vale Lab Services | billing@cedarvalelab.com | akowalski@soldiercreekfoods.com | 2026-06-12 15:43 | 2260 | 76435.pdf |
| &lt;PH0PR14MB7597CBA6CCD8EAF3AEF3769265E4@PH0PR14MB7597.namprd14.prod.outlook.com&gt; | \\Inbox | Receiver needed for PO 4504747 | topeka.receiving@soldiercreekfoods.com | akowalski@soldiercreekfoods.com | 2026-06-12 15:52 | 53 |   |
| &lt;1e5e239ecb1c242f0c4d.4148735055@salinepropane.com&gt; | \\Inbox | Invoice INV-33170 - Saline County Propane | billing@salinepropane.com | akowalski@soldiercreekfoods.com | 2026-06-12 16:46 | 1300 | INV-33170.pdf |
| &lt;368cd553aa0b89a40d3c.5757697435@verdigriscold.com&gt; | \\Inbox | Invoice INV-51480 - Verdigris Valley Cold Storage | billing@verdigriscold.com | akowalski@soldiercreekfoods.com | 2026-06-12 18:54 | 951 | INV-51480.pdf |

… (528 more rows in the original file)

**Sheet: awood**

| InternetMessageId | Folder | Subject | From | To | Received / sent (UTC) | Size (KB) | Attachments |
|---|---|---|---|---|---|---|---|
| &lt;SJ0PR14MB92886376855683A5B5F3F3F04432@SJ0PR14MB9288.namprd14.prod.outlook.com&gt; | \\Inbox | Pay stub access, E31846 | salina.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-01 13:56 | 42 |   |
| &lt;DM6PR08MB99402642C79750E44A2801EB18A9@DM6PR08MB9940.namprd08.prod.outlook.com&gt; | \\Inbox | PTO balance question, E21052 | salina.scale@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-01 14:19 | 56 |   |
| &lt;CH3PR12MB95922B2C8018AE1C0F3B3DBB2666@CH3PR12MB9592.namprd12.prod.outlook.com&gt; | \\Inbox | Address change form, E28323 | dwoods@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-01 18:18 | 2391 | AddrChg\_E28323.pdf |
| &lt;BN8PR12MB57587BDF77313B7DA1C89650259F@BN8PR12MB5758.namprd12.prod.outlook.com&gt; | \\Inbox | Termination final pay, E20201 | topeka.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-01 18:45 | 1550 | Final Pay E20201.pdf |
| &lt;CH3PR12MB7472979FCD45A0E0B2E3E4944078@CH3PR12MB7472.namprd12.prod.outlook.com&gt; | \\Inbox | PTO balance question, E20848 | salina.scale@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-01 22:06 | 75 |   |
| &lt;BN8PR08MB2665FBBA092D09F4C49D527C5AE1@BN8PR08MB2665.namprd08.prod.outlook.com&gt; | \\Inbox | Termination final pay, E30481 | topeka.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-02 13:10 | 1517 | Final Pay E30481.pdf |
| &lt;SJ0PR12MB85776026ABA975F3BE674DF84A0C@SJ0PR12MB8577.namprd12.prod.outlook.com&gt; | \\Inbox | Pay stub access, E31528 | topeka.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-02 17:59 | 77 |   |
| &lt;CH3PR12MB5692BDE579A18C45A97D7BAB7A6F@CH3PR12MB5692.namprd12.prod.outlook.com&gt; | \\Inbox | Pay stub access, E29780 | salina.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-02 18:51 | 43 |   |
| &lt;PH0PR14MB42547BE78A015967E61DC016A817@PH0PR14MB4254.namprd14.prod.outlook.com&gt; | \\Inbox | Address change form, E21041 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-02 21:15 | 1093 | AddrChg\_E21041.pdf |
| &lt;CH3PR14MB513166EB054F0BD21BC7B050404C@CH3PR14MB5131.namprd14.prod.outlook.com&gt; | \\Inbox | Pay stub access, E24917 | salina.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-03 13:29 | 18 |   |
| &lt;BN8PR14MB88287BA752204F06D99E30A83F5B@BN8PR14MB8828.namprd14.prod.outlook.com&gt; | \\Inbox | Address change form, E26244 | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-03 14:58 | 2317 | AddrChg\_E26244.pdf |
| &lt;PH0PR08MB944023DB6000B5A18448E3116B97@PH0PR08MB9440.namprd08.prod.outlook.com&gt; | \\Inbox | Pay stub access, E28030 | topeka.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-03 15:16 | 69 |   |
| &lt;BN8PR14MB2112FC7C0375120083738BEF52E5@BN8PR14MB2112.namprd14.prod.outlook.com&gt; | \\Inbox | Address change form, E24240 | topeka.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-03 15:46 | 1404 | AddrChg\_E24240.pdf |
| &lt;DM6PR14MB713295120B5F24BAAB8B34970ED8@DM6PR14MB7132.namprd14.prod.outlook.com&gt; | \\Inbox | Shift differential Topeka Sanitation | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-03 20:03 | 59 |   |
| &lt;BN8PR14MB26274C4708C0AB6C617B1671A484@BN8PR14MB2627.namprd14.prod.outlook.com&gt; | \\Inbox | Termination final pay, E33628 | topeka.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-03 21:34 | 1372 | Final Pay E33628.pdf |
| &lt;PH0PR12MB1597012B9D03B484C9830A049714@PH0PR12MB1597.namprd12.prod.outlook.com&gt; | \\Inbox | Shift differential Salina Hourly | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-04 13:00 | 34 |   |
| &lt;BN8PR12MB75067A604EF9A945A5FCC3341A82@BN8PR12MB7506.namprd12.prod.outlook.com&gt; | \\Inbox | Address change form, E24474 | emporia.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-04 16:39 | 625 | AddrChg\_E24474.pdf |
| &lt;CH3PR14MB3899630E6461BDE38CEDB1B4F0D6@CH3PR14MB3899.namprd14.prod.outlook.com&gt; | \\Inbox | Shift differential Salina Hourly | topeka.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-04 21:06 | 81 |   |
| &lt;DM6PR08MB2958006C3B58C286CA7D5F1F1915@DM6PR08MB2958.namprd08.prod.outlook.com&gt; | \\Inbox | Pay stub access, E22149 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-05 16:44 | 61 |   |
| &lt;SJ0PR14MB9265D0DC80337ED38067B1424794@SJ0PR14MB9265.namprd14.prod.outlook.com&gt; | \\Inbox | Termination final pay, E30166 | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-05 18:35 | 2120 | Final Pay E30166.pdf |
| &lt;CH3PR14MB8129A3B416580883E6BF04EB830D@CH3PR14MB8129.namprd14.prod.outlook.com&gt; | \\Inbox | Pay stub access, E27806 | emporia.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-05 22:26 | 65 |   |
| &lt;DM6PR08MB231052277E692A02F6D0270E74DC@DM6PR08MB2310.namprd08.prod.outlook.com&gt; | \\Inbox | Termination final pay, E30126 | topeka.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-09 13:22 | 2300 | Final Pay E30126.pdf |
| &lt;BN8PR08MB6506440984C6B1935F03E70FCB0B@BN8PR08MB6506.namprd08.prod.outlook.com&gt; | \\Inbox | Termination final pay, E22823 | topeka.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-09 14:06 | 2487 | Final Pay E22823.pdf |
| &lt;PH0PR12MB4246EA29B1AC2ECB1CEB344CAF93@PH0PR12MB4246.namprd12.prod.outlook.com&gt; | \\Inbox | Pay stub access, E25634 | salina.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-09 17:44 | 34 |   |
| &lt;SJ0PR14MB35282F488882424FE27D2F1C8235@SJ0PR14MB3528.namprd14.prod.outlook.com&gt; | \\Inbox | Address change form, E23388 | salina.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-09 18:51 | 608 | AddrChg\_E23388.pdf |
| &lt;BN8PR12MB7068FCF2B594A2BFF29DEC4166F4@BN8PR12MB7068.namprd12.prod.outlook.com&gt; | \\Inbox | Shift differential Topeka Sanitation | payroll-help@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-10 13:10 | 73 |   |
| &lt;SJ0PR14MB269406DFA0AACE52B8393F9A65A5@SJ0PR14MB2694.namprd14.prod.outlook.com&gt; | \\Inbox | Shift differential Salina QA | payroll-help@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-10 13:11 | 48 |   |
| &lt;BN8PR14MB65520F52034EFDE099DAE006B393@BN8PR14MB6552.namprd14.prod.outlook.com&gt; | \\Inbox | Pay stub access, E23697 | topeka.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-10 13:14 | 38 |   |
| &lt;PH0PR08MB12653F4EA46A71808CC806970434@PH0PR08MB1265.namprd08.prod.outlook.com&gt; | \\Inbox | Address change form, E31903 | emporia.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-11 17:58 | 1115 | AddrChg\_E31903.pdf |
| &lt;CH3PR08MB1052EB7750BFEE1FD128B36EDA38@CH3PR08MB1052.namprd08.prod.outlook.com&gt; | \\Inbox | PTO balance question, E21479 | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-11 19:06 | 17 |   |
| &lt;CH3PR12MB12604907CCD7D8616A6FA4BCCE6B@CH3PR12MB1260.namprd12.prod.outlook.com&gt; | \\Inbox | Pay stub access, E32846 | emporia.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-11 21:00 | 60 |   |
| &lt;BN8PR08MB339702076A259E630A949AC46B55@BN8PR08MB3397.namprd08.prod.outlook.com&gt; | \\Inbox | Termination final pay, E30196 | topeka.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-12 13:12 | 2429 | Final Pay E30196.pdf |
| &lt;CH3PR08MB54871155F7CC566D5486F793545D@CH3PR08MB5487.namprd08.prod.outlook.com&gt; | \\Inbox | Missed punch E28761, 6/12 | topeka.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-12 20:02 | 77 |   |
| &lt;SJ0PR14MB3523834D53124859A2D0B4B9AC57@SJ0PR14MB3523.namprd14.prod.outlook.com&gt; | \\Inbox | PTO balance question, E25347 | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-12 22:25 | 57 |   |
| &lt;CH3PR08MB95695718480079D337D20C554D5E@CH3PR08MB9569.namprd08.prod.outlook.com&gt; | \\Inbox | Address change form, E25190 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 13:14 | 1751 | AddrChg\_E25190.pdf |
| &lt;CH3PR08MB8905435C55CAB07F704866A6965C@CH3PR08MB8905.namprd08.prod.outlook.com&gt; | \\Inbox | Pay stub access, E29551 | salina.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 18:25 | 29 |   |
| &lt;DM6PR12MB3175A00B5AFE24850F5548D41863@DM6PR12MB3175.namprd12.prod.outlook.com&gt; | \\Inbox | Missed punch E23069, 6/15 | emporia.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 19:13 | 35 |   |
| &lt;PH0PR08MB73992061FB5589AED0C9A16DA1AF@PH0PR08MB7399.namprd08.prod.outlook.com&gt; | \\Inbox | PTO balance question, E22380 | salina.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 19:21 | 74 |   |
| &lt;PH0PR14MB66554CE918859C876BF7EAAFA427@PH0PR14MB6655.namprd14.prod.outlook.com&gt; | \\Inbox | Missed punch E31088, 6/15 | topeka.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 19:45 | 52 |   |
| &lt;CH3PR08MB586026AB55AC5D69C2FC43315DEB@CH3PR08MB5860.namprd08.prod.outlook.com&gt; | \\Inbox | Address change form, E20542 | salina.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 20:06 | 1540 | AddrChg\_E20542.pdf |
| &lt;BN8PR08MB494186EAE1D975D8CA1E54A7322A@BN8PR08MB4941.namprd08.prod.outlook.com&gt; | \\Inbox | Termination final pay, E26671 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-15 22:34 | 1834 | Final Pay E26671.pdf |
| &lt;PH0PR08MB8680AB4C93EDE2B00E9ED00201EB@PH0PR08MB8680.namprd08.prod.outlook.com&gt; | \\Inbox | Shift differential Emporia 2nd Shift | salina.scale@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-16 13:35 | 17 |   |
| &lt;CH3PR08MB355332348D06F6903EE6A7C11249@CH3PR08MB3553.namprd08.prod.outlook.com&gt; | \\Inbox | Pay stub access, E33777 | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-16 14:57 | 79 |   |
| &lt;CH3PR12MB8894C17E94ADD483EC13D16C5C34@CH3PR12MB8894.namprd12.prod.outlook.com&gt; | \\Inbox | PTO balance question, E23795 | emporia.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-16 22:20 | 34 |   |
| &lt;DM6PR12MB600995FA725980AB0CE88CCE77FF@DM6PR12MB6009.namprd12.prod.outlook.com&gt; | \\Inbox | Shift differential Salina Hourly | emporia.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-17 16:19 | 15 |   |
| &lt;DM6PR14MB2663596C2D6217EEF29CC11D2AA0@DM6PR14MB2663.namprd14.prod.outlook.com&gt; | \\Inbox | Missed punch E30618, 6/17 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-17 21:03 | 85 |   |
| &lt;CH3PR12MB9365C2BE25EF7544DF24F9D5C955@CH3PR12MB9365.namprd12.prod.outlook.com&gt; | \\Inbox | Missed punch E27400, 6/18 | payroll-help@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-18 13:18 | 78 |   |
| &lt;DM6PR14MB2224682E01C7BDFD8C4C2873739E@DM6PR14MB2224.namprd14.prod.outlook.com&gt; | \\Inbox | Missed punch E31719, 6/19 | salina.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-19 14:32 | 65 |   |
| &lt;SJ0PR08MB270134CD543AC5392279A9AC1D69@SJ0PR08MB2701.namprd08.prod.outlook.com&gt; | \\Inbox | Missed punch E28022, 6/19 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-19 21:58 | 88 |   |
| &lt;PH0PR12MB7960A77EF790519B0A7882843EB4@PH0PR12MB7960.namprd12.prod.outlook.com&gt; | \\Inbox | Address change form, E23937 | emporia.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-22 18:02 | 105 | AddrChg\_E23937.pdf |
| &lt;SJ0PR12MB506600ED9ADBB1BA3307A0D1D807@SJ0PR12MB5066.namprd12.prod.outlook.com&gt; | \\Inbox | PTO balance question, E25417 | salina.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-22 22:36 | 53 |   |
| &lt;DM6PR14MB55246C59E9E18DF7354C85C0BE4C@DM6PR14MB5524.namprd14.prod.outlook.com&gt; | \\Inbox | Address change form, E29995 | dwoods@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-23 22:32 | 1883 | AddrChg\_E29995.pdf |
| &lt;DM6PR14MB9099B2F3554240CE3480E7AA24FC@DM6PR14MB9099.namprd14.prod.outlook.com&gt; | \\Inbox | Missed punch E30625, 6/24 | emporia.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-24 18:00 | 15 |   |
| &lt;PH0PR12MB6736FCE9C55EA3F02FD1A12A5591@PH0PR12MB6736.namprd12.prod.outlook.com&gt; | \\Inbox | Termination final pay, E30452 | salina.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-24 19:37 | 230 | Final Pay E30452.pdf |
| &lt;SJ0PR12MB44843CDC9EBCFD3120D7469EC8FF@SJ0PR12MB4484.namprd12.prod.outlook.com&gt; | \\Inbox | Pay stub access, E32647 | topeka.shipping@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-25 16:57 | 35 |   |
| &lt;SJ0PR08MB165845C9A9A4D98F88EDB5864B41@SJ0PR08MB1658.namprd08.prod.outlook.com&gt; | \\Inbox | PTO balance question, E28358 | emporia.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-26 13:35 | 37 |   |
| &lt;PH0PR14MB5912B2BD26C1AD23C9113C364BA3@PH0PR14MB5912.namprd14.prod.outlook.com&gt; | \\Inbox | Pay stub access, E22099 | emporia.maintenance@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-26 14:36 | 81 |   |
| &lt;PH0PR14MB3014FD767573CAC51EE939A22839@PH0PR14MB3014.namprd14.prod.outlook.com&gt; | \\Inbox | Address change form, E29772 | emporia.qa@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-26 20:58 | 2399 | AddrChg\_E29772.pdf |
| &lt;PH0PR08MB9546050735A297726EA929E94DAC@PH0PR08MB9546.namprd08.prod.outlook.com&gt; | \\Inbox | Address change form, E29766 | salina.receiving@soldiercreekfoods.com | awood@soldiercreekfoods.com | 2026-06-29 14:16 | 1986 | AddrChg\_E29766.pdf |

… (406 more rows in the original file)

## purview\_audit\_0810-0820.csv

[Open the file](inputs/purview_audit_0810-0820.csv) · CSV table, 626 KB

| RecordId | CreationDate | RecordType | Operation | UserId | AuditData |
|---|---|---|---|---|---|
| 3cb20b10-25e2-4014-bb32-1dac16b69a5e | 2026-08-10T12:49:59.0000000Z | 2 | Send | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T12:49:59","Id":"3cb20b10-25e2-4014-bb32-1dac16b69a5e","Operation":"Send","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":2,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSessionId":"dbc4 … |
| 9d452dd1-a84e-4c7d-8412-4430aaf00598 | 2026-08-10T12:54:36.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T12:54:36","Id":"9d452dd1-a84e-4c7d-8412-4430aaf00598","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| cd9aa024-393c-414d-9f33-0028c58d364b | 2026-08-10T13:01:44.0000000Z | 6 | FileAccessed | topeka.receiving@soldiercreekfoods.com | {"CreationTime":"2026-08-10T13:01:44","Id":"cd9aa024-393c-414d-9f33-0028c58d364b","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"topeka.receiving@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext": … |
| 87e7c842-51df-4749-8457-c1c27f579a22 | 2026-08-10T13:03:08.0000000Z | 6 | FileDownloaded | salina.shipping@soldiercreekfoods.com | {"CreationTime":"2026-08-10T13:03:08","Id":"87e7c842-51df-4749-8457-c1c27f579a22","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"salina.shipping@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext" … |
| 25d8fb1f-9652-403d-a176-6ef028c62238 | 2026-08-10T13:06:53.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T13:06:53","Id":"25d8fb1f-9652-403d-a176-6ef028c62238","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 1b17c807-569b-4b76-9857-f2d9293d2475 | 2026-08-10T13:24:20.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T13:24:20","Id":"1b17c807-569b-4b76-9857-f2d9293d2475","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 4e1a39b8-e0e5-4b31-8eae-4c29c8779b48 | 2026-08-10T13:27:27.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T13:27:27","Id":"4e1a39b8-e0e5-4b31-8eae-4c29c8779b48","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| cc5f7d39-ba75-4491-a0f0-c0f5129cd7af | 2026-08-10T13:54:55.0000000Z | 6 | FileDownloaded | dwoods@soldiercreekfoods.com | {"CreationTime":"2026-08-10T13:54:55","Id":"cc5f7d39-ba75-4491-a0f0-c0f5129cd7af","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"dwoods@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSes … |
| 086d18ae-bd1c-42d7-ac30-b6a224e25472 | 2026-08-10T14:12:21.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T14:12:21","Id":"086d18ae-bd1c-42d7-ac30-b6a224e25472","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| 572261e0-fb46-49e6-b672-9a518ec88903 | 2026-08-10T14:17:16.0000000Z | 6 | FileDownloaded | mwong@soldiercreekfoods.com | {"CreationTime":"2026-08-10T14:17:16","Id":"572261e0-fb46-49e6-b672-9a518ec88903","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"mwong@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSess … |
| 962c27a1-b158-4d4b-a10c-214c66e7fee1 | 2026-08-10T15:00:58.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:00:58","Id":"962c27a1-b158-4d4b-a10c-214c66e7fee1","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| c7b3197f-b80e-4f02-b1da-336fb614991d | 2026-08-10T15:01:58.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:01:58","Id":"c7b3197f-b80e-4f02-b1da-336fb614991d","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 884177b7-f134-4253-b9dd-20eede492dca | 2026-08-10T15:09:21.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:09:21","Id":"884177b7-f134-4253-b9dd-20eede492dca","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| a55cf4c9-6593-45cb-8825-a355352de2eb | 2026-08-10T15:12:01.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:12:01","Id":"a55cf4c9-6593-45cb-8825-a355352de2eb","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| 36561cc6-b632-4994-a1b7-c5263c772298 | 2026-08-10T15:22:21.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:22:21","Id":"36561cc6-b632-4994-a1b7-c5263c772298","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| 957edb0f-c40d-46df-971d-825d8bb8451f | 2026-08-10T15:28:11.0000000Z | 6 | FileDownloaded | emporia.maintenance@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:28:11","Id":"957edb0f-c40d-46df-971d-825d8bb8451f","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"emporia.maintenance@soldiercreekfoods.com","Workload":"SharePoint","AppAccessCont … |
| 07d5a959-9406-4d6b-b2d0-8ff55ea42525 | 2026-08-10T15:34:08.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:34:08","Id":"07d5a959-9406-4d6b-b2d0-8ff55ea42525","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 375a7edd-432b-4659-8bb0-a0d9bb4c45fd | 2026-08-10T15:36:09.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T15:36:09","Id":"375a7edd-432b-4659-8bb0-a0d9bb4c45fd","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| ceb9dfc7-fcc7-4504-bb98-bfbf3a90a046 | 2026-08-10T16:06:54.0000000Z | 6 | FileAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T16:06:54","Id":"ceb9dfc7-fcc7-4504-bb98-bfbf3a90a046","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSe … |
| 5e7d382f-0b38-420f-8dfe-dd07bdd3f7a9 | 2026-08-10T16:08:05.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T16:08:05","Id":"5e7d382f-0b38-420f-8dfe-dd07bdd3f7a9","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| 348cbdc8-1343-4f20-ac38-4fd063a7ece3 | 2026-08-10T16:49:21.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T16:49:21","Id":"348cbdc8-1343-4f20-ac38-4fd063a7ece3","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 856ca019-2124-4d4e-8f55-62d969adab2e | 2026-08-10T16:50:55.0000000Z | 6 | FileModified | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T16:50:55","Id":"856ca019-2124-4d4e-8f55-62d969adab2e","Operation":"FileModified","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSessio … |
| 32a1cb4d-0ed1-4b57-81fd-c0ac489ac39d | 2026-08-10T16:52:40.0000000Z | 6 | FileAccessed | rgarcia@soldiercreekfoods.com | {"CreationTime":"2026-08-10T16:52:40","Id":"32a1cb4d-0ed1-4b57-81fd-c0ac489ac39d","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"rgarcia@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSess … |
| d5ebe0e1-dc36-4eee-9e85-017a4a40691b | 2026-08-10T17:00:32.0000000Z | 6 | FileDownloaded | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T17:00:32","Id":"d5ebe0e1-dc36-4eee-9e85-017a4a40691b","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSess … |
| 69eba16b-2145-46ac-ad0b-963faef857d3 | 2026-08-10T17:07:48.0000000Z | 6 | FileDownloaded | mwong@soldiercreekfoods.com | {"CreationTime":"2026-08-10T17:07:48","Id":"69eba16b-2145-46ac-ad0b-963faef857d3","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"mwong@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSess … |
| 1e5a2776-c7dc-470e-8cc9-7be8a235f243 | 2026-08-10T17:13:30.0000000Z | 6 | FileAccessed | salina.shipping@soldiercreekfoods.com | {"CreationTime":"2026-08-10T17:13:30","Id":"1e5a2776-c7dc-470e-8cc9-7be8a235f243","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"salina.shipping@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{ … |
| 13f031e2-c5fd-4b52-9b08-6359a00f395b | 2026-08-10T17:35:41.0000000Z | 6 | FileModified | mwong@soldiercreekfoods.com | {"CreationTime":"2026-08-10T17:35:41","Id":"13f031e2-c5fd-4b52-9b08-6359a00f395b","Operation":"FileModified","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"mwong@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSessio … |
| 2f6b77f9-0feb-4a06-9662-94561a67d7aa | 2026-08-10T17:39:49.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T17:39:49","Id":"2f6b77f9-0feb-4a06-9662-94561a67d7aa","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| c0b99171-a2f6-43fb-a96d-f81e9cde3cae | 2026-08-10T17:57:23.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T17:57:23","Id":"c0b99171-a2f6-43fb-a96d-f81e9cde3cae","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 1df17dc1-4b4a-4a9c-aede-8e0281abc214 | 2026-08-10T18:00:57.0000000Z | 6 | FileDownloaded | emporia.maintenance@soldiercreekfoods.com | {"CreationTime":"2026-08-10T18:00:57","Id":"1df17dc1-4b4a-4a9c-aede-8e0281abc214","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"emporia.maintenance@soldiercreekfoods.com","Workload":"SharePoint","AppAccessCont … |
| 28ab8c4e-a320-4709-abaa-003069e404a9 | 2026-08-10T18:23:38.0000000Z | 6 | FileModified | topeka.receiving@soldiercreekfoods.com | {"CreationTime":"2026-08-10T18:23:38","Id":"28ab8c4e-a320-4709-abaa-003069e404a9","Operation":"FileModified","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"topeka.receiving@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext": … |
| df6014d9-ce3d-4005-8567-1aba7d80f55d | 2026-08-10T18:34:26.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T18:34:26","Id":"df6014d9-ce3d-4005-8567-1aba7d80f55d","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 0429762c-b062-4d14-946f-db01b6434ca0 | 2026-08-10T18:38:56.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T18:38:56","Id":"0429762c-b062-4d14-946f-db01b6434ca0","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| 838a8a06-446c-4f16-be56-31dbd7a4f8fd | 2026-08-10T18:44:46.0000000Z | 50 | MailItemsAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T18:44:46","Id":"838a8a06-446c-4f16-be56-31dbd7a4f8fd","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSe … |
| aee6e708-42a0-4e15-8c43-891c2221d189 | 2026-08-10T18:54:38.0000000Z | 6 | FileDownloaded | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T18:54:38","Id":"aee6e708-42a0-4e15-8c43-891c2221d189","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AAD … |
| 01d156e7-b132-43bf-bb47-f6b8c499b902 | 2026-08-10T19:01:47.0000000Z | 6 | FileAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:01:47","Id":"01d156e7-b132-43bf-bb47-f6b8c499b902","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSessio … |
| 45516f06-6c86-427d-bec7-7626814d49ac | 2026-08-10T19:10:38.0000000Z | 6 | FileDownloaded | salina.shipping@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:10:38","Id":"45516f06-6c86-427d-bec7-7626814d49ac","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"salina.shipping@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext" … |
| 5cb03ab4-867e-4023-a464-7b9608a94368 | 2026-08-10T19:12:58.0000000Z | 6 | FileDownloaded | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:12:58","Id":"5cb03ab4-867e-4023-a464-7b9608a94368","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AAD … |
| 6b27d38c-f66c-404d-9cfa-9b88260d766f | 2026-08-10T19:19:09.0000000Z | 2 | Send | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:19:09","Id":"6b27d38c-f66c-404d-9cfa-9b88260d766f","Operation":"Send","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":2,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"AADSessionId":" … |
| e4f9c973-4304-4cb8-83cd-bdd81f71c97d | 2026-08-10T19:28:33.0000000Z | 6 | FileModified | rgarcia@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:28:33","Id":"e4f9c973-4304-4cb8-83cd-bdd81f71c97d","Operation":"FileModified","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"rgarcia@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSess … |
| 7ae95406-ca72-4413-9deb-96c71255711e | 2026-08-10T19:43:11.0000000Z | 6 | FileAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:43:11","Id":"7ae95406-ca72-4413-9deb-96c71255711e","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSessio … |
| d3660a1f-f091-4e1e-9485-0d4b6dde636d | 2026-08-10T19:53:52.0000000Z | 6 | FileAccessed | awood@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:53:52","Id":"d3660a1f-f091-4e1e-9485-0d4b6dde636d","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"awood@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSessio … |
| bf1a1a01-401f-4752-94d6-9a87c1f8d0d1 | 2026-08-10T19:54:23.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T19:54:23","Id":"bf1a1a01-401f-4752-94d6-9a87c1f8d0d1","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |
| 9604661c-86da-40ce-ac92-89e8f2c2169f | 2026-08-10T20:02:54.0000000Z | 6 | FileAccessed | emporia.maintenance@soldiercreekfoods.com | {"CreationTime":"2026-08-10T20:02:54","Id":"9604661c-86da-40ce-ac92-89e8f2c2169f","Operation":"FileAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"emporia.maintenance@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContex … |
| 0b259e8a-c9e3-4019-b7d6-6778d66107e7 | 2026-08-10T20:03:34.0000000Z | 6 | FileDownloaded | rgarcia@soldiercreekfoods.com | {"CreationTime":"2026-08-10T20:03:34","Id":"0b259e8a-c9e3-4019-b7d6-6778d66107e7","Operation":"FileDownloaded","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":6,"ResultStatus":"Succeeded","UserId":"rgarcia@soldiercreekfoods.com","Workload":"SharePoint","AppAccessContext":{"AADSe … |
| ddc2821d-0ccf-46be-b3aa-fd91ffbc2ef8 | 2026-08-10T20:13:23.0000000Z | 50 | MailItemsAccessed | akowalski@soldiercreekfoods.com | {"CreationTime":"2026-08-10T20:13:23","Id":"ddc2821d-0ccf-46be-b3aa-fd91ffbc2ef8","Operation":"MailItemsAccessed","OrganizationId":"7c0e41d2-5b1f-4f0a-9a6e-2f6b8c1d9e33","RecordType":50,"ResultStatus":"Succeeded","UserId":"akowalski@soldiercreekfoods.com","Workload":"Exchange","AppAccessContext":{"A … |

… (the rest is in the original file)

## sensitive\_data\_scan.csv

[Open the file](inputs/sensitive_data_scan.csv) · CSV table, 821 KB

| Location | Container | ItemRef | FileName | SubjectID | SubjectType | State | SSN | DOB | BankAcct | HealthPlanID |
|---|---|---|---|---|---|---|---|---|---|---|
| Exchange | akowalski@soldiercreekfoods.com | &lt;BN8PR08MB9557CB374BB104B82FAB0ADA0822@BN8PR08MB9557.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-21035.pdf | V-21035 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;BN8PR08MB98884803D1F8D10716FA022BB066@BN8PR08MB9888.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-20332.pdf | V-20332 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;BN8PR12MB1014E12B9A12974ABF38C90EA554@BN8PR12MB1014.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20258.pdf | V-20258 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;BN8PR12MB354913640D94C7EF848070B9D4B2@BN8PR12MB3549.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20702.pdf | V-20702 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;BN8PR14MB165174F7625BCCF391E736F8F03D@BN8PR14MB1651.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20961.pdf | V-20961 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;BN8PR14MB548389735B9844F8A585C91DDF5C@BN8PR14MB5483.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20554.pdf | V-20554 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;CH3PR08MB2465AF5FDF374EC62F6199EA58DC@CH3PR08MB2465.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-20628.pdf | V-20628 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;CH3PR12MB6216D2522C671786792D656FFB0C@CH3PR12MB6216.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20887.pdf | V-20887 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;CH3PR12MB8023988FFF25F2C22EF2E6333319@CH3PR12MB8023.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20776.pdf | V-20776 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;CH3PR14MB1738C5730AC0FE1177D7C204D3C0@CH3PR14MB1738.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20480.pdf | V-20480 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;CH3PR14MB72197D72E8E36980457B5C4F10E9@CH3PR14MB7219.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20406.pdf | V-20406 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;DM6PR12MB4972F887AF9A177E928A983F7F9E@DM6PR12MB4972.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20517.pdf | V-20517 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;DM6PR12MB502108DEC78EC521D3DE532680BE@DM6PR12MB5021.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20221.pdf | V-20221 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;DM6PR14MB2722C93FD83FAEA431488614D9A2@DM6PR14MB2722.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20295.pdf | V-20295 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR08MB208234FA003DD1F1872BE8646A99@PH0PR08MB2082.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-21072.pdf | V-21072 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR08MB487327462C3497F1099FD2940389@PH0PR08MB4873.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-20369.pdf | V-20369 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR08MB769868CAED995AB7D66F7B3E3BBD@PH0PR08MB7698.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-20443.pdf | V-20443 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR08MB9449F9B6C1A957DB496056CA6D00@PH0PR08MB9449.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-20591.pdf | V-20591 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR12MB2847383601339D6767533589890E@PH0PR12MB2847.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20850.pdf | V-20850 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR12MB7372F28FC5299AEEF37F6A0BFA1A@PH0PR12MB7372.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20813.pdf | V-20813 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR14MB2334D7F1914E7630CC4E474BE4D0@PH0PR14MB2334.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20739.pdf | V-20739 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR14MB3341C9FF813FEA27CE576C741BD0@PH0PR14MB3341.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-21109.pdf | V-21109 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR14MB5824487A940138116372632CFF6F@PH0PR14MB5824.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20665.pdf | V-20665 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;PH0PR14MB655658DA4B79464E9CB366E7E6D3@PH0PR14MB6556.namprd14.prod.outlook.com&gt; | W9\_ACH\_V-20110.pdf | V-20110 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;SJ0PR08MB40922219C76430921358FA1D9B2F@SJ0PR08MB4092.namprd08.prod.outlook.com&gt; | W9\_ACH\_V-20147.pdf | V-20147 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;SJ0PR12MB1390CA8B6E3162C196B283859761@SJ0PR12MB1390.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20924.pdf | V-20924 | Vendor (individual) | KS | Y | N | Y | N |
| Exchange | akowalski@soldiercreekfoods.com | &lt;SJ0PR12MB57047744AA7480DD675063A0B587@SJ0PR12MB5704.namprd12.prod.outlook.com&gt; | W9\_ACH\_V-20184.pdf | V-20184 | Vendor (individual) | MO | Y | N | Y | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB115931C0C66707F6CE490B0A9483@BN8PR08MB1159.namprd08.prod.outlook.com&gt; | Enroll\_E23581.pdf | E23581 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB115931C0C66707F6CE490B0A9483@BN8PR08MB1159.namprd08.prod.outlook.com&gt; | Enroll\_E23581.pdf | E23581-D1 | Dependent | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB1974161DEC6B95277357DC3374A8@BN8PR08MB1974.namprd08.prod.outlook.com&gt; | Enroll\_E34383.pdf | E34383 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB2665FBBA092D09F4C49D527C5AE1@BN8PR08MB2665.namprd08.prod.outlook.com&gt; | Final Pay E30481.pdf | E30481 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB3069C1ADD5CEFE953838DF0D0665@BN8PR08MB3069.namprd08.prod.outlook.com&gt; | Order\_26-LM-1470.pdf | E31819 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB339702076A259E630A949AC46B55@BN8PR08MB3397.namprd08.prod.outlook.com&gt; | Final Pay E30196.pdf | E30196 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB3595ED14290FD0AF5F6C84821EDB@BN8PR08MB3595.namprd08.prod.outlook.com&gt; | Enroll\_E28179.pdf | E28179 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB4677E00445CFD247BF138AAEB2FD@BN8PR08MB4677.namprd08.prod.outlook.com&gt; | DD\_Change\_E21169.pdf | E21169 | Employee | KS | N | N | Y | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB494186EAE1D975D8CA1E54A7322A@BN8PR08MB4941.namprd08.prod.outlook.com&gt; | Final Pay E26671.pdf | E26671 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB531156BBF8D798921F9E85CBB3A3@BN8PR08MB5311.namprd08.prod.outlook.com&gt; | Order\_26-LM-2553.pdf | E23732 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB6506440984C6B1935F03E70FCB0B@BN8PR08MB6506.namprd08.prod.outlook.com&gt; | Final Pay E22823.pdf | E22823 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB6902A1ABFF9A53357AC0AE95F3F4@BN8PR08MB6902.namprd08.prod.outlook.com&gt; | Order\_26-LM-1595.pdf | E28494 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB7524440B3DB410B74E3C7B13B38B@BN8PR08MB7524.namprd08.prod.outlook.com&gt; | DD\_Change\_E31249.pdf | E31249 | Employee | OK | N | N | Y | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB83845ED0E12E98895AA27FFEF9DB@BN8PR08MB8384.namprd08.prod.outlook.com&gt; | Final Pay E26928.pdf | E26928 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E32626 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E32710 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E32778 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E32856 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E33138 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E33212 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E33504 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E33628 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB8844960F65EE18C101C2AAD966C2@BN8PR08MB8844.namprd08.prod.outlook.com&gt; | New Hire Enrollments wk 0727.xlsx | E33924 | Employee | KS | Y | Y | N | Y |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB88637D9BEB274719BE36C6E068C3@BN8PR08MB8863.namprd08.prod.outlook.com&gt; | Order\_26-LM-2640.pdf | E20200 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR08MB93221B2118D45948BE2947808ABE@BN8PR08MB9322.namprd08.prod.outlook.com&gt; | DD\_Change\_E24500.pdf | E24500 | Employee | KS | N | N | Y | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E20676 | Employee | IA | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E21457 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E24893 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E25201 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E25255 | Employee | MO | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E26864 | Employee | KS | Y | N | N | N |
| Exchange | awood@soldiercreekfoods.com | &lt;BN8PR12MB1310CC4BFE594B50279B7026E693@BN8PR12MB1310.namprd12.prod.outlook.com&gt; | PP16 SSN Verification Topeka Sanitation.xlsx | E28243 | Employee | KS | Y | N | N | N |

… (4,191 more rows in the original file)
