# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## chat\_guide\_for\_agents\_2026-02-02.docx

[Open the file](output/chat_guide_for_agents_2026-02-02.docx) · Word document, 39 KB

For Pedro, Charlotte and Jeremy. In use from **Monday, February 2, 2026**. Not covered here? Ask Latoya before you answer.

#### 1. What the assistant handles

**Answers by itself:** order tracking, shipping, where citrus can go, what’s in season, keeping nuts and fruit, allergens, returns, promo codes, gifts, Valentine’s Day, Harvest Club (including canceling), farm store, Blossom Tours, corporate gifts and wholesale.

**Asks for the details, then passes to you:** the High topics below, plus refunds, damaged food and late orders. Read what the customer has already sent before you ask for anything.

#### 2. What comes to you, and how fast

| **Priority**        | **What it is**                                                                          | **What you do**                                                                                                                                                                                                           |
|---------------------|-----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Urgent**: at once | Illness, allergic reaction, or an object in the food                                    | Tell Kathleen Harris right away and send **SR-221**. If it comes up mid-chat, send **SR-201** first. QA phones the customer within 1 hour, 7 days a week. No guessing the cause, no mention of a recall, no refund offer. |
| **High**: 3 min     | Address or order change, cancel an order, marked delivered but not there, charged twice | Changes and cancellations first: packing starts at 11 a.m. Pacific.                                                                                                                                                       |
| **Normal**: 10 min  | Damaged food, late orders, refunds, anyone who asks for a person                        | Start with **SR-222** (hello). No order details? Send **SR-223**.                                                                                                                                                         |
| **Pass on**         | Corporate, wholesale: Sean. Store stock, pickup, tours: Timothy                         | **SR-244** (Sean, 1 business day). **SR-245** (Timothy, same store day).                                                                                                                                                  |

Chats left outside chat hours (Monday to Friday 8 to 5, Saturday 9 to 1, Pacific) are answered by **10 a.m. on the next chat day**.

#### 3. Which reply to reach for

| **When**                                        | **Send**   | **When**                                           | **Send**   |
|-------------------------------------------------|------------|----------------------------------------------------|------------|
| Tracking number for this order                  | **SR-224** | Late: no scan for 3 business days, open a trace    | **SR-225** |
| Late: 5 business days past the estimated date   | **SR-226** | Marked delivered, still missing next business day  | **SR-227** |
| 1 to 3 pieces of bad fruit: \$3 each, no photo  | **SR-229** | More than that, or bad nuts: replace or refund     | **SR-228** |
| Food reported too late (citrus 5 days, nuts 30) | **SR-230** | Replacement set up                                 | **SR-231** |
| Refund sent                                     | **SR-232** | Order or address changed                           | **SR-233** |
| Already packed, nuts: one free redirect         | **SR-234** | Already packed, citrus: can’t redirect             | **SR-235** |
| Order canceled                                  | **SR-236** | Already packed: can’t cancel                       | **SR-237** |
| Charged twice: one order, so a bank hold        | **SR-238** | Charged twice: second order found, refund today    | **SR-239** |
| Harvest Club: can’t cancel online, you do it    | **SR-240** | Harvest Club: the member has died                  | **SR-241** |
| Forgot a code, within 7 days of the order       | **SR-242** | Code can’t be used                                 | **SR-243** |
| Valentine’s, after 11 a.m. Thursday, February 5 | **SR-246** | Allergen question: send word for word, add nothing | **SR-213** |

For common questions, send the same reply the assistant uses. Search by topic. **SR-103** and **SR-107** are retired: the chat sends its own thank-you when you end it.

#### 4. What we no longer say or offer

| **Not any more**                                              | **Now**                                                                       |
|---------------------------------------------------------------|-------------------------------------------------------------------------------|
| Our own codes, MERRY25, or a discount instead of a fix        | WELCOME10 is the only public code. Bad food: **SR-228** or **SR-229**.        |
| Phone to cancel the club. Discounts to stay. 6-month pause    | Link first (**SR-104**). Mention skipping once at most. Pause up to 3 months. |
| “Report it within 48 hours” or 7 days. “Email us a photo”     | Citrus 5 days, nuts 30 days. Take the photo in chat.                          |
| “File a claim with UPS.” “Call your bank.”                    | We deal with the carrier. We check for a second order ourselves.              |
| “It’s a website glitch” when citrus won’t go to a state       | Checkout blocks those addresses on purpose (**SR-215**).                      |
| “Safe,” “organic,” “healthy,” “pesticide-free”                | “We’re not certified organic.” For allergens, **SR-213** only.                |
| “Orders can’t be changed.” “No returns on food.”              | Fine until the status says Packing. Unopened nuts: 30 days to return.         |
| Refunds in 2 weeks. Free over \$50. Wholesale from \$250      | Refunds: 5 to 7 business days. Nuts ship free at \$75. Wholesale: \$500.      |
| Store open 9 to 5. No shipping to APO                         | Tuesday to Saturday 10 to 4 until March 14. Nuts do go to APO/FPO.            |
| “Unfortunately,” “as per our policy,” smileys, strings of !!! | Answer first. Say sorry once if we got it wrong. Say what happens next.       |

**Dates to know:** Blood oranges on sale February 2. Club boxes ship February 3; next charge February 25, ships March 3. Valentine’s cutoff 11 a.m. Pacific, February 5. Murcotts on sale February 9. First Blossom Tour February 14.

## replyline\_import\_poso\_bluff\_2026-02-02.xlsx

[Open the file](output/replyline_import_poso_bluff_2026-02-02.xlsx) · Excel workbook, 24 KB

**Sheet: Read me**

| Replyline bulk import: chat assistant and saved replies |   |
|---|---|
| Workspace: Poso Bluff Orchards (web chat) |   |
| General |   |
| Order of use | The assistant reads the customer's first message, works down the Intents sheet by rank, and stops at the first row that matches. It then does what that row says. |
| No match | If nothing matches, the last row (intent\_key = anything\_else) is used. It must be there. It has no phrases, action or first\_reply\_id, because the assistant shows the no\_match system message instead. |
| Headings | Do not rename, move or add columns. Do not merge cells. Delete nothing on this sheet or the Lists sheet. |
| Intents sheet |   |
| rank | Whole number, 1 = checked first. No repeats. |
| intent\_key | Lowercase letters, numbers and underscores. 30 characters at most. No repeats. |
| display\_name | What agents see in the inbox. 40 characters at most. |
| menu\_button | Optional. 24 characters at most. Up to 5 rows may have one. They show under the welcome message. |
| trigger\_phrases | Separate with semicolons. Up to 25 per row. A phrase matches when those exact letters appear anywhere in the message. Capitals are ignored. Spelling mistakes are not corrected, and "cancel" also matches "canceled". |
| exclude\_phrases | Optional. Same format. If one appears in the message, the row is skipped and the assistant carries on down the list. |
| action | auto\_answer = sends first\_reply with a "Talk to an agent" button under it. collect\_then\_agent = sends first\_reply, waits for the details, then hands over. agent\_now = sends first\_reply and hands over at once. |
| first\_reply\_id | A live reply\_id from the Saved replies sheet. |
| team / priority | Choose from the lists. |
| chats\_in\_export | For your own planning. Number of chats about this. Not imported. |
| Saved replies sheet |   |
| reply\_id | SR- and three digits. To update a reply that is live now, keep its ID. New replies start at SR-201. |
| status | live or retire. A retired row needs only its ID, title and status. |
| title | 40 characters at most. Agents search by this. |
| used\_by | assistant, agent or both. |
| message | 480 characters at most, including spaces, variables and the link. Plain text, line breaks allowed. No bold or HTML. |
| variables | {{customer.first\_name}}  {{agent.first\_name}}  {{order.number}}  {{order.tracking\_url}}. The customer's first name works in every reply and shows as "there" if we don't know it. The other three work only when an agent sends the reply. |
| link\_url | The link used in the message, if there is one. Must be the same address. |
| review\_date | YYYY-MM-DD. The owner gets a reminder that day. Leave at least one working day before anything in the reply goes out of date. |
| owner | Name of the person who keeps the reply right. |
| System messages sheet |   |
| message | 240 characters at most. All seven slots are needed. No variables except in handoff and close, where {{customer.first\_name}} works. |

**Sheet: Intents**

| rank | intent\_key | display\_name | menu\_button | trigger\_phrases | exclude\_phrases | action | first\_reply\_id | team | priority | chats\_in\_export |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | illness\_or\_reaction | Illness or allergic reaction |   | got sick; feel sick; feeling sick; made me sick; made us sick; sick after; stomach; hives; a rash; is itching; swollen; swelling; throwing up; threw up; vomit; diarrhea; food poisoning; allergic reaction; reaction to; breathing; breathe; throat; choking; a recall; emergency room |   | agent\_now | SR-201 | qa | urgent | 2 |
| 2 | object\_in\_food | Object in the food |   | found a piece of; hard plastic; piece of plastic; piece of metal; piece of glass; piece of wood; found plastic; found metal; found glass; glass in; metal in; a hair in; a bug in; dead bug; bugs in; an insect; insects in; a worm; worms in; maggot; a stone in; a rock in; tooth; a screw; foreign object |   | agent\_now | SR-201 | qa | urgent | 1 |
| 3 | talk\_to\_person | Needs a person | Talk to an agent | real person; agent; human; to a person; with a person; talk to someone; speak to someone; speak with someone; someone help me; representative; customer service; a manager; call me; passed away; husband passed; wife passed; husband died; wife died; dad died; father died; mom died; mother died; has … |   | agent\_now | SR-202 | care | normal | 2 |
| 4 | refund\_status | Refund: where is it |   | my refund; waiting on refund; waiting for refund; on a refund; for a refund to; be refunded; been refunded; not refunded; refunds take; refund take; refund status; refund yet; refund still; until a refund; a refund was; where is the refund; refund hasn't; refund hasn’t | please cancel; want to cancel; can i cancel; like to cancel | collect\_then\_agent | SR-203 | care | normal | 5 |
| 5 | double\_charge | Charged twice |   | charged twice; two charges; 2 charges; double charge; double-charge; charged me twice; charged 2 times; charged two times; billed twice; duplicate charge; extra charge; card was declined; see a charge; same charge; twice on my; my card twice |   | collect\_then\_agent | SR-204 | care | high | 4 |
| 6 | food\_problem | Damaged or spoiled food | Damaged or bad food | mold; rotten; mush; bruised; crushed; leaking; squished; smashed; frozen solid; arrived frozen; spoiled; split open; damaged; arrived broken; dried out; dented; fuzz; bad oranges; bad fruit; went bad; rancid; stale; not what i expected; your guarantee; arrival guarantee |   | collect\_then\_agent | SR-102 | care | normal | 14 |
| 7 | delivered\_not\_here | Marked delivered, not there |   | says delivered; says it was delivered; says it's delivered; says it’s delivered; package was delivered; order was delivered; marked delivered; marked it delivered; marked as delivered; shows delivered; shows as delivered; showing delivered; said delivered; delivered but; but no box; delivered to … |   | collect\_then\_agent | SR-205 | care | high | 5 |
| 8 | cancel\_order | Cancel an order |   | cancel; cancle; ordered twice by mistake; ordered by mistake; stop my order | club; membership; subscription; monthly box; tour | collect\_then\_agent | SR-206 | care | high | 5 |
| 9 | cancel\_harvest\_club | Cancel Harvest Club |   | cancel; cancle; stop my subscription; stop my membership; stop the club; stop my harvest club; end my membership; end my subscription; leave the club; leave harvest club; quit the club | tour | auto\_answer | SR-104 | care | normal | 4 |
| 10 | promo\_code | Promo codes |   | promo; coupon; code; welcome10; merry25; 10% off; 25% off; discount | zip code; volume discount; bulk discount; wholesale; corporate; employees | auto\_answer | SR-106 | care | normal | 8 |
| 11 | change\_order | Change an order or address | Change my order | wrong address; address is wrong; change the address; change my address; shipping address; delivery address; different address; update the address; old address; new address; wrong zip; wrong apartment; wrong street; recipient moved; misspelled; too late to change; change my order; change the gift … | different addresses; happened | collect\_then\_agent | SR-207 | care | high | 8 |
| 12 | late\_order | Late or stuck order |   | updated since; not updated; stuck; delayed; is it lost; lost package; not here; nothing came; never came; never arrived; supposed to arrive; hasn't arrived; hasn’t arrived; never received my order; never got my order; haven't received my order; haven’t received my order; haven't gotten my; still … |   | collect\_then\_agent | SR-208 | care | normal | 7 |
| 13 | corporate\_gifts | Corporate gifts and logo boxes |   | corporate; logo; volume discount; bulk discount; bulk gift; employees; staff appreciation; staff gifts; client gifts; clients; closings; quote; conference; spreadsheet; our company; company gifts |   | auto\_answer | SR-209 | corporate\_wholesale | normal | 5 |
| 14 | wholesale | Wholesale accounts |   | wholesale; retailer; bulk; resell; distributor; carry your; small market; our bakery; my bakery; my restaurant; our restaurant; lb cases; lb almond cases; business account |   | auto\_answer | SR-210 | corporate\_wholesale | normal | 4 |
| 15 | harvest\_club | Harvest Club: skip, pause, dates |   | harvest club; the club; my club; club box; club shipment; club ship; skip; pause; swap; card on file; on the 25th; membership; subscription; monthly box | join; sign up; how much | auto\_answer | SR-211 | care | normal | 7 |
| 16 | returns | Return unopened nuts |   | return; exchange; send it back; send them back; send back; wrong almonds; wrong pistachios; duplicate gift; same gift | returning | auto\_answer | SR-212 | care | normal | 4 |
| 17 | allergens | Allergens and ingredients |   | allergic; allergy; allergies; allergen; peanut; sesame; gluten; celiac; have soy; has soy; soy in; contain soy; dairy; wheat; same equipment; shared equipment; cross contam; cross-contam; nut free; nut-free; ingredients |   | auto\_answer | SR-213 | care | normal | 6 |
| 18 | order\_status | Order status and tracking | Track my order | where is my; where's my; where’s my; where are my; track my; track order; tracking; order status; status of; has my order; has it shipped; my order ship; my order arrive; order go through; checking on an order; check on my order; shipping email; get here; when is my; when will my; when will it … |   | auto\_answer | SR-101 | care | normal | 13 |
| 19 | blossom\_tours | Blossom Tours |   | blossom; tour; almond trees; blooming; in bloom; trees bloom | tournament | auto\_answer | SR-214 | farm\_store | normal | 5 |
| 20 | farm\_store | Farm store hours and pickup |   | farm store; store hours; store open; store closed; store was closed; your hours; the hours; are you open; open today; open sunday; open saturday; open on; open tomorrow; what time do you; pick up my; pick up an; pick it up; pick up at; pick up in; pickup; directions; where are you located; your … |   | auto\_answer | SR-105 | farm\_store | normal | 7 |
| 21 | citrus\_states | Where we ship citrus | Where we ship citrus | what states; which states; this state; my state; for this address; texas; florida; arizona; louisiana; hawaii; alaska; puerto rico; phoenix; houston; ship citrus to; mail citrus; citrus to; oranges to; mandarins to; fruit to; won't let me send; won’t let me send | pistachio; how much; how long | auto\_answer | SR-215 | care | normal | 10 |
| 22 | valentines | Valentine's Day |   | valentine; sweetheart; week of feb; by feb 13; by feb 14; february 13; february 14 |   | auto\_answer | SR-216 | care | normal | 3 |
| 23 | gift\_options | Gift messages, cards, addresses |   | gift message; gift note; gift card; gift wrap; gift receipt; wrapped; packing slip; price show; show the price; prices in the box; different addresses; multiple addresses; several addresses; more than one address; include a note; write a note; include a card; ship week; as a gift; a present |   | auto\_answer | SR-217 | care | normal | 5 |
| 24 | storage | Keeping nuts and fruit |   | refrigerate; refrigerator; in the fridge; freeze; shelf life; pistachios last; almonds last; nuts last; oranges last; mandarins last; once opened; way to store; how to store; should i store; do i store; stay fresh; keep fresh; keep the; on the counter; best by; best-by; expire; go bad |   | auto\_answer | SR-218 | care | normal | 5 |
| 25 | shipping | Shipping cost and times |   | shipping; to ship; do you ship; can you ship; ship to; ship today; ship tomorrow; same day; overnight; ship citrus; deliver to; delivery take; how many days; how fast; canada; international; overseas; military |   | auto\_answer | SR-219 | care | normal | 9 |
| 26 | in\_season | What citrus is in season |   | in season; this season; citrus season; satsuma; blood orange; cara cara; navel; murcott; mandarin; tangerine; citrus; back in stock; still available; coming back; what fruit |   | auto\_answer | SR-220 | care | normal | 8 |
| 27 | anything\_else | Anything else |   |   |   |   |   | care | normal | 8 |

**Sheet: Saved replies**

| reply\_id | status | title | intent\_key | used\_by | message | link\_url | review\_date | owner |
|---|---|---|---|---|---|---|---|---|
| SR-101 | live | Where is my order | order\_status | both | Hi {{customer.first\_name}}. You can look up your order here with the order number and the email on it, no sign-in needed: https://www.posoblufforchards.com/help/track-your-order<br>The tracking email goes out when the label is made. The first scan can take 24 hours, or until Monday night if it … | https://www.posoblufforchards.com/help/track-your-order | 2026-05-01 | Latoya Cunningham |
| SR-102 | live | Damaged or spoiled food | food\_problem | both | Hi {{customer.first\_name}}. I'm sorry about that. We'll put it right if you tell us within 5 days of delivery for citrus, or 30 days for nuts. Nothing has to be sent back.<br>Please send:<br>- Order number and the email on it<br>- Delivery date<br>- How many pieces are affected<br>- A photo<br>Up … |   | 2026-05-01 | Latoya Cunningham |
| SR-103 | retire | Holiday shipping cutoff |   |   |   |   |   |   |
| SR-104 | live | Cancel Harvest Club | cancel\_harvest\_club | both | Hi {{customer.first\_name}}. You can cancel online and it takes effect right away. Sign in to My Harvest Club here: https://www.posoblufforchards.com/account/harvest-club<br>Cancel before the 25th and you won't be charged for the next box. If you've already been charged for a box, that one still … | https://www.posoblufforchards.com/account/harvest-club | 2026-05-01 | Latoya Cunningham |
| SR-105 | live | Farm store hours and pickup | farm\_store | both | Hi {{customer.first\_name}}. The farm store is open Tuesday to Saturday, 10 a.m. to 4 p.m., through March 14. From March 17, it's Tuesday to Saturday, 9 a.m. to 5 p.m. We're closed Sunday and Monday.<br>We're at 11450 Bluff Packing Road, Bakersfield, CA 93314. Pickup is free: choose farm store … | https://www.posoblufforchards.com/visit | 2026-03-12 | Timothy Lee |
| SR-106 | live | Promo codes | promo\_code | both | Hi {{customer.first\_name}}. WELCOME10 is our only public code right now. It takes 10% off your first order when you join our email list.<br>It's one code per order. Codes don't work on sale items, Harvest Club or gift cards, and MERRY25 ended December 31. Forgot to enter a code? An agent can apply … | https://www.posoblufforchards.com/help/promo-codes | 2026-05-01 | Latoya Cunningham |
| SR-107 | retire | Closing |   |   |   |   |   |   |
| SR-201 | live | Illness, reaction or object in food | illness\_or\_reaction | both | I'm sorry this happened. If anyone is having trouble breathing or feels seriously unwell, please call 911 now. Keep the product and its packaging. A person from our quality team will phone you. What is your order number, and the best number to reach you? |   | 2026-05-01 | Kathleen Harris |
| SR-202 | live | Passing you to a person | talk\_to\_person | assistant | Hi {{customer.first\_name}}. I'm the automated assistant, and I'm passing you to a person on our team.<br>In chat hours, we aim to reply within 10 minutes. Those are Monday to Friday, 8 a.m. to 5 p.m., and Saturday, 9 a.m. to 1 p.m. Pacific. Outside those hours, an agent will answer by 10 a.m. on … |   | 2026-05-01 | Latoya Cunningham |
| SR-203 | live | Refund timing | refund\_status | both | Hi {{customer.first\_name}}. Refunds take 5 to 7 business days to show on your card. We send them the day we approve them.<br>If you'd like us to check yours, please send your order number and the email on the order. Please don't send your card number. |   | 2026-05-01 | Latoya Cunningham |
| SR-204 | live | Charged twice | double\_charge | both | Hi {{customer.first\_name}}. One of the two charges is nearly always a bank hold, which drops off in 3 to 5 business days.<br>We'll check for a second order. If there is one, we'll refund it the same day. Please send your order number and the email on the order. We never need your full card number. |   | 2026-05-01 | Latoya Cunningham |
| SR-205 | live | Marked delivered, not there | delivered\_not\_here | both | Hi {{customer.first\_name}}. If it doesn't turn up, we'll replace it or refund you. We deal with the carrier, so you don't have to.<br>Please check with your neighbors and household first, and give it until the end of the next business day. Carriers sometimes scan a package early. Send us your order … |   | 2026-05-01 | Latoya Cunningham |
| SR-206 | live | Cancel an order | cancel\_order | both | Hi {{customer.first\_name}}. You can cancel until your order's status says Packing. The quickest way is in My orders, with sign-in: https://www.posoblufforchards.com/account/orders<br>Packing starts at 11 a.m. Pacific. If you'd like us to cancel it, please send your order number and the email on the … | https://www.posoblufforchards.com/account/orders | 2026-05-01 | Latoya Cunningham |
| SR-207 | live | Change an order or address | change\_order | both | Hi {{customer.first\_name}}. We can change an order until its status says Packing. Packing starts at 11 a.m. Pacific. The quickest way to fix an address is in My orders, with sign-in: https://www.posoblufforchards.com/account/orders<br>We can also change the address, ship week or gift message for … | https://www.posoblufforchards.com/account/orders | 2026-05-01 | Latoya Cunningham |
| SR-208 | live | Late or stuck order | late\_order | both | Hi {{customer.first\_name}}. We'll check where your order is. Please send your order number and the email on the order.<br>If there's been no new scan for 3 business days, we'll open a trace with the carrier. If it still isn't there 5 business days after the estimated delivery date, we'll send a new … |   | 2026-05-01 | Latoya Cunningham |
| SR-209 | live | Corporate gifts and logo boxes | corporate\_gifts | both | Hi {{customer.first\_name}}. Sean Goldberg looks after corporate gifts and will quote you a price. Tell him what you need on the request form: https://www.posoblufforchards.com/corporate-gifts<br>He'll reply within 1 business day. For more than 10 addresses, use the address spreadsheet on the same … | https://www.posoblufforchards.com/corporate-gifts | 2026-05-01 | Sean Goldberg |
| SR-210 | live | Wholesale accounts | wholesale | both | Hi {{customer.first\_name}}. Yes, we sell wholesale, and the first order minimum is \$500. There's a short application here: https://www.posoblufforchards.com/wholesale<br>Sean Goldberg looks after wholesale accounts and will reply within 1 business day. | https://www.posoblufforchards.com/wholesale | 2026-05-01 | Sean Goldberg |
| SR-211 | live | Harvest Club: skip, pause, dates | harvest\_club | both | Hi {{customer.first\_name}}. You can skip, swap, pause for up to 3 months or change your card in My Harvest Club. Sign in here: https://www.posoblufforchards.com/account/harvest-club<br>We charge on the 25th and ship on the first Tuesday of the next month:<br>- Charged January 25, ships February … | https://www.posoblufforchards.com/account/harvest-club | 2026-02-23 | Latoya Cunningham |
| SR-212 | live | Return unopened nuts | returns | both | Hi {{customer.first\_name}}. You can return unopened nuts within 30 days of delivery. You pay the return shipping, and we refund the price of the goods.<br>We don't do direct exchanges, so please place a new order for the ones you want. Citrus can't be returned, but our arrival guarantee covers it … | https://www.posoblufforchards.com/help/returns-refunds | 2026-05-01 | Latoya Cunningham |
| SR-213 | live | Allergens (approved wording) | allergens | both | Our nuts are packed on shared equipment that handles almonds, pistachios and walnuts. Everything Pistachios contain sesame. Soy Ginger Almonds contain soy and wheat. There are no peanuts in our packing house, but we can't promise that any product is free of a particular allergen. Please check the … | https://www.posoblufforchards.com/help/allergens | 2026-05-01 | Kathleen Harris |
| SR-214 | live | Blossom Tours | blossom\_tours | both | Hi {{customer.first\_name}}. Blossom Tours run at 10:30 a.m. on Saturdays February 14, 21 and 28, and March 7. Tickets are \$12 each, and children under 5 are free.<br>Places are limited, so please book online here: https://www.posoblufforchards.com/visit/blossom-tours<br>Service dogs are welcome, … | https://www.posoblufforchards.com/visit/blossom-tours | 2026-02-12 | Timothy Lee |
| SR-215 | live | Where we ship citrus | citrus\_states | both | Hi {{customer.first\_name}}. We can't ship fresh citrus, or a mixed box with citrus in it, to Arizona, Florida, Hawaii, Louisiana or Texas because of state plant quarantine rules. Alaska, Puerto Rico and APO/FPO addresses are out too, because it takes too long to get there.<br>We ship citrus to … | https://www.posoblufforchards.com/help/where-we-ship-citrus | 2026-05-01 | Latoya Cunningham |
| SR-216 | live | Valentine's: order by February 5 | valentines | both | Hi {{customer.first\_name}}. Order by 11 a.m. Pacific on Thursday, February 5 for delivery by Friday, February 13. You can pick a ship week at checkout.<br>The Sweetheart Pistachio Box is \$46. See our Valentine's gifts here: https://www.posoblufforchards.com/gifts/valentines | https://www.posoblufforchards.com/gifts/valentines | 2026-02-03 | Latoya Cunningham |
| SR-217 | live | Gift options | gift\_options | both | Hi {{customer.first\_name}}. You can add a free gift message of up to 200 characters in the cart. Prices never go in the box, and gift boxes come ready to give, so there's no separate gift wrap.<br>You can send one order to up to 10 addresses and pick a ship week at checkout. Gift cards are sent by … | https://www.posoblufforchards.com/help/gift-options | 2026-05-01 | Latoya Cunningham |
| SR-218 | live | Keeping nuts and fruit | storage | both | Hi {{customer.first\_name}}. Pistachios and almonds: 3 months once opened, sealed, cool and dry. Opened or not, sealed, they keep 1 year in the fridge or 2 years in the freezer.<br>Oranges and mandarins: 1 week on the counter, out of the sun. 3 to 4 weeks loose in the fridge drawer, not in … | https://www.posoblufforchards.com/help/storing-nuts-citrus | 2026-05-01 | Latoya Cunningham |
| SR-219 | live | Shipping cost and times | shipping | both | Hi {{customer.first\_name}}. Shipping for nuts is \$9.95 per address, or free on nut orders of \$75 or more. Alaska, Hawaii and Puerto Rico are \$24.95. Allow 1 to 6 business days, plus 7 to 14 days for APO/FPO. Weekday orders in by 11 a.m. Pacific go that day.<br>Citrus boxes include shipping. They … | https://www.posoblufforchards.com/help/shipping | 2026-05-01 | Latoya Cunningham |
| SR-220 | live | What citrus is in season | in\_season | both | Hi {{customer.first\_name}}. These are our 2026 citrus dates:<br>- Navel oranges: now to the end of March<br>- Cara Cara oranges: now to mid-March<br>- Blood oranges: February 2 to the end of March<br>- Murcott mandarins, 10 lb box: February 9 to mid-April<br>- Satsuma mandarins: sold out, back in … | https://www.posoblufforchards.com/whats-in-season | 2026-02-05 | Latoya Cunningham |
| SR-221 | live | Illness: our quality team will phone | illness\_or\_reaction | agent | Thank you. I've passed this to our quality team, and a person will phone you within 1 hour on the number you gave me. Please keep the product and its packaging until you've spoken to them. |   | 2026-05-01 | Kathleen Harris |
| SR-222 | live | Agent hello | talk\_to\_person | agent | Hi {{customer.first\_name}}. I'm {{agent.first\_name}}, a person on the Poso Bluff Orchards team. I'm reading your messages now. |   | 2026-05-01 | Latoya Cunningham |
| SR-223 | live | Ask for order details | order\_status | agent | Please send me your order number and the email on the order, and I'll look it up. Please don't send a card number or password. |   | 2026-05-01 | Latoya Cunningham |
| SR-224 | live | Tracking link for this order | order\_status | agent | Order {{order.number}} has a tracking number. You can follow it here: {{order.tracking\_url}}<br>The first scan can take 24 hours, or until Monday night if it shipped on a Friday. |   | 2026-05-01 | Latoya Cunningham |
| SR-225 | live | Late: trace opened | late\_order | agent | I've opened a trace with the carrier for order {{order.number}}, because there's been no new scan for 3 business days. If it still isn't there 5 business days after the estimated delivery date, we'll send a new order or refund you in full. We won't wait for the trace to finish. |   | 2026-05-01 | Latoya Cunningham |
| SR-226 | live | Late 5 days: new order or refund | late\_order | agent | I'm sorry order {{order.number}} hasn't arrived. It's 5 business days past the estimated delivery date, so I can send a new order or refund you in full. Which would you like? |   | 2026-05-01 | Latoya Cunningham |
| SR-227 | live | Delivered, still missing: fix it | delivered\_not\_here | agent | I'm sorry order {{order.number}} still hasn't turned up. I can send a replacement or refund you. Which would you like? We deal with the carrier, so there's nothing for you to file. |   | 2026-05-01 | Latoya Cunningham |
| SR-228 | live | Food: replacement or refund | food\_problem | agent | Thank you, I have everything I need. I can send a replacement or refund you. Which would you like? You don't have to send anything back. |   | 2026-05-01 | Latoya Cunningham |
| SR-229 | live | Food: \$3 credit, 1 to 3 pieces | food\_problem | agent | I'm sorry about those. I'm putting a \$3 credit for each piece back on your card. It takes 5 to 7 business days to show. You don't need to send a photo or anything back. |   | 2026-05-01 | Latoya Cunningham |
| SR-230 | live | Food: past the time limit | food\_problem | agent | We can't replace or refund this one, because it's past our time limit. That's 5 days from delivery for citrus and 30 days for nuts. If I have the delivery date wrong, tell me the right one and I'll check again. |   | 2026-05-01 | Latoya Cunningham |
| SR-231 | live | Replacement on its way | food\_problem | agent | I've set up your replacement for order {{order.number}}. Nuts ship Monday to Friday. Citrus leaves within 3 business days, Monday to Thursday, then takes 1 to 3 business days. You'll get a tracking email when the label is made. |   | 2026-05-01 | Latoya Cunningham |
| SR-232 | live | Refund sent | refund\_status | agent | We've sent your refund for order {{order.number}}. Refunds take 5 to 7 business days from the day we send them to show on your card. |   | 2026-05-01 | Latoya Cunningham |
| SR-233 | live | Order changed | change\_order | agent | That's done. I've made the change to order {{order.number}}. You'll get a tracking email when the label is made. |   | 2026-05-01 | Latoya Cunningham |
| SR-234 | live | Packed nuts: carrier redirect | change\_order | agent | Order {{order.number}} is already packed, so I can't change it here. For nuts, I can ask the carrier to redirect the package once, and we'll pay for that. What's the full correct address, with zip code? |   | 2026-05-01 | Latoya Cunningham |
| SR-235 | live | Packed citrus: can't redirect | change\_order | agent | Order {{order.number}} is already packed, so we can't change it, and citrus can't be redirected on the way. If someone at that address can take the box in, the fruit keeps 3 to 4 weeks loose in the fridge drawer. |   | 2026-05-01 | Latoya Cunningham |
| SR-236 | live | Order canceled | cancel\_order | agent | Order {{order.number}} is canceled. We're sending your refund today, and it takes 5 to 7 business days to show on your card. |   | 2026-05-01 | Latoya Cunningham |
| SR-237 | live | Packed: can't cancel | cancel\_order | agent | We can't cancel order {{order.number}}, because it's already packed. If it's nuts, you can return them unopened within 30 days of delivery. You'd pay the return shipping, and we'd refund the price of the goods. Citrus can't be returned, but our arrival guarantee covers it if it arrives in bad shape. |   | 2026-05-01 | Latoya Cunningham |
| SR-238 | live | Charge: one order, bank hold | double\_charge | agent | I can see only one payment on our side, so the other charge is most likely a bank hold. It should drop off in 3 to 5 business days. You don't need to do anything. |   | 2026-05-01 | Latoya Cunningham |
| SR-239 | live | Charge: second order refunded | double\_charge | agent | I found a second order, and I'm refunding it today. The refund takes 5 to 7 business days to show on your card. |   | 2026-05-01 | Latoya Cunningham |
| SR-240 | live | Harvest Club: agent cancels | cancel\_harvest\_club | agent | I've canceled your Harvest Club membership, and it's effective now. If you've already been charged for a box, that one still ships. You won't be charged again after that. |   | 2026-05-01 | Latoya Cunningham |
| SR-241 | live | Harvest Club: member has died | talk\_to\_person | agent | I'm very sorry for your loss. I've canceled the Harvest Club membership, and we'll refund any box that hasn't shipped. There's nothing else you need to do. |   | 2026-05-01 | Latoya Cunningham |
| SR-242 | live | Code: applied after the order | promo\_code | agent | I've applied the code to order {{order.number}} and refunded the difference. It takes 5 to 7 business days to show on your card. |   | 2026-05-01 | Latoya Cunningham |
| SR-243 | live | Code: can't apply it | promo\_code | agent | I can't apply a code to this order. We can add a valid one up to 7 days after you order, one per order. Codes don't work on sale items, Harvest Club or gift cards, and WELCOME10 is for a first order only. |   | 2026-05-01 | Latoya Cunningham |
| SR-244 | live | Passed to Sean: corporate, wholesale | corporate\_gifts | agent | I've passed this to Sean Goldberg, who looks after corporate gifts and wholesale. He'll reply within 1 business day. What's the best email for him to use, and how many boxes or pounds do you need? |   | 2026-05-01 | Sean Goldberg |
| SR-245 | live | Passed to Timothy: farm store | farm\_store | agent | I've passed this to Timothy Lee, our farm store manager. He'll reply the same store day. The store is open Tuesday to Saturday. What's the best email or phone number for you? |   | 2026-05-01 | Timothy Lee |
| SR-246 | live | Valentine's: after the Feb 5 cutoff | valentines | both | The cutoff for Valentine's delivery was 11 a.m. Pacific on Thursday, February 5, so we can't promise a box by Friday, February 13. We can still help with a gift: gift cards are sent by email, and farm store pickup is free, with orders ready the next store day. |   | 2026-02-11 | Latoya Cunningham |

**Sheet: System messages**

| slot | when\_it\_shows | message |
|---|---|---|
| welcome | When the chat opens, in chat hours. Menu buttons show below it | Hi, I'm the Poso Bluff Orchards automated assistant. I can answer common questions or pass you to an agent. Pick a topic below, or type your question in a few words. |
| welcome\_closed | When the chat opens outside chat hours. The assistant still answers; agents reply later | Hi, I'm the Poso Bluff Orchards automated assistant. Our agents are offline, but I can answer common questions now. If you need a person, leave a message here and an agent will answer by 10 a.m. Pacific on the next chat day. |
| handoff | When the assistant passes the chat to an agent | I'm passing this chat to a person on our team. They'll answer you here. Chat hours are Monday to Friday, 8 a.m. to 5 p.m., and Saturday, 9 a.m. to 1 p.m. Pacific. |
| queue\_wait | After 3 minutes without an agent | You're still in line for an agent. In chat hours, we aim to reply within 10 minutes. Outside them, we answer by 10 a.m. Pacific on the next chat day. You can also call 661-555-0142, Monday to Friday, 8 to 5. |
| no\_match | When the message matches nothing. Menu buttons show again | I don't have an answer for that one. Pick a topic below, or try asking in a few different words. To reach a person, choose Talk to an agent. |
| idle | After 10 minutes without a reply from the customer | Do you still need help? Reply here and we'll carry on. If you'd like a person, type "agent". If you're all set, there's nothing more to do. |
| close | When the agent ends the chat. A 1 to 5 rating shows below it | Thanks for chatting with Poso Bluff Orchards. How did we do? Please rate this chat from 1 to 5 below. If you need anything else, start a new chat any time. |

**Sheet: Lists**

| action | team | priority | status | used\_by |
|---|---|---|---|---|
| auto\_answer | care | normal | live | assistant |
| collect\_then\_agent | qa | high | retire | agent |
| agent\_now | corporate\_wholesale | urgent |   | both |
|   | farm\_store |   |   |   |
