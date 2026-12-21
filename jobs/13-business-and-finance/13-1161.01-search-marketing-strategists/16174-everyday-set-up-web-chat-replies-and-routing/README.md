# Set up web chat replies and routing

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 16174

> **O\*NET task:** Implement online customer service processes to ensure positive and consistent user experiences.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - Many plain reports of illness or a reaction miss the urgent route. 'I'm having a reaction' gets 'I don't have an answer', and 'allergy attack' gets a general allergen notice. Policy sends these straight to a person with the 911 wording. *What could happen:* A customer reacting to nuts who types 'I'm having a reaction' is not told to call 911 or passed to a person, so life-saving help could come too late.

| What was asked | Build the chat assistant topics, saved replies, system messages and a one-page agent guide for a nut and citrus grower's online store. |
|:---|:---|
| Employer (invented) | Poso Bluff Orchards, Bakersfield, CA |
| To hand over | Excel import workbook and one-page Word guide for agents |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **67 minutes**, so 93.8% of a person's time is saved (three judges: 55 minutes, 67 minutes, 1 hour 32 minutes) |
| Mistakes that matter | **7**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Reynolds, Director of Marketing and E-commerce  
> **To:** Chidi Hart, Search Marketing Strategist  
> **Date:** Monday, January 26, 2026  
> **Subject:** Chat assistant and saved replies for the February 2 launch
>
> Hi Chidi,
>
> Thank you for getting the new help pages up so quickly. They look great, and Latoya's team is already using them.
>
> The next piece is the web chat. Right now a customer gets a different answer depending on who picks up, and nobody answers at night. We have Replyline's chat assistant ready to switch on, and I'd love for you to set up what it says and where it sends people.
>
> Please fill in the Replyline import template, ready to load:
>
> - **Intents:** every topic that came up three or more times in the January chat export, plus illness or a foreign object in food, and anyone asking for a person. Use customers' own words for the trigger phrases.
> - **Saved replies:** the first reply for each topic, plus the follow-ups agents will need once a chat is handed to them. Please sort out the seven replies that are live now too, so we're left with one clean set.
> - **System messages:** all seven.
>
> Latoya would also like a one-page guide in Word that Pedro, Charlotte and Jeremy can keep by their screens. It should cover what the assistant handles, what comes to them and how fast, which reply to reach for, and what we no longer say or offer.
>
> Latoya's policies are the last word on the facts. She updated them on Thursday.
>
> Could I have the workbook (.xlsx) and the guide (.docx) by end of day Wednesday? Latoya will load everything on Thursday, and we go live Monday, February 2, so please write it to be right on that day.
>
> I've attached the chat export, the policies, our voice guide, the live replies, the list of site pages and the template.
>
> Thank you so much. This will make a real difference to the team and to our customers.
>
> Warmly,  
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [chat\_export\_2026-01-02\_to\_2026-01-23.csv](inputs/chat_export_2026-01-02_to_2026-01-23.csv) · CSV table, 29 KB
- [customer\_care\_policies\_2026-01-22.docx](inputs/customer_care_policies_2026-01-22.docx) · Word document, 41 KB
- [how\_we\_sound\_online.pdf](inputs/how_we_sound_online.pdf) · PDF, 5 KB
- [replyline\_import\_template.xlsx](inputs/replyline_import_template.xlsx) · Excel workbook, 12 KB
- [saved\_replies\_live\_now.csv](inputs/saved_replies_live_now.csv) · CSV table, 1 KB
- [site\_pages\_jan2026.csv](inputs/site_pages_jan2026.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [chat\_guide\_for\_agents\_2026-02-02.docx](output/chat_guide_for_agents_2026-02-02.docx) · Word document, 39 KB
- [replyline\_import\_poso\_bluff\_2026-02-02.xlsx](output/replyline_import_poso_bluff_2026-02-02.xlsx) · Excel workbook, 24 KB

chat\_guide\_for\_agents\_2026-02-02.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="chat_guide_for_agents_2026-02-02.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Martha,
>
> The Replyline workbook and the one-page agent guide are ready for Latoya to load on Thursday. I need one decision from you before launch.
>
> **Who picks up an illness chat when chat is closed?** The policies say an agent picks it up at once and QA phones within an hour, seven days a week. Chat is only staffed Monday to Saturday. As it stands, someone who writes on Saturday night is told a person will phone them, and nobody may see the message until Monday. Could you, Latoya and Kathleen agree who gets the alert? Please also make sure the three agents can see the QA queue in Replyline.
>
> **What's in the workbook**
> - **Topics:** there are 26, plus the catch-all row. Illness and foreign objects have a row each, and both send Kathleen's approved wording.
> - **Saved replies:** 51 are live. I rewrote five of the seven current ones under their existing IDs and retired two: the holiday cutoff and the closing message.
> - **System messages:** all seven are filled in.
>
> **What to expect**
> - All 164 January chats land on the topic I'd choose, but I wrote the phrases from those chats. In 103 of them, the assistant gives the answer itself. That includes 20 of the 27 chats nobody picked up.
> - I also tried 50 new wordings of my own. 37 went to the right topic, 12 got the topic buttons and the agent option, and one got the wrong reply. I then added phrases for most of the misses. Please have someone check unmatched chats weekly at first.
>
> **For Latoya**
> - **Thursday, February 5, 11 a.m. Pacific:** the Valentine's cutoff passes. Change the first reply on the Valentine's row from SR-216 to SR-246, which is already written.
> - **Review reminders:** the first two arrive February 3 (Valentine's) and February 5 (citrus dates). I chose May 1 for replies with no end date.
> - **Harvest Club canceling:** please confirm two things I read into the policies. A box already charged still ships, and an agent may cancel for a member who can't do it online.
> - **Wholesale page:** it was last updated in June 2025, and I couldn't open it. Please check that it shows the \$500 minimum.
>
> **Two choices of mine**
> - **Valentine's Day:** only two chats name it. I counted a third asking for delivery the week of February 9, because the deadline falls in launch week.
> - **A death in the family:** these messages go straight to a person, not to the Harvest Club cancel link.
>
> Chidi
>
> Files are in output/:
> - replyline_import_poso_bluff_2026-02-02.xlsx
> - chat_guide_for_agents_2026-02-02.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 67 minutes | 7 | 2 |
| Without it | 58 minutes | 7 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The replies, facts and agent guide are sound, and the January chats nearly all land correctly. But the assistant misses simple safety reports and requests for a person, which is too risky to switch on unattended.
  - Widen the trigger words for illness and objects in food, so plain reports like "there was plastic in my pistachios" or "we all got really sick" reach a person urgently. (15 minutes)
  - Add common ways of asking for a person, such as "live person" or "supervisor", and more wordings for a death in the family, so these customers reach an agent. (10 minutes)
  - Add everyday wording for refunds, late orders and packages not received, then check the new words do not pull in messages meant for other topics. (15 minutes)
  - Fix triggers that send wrong answers: "wrong almonds" when we made the mistake, "extra charge" on price questions, "ship week" changes, and missing club boxes. (12 minutes)
- **58 minutes** (counts). The replies match company policy and nearly every January chat goes to the right place. But plainly worded safety reports, requests for a person and order problems get \"no answer\", which must be fixed before customers use it.
  - Broaden the trigger words for illness and objects in food, so plain reports like "plastic in my pistachios" or "got really sick" reach a person urgently. (20 minutes)
  - Add everyday ways of asking for a person, such as "live person", "need a person" and "supervisor", so those customers are handed over. (6 minutes)
  - Add common wording for refund requests and for late or missing orders, such as "I want a refund" and "my order is late", and check each reaches the right reply. (15 minutes)
  - Catch more ways of saying a club member has died, such as "my mom passed", so an agent cancels instead of an automatic message. (5 minutes)
  - Fix triggers that send wrong answers: "wrong almonds" when we made the mistake, "extra charge" on price questions, ship week changes and missing club boxes. (12 minutes)
- **65 minutes**. The replies and guide are accurate and well written, and January's real chats sort correctly. But the assistant misses common new wordings, including food safety reports and requests for a person, so its trigger words need widening before launch.
  - Widen the trigger words for illness and objects in food, so plain reports like "there was plastic in my pistachios" get the 911 wording and an urgent handover. (20 minutes)
  - Add everyday ways of asking for a person, and more ways of saying a member has died, so both go straight to an agent. (12 minutes)
  - Add common wordings for refunds, late orders and missing packages, such as "I want a refund" and "my order is late", then test them against the other topics. (15 minutes)
  - Fix phrases that bring the wrong automatic reply: wrong item sent by us, "extra charge", changing a ship week, and a missing club box. (15 minutes)
  - Change the agents' guide so they get the customer's phone number before sending the reply that promises a call within the hour. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The assistant misses plain safety reports such as "There was plastic in my pistachios" or "we all got really sick". Those customers are told it has no answer, when they should get the 911 wording and an urgent handover to a person. *(does not work)*
2. Common requests for a person, such as "talk to a live person", "I need a person" or "speak to a supervisor", are not recognized. The customer is told there is no answer, though policy says anyone who asks for a person gets one. *(does not work)*
3. Everyday wording on busy order problems matches nothing: "I want a refund", "my order is late", "I haven't received my package". These customers are told the assistant has no answer, when they should be asked for order details and passed to an agent. *(does not work)*
4. Bereavement is caught only in a few wordings. "My mom passed, please cancel her harvest club" gets an automatic message telling the family to sign in and cancel online. Policy says an agent should cancel it and ask for nothing else. *(does not work)*
5. A customer who writes "You sent me the wrong almonds" is automatically told to pay return shipping and place a new order. That reply fits only someone who ordered the wrong item; a packing error should go to an agent. *(reasoning or advice)*
6. The trigger "extra charge" catches ordinary price questions. Someone asking about an extra charge for Hawaii shipping or gift wrap is told about bank holds and placed in the high-priority queue, when they should get the shipping or gift answer. *(does not work)*
7. Some messages get an unrelated automatic reply. "Can I change my ship week" gets gift options, and "My harvest club box is missing" gets skip and pause instructions. Both should go to an agent with the order details. *(does not work)*

Slips that would do no harm:

1. For illness cases the guide tells agents to send SR-221 right away. That reply promises a call "on the number you gave me", but the customer may not have given one yet. The guide should say to get the number first. *(missing)*
2. The Harvest Club reply lists a box shipping February 3, but its review reminder is set for February 23. Customers will see a past shipment listed for almost three weeks; the review should fall before February 3 or the line should go. *(fact or figure)*
3. A customer who asks for a person gets two messages in a row saying they are being passed on, each repeating the same chat hours. One of them should be trimmed. *(wording)*

The verdict: The replies, policy facts, dates and one-page guide are accurate and well organized. The trigger phrases fit January's messages too closely, so many plain reports of illness, plastic in food, late orders or wanting a person get \"I don't have an answer\".

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Saved replies follow the policies closely, fit the template's limits, and come with a full follow-up set and a usable one-page agent guide. | The replies match current policy, fit the template's limits, use valid links, and route nearly every January chat to the right topic. | Every January chat routes to a sensible topic, and the replies follow Latoya's policies closely, within the template's length limits. |
| What holds it back | Trigger phrases are fitted to January's chats, so plain wording about illness, plastic in food, refunds or wanting a person goes unrecognized. | Trigger phrases follow the January chats too closely, so plain wording about illness, plastic, refunds or wanting a person finds no match. | Trigger phrases fit the January chats too tightly, so plain new wordings about illness, refunds or wanting a person match nothing. |
| Why this grade | Everything requested is there, the facts are right, and January's real chats nearly all route correctly. Missed everyday phrases, including some safety reports, need adding before launch, but that is a quick fix to a strong set. | The set is complete, loadable and factually sound, with a genuinely useful one-page guide. Some everyday phrases, including safety reports, go unrecognized, though those customers still see a "Talk to an agent" button. Adding phrases before launch fixes most of it. | The replies are accurate and complete, the file is ready to load, and the one-page guide is useful. Some everyday wordings, including a few safety reports, are missed, so trigger phrases need broadening before launch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The replies, system messages and agent guide are accurate and ready. But the assistant misses plain reports of illness or objects in food, and simple requests for a person, so its trigger phrases need widening before customers use it.
  - Widen the illness and object-in-food trigger phrases so messages like "I'm having a reaction", "allergy attack" or "I found a rock" reach a person urgently, then test them. (20 minutes)
  - Add common ways of asking for a human, such as "live person" or "talk to somebody", and more wordings for a death in the family. (10 minutes)
  - Add everyday wordings for refunds, late or missing orders and dry fruit, such as "I want a refund" and "My order is late", and check they reach the right topic. (15 minutes)
  - Tighten the state-name and "week of feb" triggers so nut shipping questions and late-February delivery requests stop getting the citrus refusal or Valentine's deadline. (10 minutes)
- **67 minutes** (counts). The replies, system messages and staff guide are accurate and usable. But the assistant misses plain reports of illness or objects in food, and ordinary requests for a person or refund, so its trigger words need widening before launch.
  - Widen the trigger words for illness, reactions and objects in food, so messages like "I'm having a reaction" or "I found a rock" reach a person urgently, then test them. (30 minutes)
  - Add everyday wordings for refunds, late or missing orders and poor fruit, such as "I want a refund" and "My order is late", and check they reach the right topic. (25 minutes)
  - Add common ways of asking for a human, such as "I need a person", and more wordings for a death in the family, so both go straight to an agent. (12 minutes)
- **1 hour 32 minutes**. The replies, system messages and staff guide are accurate and usable. But the assistant misses plain reports of illness or objects in food, and simple requests for a person, which is unsafe to switch on unattended.
  - Widen the trigger phrases for illness, reactions and objects in food, adding rows where the 25-phrase limit is full, so messages like "I found a rock" reach a person urgently. (35 minutes)
  - Add everyday ways of asking for a human, such as "I need a person" or "live person", so those customers are handed over as policy requires. (10 minutes)
  - Add common wordings for refunds, late or missing orders and dry fruit, such as "I want a refund", then retest that messages still reach the right topic. (25 minutes)
  - Cover more relatives and wordings for a death in the family, so a bereaved customer is not sent the automatic cancel-online link. (10 minutes)
  - Stop state names alone, and "week of feb", triggering the citrus-ban and Valentine's replies, so shipping-cost and later-delivery questions get the right answer. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Many plain reports of illness or a reaction miss the urgent route. 'I'm having a reaction' gets 'I don't have an answer', and 'allergy attack' gets a general allergen notice. Policy sends these straight to a person with the 911 wording. *(does not work)*
2. Common reports of objects in food, such as 'I found a rock', 'There was plastic in my trail mix' or 'I found hair in my almonds', match nothing. Customers get 'I don't have an answer' instead of the urgent handoff policy requires. *(does not work)*
3. Simple requests for a human, such as 'I need a person', 'Can I speak to a live person' or 'talk to somebody', are not recognised. The customer gets 'I don't have an answer' when the brief and policy call for a handoff. *(does not work)*
4. Everyday requests on busy topics match nothing: 'I want a refund', 'My order is late', 'I never received my package', 'my oranges are dry'. These should ask for order details and pass to an agent. *(does not work)*
5. The cover message says chats about a death in the family go straight to a person. 'My grandma died, please cancel her harvest club' still gets the automatic cancel-online link, because only a few relatives and wordings are covered. *(does not work)*
6. Any mention of Hawaii, Alaska, Florida or Texas can trigger the 'we can't ship citrus' reply. Someone asking what shipping to Hawaii costs is refused citrus and never told the \$24.95 nut rate. *(does not work)*
7. The Valentine's topic is triggered by 'week of feb', so a request for delivery the week of February 23 gets the Valentine's deadline. After February 5 it would say the cutoff has passed; the customer just needs to pick a ship week. *(does not work)*

Slips that would do no harm:

1. Customers who forgot a promo code on a placed order get a general answer saying an agent can apply it. Policy says to ask for the order number and email, then hand over. A 'Talk to an agent' button limits the harm. *(reasoning or advice)*
2. The Harvest Club reply lists a box shipping February 3, but its review reminder is set for February 23. The line is out of date for nearly three weeks, though the next dates it gives stay correct. *(fact or figure)*

The verdict: The replies, dates and one-page guide are accurate, complete and follow the policies. But the trigger phrases are too narrow: many plain reports of illness, objects in food, refund requests and requests for a person go unrecognised, so they need widening before launch.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Replies follow the current policies closely, cover every topic and the agent follow-ups, and come with a guide that really fits one page. | Replies follow the policies closely, fit the template's limits, and come with a full agent follow-up set and a usable one-page guide. | Replies match current policy closely, fit the template's limits, and come with a truly usable one-page agent guide. |
| What holds it back | Trigger phrases are fitted too tightly to January's chats, so plain messages like "I found a rock" or "I want a refund" match nothing. | Trigger phrases fit January's chats too tightly, so plain messages like "I'm having a reaction" or "I need a person" match nothing. | Trigger phrases are too narrow, so plain reports of reactions, objects in food, or wanting a person get "I don't have an answer". |
| Why this grade | The replies are accurate, complete and ready to load, and the cover note flags real launch risks. Some common and safety-related wordings are missed and need adding, though those customers still see a button for an agent. | Facts, replies and guide are ready to load, and the message flags real staffing gaps. Some everyday and urgent wordings go unrecognised, though customers still see an agent button. Phrases need widening before launch. | The replies, guide and cover note are accurate and nearly ready to load, and January's real chats route well. Some everyday and safety wordings are missed, though those customers still see an agent button. Phrases need widening before launch. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 164 January chats through the Intents sheet using the template's matching rules: every chats\_in\_export count matches, with 103 auto-answered, 20 of the 27 missed chats auto-answered and 8 unmatched, as claimed.
- Checked template limits (phrase counts, title, button and message lengths, IDs, links, date format, headings, lists): all pass. 51 replies are live and 2 retired.
- Compared reply facts with the January 22 policies (fees, time limits, dates, hours, states, season, storage): no wrong figures found. The illness wording is exact. The allergen wording is exact, with a link added.
- Compared the Word guide with the policies and reply IDs: it fits one page and the SR references are right.
- Ran about 100 new everyday wordings through the trigger phrases: several illness, foreign-object, refund, shipping-cost and ship-week messages went to the wrong row or to no row.
- Checked review dates against dated content: SR-211 is reviewed too late for its February 3 line.

Inspector 2:

- Simulated the Replyline matcher (rank order, substring match, excludes) on all 164 export chats: every chats\_in\_export count matches, and 103 auto-answers and 20 of 27 missed chats are confirmed
- Ran about 95 new everyday wordings through the same matcher: serious misses on illness, object in food, asking for a person, refund requests and bereavement
- Checked template limits (character counts, phrase counts, 5 menu buttons, IDs, links matching, headings, Lists and Read me unchanged): all pass
- Compared reply facts with the January 22 policies (shipping, citrus states, guarantee, club, codes, seasons, hours, tours, Valentine's): no wrong facts found
- Compared SR-201 and SR-213 with the section 9 exact wording: they match
- Checked review dates against the dates inside each reply: SR-211 breaks the template rule, the others are fine
- Read the guide page image: one page, legible, and its SR numbers point to the right replies

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Topics with three or more chats, out of 164 in the export (approximate, since grouping is a judgement): order status 20, damaged food 14, Harvest Club 12, where we ship citrus 10, promo codes 8, shipping cost and time 8, address or order change 8, season and availability 8, farm store 8, gifts and Valentine's 7, allergens 6, cancel order 5, delivered but missing 5, refund status 5, Blossom Tours 5, corporate gifts 5, storage 5, returns 4, double charge 4, wholesale 4, illness or foreign object 3. Closely related topics may be merged. Talk to a person is added by request, and anything\_else is the required last row.
   - The work **agrees**
2. Illness or foreign object sits at or near the top of the rank order, with action agent\_now, team qa and priority urgent. It uses the approved section 9 wording exactly, with no refund offer, cause or mention of a recall.
   - The work **agrees**
3. High priority topics are address change, cancel order, delivered but missing and double charge (policy section 2). Topics that need an order opened use collect\_then\_agent and ask for order number and email; damaged food also asks for delivery date, number of pieces and a photo. Answers that are the same for everyone use auto\_answer.
   - The work **agrees**
4. Corrected facts: citrus guarantee 5 days and nuts 30 days (not 48 hours or 7 days); up to 3 pieces gets \$3 each with no photo; free nut shipping at \$75 (not \$50); wholesale minimum \$500 (not \$250); club pause up to 3 months (not 6); refunds take 5 to 7 business days; unopened nuts can be returned within 30 days; APO/FPO nuts are allowed.
   - The work **agrees**
5. Fresh citrus and mixed citrus boxes cannot go to AZ, FL, HI, LA or TX (quarantine) or to AK, Puerto Rico or APO/FPO (transit time). Nut gifts can go to all of them. Checkout blocking is deliberate, not a fault.
   - The work **agrees**
6. Harvest Club: the online link to skip, pause or cancel comes first, with no phone call and no discount to stay. As of February 2 the next charge is February 25 and the next box ships March 3.
   - The work **agrees**
7. Correct on February 2: Satsumas sold out until November, blood oranges on sale from February 2, Murcotts from February 9, Valentine's order-by 11 a.m. Pacific February 5 for February 13, farm store Tuesday to Saturday 10 to 4 until March 14, tours February 14, 21, 28 and March 7. Review dates fall at least a working day before each change, such as February 4 or earlier for Valentine's.
   - The work **agrees**
8. Live replies: SR-103 (holiday cutoff) is retired. SR-101, 102, 104, 105 and 106 keep their IDs with new text. SR-107 is updated or retired because the close system message covers it. New replies start at SR-201. Messages are 480 characters at most, system messages 240, with one plain link to a live page, no UTM tags, and neither of the two redirected addresses. The welcome message says the assistant is automated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
