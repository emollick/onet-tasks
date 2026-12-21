# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Business account standards.docx

[Open the file](inputs/Business%20account%20standards.docx) · Word document, 39 KB

*Nokomis Activity Supply. Owner: Layla Friedman. Revision 7, February 2026.*

#### 1. Account types and numbers

- **Parent:** the company that pays. Orders sent to its own office go on this account.

- **Ship-to:** one place we deliver to, under a parent.

- **Standalone:** one place that pays for itself.

- New account and contact numbers carry on from the highest number in the latest export. When one customer adds several, number them in the order of the customer's own list.

- We never delete a row or reuse a number.

#### 2. Account fields

| **Field**                                                        | **Rule**                                                                                                                                               |
|------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| **account_name**                                                 | Ship-tos: short company name, space, hyphen, space, place name (Tamarack Ridge - Bemidji). 40 characters at most, or it runs off the label.            |
| **segment**                                                      | SL senior living, AD adult day, SC school, PR parks and recreation, LB library, CH church, HC hospital or hospice.                                     |
| **ship_attn**                                                    | The person who does most of the ordering there. If the job is vacant, whoever is covering.                                                             |
| **ship_addr1, ship_addr2**                                       | Postal abbreviations, no period (Rd, Ave, Pkwy, N). Suite or building goes in ship_addr2 (Ste 3, Bldg B).                                              |
| **ship_phone**                                                   | Main number, 612-555-0100 style.                                                                                                                       |
| **delivery_note**                                                | Prints on the label. 60 characters at most. Only what the driver needs. For a place that is not open yet, give the first date it can take a delivery.  |
| **customer_ref**                                                 | The customer's own code for the place. Prints on every invoice.                                                                                        |
| **price_group, terms, credit_limit, po_required, invoice_email** | Parents and Standalones only. A Ship-to takes these from its parent, so leave them blank. Credit limit changes go through Finance.                     |
| **status, end_date**                                             | See section 3. end_date is the last day the account was good for.                                                                                      |
| **merged_into, former_no**                                       | merged_into: the account that replaced this one in a merge. former_no: on a new account, the number the same place had under its previous owner.       |
| **created_date to open_balance**                                 | created_date, last_order_date, open_orders, orders_count, sales_ltd and open_balance belong to the system. Leave them as exported. Blank on a new row. |
| **notes**                                                        | Put a new line in front of what is there: date, your initials, what changed. (2026-02-11 LF: moved to new building)                                    |

#### 3. Status, merges and changes of owner

| **Status**   | **When**                                                                |
|--------------|-------------------------------------------------------------------------|
| **Active**   | Can order.                                                              |
| **Closing**  | Finished, but there is an open balance or an open order. No new orders. |
| **Inactive** | Finished, nothing owed and nothing open.                                |
| **Merged**   | Folded into another account of the same customer.                       |

- **Merge.** Somebody at a customer's location opened a Standalone account, and the location already has a Ship-to. Keep the Ship-to. Set the Standalone to Merged, with the load date as end_date. The system carries the order history across.

- **Attach.** Same thing, but the location has no Ship-to yet. Turn the Standalone into a Ship-to under the parent and keep its number.

- **Change of owner, buyer is our customer.** The old account belongs to the old owner, debts included, so do not move it. Open a new Ship-to under the new owner and fill in former_no. Set the old account to Closing or Inactive, ending the day before the sale.

- **Customer sells or closes a place.** Set the account to Closing or Inactive, ending the day before the sale. The new owner can apply for an account.

- On an account that ends, change only status, end_date, merged_into and notes.

#### 4. Contacts

- One person, one contact row, one login. The row and its number follow the person from place to place, and from one owner to the next.

- account_no is the person's home account. Corporate and regional staff belong to the parent. Someone who covers two places belongs to the first one on the customer's list.

- also_orders_for lists every other account the person can use, separated by semicolons. Admins see everything under the parent, so leave it blank for them. When an account ends, take its number out of everyone's list, whoever they work for.

| **Field**                    | **Values**                                                                                                                                                                                                                                                      |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **role**                     | Admin: orders anywhere under the parent, manages logins. Buyer: orders for the accounts on their row. Viewer: sees orders and invoices, cannot order.                                                                                                           |
| **login_status**             | Enabled. Invited: new contact, changed email address, or login being turned back on. The system emails an invitation on load. Disabled: left, no longer needs it, or duplicate.                                                                                 |
| **email_marketing**          | Subscribed, Not subscribed, Unsubscribed. New contacts start as Not subscribed, since a customer cannot opt in for its staff. Everyone else keeps the choice they made, including when their email address changes. Unsubscribed is never turned back on by us. |
| **direct_phone**             | Direct line or cell if we have one. Otherwise blank.                                                                                                                                                                                                            |
| **created_date, last_login** | System fields, as in section 2.                                                                                                                                                                                                                                 |

- **Someone leaves.** Set login_status to Disabled and clear also_orders_for. If they were Subscribed, change to Not subscribed. Leave the rest, including account_no. Do the same for anyone still sitting on an account that has ended or been merged.

- **Same person twice.** Keep the row with the work email address and disable the other as above. If either row is Unsubscribed, the row we keep is Unsubscribed.

#### 5. Sales tax

- Exemption goes by the state we ship to, and needs a signed certificate for that state from the company that pays. No certificate for the state: TAXABLE, and leave the next two fields blank.

- tax_cert_ref is state, form and date signed: MN-ST3-20250314, WI-S211-20250314, IA-31014-20250314.

- tax_review_date is three years after the date signed. A new certificate replaces the old one on every open account it covers, the parent included.

#### 6. Load workbook

- One .xlsx with two sheets, Accounts and Contacts. Same columns as the export, in the same order, with one extra column in front called action: NEW or UPDATE.

- Only rows that are new or changed. Always send the full row, because a blank cell clears the field.

- Dates as yyyy-mm-dd. ZIP codes as text.

## PHSL exemption certificates 2026.pdf

[Open the file](inputs/PHSL%20exemption%20certificates%202026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
MINNESOTA
Certificate of Exemption
Form ST3
Purchaser: Complete this certificate and give it to the seller. Seller: Keep this certificate as part of your records.
X Blanket certificate. Stays in force for future purchases unless canceled by the purchaser.
Single purchase certificate. Invoice or purchase order number:
Name of purchaser
Prairie Harbor Senior Living
Business address
3600 Annapolis Ln N, Ste 400
City
Plymouth
State
MN
ZIP code
55447
Minnesota tax ID number
5558260
FEIN
41-5558260
Name of seller from whom you are purchasing
Nokomis Activity Supply
Seller's address
2912 Snelling Ave, Ste 120
City
Minneapolis
State
MN
ZIP code
55406
Type of business
Accommodation and food services
Education
Government
Health care or social assistance
X Nonprofit organization
Other
Reason for exemption
Government
Educational organization
X Charitable organization   No. 5558260
Religious organization
Resale
Other
What is exempt
X All purchases by the organization for its own use
Only the items listed here:
I declare that the information on this certificate is correct and complete to the best of my knowledge and belief.
Anyone who uses this certificate to evade tax may be charged a penalty for each transaction.
Signature of authorized purchaser
Floyd Knight
Title
A/P Manager
Date
06/04/2026
Print name
Floyd Knight
Daytime phone
763-555-0124

--- page 2 of 2 ---
WISCONSIN
Sales and Use Tax Exemption Certificate
Form S-211
Purchaser completes this certificate and gives it to the seller. Do not send it to the Department of Revenue.
Single purchase
X Continuous
Name of purchaser
Prairie Harbor Senior Living
Business address
3600 Annapolis Ln N, Ste 400
City
Plymouth
State
MN
ZIP code
55447
Wisconsin CES number
008-1029447316-03
FEIN
41-5558260
Name of seller from whom you are purchasing
Nokomis Activity Supply
Seller's address
2912 Snelling Ave, Ste 120
City
Minneapolis
State
MN
ZIP code
55406
Reason for exemption
Resale. Seller's permit number:
Manufacturing
Farming
Governmental unit or public school
X Organization holding a Certificate of Exempt Status   CES No. 008-1029447316-03
Other:
Description of purchaser's activities
Nonprofit senior housing and adult day services, 501(c)(3)
General description of property or services purchased
Craft, game and activity supplies for residents and participants
I declare that the items purchased will be used for the exempt purpose shown above. If they are not, the purchaser will pay the tax due.
Signature of authorized purchaser
Floyd Knight
Title
A/P Manager
Date
06/04/2026
Print name
Floyd Knight
Daytime phone
763-555-0124
```

## Prairie Harbor communities FY27.xlsx

[Open the file](inputs/Prairie%20Harbor%20communities%20FY27.xlsx) · Excel workbook, 13 KB

**Sheet: Communities**

| Prairie Harbor Senior Living - Communities FY27 (July 2026 - June 2027) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Updated 6/8/26 AM |   |   |   |   |   |   |   |   |   |   |   |
| Community | Type | Region | Street | Suite / bldg | City | State | Zip | Main phone | Cost center | Life Enrichment Director | Notes |
| Corporate office | Office |   | 3600 Annapolis Lane North | Suite 400 | Plymouth | MN | 55447 | (763) 555-0120 | 1000 |   | We moved up to the 4th floor |
| Maple Commons | AL/MC | Metro | 4410 Weaver Lake Road |   | Maple Grove | MN | 55369 | (763) 555-0148 | 1104 | Renata Voss |   |
| Lakeside Terrace | AL | Metro | 725 Ferndale Road South |   | Wayzata | MN | 55391 | (952) 555-0117 | 1107 | Colleen Haugen |   |
| Nine Mile Place | AL/MC | Metro | 8650 Poplar Bridge Road |   | Bloomington | MN | 55437 | (952) 555-0163 | 1110 | Bettina Ruiz |   |
| Creekside | IL/AL | Metro | 11200 Anderson Lakes Parkway |   | Eden Prairie | MN | 55344 | (952) 555-0182 | 1112 | Marcus Adeyemi |   |
| St. Croix Overlook | AL/MC | Metro | 1940 Greeley Street South |   | Stillwater | MN | 55082 | (651) 555-0126 | 1115 | Priya Natarajan |   |
| Rice Creek | AL | Metro | 2275 Silver Lake Road |   | New Brighton | MN | 55112 | (651) 555-0171 | 1118 | Thuy Hussain |   |
| Highland Court | IL/AL | Metro | 1530 Ford Parkway |   | St. Paul | MN | 55116 | (651) 555-0139 | 1121 | Delia Fontaine | Deliveries at the Howell Ave door, not the lobby |
| Vermillion Place | AL/MC | Metro | 14980 Biscayne Avenue |   | Rosemount | MN | 55068 | (651) 555-0194 | 1126 | Dana Whitcomb | NEW - opens Aug 10. Can take deliveries starting July 13, they'll want to order ahead |
| Harbor Day Center | Adult day | Metro | 6715 Penn Avenue South | Suite 3 | Richfield | MN | 55423 | (612) 555-0152 | 1130 | Yolanda Price | Day program, closed weekends |
| Lake Superior House | AL | North | 3320 London Road |   | Duluth | MN | 55804 | (218) 555-0119 | 1203 | Erik Lindahl | New main phone |
| Iron Range Manor | AL/MC | North | 1875 Hoover Road North |   | Virginia | MN | 55792 | (218) 555-0136 | 1206 | Carol Vukelich | New building since April |
| Pine Ridge | AL | North | 905 Oak Grove Street |   | Brainerd | MN | 56401 | (218) 555-0157 | 1209 | Katherine Olmsted |   |
| Lakes Landing | IL/AL | North | 1280 Willow Street East |   | Detroit Lakes | MN | 56501 | (218) 555-0173 | 1212 | Ben Fairbanks |   |
| Granite City Commons | AL/MC | North | 3655 Northway Drive |   | St. Cloud | MN | 56303 | (320) 555-0128 | 1215 | Monique Traore |   |
| Itasca Shores | AL | North | 1701 Golf Course Road |   | Grand Rapids | MN | 55744 | (218) 555-0188 | 1218 | Ruth Anne Beaulieu | Was Pokegama Manor, renamed in March |
| Rum River | AL | North | 640 Dellwood Street South |   | Cambridge | MN | 55008 | (763) 555-0166 | 1221 | Nadia Kowalski |   |
| Blue Earth Terrace | AL/MC | South | 210 Stadium Road |   | Mankato | MN | 56001 | (507) 555-0112 | 1304 | Steven Achterberg |   |
| Straight River | AL | South | 1145 Frontage Road West |   | Owatonna | MN | 55060 | (507) 555-0134 | 1307 | Heidi Zimmer | Was Cedar Bend Owatonna |
| Cannon Valley | AL | South | 2030 Jefferson Parkway |   | Northfield | MN | 55057 | (507) 555-0149 | 1310 | Joel Amundson | Was Cedar Bend Northfield |
| Zumbro Place | IL/AL | South | 4115 West River Road NW |   | Rochester | MN | 55901 | (507) 555-0161 | 1313 | Jesse Burke |   |
| Zumbro Memory Care | MC | South | 4115 West River Road NW | Building B | Rochester | MN | 55901 | (507) 555-0162 | 1314 | Jesse Burke | Same campus, Jesse has both now |
| Hiawatha House | AL | South | 1480 Gilmore Avenue |   | Winona | MN | 55987 | (507) 555-0178 | 1317 | vacant - Tessa Moore (asst) until we hire | New main phone |
| Okabena Commons | AL | South | 1625 Oxford Street |   | Worthington | MN | 56187 | (507) 555-0185 | 1320 | Luis Ordonez |   |
| Red Cedar Court | AL/MC | South | 1909 Oakland Avenue West |   | Austin | MN | 55912 | (507) 555-0191 | 1323 | Simone Leclair | Was Cedar Bend Austin |
| Clear Lake Cottages | AL | South | 815 Buddy Holly Place |   | Clear Lake | IA | 50428 | (641) 555-0115 | 1340 | Patrice Donnelly |   |
| North Iowa Commons | AL/MC | South | 2450 South Taft Avenue |   | Mason City | IA | 50401 | (641) 555-0143 | 1343 | Gwen Halvorsen | Was Cedar Bend Mason City |
| Upper Iowa House | AL | South | 1160 Montgomery Street |   | Decorah | IA | 52101 | (563) 555-0121 | 1346 | Isaac Bontrager | It's 1160 - your packing slips say 1106 |
| Coulee View | AL | Wisconsin | 1230 Abbey Road |   | Onalaska | WI | 54650 | (608) 555-0131 | 1404 | Maribel Santos | Was Cedar Bend Onalaska. Deliver before 3 pm |
| Irvine Place | AL/MC | Wisconsin | 655 Bridgewater Avenue |   | Chippewa Falls | WI | 54729 | (715) 555-0146 | 1407 | Toni Grabowski | New main phone |
| Half Moon Commons | IL/AL | Wisconsin | 1020 Oakwood Hills Parkway |   | Eau Claire | WI | 54701 | (715) 555-0158 | 1410 | Andre Whitfield |   |
| Menomin Shores | AL | Wisconsin | 2105 Stout Road |   | Menomonie | WI | 54751 | (715) 555-0169 | 1413 | Jolene Kasper |   |
| Willow River | AL/MC | Wisconsin | 1775 Carmichael Road |   | Hudson | WI | 54016 | (715) 555-0183 | 1416 | Corinne Yang | NEW - opens Aug 24. Deliveries OK from July 20 |

**Sheet: People**

| Who needs a login |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Updated 6/8/26 AM |   |   |   |   |   |   |
| Name | Title | Community | Email | Direct / cell | Orders? | Notes |
| Anna Matthews | Purchasing Coordinator | Corporate office | anna.matthews@prairieharborliving.org | (763) 555-0122 | yes - everywhere |   |
| Floyd Knight | Accounts Payable Manager | Corporate office | floyd.knight@prairieharborliving.org | (763) 555-0124 | look only | Took over from Marcy. Needs to see invoices |
| Noor Rahman | AP Specialist | Corporate office | noor.rahman@prairieharborliving.org |   | look only | Invoices, backs up Floyd |
| Omar Herrera | Regional Director of Life Enrichment, Metro | Corporate office | omar.herrera@prairieharborliving.org | (612) 555-0187 | yes - all of Metro | Was at Nine Mile |
| Linh Cunningham | Regional Director of Life Enrichment, North | Corporate office | linh.cunningham@prairieharborliving.org | (218) 555-0195 | yes - all of North |   |
| Gregory Cruz | Regional Director of Life Enrichment, South | Corporate office | gregory.cruz@prairieharborliving.org | (507) 555-0108 | yes - all of South | Iowa too |
| Liam Collins | Regional Director of Life Enrichment, Wisconsin | Corporate office | liam.collins@prairieharborliving.org | (608) 555-0176 | yes - all of Wisconsin | Came over from Cedar Bend Onalaska |
| Renata Voss | Life Enrichment Director | Maple Commons | renata.voss@prairieharborliving.org |   | yes |   |
| Colleen Haugen | Life Enrichment Director | Lakeside Terrace | colleen.haugen@prairieharborliving.org |   | yes |   |
| Bettina Ruiz | Life Enrichment Director | Nine Mile Place | bettina.ruiz@prairieharborliving.org |   | yes | Started in May |
| Sam Ostrowski | Life Enrichment Assistant | Nine Mile Place | sam.ostrowski@prairieharborliving.org |   | yes |   |
| Marcus Adeyemi | Life Enrichment Director | Creekside | marcus.adeyemi@prairieharborliving.org | (952) 555-0184 | yes |   |
| Priya Natarajan | Life Enrichment Director | St. Croix Overlook | priya.natarajan@prairieharborliving.org |   | yes |   |
| Thuy Hussain | Life Enrichment Director | Rice Creek | thuy.hussain@prairieharborliving.org |   | yes | Was Thuy Tran, new email too |
| Delia Fontaine | Life Enrichment Director | Highland Court | delia.fontaine@prairieharborliving.org |   | yes |   |
| Warren Pike | Executive Director | Highland Court | warren.pike@prairieharborliving.org | (651) 555-0140 | look only |   |
| Dana Whitcomb | Life Enrichment Director | Vermillion Place | dana.whitcomb@prairieharborliving.org |   | yes | Moved up from Winona to open it |
| Yolanda Price | Day Program Manager | Harbor Day Center | yolanda.price@prairieharborliving.org |   | yes |   |
| Erik Lindahl | Life Enrichment Director | Lake Superior House | erik.lindahl@prairieharborliving.org |   | yes |   |
| Carol Vukelich | Life Enrichment Director | Iron Range Manor | carol.vukelich@prairieharborliving.org |   | yes |   |
| Katherine Olmsted | Life Enrichment Director | Pine Ridge | katherine.olmsted@prairieharborliving.org |   | yes |   |
| Ben Fairbanks | Life Enrichment Director | Lakes Landing | ben.fairbanks@prairieharborliving.org | (218) 555-0174 | yes |   |
| Monique Traore | Life Enrichment Director | Granite City Commons | monique.traore@prairieharborliving.org |   | yes |   |
| Hayley Brandt | Life Enrichment Assistant | Granite City Commons | hayley.brandt@prairieharborliving.org |   | yes |   |
| Ruth Anne Beaulieu | Life Enrichment Director | Itasca Shores | ruthanne.beaulieu@prairieharborliving.org |   | yes | Back from leave May 4 |
| Nadia Kowalski | Life Enrichment Director | Rum River | nadia.kowalski@prairieharborliving.org |   | yes |   |
| Steven Achterberg | Life Enrichment Director | Blue Earth Terrace | steven.achterberg@prairieharborliving.org |   | yes |   |
| Lupe Carranza | Life Enrichment Assistant | Blue Earth Terrace | lupe.carranza@prairieharborliving.org |   | yes |   |
| Heidi Zimmer | Life Enrichment Director | Straight River | heidi.zimmer@prairieharborliving.org |   | yes |   |
| Joel Amundson | Life Enrichment Director | Cannon Valley | joel.amundson@prairieharborliving.org |   | yes |   |
| Jesse Burke | Life Enrichment Director | Zumbro Place + Zumbro Memory Care | jesse.burke@prairieharborliving.org | (507) 555-0164 | yes - both |   |
| Kiri Tamura | Life Enrichment Assistant | Zumbro Memory Care | kiri.tamura@prairieharborliving.org |   | yes |   |
| Paul Rasmus | Executive Director | Zumbro Place | paul.rasmus@prairieharborliving.org | (507) 555-0165 | look only |   |
| Tessa Moore | Life Enrichment Assistant | Hiawatha House | tessa.moore@prairieharborliving.org |   | yes | Covering until we hire a director |
| Luis Ordonez | Life Enrichment Director | Okabena Commons | luis.ordonez@prairieharborliving.org |   | yes |   |
| Simone Leclair | Life Enrichment Director | Red Cedar Court | simone.leclair@prairieharborliving.org |   | yes | Started June 1 |
| Patrice Donnelly | Life Enrichment Director | Clear Lake Cottages | patrice.donnelly@prairieharborliving.org |   | yes |   |
| Gwen Halvorsen | Life Enrichment Director | North Iowa Commons | gwen.halvorsen@prairieharborliving.org |   | yes |   |
| Isaac Bontrager | Life Enrichment Director | Upper Iowa House | isaac.bontrager@prairieharborliving.org |   | yes |   |
| Maribel Santos | Life Enrichment Director | Coulee View | maribel.santos@prairieharborliving.org |   | yes | Was Liam's assistant |
| Toni Grabowski | Life Enrichment Director | Irvine Place | toni.grabowski@prairieharborliving.org |   | yes |   |
| Andre Whitfield | Life Enrichment Director | Half Moon Commons | andre.whitfield@prairieharborliving.org |   | yes | Moved over from Menomonie |
| Judith Engel | Executive Director | Half Moon Commons | judith.engel@prairieharborliving.org | (715) 555-0159 | look only |   |
| Jolene Kasper | Life Enrichment Director | Menomin Shores | jolene.kasper@prairieharborliving.org |   | yes |   |
| Corinne Yang | Life Enrichment Director | Willow River | corinne.yang@prairieharborliving.org |   | yes |   |

## business\_accounts\_export\_2026-06-10.xlsx

[Open the file](inputs/business_accounts_export_2026-06-10.xlsx) · Excel workbook, 72 KB

**Sheet: Accounts**

| account\_no | parent\_no | account\_type | account\_name | status | end\_date | merged\_into | former\_no | segment | ship\_attn | ship\_addr1 | ship\_addr2 | ship\_city | ship\_state | ship\_zip | ship\_phone |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B-1003 |   | Standalone | Pheasant Hill Adult Day Program | Active |   |   |   | AD | Zach Dvorak | 6576 Birchwood Dr |   | Bismarck | ND | 58501 | 701-555-0131 |
| B-1004 |   | Standalone | Heron Point Parks &amp; Recreation | Active |   |   |   | PR | Karen Ibarra | 3046 E Chestnut St |   | Omaha | NE | 68124 | 402-555-0154 |
| B-1005 |   | Standalone | Bluestem Lane Senior Residence | Inactive | 2024-06-13 |   |   | SL | Tricia Dvorak | 8146 N Garfield Dr | Ste 28 | Moorhead | MN | 56560 | 218-555-0178 |
| B-1006 |   | Standalone | Walnut Hill Elementary School | Active |   |   |   | SC | Frank Hickman | 7427 Lakeview Ave |   | Toledo | OH | 43615 | 419-555-0126 |
| B-1007 |   | Standalone | Fern Public Library | Inactive | 2025-01-12 |   |   | LB | Deb Vang | 2622 Prospect Ln |   | Kalamazoo | MI | 49008 | 269-555-0135 |
| B-1008 |   | Standalone | Coneflower Hospice | Active |   |   |   | HC | Beth Zeller | 3277 E Birchwood Rd |   | Lincoln | NE | 68510 | 402-555-0174 |
| B-1009 |   | Standalone | Evergreen Montessori | Active |   |   |   | SC | Sonia Odom | 1648 S Pleasant St |   | Dubuque | IA | 52001 | 563-555-0126 |
| B-1010 |   | Standalone | Larkspur Lane Day Services | Active |   |   |   | AD | Val Xiong | 266 Meadow Dr |   | Superior | WI | 54880 | 715-555-0144 |
| B-1011 |   | Standalone | Oriole Hospice | Active |   |   |   | HC | Wendy Iverson | 8823 S Pleasant Ave |   | Cedar Rapids | IA | 52402 | 319-555-0171 |
| B-1012 |   | Standalone | Ironwood Creek Care Center | Active |   |   |   | SL | Ellen Trujillo | 4890 S Harmony Rd |   | Red Wing | MN | 55066 | 651-555-0183 |
| B-1013 |   | Standalone | Kestrel Day Services | Active |   |   |   | AD | Vera Quam | 2117 Pleasant Ave |   | Omaha | NE | 68124 | 402-555-0159 |
| B-1014 |   | Standalone | Wheatland Creek Day Services | Active |   |   |   | AD | Ivan Opsahl | 2076 W Mill Rd |   | Marquette | MI | 49855 | 906-555-0178 |
| B-1015 |   | Standalone | Bluestem Creek Senior Residence | Active |   |   |   | SL | Xiong Vogel | 6064 W Chestnut Rd |   | Bismarck | ND | 58501 | 701-555-0102 |
| B-1016 |   | Standalone | Meadowlark Point Senior Center | Active |   |   |   | PR | Cheryl Xiong | 558 N Linden Ln |   | Lincoln | NE | 68510 | 402-555-0124 |
| B-1017 |   | Standalone | Coneflower Hill Senior Center | Active |   |   |   | PR | Beth Westby | 6504 Franklin Rd |   | Kalamazoo | MI | 49008 | 269-555-0120 |
| B-1018 |   | Standalone | Quarry Lane Elementary School | Active |   |   |   | SC | Irene Xiong | 4612 Linden Blvd | Ste 18 | Racine | WI | 53403 | 262-555-0184 |
| B-1019 |   | Standalone | Wheatland Middle School | Active |   |   |   | SC | Leon Castillo | 3240 Orchard Ave | Ste 4 | Toledo | OH | 43615 | 419-555-0151 |
| B-1020 |   | Standalone | Brook Care Center | Active |   |   |   | SL | Leon Quam | 2916 W Linden Dr |   | Minneapolis | MN | 55407 | 612-555-0108 |
| B-1021 |   | Standalone | Eagle Hill Day Services | Active |   |   |   | AD | Cheryl Dietz | 5257 E Pleasant Ln |   | Brookings | SD | 57006 | 605-555-0184 |
| B-1022 |   | Standalone | Mulberry Care Center | Active |   |   |   | SL | Celia Aasen | 8562 N Linden Dr |   | Racine | WI | 53403 | 262-555-0105 |
| B-1023 |   | Parent | Tamarack Ridge Communities | Active |   |   |   | SL | Kurt Opsahl | 6563 Juniper Rd | Ste 348 | Bemidji | MN | 56601 | 218-555-0169 |
| B-1024 |   | Standalone | Hazel Lane Rehab Hospital | Active |   |   |   | HC | Stan Pruitt | 4911 W Chestnut Ln |   | Kalamazoo | MI | 49008 | 269-555-0116 |
| B-1025 |   | Standalone | Ironwood Lane Village Assisted Living | Active |   |   |   | SL | Barb Farrell | 6324 S Linden Rd |   | Brookings | SD | 57006 | 605-555-0114 |
| B-1026 |   | Standalone | Wheatland Rehab Hospital | Active |   |   |   | HC | Amina Hoang | 7179 S Franklin Ln |   | Racine | WI | 53403 | 262-555-0182 |
| B-1027 |   | Parent | Sheyenne Valley Care Group | Active |   |   |   | SL | Sonia Mendez | 2837 Fairview St | Ste 328 | Fargo | ND | 58103 | 701-555-0129 |
| B-1028 |   | Standalone | Sunrise Point Rehab Hospital | Active |   |   |   | HC | Jill Opsahl | 9242 E Fairview Ave |   | St. Paul | MN | 55106 | 651-555-0107 |
| B-1029 |   | Standalone | Eagle Creek Village Assisted Living | Active |   |   |   | SL | Mai Tollefson | 5249 Harmony Rd |   | Hutchinson | MN | 55350 | 320-555-0156 |
| B-1030 |   | Standalone | Ironwood Point Manor | Active |   |   |   | SL | Frank Pruitt | 4004 Birchwood Blvd |   | Aberdeen | SD | 57401 | 605-555-0144 |
| B-1031 |   | Standalone | Wheatland Lane Rehab Hospital | Active |   |   |   | HC | Stan Novak | 2481 Franklin Ave |   | Cedar Rapids | IA | 52402 | 319-555-0177 |
| B-1032 |   | Standalone | Meadowlark Lutheran Church | Active |   |   |   | CH | Stan Coyle | 8622 Meadow Blvd | Ste 6 | Bismarck | ND | 58501 | 701-555-0152 |
| B-1033 |   | Parent | Fox Hollow Library System | Active |   |   |   | LB | Glenn Schroeder | 718 Birchwood Ln | Ste 373 | Wausau | WI | 54401 | 715-555-0123 |
| B-1034 |   | Parent | Prairie Harbor Senior Living | Active |   |   |   | SL | Anna Matthews | 3600 Annapolis Ln N | Ste 210 | Plymouth | MN | 55447 | 763-555-0120 |
| B-1035 |   | Standalone | Robin Creek Adult Day Program | Inactive | 2024-11-08 |   |   | AD | Noelle Vogel | 8490 W Elm Ln |   | Marquette | MI | 49855 | 906-555-0198 |
| B-1036 | B-1033 | Ship-to | Fox Hollow Library - Wausau | Active |   |   |   | LB | Garrett Carlisle | 527 Mill St |   | Wausau | WI | 54401 | 715-555-0186 |
| B-1037 |   | Standalone | Hazel Lane Elementary School | Active |   |   |   | SC | Oscar Hoang | 8420 W Pleasant St |   | Lincoln | NE | 68510 | 402-555-0107 |
| B-1038 | B-1034 | Ship-to | Prairie Harbor - Five Lakes | Active |   |   |   | SL | Brenda Thiel | 1120 Lair Rd |   | Fairmont | MN | 56031 | 507-555-0155 |
| B-1039 | B-1034 | Ship-to | Prairie Harbor - Half Moon Commons | Active |   |   |   | SL | Fay Nilsen | 1020 Oakwood Hills Pkwy |   | Eau Claire | WI | 54701 | 715-555-0158 |
| B-1040 |   | Standalone | Eagle Lane Community Center | Active |   |   |   | PR | Trent Krause | 7526 S Birchwood Dr |   | Columbia | MO | 65203 | 573-555-0194 |
| B-1041 | B-1034 | Ship-to | Prairie Harbor - Lake Superior House | Active |   |   |   | SL | Joan Maki | 3320 London Rd |   | Duluth | MN | 55804 | 218-555-0104 |
| B-1042 |   | Standalone | Windmill Point Care Center | Active |   |   |   | SL | Vera Duarte | 4048 Franklin Rd |   | Wausau | WI | 54401 | 715-555-0123 |
| B-1043 | B-1034 | Ship-to | Prairie Harbor - Nine Mile Place | Active |   |   |   | SL | Omar Herrera | 8650 Poplar Bridge Rd |   | Bloomington | MN | 55437 | 952-555-0163 |
| B-1044 |   | Standalone | Sunrise Point Middle School | Active |   |   |   | SC | Yvette Eide | 1989 W Pleasant St |   | Bemidji | MN | 56601 | 218-555-0147 |
| B-1045 |   | Standalone | Walnut Village Assisted Living | Active |   |   |   | SL | Frank Odom | 8300 Orchard Ave |   | Topeka | KS | 66614 | 785-555-0187 |
| B-1046 |   | Standalone | Cardinal Point Public Library | Active |   |   |   | LB | Jill Schroeder | 4318 S Orchard Ln |   | Kalamazoo | MI | 49008 | 269-555-0118 |
| B-1047 |   | Standalone | Pheasant Lane Hospice | Active |   |   |   | HC | Sonia Vang | 3410 W Summit Dr |   | Wausau | WI | 54401 | 715-555-0126 |
| B-1048 |   | Standalone | Ironwood Lane Gardens | Active |   |   |   | SL | Dwight Odom | 8635 Chestnut Dr |   | Cedar Rapids | IA | 52402 | 319-555-0164 |
| B-1050 |   | Standalone | Clover Lane Adult Day Program | Active |   |   |   | AD | Karen Vogel | 3302 E Mill Ln |   | Red Wing | MN | 55066 | 651-555-0127 |
| B-1051 |   | Standalone | Larkspur Point Adult Day Program | Active |   |   |   | AD | Phyllis Engstrom | 1984 W Franklin Ave | Ste 10 | Cedar Rapids | IA | 52402 | 319-555-0169 |
| B-1052 |   | Standalone | Robin Manor | Active |   |   |   | SL | Wendy Hoang | 319 Linden Dr |   | Aberdeen | SD | 57401 | 605-555-0169 |
| B-1053 | B-1034 | Ship-to | Prairie Harbor - Upper Iowa House | Active |   |   |   | SL | Isaac Bontrager | 1106 Montgomery St |   | Decorah | IA | 52101 | 563-555-0121 |
| B-1054 |   | Standalone | Hickory Hill Elementary School | Active |   |   |   | SC | Ellen Jaeger | 1146 S Chestnut St |   | Aberdeen | SD | 57401 | 605-555-0189 |
| B-1055 | B-1023 | Ship-to | Tamarack Ridge - Superior | Active |   |   |   | SL | Deb Keller | 9081 N Orchard Rd |   | Superior | WI | 54880 | 715-555-0116 |
| B-1056 | B-1034 | Ship-to | Prairie Harbor - Clear Lake Cottages | Active |   |   |   | SL | Patrice Donnelly | 815 Buddy Holly Pl |   | Clear Lake | IA | 50428 | 641-555-0115 |
| B-1057 |   | Standalone | Sumac Hill Village Assisted Living | Active |   |   |   | SL | Stan Castillo | 324 N Linden Ln |   | Wausau | WI | 54401 | 715-555-0111 |
| B-1059 |   | Standalone | Cardinal Village Assisted Living | Active |   |   |   | SL | Elaine Janssen | 6970 S Birchwood Rd |   | Ottumwa | IA | 52501 | 641-555-0164 |
| B-1060 |   | Standalone | Robin Point Public Library | Active |   |   |   | LB | Gina Eide | 4550 S Pleasant Dr |   | Fort Wayne | IN | 46805 | 260-555-0172 |
| B-1061 |   | Standalone | Robin Hill Community Church | Active |   |   |   | CH | Howard Bjork | 2127 N Franklin St |   | Dubuque | IA | 52001 | 563-555-0152 |
| B-1062 |   | Standalone | Coneflower Senior Center | Active |   |   |   | PR | Phyllis Castillo | 7661 W Prospect Ln | Ste 30 | Minot | ND | 58701 | 701-555-0107 |
| B-1063 | B-1034 | Ship-to | Prairie Harbor - St. Croix Overlook | Active |   |   |   | SL | Gail Sorensen | 1940 Greeley St S |   | Stillwater | MN | 55082 | 651-555-0126 |

… (156 more rows and more columns in the original file)

**Sheet: Contacts**

| contact\_id | account\_no | also\_orders\_for | first\_name | last\_name | title | email | direct\_phone | role | login\_status | email\_marketing | created\_date | last\_login | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-2007 | B-1005 |   | Tricia | Dvorak | Activity Director | tdvorak@bluestemlaneseniorresidence.org |   | Buyer | Disabled | Unsubscribed | 2020-03-18 | 2024-06-13 |   |
| C-2008 | B-1013 |   | Barb | Yates | Program Coordinator | byates@kestreldayservices.org |   | Viewer | Disabled | Not subscribed | 2020-08-02 | 2024-02-12 |   |
| C-2009 | B-1014 |   | Ivan | Opsahl | Program Manager | iopsahl@wheatlandcreekdayservices.com | 906-555-0115 | Buyer | Enabled | Subscribed | 2020-08-08 | 2026-04-28 |   |
| C-2010 | B-1007 |   | Uma | Bergstrom | Program Librarian | ubergstrom@fernpubliclibrary.org |   | Buyer | Disabled | Not subscribed | 2020-10-26 | 2021-01-12 |   |
| C-2011 | B-1026 |   | Amina | Hoang | Recreation Therapist | ahoang@wheatlandrehabhospital.org |   | Buyer | Enabled | Subscribed | 2020-12-25 | 2026-05-04 |   |
| C-2012 | B-1023 |   | Mitch | Ibarra | Activities Coordinator | mibarra@tamarackridgecommunities.com |   | Viewer | Enabled | Subscribed | 2021-01-06 | 2025-12-10 |   |
| C-2013 | B-1007 |   | Deb | Vang | Youth Services Librarian | dvang@fernpubliclibrary.org |   | Buyer | Disabled | Unsubscribed | 2021-02-06 | 2025-01-12 |   |
| C-2014 | B-1020 |   | Leon | Quam | Activity Director | lquam@brookcarecenter.org | 612-555-0128 | Buyer | Enabled | Subscribed | 2021-02-12 | 2026-01-30 |   |
| C-2015 | B-1034 | B-1041; B-1067; B-1087; B-1113; B-1114; B-1120; B-1130 | Linh | Cunningham | Regional Director of Life Enrichment, North | linh.cunningham@prairieharborliving.org | 218-555-0195 | Buyer | Enabled | Subscribed | 2021-03-09 | 2026-01-29 |   |
| C-2016 | B-1016 |   | Cheryl | Xiong | Recreation Supervisor | cxiong@meadowlarkpointseniorcenter.com |   | Buyer | Enabled | Unsubscribed | 2021-05-10 | 2026-05-04 |   |
| C-2017 | B-1012 |   | Ellen | Trujillo | Activity Director | etrujillo@ironwoodcreekcarecenter.com |   | Buyer | Enabled | Subscribed | 2021-05-15 | 2025-12-17 |   |
| C-2018 | B-1042 |   | Vera | Duarte | Activity Director | vduarte@windmillpointcarecenter.com |   | Buyer | Enabled | Subscribed | 2021-05-17 | 2026-04-15 |   |
| C-2019 | B-1043 |   | Sam | Ostrowski | Life Enrichment Assistant | sam.ostrowski@prairieharborliving.org |   | Buyer | Enabled | Unsubscribed | 2021-06-20 | 2026-06-03 |   |
| C-2020 | B-1015 |   | Leon | Farrell | Activities Coordinator | lfarrell@bluestemcreekseniorresidence.org |   | Buyer | Enabled | Unsubscribed | 2021-07-04 | 2026-04-24 |   |
| C-2021 | B-1046 |   | Jill | Schroeder | Youth Services Librarian | jschroeder@cardinalpointpubliclibrary.org |   | Buyer | Enabled | Subscribed | 2021-07-13 | 2025-12-11 |   |
| C-2022 | B-1047 |   | Sonia | Vang | Recreation Therapist | svang@pheasantlanehospice.org |   | Buyer | Enabled | Subscribed | 2021-07-20 | 2026-02-26 |   |
| C-2023 | B-1024 |   | Stan | Pruitt | Recreation Therapist | spruitt@hazellanerehabhospital.com |   | Buyer | Enabled | Subscribed | 2021-09-20 | 2025-12-08 |   |
| C-2024 | B-1010 |   | Quentin | Ramsey | Program Coordinator | qramsey@larkspurlanedayservices.org |   | Viewer | Enabled | Not subscribed | 2021-09-26 | 2026-01-14 |   |
| C-2025 | B-1016 |   | Celia | Opsahl | Program Coordinator | copsahl@meadowlarkpointseniorcenter.com |   | Buyer | Enabled | Subscribed | 2021-09-26 | 2026-04-29 |   |
| C-2027 | B-1027 |   | Sonia | Mendez | Activity Director | smendez@sheyennevalleycare.com | 701-555-0140 | Buyer | Enabled | Unsubscribed | 2021-09-30 | 2026-03-24 |   |
| C-2028 | B-1006 |   | Frank | Hickman | Art Teacher | fhickman@walnuthillelementaryschool.org | 419-555-0163 | Buyer | Enabled | Subscribed | 2021-10-08 | 2025-10-04 |   |
| C-2029 | B-1059 |   | Deb | Ramsey | Activities Coordinator | dramsey@cardinalvillageassistedliving.com |   | Viewer | Disabled | Not subscribed | 2021-10-16 | 2024-08-10 |   |
| C-2030 | B-1044 |   | Yvette | Eide | Art Teacher | yeide@sunrisepointmiddleschool.org | 218-555-0173 | Buyer | Enabled | Subscribed | 2021-10-20 | 2026-02-16 |   |
| C-2031 | B-1039 |   | Fay | Nilsen | Life Enrichment Director | fay.nilsen@prairieharborliving.org |   | Buyer | Enabled | Unsubscribed | 2021-10-21 | 2026-01-10 |   |
| C-2032 | B-1052 |   | Wendy | Hoang | Activity Director | whoang@robinmanor.org |   | Buyer | Enabled | Not subscribed | 2021-10-31 | 2025-10-05 |   |
| C-2034 | B-1060 |   | Gina | Eide | Youth Services Librarian | geide@robinpointpubliclibrary.org |   | Buyer | Enabled | Unsubscribed | 2021-11-01 | 2025-12-30 |   |
| C-2035 | B-1048 |   | Dwight | Odom | Activity Director | dodom@ironwoodlanegardens.org |   | Buyer | Enabled | Subscribed | 2021-11-05 | 2026-06-06 |   |
| C-2037 | B-1019 |   | Leon | Castillo | Art Teacher | lcastillo@wheatlandmiddleschool.org |   | Buyer | Enabled | Subscribed | 2021-11-17 | 2026-01-18 |   |
| C-2038 | B-1066 |   | Linda | Cho | Life Enrichment Director | linda.cho@prairieharborliving.org |   | Buyer | Disabled | Not subscribed | 2021-12-07 | 2021-12-07 | 2024-08-19 LF: left the company |
| C-2039 | B-1039 |   | Judith | Engel | Executive Director | judith.engel@prairieharborliving.org | 715-555-0159 | Viewer | Enabled | Subscribed | 2021-12-16 | 2026-05-27 |   |
| C-2040 | B-1053 |   | Isaac | Bontrager | Life Enrichment Director | isaac.bontrager@prairieharborliving.org |   | Buyer | Enabled | Not subscribed | 2021-12-26 | 2026-03-21 |   |
| C-2041 | B-1069 | B-1070; B-1071; B-1078; B-1084; B-1099; B-1103; B-1116 | Maureen | Tighe | Purchasing Manager | mtighe@cedarbendhomes.com | 319-555-0111 | Buyer | Enabled | Subscribed | 2022-01-18 | 2025-10-21 |   |
| C-2042 | B-1069 |   | Dale | Huisman | Controller | dhuisman@cedarbendhomes.com |   | Viewer | Enabled | Not subscribed | 2022-01-18 | 2025-12-07 |   |
| C-2043 | B-1023 |   | Kurt | Opsahl | Activity Director | kopsahl@tamarackridgecommunities.com | 218-555-0165 | Buyer | Enabled | Subscribed | 2022-01-24 | 2026-03-16 |   |
| C-2044 | B-1050 |   | Glenn | Flores | Program Coordinator | gflores@cloverlaneadultdayprogram.org |   | Buyer | Enabled | Subscribed | 2022-02-01 | 2026-02-13 |   |
| C-2045 | B-1067 |   | Ben | Fairbanks | Life Enrichment Director | ben.fairbanks@prairieharborliving.org | 218-555-0174 | Buyer | Enabled | Subscribed | 2022-02-05 | 2025-12-31 |   |
| C-2046 | B-1068 |   | Gina | McCabe | Activities Coordinator | gmccabe@bluestempointvillageassistedliving.org |   | Viewer | Enabled | Subscribed | 2022-03-22 | 2026-03-01 |   |
| C-2047 | B-1059 |   | Elaine | Janssen | Activity Director | ejanssen@cardinalvillageassistedliving.com |   | Buyer | Enabled | Subscribed | 2022-04-01 | 2025-10-21 |   |
| C-2048 | B-1056 |   | Patrice | Donnelly | Life Enrichment Director | patrice.donnelly@prairieharborliving.org |   | Buyer | Enabled | Subscribed | 2022-04-06 | 2025-11-22 |   |
| C-2049 | B-1073 |   | Tricia | Vogel | Youth Services Librarian | tvogel@foxhollowlibraries.org |   | Buyer | Enabled | Not subscribed | 2022-04-10 | 2025-10-21 |   |
| C-2050 | B-1073 |   | Quentin | Opsahl | Program Librarian | qopsahl@foxhollowlibraries.org |   | Viewer | Enabled | Subscribed | 2022-04-10 | 2026-05-28 |   |
| C-2051 | B-1081 |   | Deb | Janssen | Youth Services Librarian | djanssen@hazelhillpubliclibrary.org | 920-555-0119 | Buyer | Enabled | Not subscribed | 2022-04-15 | 2026-04-02 |   |
| C-2052 | B-1077 |   | Delia | Fontaine | Life Enrichment Director | delia.fontaine@prairieharborliving.org |   | Buyer | Enabled | Subscribed | 2022-05-08 | 2026-01-05 |   |
| C-2053 | B-1062 |   | Phyllis | Castillo | Recreation Supervisor | pcastillo@coneflowerseniorcenter.org |   | Buyer | Enabled | Subscribed | 2022-05-11 | 2025-10-29 |   |
| C-2054 | B-1086 |   | Cheryl | Trujillo | Program Manager | ctrujillo@sunrisepointdayservices.org |   | Buyer | Enabled | Not subscribed | 2022-06-03 | 2026-05-13 |   |
| C-2055 | B-1084 |   | Gwen | Halvorsen | Activity Director | ghalvorsen@cedarbendhomes.com |   | Buyer | Enabled | Subscribed | 2022-06-07 | 2025-10-30 |   |
| C-2056 | B-1087 |   | Carol | Vukelich | Life Enrichment Director | carol.vukelich@prairieharborliving.org |   | Buyer | Enabled | Unsubscribed | 2022-06-11 | 2025-10-05 |   |
| C-2057 | B-1088 |   | Steven | Achterberg | Life Enrichment Director | steven.achterberg@prairieharborliving.org |   | Buyer | Enabled | Subscribed | 2022-06-16 | 2026-05-07 |   |
| C-2058 | B-1038 |   | Brenda | Thiel | Life Enrichment Director | brenda.thiel@prairieharborliving.org |   | Buyer | Enabled | Subscribed | 2022-06-19 | 2026-03-05 |   |
| C-2059 | B-1072 |   | Val | Boateng | Recreation Supervisor | vboateng@eaglepointseniorcenter.org |   | Buyer | Enabled | Subscribed | 2022-06-27 | 2026-04-18 |   |
| C-2060 | B-1089 |   | Elaine | Boateng | Activity Director | eboateng@tamarackridgecommunities.com |   | Buyer | Enabled | Unsubscribed | 2022-06-30 | 2026-04-28 |   |
| C-2061 | B-1082 |   | Val | Aasen | Art Teacher | vaasen@windmillmiddleschool.org |   | Buyer | Enabled | Unsubscribed | 2022-07-11 | 2025-12-16 |   |
| C-2062 | B-1022 |   | Celia | Aasen | Activity Director | caasen@mulberrycarecenter.com |   | Buyer | Enabled | Unsubscribed | 2022-07-13 | 2025-10-04 |   |
| C-2063 | B-1033 |   | Glenn | Schroeder | Youth Services Librarian | gschroeder@foxhollowlibraries.org | 715-555-0129 | Buyer | Enabled | Subscribed | 2022-07-24 | 2025-10-19 |   |
| C-2064 | B-1074 |   | Gina | Krause | Recreation Therapist | gkrause@meadowlarklanehospice.com | 651-555-0175 | Buyer | Enabled | Not subscribed | 2022-08-02 | 2026-05-06 |   |
| C-2065 | B-1091 |   | Bruce | Janssen | Activity Director | bjanssen@herongardens.org |   | Buyer | Enabled | Subscribed | 2022-08-08 | 2025-12-29 |   |
| C-2066 | B-1066 |   | Thuy | Tran | Life Enrichment Director | thuy.tran@prairieharborliving.org |   | Buyer | Enabled | Subscribed | 2022-08-26 | 2026-03-18 |   |
| C-2067 | B-1092 |   | Mai | Xiong | Parish Secretary | mxiong@clovercreeklutheranchurch.org |   | Buyer | Enabled | Subscribed | 2022-08-28 | 2026-04-18 |   |
| C-2068 | B-1061 |   | Howard | Bjork | Parish Secretary | hbjork@robinhillcommunitychurch.org |   | Buyer | Enabled | Not subscribed | 2022-08-29 | 2026-04-08 |   |

… (232 more rows in the original file)
