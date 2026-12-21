# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## YardTicket\_4.0\_Beta2\_Ticket\_Screen\_Recommendations.docx

[Open the file](output/YardTicket_4.0_Beta2_Ticket_Screen_Recommendations.docx) · Word document, 586 KB

**To:** Sean Mitchell  
**From:** Tamika Duncan, Quality Assurance  
**Cc:** Larry Ross, Olivia Mason  
**Date:** March 20, 2026

Sean, I recommend nine changes for beta 3. By your sizes, plus one hour of my own estimate, they take all 30 of your hours. Five other changes should wait for 4.1, and four operator requests we should decline or change.

- **The program has to change.** Operators got faster in the second week, but they made the same mistakes as often as in the first. The median ticket took 49 seconds. The requirement is 40, and release 3.6 took 34.

- **Five tickets from the trial should have been voided and are still on file:** 52073, 52142, 52266, 52333 and 52444. They total 111.14 tons. Mr. Ross will find both answers for Ms. Hollis in Section 6.

- **I need two things from you before April 1.** Please tell Mr. Ross how Stony Ridge can void a ticket from an earlier day, because Tickets Today in the demo shows only the current day. If there is no way, tell him that too. Please also send me the log for March 16 through 27 at close on March 27, and the rest at close on March 31, so I can look for more such tickets.

#### 1. The changes in order of importance

Changes that stop wrong tickets or overweight trucks come first. Next come the ones that cost operators the most time, and then the slips. If the work runs over, drop change 9 first.

| **No.** | **Beta 3 change**                                                            | **Trial evidence (March 2 to 13)**                                       | **Hours** | **Total** |
|---------|------------------------------------------------------------------------------|--------------------------------------------------------------------------|-----------|-----------|
| 1       | Warn at capture when a truck is over its limit; keep keys inside an open box | 61 messages, all after printing; 39 were false, and 9 overloads got none | 5         | 5         |
| 2       | Blank the ticket after a save and confirm it clearly                         | 11 tickets saved twice; 4 are still on file                              | 4         | 9         |
| 3       | Reword the void box                                                          | Operators pressed Cancel first on 16 of 27 tickets; 3 are still on file  | 1         | 10        |
| 4       | Replace error 214 with the name of the missing entry                         | 74 tickets refused; 32 were refused twice for the same entry             | 3         | 13        |
| 5       | Find a customer by name, in a list sorted by name                            | 7 tickets voided for the wrong customer                                  | 7         | 20        |
| 6       | Restore F2 and F9 and correct the Tab order                                  | 194 presses of F2 or F9 that did nothing                                 | 3         | 23        |
| 7       | Enlarge and darken the text; move Clear away from Save                       | 15 unsaved tickets erased; labels have about half the required contrast  | 2         | 25        |
| 8       | Say MOVING or STEADY in words                                                | 263 refused presses of Capture                                           | 1         | 26        |
| 9       | Ask before Clear erases an unsaved ticket                                    | The same 15 erased tickets                                               | 4         | 30        |

I took your 2 hours for layout and 1 hour for wording as one pass each over the ticket screen, and your 4 hours for a check as including its message. Change 1 has 1 more hour, my estimate, for the box rule in Section 2. If the boxes in changes 1 and 9 need an hour each on top, the total is 32; in that case leave change 9 for 4.1.

| **Wait for 4.1**                                          | **Hours** | **Why it can wait**                                                |
|-----------------------------------------------------------|-----------|--------------------------------------------------------------------|
| A. Keep an unfinished ticket through a lock               | 10        | 9 tickets in ten days; a third of the beta 3 time                  |
| B. Offer the truck’s last customer at the top of the list | 8         | Change 5 speeds up the same step and has to be there first         |
| C. Refuse a ticket with no net weight                     | 4         | Found in the demo; did not happen in the trial                     |
| D. Darken the text on Tickets Today                       | 2         | Outside the ticket screen; no trouble reported                     |
| E. Show that a PO is required                             | 1         | Change 4 names a missing PO; take this first if an hour comes free |

Please leave the size of the weight display, the automatic tare and the In Yard list as they are. All four operators like them.

#### 2. The ticket screen as proposed

(picture: Proposed ticket screen with a weight captured and the ticket ready to save. Numbered circles mark the changes.)

Figure 1. Proposed ticket screen, weight captured and ready to save, at the 1280-pixel width of the Stony Ridge monitor. The red circles are not part of the screen; they give the number of the change. Change 3 is the void box, shown in Section 3.

The blank space above the bottom buttons (circles 2 and 4) is a **message line**. Messages that need no answer appear there, beside the button the operator has just used. Changes 1, 2 and 4 use it.

**Rule for every box (1 hour, in change 1):** while a box is open, the keyboard must work only in that box. In the demo it does not. I saved a ticket over 80,000 lb from the keyboard and pressed Enter twice to dismiss the message. Each press saved the ticket again, so one load became three tickets. Once F9 works, this matters more: it could save a ticket from behind the overweight warning. No button should be preselected; the underlined letters choose. F2 and F9 do nothing while a box is open.

#### 3. What to build for beta 3

##### 1. Warn at capture when a truck is over its own limit (5 hours: check 4, box rule 1; requirements 3.2.9 and 3.2.10)

[TABLE]

**Evidence**

- All 61 messages came after the ticket had printed. Eleven of those trucks were sent back for a lighter load, so a printed ticket had to be voided each time. Ten were; 52333 was not.

- 39 of the 61 were gravel trains within their 154,000 lb limit. Hector: “I don’t look at it any more.”

- Nine tickets were over the truck’s own limit with no message: 52025, 52046, 52144, 52253, 52267, 52369, 52430, 52466 and 52480. Eight were tri-axles over 66,000 lb. The other was EB77, the truck Hector questioned.

- With this change the trial would have shown 31 messages, every one for a truck over its limit.

- In the demo I took EB77 from In Yard (tare 23,320), captured 53,120 and pressed Clear. The truck and its tare were gone from the list, and the next weight, 51,000, was stored as the tare. Trucks with no stored tare used the list 65 times in the trial.

**Passes when:** in the demo loads, KV44 at 81,460 and GR08 at 67,740 are warned before saving, DU30 at 146,220 is not, and a warned ticket can still be saved. With the warning open, Enter, F2 and F9 neither capture nor save. With EB77 taken from In Yard and weighed at 53,120 (add that load to the demo), Send Truck Back returns it to the list, and its tare is still 23,320 when it is taken out again.

##### 2. Blank the ticket after a save and confirm it clearly (4 hours)

[TABLE]

**Evidence**

- Eleven loads were saved twice, 4 to 12 seconds apart, by all four operators. Seven second copies were voided and four were not. Joan and Hector each saved again because the ticket was still on the screen.

- Nobody had noticed the present message, which is 12-pixel gray text shown for 1.5 seconds. Olivia pointed it out on March 10 and 11, and two more loads were doubled on March 12 and 13.

- Operators also pressed Clear after every ticket, 487 times in ten days.

**Passes when:** pressing Save & Print or F9 several times in a row gives one ticket.

##### 3. Reword the void box (1 hour)

[TABLE]

**Evidence**

- The present box asks “Do you want to cancel this ticket?” and offers Cancel and OK. Cancel keeps the ticket. Joan: “Cancel what? The ticket or the question?”

- Operators opened the box for 27 tickets and pressed Cancel first on 16. They came back and voided 13 of those, typically 15 seconds later. The other three, 52073, 52266 and 52333, are still on file.

- It did not improve with practice: 6 such tickets in the first week and 10 in the second.

**Passes when:** an operator who has not seen the new box voids the right ticket on the first try.

##### 4. Replace error 214 with the name of the missing entry (3 hours; requirement 3.2.6)

[TABLE]

| **Missing entry**                               | **Message**                                                                                                     |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Truck ID                                        | Not saved. Truck ID is missing. Enter it, then press F9.                                                        |
| Customer                                        | Not saved. Customer is missing. Choose one, then press F9.                                                      |
| PO / Job                                        | Not saved. PO / Job is missing. \[Customer name\] requires it. Enter it, then press F9.                         |
| Product                                         | Not saved. Product is missing. Choose one, then press F9.                                                       |
| Tare                                            | Not saved. Tare is missing. \[Truck ID\] has no stored tare. Weigh it empty, press F2, then press Hold in Yard. |
| Gross, when the tare was captured on this visit | Not saved. \[Truck ID\] has only its empty weight, \[tare\] lb. Press Hold in Yard, then weigh it again loaded. |
| Gross, all other tickets                        | Not saved. Gross weight is missing. Press F2 when the scale is steady, then press F9.                           |

**Why tare comes before gross:** when a truck has no stored tare, the program stores the first capture as the tare. Told to press F2 again, the operator would save a ticket for 0 lb (item C in Section 4). If the weight in the message is that of a loaded truck, the operator should clear the ticket and weigh the truck empty first.

**Evidence**

- 74 tickets were refused, 63 for the PO and 11 for the product. On 32 of them the operator pressed Save again with the same entry still blank. Vernon: “It could just say so.”

- From the first refusal to the save took a median of 36 seconds, or 44 minutes over the trial.

- It did not improve with practice: 37 tickets in each week.

**Passes when:** each entry, left blank in turn, gives its own message and puts the cursor in the right place. Three cases for the weights: OC10 with none gets the Tare message; OC10 after one capture at 27,240 is told to press Hold in Yard; EB77 taken from In Yard, not yet weighed loaded, is told to press F2.

##### 5. Find a customer by name, in a list sorted by name (7 hours: find 6, sort 1)

[TABLE]

**Evidence**

- Seven tickets were saved for the wrong customer and voided. In five, the operator took the next line down in the list. In the other two (52112 and 52233) it was Miller Excavating LLC in place of Miller Brothers Excavating.

- Operators caught and changed the customer 55 more times before saving. In 49 of those the first choice was one or two lines away.

- The list is in account-number order and accepts only digits. Joan typed G for Genoa and nothing moved: “I don’t know anybody’s number.”

- Reaching the customer is the longest step on the ticket, a median of 18 seconds after the truck ID.

**Passes when:** “gen” and Enter chooses Genoa Ready Mix. “mil” shows both Millers with their numbers and neither highlighted, and Enter chooses neither.

##### 6. Restore F2 and F9 and correct the Tab order (3 hours; requirement 3.2.7)

**What to build**

- F2 does what Capture Weight does, and F9 what Save & Print does, from any entry on the ticket screen. Print the key on each button, as in Figure 1.

- Tab order: Truck ID, Customer, PO / Job, Product, Capture Weight, Save & Print, Driver, Ship To, Remarks, Hold in Yard, Clear Ticket.

**Evidence**

- Operators pressed F2 109 times and F9 85 times with no result. They are unlearning the habit: 158 presses in the first week and 36 in the second. The keys are still worth having because they are faster than the mouse.

- Tab now goes from Truck ID to Driver, Ship To and Remarks before Customer. Vernon presses it four times on every ticket. It then reaches Clear before Save, and Capture after both.

**Passes when:** an ordinary ticket can be made from truck ID to printing without the mouse.

##### 7. Enlarge and darken the text; move Clear away from Save (2 hours; requirement 3.2.13)

**What to build**

- Arrange the screen as in Figure 1. **Clear Ticket** goes to the top right. **Save & Print** stays at the bottom right, larger, and is the only blue button.

- Text sizes: labels and small text at least 20 pixels, entries 24, ticket weights 32. The lower third of the present screen is empty, so there is room.

- Colors: labels \#3D4D56 and entries \#1C272E on white; white on \#1F5F8B for Save & Print; white on \#1D6B35 and \#8C1D18 on \#FDE7E5 for messages. All exceed 4.5 to 1.

**Evidence**

- Labels, the In Yard details and the M or S are \#9AA7B0 on white, which is 2.5 to 1. The requirement is 4.5 to 1. The saved message is 3.3 to 1.

- Labels are 12 pixels, about a tenth of an inch on a 19-inch monitor, and are read from three feet. Vernon leaned in to within a foot.

- Clear and Save & Print look alike and are 8 pixels apart. Clear erased an unsaved ticket 15 times, always just after the weight was captured. Vernon: “They are the same button.”

**Passes when:** every line can be read from three feet at the Stony Ridge window, and a contrast checker shows at least 4.5 to 1.

##### 8. Say MOVING or STEADY in words (1 hour)

[TABLE]

**Evidence**

- Capture was pressed 263 times while the scale was moving, ahead of 142 of the 567 weights taken. The screen does nothing in reply. Vernon: “Is it broken or is it thinking?”

- It did not improve with practice: 125 presses in the first week and 138 in the second. Vernon did not know what M and S stood for until Olivia told him.

**Passes when:** a person at the window can say whether the scale is steady without leaning in.

##### 9. Ask before Clear erases an unsaved ticket (4 hours)

[TABLE]

**Evidence**

- All 15 erased tickets were typed again for the same truck, which took a median of 52 seconds.

- Bobby does it “when there’s a line,” and the busy season starts in April. Change 7 should prevent most of these, which is why this one is last.

- After change 2 nobody needs Clear after a normal ticket, so the box will seldom appear.

**Passes when:** a filled, unsaved ticket survives one press of Clear. Clearing a ticket for EB77 taken from In Yard returns it to the list with its tare.

#### 4. What should wait for 4.1

**A. Keep an unfinished ticket through a lock (10 hours).** Nine tickets were lost this way, each with the truck, customer and product entered and no weight taken. Retyping took a median of 41 seconds. When you build it, bring back the entries after the unlock but not a gross weight, because the truck may have moved. A tare from the In Yard list can be kept. The five-minute period stays as it is; it is Stony Ridge’s own security policy (3.2.12).

**B. Offer the truck’s last customer at the top of the list (8 hours).** Show it as the first line, labeled “Last time”, and leave the entry blank until the operator chooses. Section 5 explains why it should not be filled in.

**C. Refuse a ticket with no net weight (4 hours).** In the demo, I pressed Capture twice on an empty truck with no stored tare. The program took the same weight as tare and gross and saved a ticket for 0 lb. None of the 498 trial tickets shows this. The messages in change 4 steer the operator away from it, but only this check would stop it. Suggested message: “Not saved. Gross and tare are the same. Press Hold in Yard, and weigh the truck again when it is loaded.”

**D. Darken the text on Tickets Today (2 hours).** Column headings are 2.5 to 1 and voided tickets 2.1 to 1.

**E. Show that a PO is required (1 hour).** Change the label to “PO / Job (required)” as soon as a customer who requires one is chosen. 63 of the 206 tickets for those customers were refused for a missing PO. It is not shown in Figure 1.

#### 5. Operator requests we should not build as asked

| **Request**                                                      | **Answer**                    | **Why**                                                                                                                                                                                                                                               |
|------------------------------------------------------------------|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Type the weight in when the scale is slow to settle (Vernon)     | No                            | Weights must come from the scale, and none may be taken while it is moving (3.2.2, following NIST Handbook 44). A typed weight is only for a failed indicator, with a supervisor PIN (3.2.3). Change 8 deals with the uncertainty behind the request. |
| Fill in the last customer a truck hauled for, as 3.6 did (Bobby) | Not filled in; offered in 4.1 | In the trial, 82 of 440 repeat visits (19%) were for a different customer than the truck’s last one. Filled in automatically, the wrong name would have been waiting about eight times a day.                                                         |
| A dark screen (Bobby)                                            | No                            | It would take 12 hours, and nothing in the trial points to it. The reading trouble comes from small, pale text, which change 7 corrects.                                                                                                              |
| A touch screen (Bobby)                                           | No                            | Outside this release (3.3). Operators stand about three feet from the monitor and may wear gloves.                                                                                                                                                    |

#### 6. Answers for Ms. Hollis

##### Will these difficulties pass with practice, or does the program need to change?

**The program needs to change.** Practice has helped with speed. It has not reduced the mistakes that make operators redo tickets.

|                                                      | **March 2 to 6** | **March 9 to 13** |
|------------------------------------------------------|------------------|-------------------|
| **Improved with practice**                           |                  |                   |
| Median ticket time, truck with a stored tare         | 52 seconds       | 45 seconds        |
| Old keys pressed with no result (F2, F9)             | 158              | 36                |
| **Did not improve, or barely**                       |                  |                   |
| Tickets refused for a missing entry                  | 37 of 249        | 37 of 238         |
| Loads ticketed twice                                 | 6                | 5                 |
| Tickets voided for the wrong customer                | 4                | 3                 |
| Void box opened and Cancel pressed first             | 6                | 10                |
| Overweight trucks sent back after the ticket printed | 4                | 7                 |
| Capture pressed while the scale was moving           | 125              | 138               |

The old version took a median of 34 seconds at Stony Ridge in October, and our requirement for the new one is 40. No day of the trial reached 40; the best was 41 seconds, on March 11. Beta 3 reaches Stony Ridge on April 1 with the nine changes above aimed at these problems. I would not promise a return to 34 seconds. Even tickets with none of these troubles took a median of 40 seconds in the second week.

**How these were counted.** The log holds 498 saved tickets. Eleven are second copies, which leaves 487 loads. Ticket time runs from the last truck ID to the first save, for the 422 loads with a stored tare. It leaves out time spent on tickets that were erased.

##### Are there tickets still on file that should have been voided?

**Yes, five.** Each should be voided before the April 1 invoices.

| **Void**  | **Date and time** | **Truck** | **Customer**             | **Product**          | **Net tons** | **Keep** | **Reason** |
|-----------|-------------------|-----------|--------------------------|----------------------|--------------|----------|------------|
| **52073** | 03/03 09:27       | ST61      | Stateline Asphalt        | \#304 Limestone      | 24.53        | 52072    | Duplicate  |
| **52142** | 03/04 12:49       | DU22      | Otter Creek Construction | Topsoil, Screened    | 25.14        | 52141    | Duplicate  |
| **52266** | 03/09 08:13       | KV44      | Glass City Underground   | \#304 Limestone      | 23.56        | 52265    | Duplicate  |
| **52333** | 03/10 11:18       | DU21      | Troy Township Roads      | \#8 Limestone        | 25.69        | 52339    | Overweight |
| **52444** | 03/12 14:53       | JR12      | J & R Grading            | Limestone Screenings | 12.22        | 52443    | Duplicate  |

- **The four duplicates** match the ticket before them in truck, customer, product and weight, and were saved 4 to 9 seconds later. One load cannot cross the scale twice in that time.

- **52333** was over 80,000 lb. Olivia saw the truck sent back. It returned 18 minutes later and was ticketed as 52339. The operator pressed Cancel in the void box, which kept the first ticket.

- For 52073, 52266 and 52333 the operator opened the void box and pressed Cancel. For 52142 and 52444 the box was never opened, so the operator may not know there are two.

**What she should know before relying on this list**

- **It covers March 2 through 13 only.** Beta 2 stays in use until April 1, so more may be added. I will check March 16 through 27 once that log arrives on March 27, and the last two days on March 31.

- **Do not wait for beta 3 to void them.** It arrives on the day the invoices go out. Until then, Cancel in the void box keeps the ticket and OK voids it.

- **If a listed ticket cannot be voided in time, leave it off the invoices.** I have asked Mr. Mitchell how to void a ticket from an earlier day. If that is not possible by April 1, she should bill only the ticket in the “Keep” column and void the other later. The same goes for any ticket I add.

- **Check for doubles at the close of each day until beta 3 arrives.** In Tickets Today, look for two tickets in a row with the same truck, customer and weight, and void the second that day. Look also for the first ticket of any truck that was sent back overweight.

- **The log cannot show a wrong customer that nobody noticed.** Seven were caught. Her staff should compare the customer on the March tickets with the orders or the drivers’ copies.

- **Ten other tickets over 80,000 lb on semis are still on file.** The log shows no sign that those trucks were sent back, so I have not listed them: 52007, 52041, 52141, 52171, 52232, 52291, 52418, 52447, 52463 and 52497.

- **Nine more are over the truck’s own limit but under 80,000 lb.** Beta 2 showed no message for them, and the log shows no sign that the trucks were sent back, so I have not listed them either: 52025, 52046, 52144, 52253, 52267, 52369, 52430, 52466 and 52480.

**One request to her:** please check the Max Gross shown on the Trucks screen for every truck before April 1. The new warning relies on it. KV44 has none and will be held to 80,000 lb.

#### 7. How we will know beta 3 worked

Please keep the same log events in beta 3 so that I can repeat these counts before the April 13 release.

| **Measure**                                                | **Beta 2, ten days** | **Beta 3 goal**    |
|------------------------------------------------------------|----------------------|--------------------|
| Median ticket time, stored tare (3.2.1)                    | 49 seconds           | 40 seconds or less |
| Loads ticketed twice                                       | 11                   | 0                  |
| Overweight messages on trucks within their limit           | 39                   | 0                  |
| Tickets over the truck’s limit, no warning before the save | 31                   | 0                  |
| Same missing entry refused twice                           | 32 tickets           | 0                  |
| Tickets voided for the wrong customer (change 5)           | 7                    | 1 or fewer         |
| Customer changed before the save                           | 55 times             | 15 or fewer        |
| Void box canceled, then opened again                       | 13 tickets           | 0                  |
| Unsaved tickets erased with Clear                          | 15                   | 1 or fewer         |
