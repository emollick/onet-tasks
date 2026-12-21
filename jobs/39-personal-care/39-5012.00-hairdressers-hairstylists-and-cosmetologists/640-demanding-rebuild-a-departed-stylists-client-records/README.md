# Rebuild a departed stylist's client records

[All jobs](../../../README.md) › [Personal care](../../README.md) › [Hairdressers, Hairstylists, and Cosmetologists](../README.md) › demanding assignment for O\*NET task 640

> **O\*NET task:** Update and maintain customer information records, such as beauty services provided.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a departed hairstylist's cards, tickets, mixing logs, intake forms and texts into complete client records, chair cards for upcoming bookings and a one-page call note. |
|:---|:---|
| Employer (invented) | Arroyo Hair & Skin Cooperative, Los Angeles, CA |
| To hand over | Excel client record workbook, 17-page PDF of chair cards, and one-page Word note |
| Time a person needs from scratch | **27 hours** (three estimates: 23, 27, 30) |
| Left for a person after the AI | **15 minutes**, so 99.1% of a person's time is saved (three judges: nothing, 15 minutes, 24 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#records-handover** · Tuesday, July 7, 2026
>
> **Brittany Friedman** 8:41 AM  
> morning! Willie's last day was Thursday, so his clients are yours to write up. Malia and Austin take over his chair from next week and I need proper records before they touch anybody
>
> **Brittany Friedman** 8:42 AM  
> everything I could find is in the folder: his cards, intake forms, tickets, mix bar log, the texts off his salon phone, bookings for July 14–25. Julie's record standard and the blank template are in there too, plus the product list
>
> **Brittany Friedman** 8:43 AM  
> need three things back by end of day Friday
>
> **Brittany Friedman** 8:45 AM
> 1. `client_records.xlsx`, on Julie's template, all tabs. Every client of his, every visit since they started. Date the record July 7
>
> **Brittany Friedman** 8:46 AM
> 2. `chair_cards.pdf`, one page per person booked July 14–25, in booking order. Malia and Austin will have these at the station
>
> **Brittany Friedman** 8:47 AM
> 3. `note_to_brittany.docx`, one page max. Who I have to call before they come in, what I say to them, and anything else I should know
>
> **Julie Dominguez** 8:53 AM  
> Please fill in the booking check for everyone on the list. I want to know what's on each head today and whether what's booked is right for it. If it's fine, say it's fine. I don't want 17 people called in for strand tests
>
> **Julie Dominguez** 8:54 AM  
> Formulas written out in full please. Malia shouldn't have to go back through two years of cards to mix a root touch-up
>
> **Brittany Friedman** 8:58 AM  
> mix bar scale has been dead since June 16, so nothing after that is in the log. his cards are all we've got for those
>
> **Brittany Friedman** 8:59 AM  
> and he's on a plane, so no, we can't ask him
>
> **Julie Dominguez** 9:02 AM  
> Don't move any appointments. Tell Brittany what needs to happen and she'll sort the calendar
>
> **Brittany Friedman** 9:03 AM  
> thank youuu

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bookings\_jul14-25.csv](inputs/bookings_jul14-25.csv) · CSV table, 2 KB
- [client\_record\_standard.docx](inputs/client_record_standard.docx) · Word document, 37 KB
- [client\_record\_template.xlsx](inputs/client_record_template.xlsx) · Excel workbook, 7 KB
- [intake\_forms\_W\_Kim\_clients.pdf](inputs/intake_forms_W_Kim_clients.pdf) · PDF, 39 KB
- [mix\_bar\_log.csv](inputs/mix_bar_log.csv) · CSV table, 22 KB
- [product\_shade\_service\_list.xlsx](inputs/product_shade_service_list.xlsx) · Excel workbook, 9 KB
- [salon\_phone\_2\_messages.txt](inputs/salon_phone_2_messages.txt) · text, 9 KB
- [service\_tickets\_2024-02\_to\_2026-07.csv](inputs/service_tickets_2024-02_to_2026-07.csv) · CSV table, 32 KB
- [willie\_client\_cards.pdf](inputs/willie_client_cards.pdf) · PDF, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [chair\_cards.pdf](output/chair_cards.pdf) · PDF, 60 KB
- [client\_records.xlsx](output/client_records.xlsx) · Excel workbook, 38 KB
- [note\_to\_brittany.docx](output/note_to_brittany.docx) · Word document, 38 KB

chair\_cards.pdf (the first 4 of 17 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="chair_cards.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="chair_cards.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="chair_cards.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="chair_cards.pdf, page 4" width="300"></a>

note\_to\_brittany.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="note_to_brittany.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Brittany, the records, the chair cards and your note are done. They cover all 28 of Willie's clients, 303 visits, dated July 7. I didn't move any appointments.
>
> **Of the 17 people booked July 14–25:**
>
> | Booking check | Clients |
> |---|---|
> | OK as booked (7) | 1152, 1196, 1234, 1077, 1203, 1271, 1221 |
> | OK with change (3) | 1126, 1228, 1184 |
> | Hold (7) | 1103, 1042, NEW-1, 1118, 1165, 1178, 1190 |
>
> **You have 10 calls to make**, and the note says what to tell each person. Please call these two today, because both need a doctor before any color:
> - **1103 K.S., Wednesday the 15th:** she reacted after both colors this year, including the "gentle" Lumaine one she is booked for.
> - **1118 J.M., Saturday the 18th:** a black henna tattoo blistered his arm. That ink often has the same dye as hair color.
>
> **Sort these out with Julie before you call E.'s mother (6124):**
> - E. is 15, and there is no signed under-18 form for her December foils.
> - The foils burned the back of her neck. Willie's card says 30 vol, but the mix log says 40, so I recorded 40.
>
> **What I decided or couldn't find:**
> - **Same person, two numbers:** 1377 is 1042 with a new last name, so I merged them under 1042. Her hair is still relaxed from about 11 inches down, so the Kirei can't go on it.
> - **Daughter's record:** E.'s visits were filed under her mother's number, 1131. She is NEW-1 until the desk gives her a number.
> - **Lost formula:** 1228's June 25 toner was never written down. Malia starts from the April one.
> - **Mixes after June 16:** I worked out 1203, 1215 and 1221 from his cards. Check those first if a color looks off.
> - **Inches on the head:** these are estimates at half an inch of growth a month, checked against his measurements.
> - **Left out on purpose:** his private remarks about clients. One affects Mei's safety with a client, so it is in your note only.
>
> Files are in output/:
> - client_records.xlsx
> - chair_cards.pdf
> - note_to_brittany.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | 10 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every risky booking is caught, the color recipes match Willie's cards and logs, and the calls are scripted. The three slips don't change who gets called, what is held or what gets mixed.
- **Nothing** (the middle answer). Every unsafe booking is caught, the color mixes match the old papers, and the calls are ready to make. The small slips change no decision: the hold, the mix and the warnings all still stand.
- **Nothing**. Every visit is recorded, mixes are written out, and the dangerous bookings are stopped with clear call scripts. The small slips found don't change who gets called, what is mixed, or what is held.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On card 13, add the May 29 darker demi lowlights over the old bleach, label the safer option as a repeat of that mix, then re-export and check the page.
- **10 minutes** (counts). On client 1178's card, add the May 29 darker color (7N + 7A) to the hair diagram, label the safer option as a repeat of it, and re-export the PDF.
- **10 minutes**. On card 13, add the May 29 darker demi lowlights (7N + 7A) to "On the head", label the safer-option mix as a repeat of them, then re-export the page.

**Confirmed mistakes**

Mistakes that matter:

1. The station card for client 1178 shows only old bleach under "On the head". It leaves out the darker demi color put in on May 29, and offers that same mix as a safer option without saying it is already there. *(missing)*

Slips that would do no harm:

1. Client 1203's record and card show half an inch of uncolored regrowth on July 7. Her roots were colored on June 24, so it was about 0.2 inch. Half an inch fits her July 22 appointment. *(fact or figure)*
2. The check-in alert for client 1103 says her eyes "swelled shut" in February. She wrote that they were "nearly swollen shut", as the rest of her record says. The warning not to color her is still right. *(wording)*

The verdict: Reliable, thorough work: all 303 visits are recorded, the unsafe bookings are caught, the June mixes are correctly worked out and the call scripts are clear. The main flaw is one station card that omits color applied in May.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches every dangerous booking, clears the safe ones despite outdated warnings, and gives full mixing formulas with ready-to-read phone scripts. | It catches every dangerous booking, clears the seven safe ones, and gives Brittany exact words for each of ten calls. | It catches every dangerous booking, clears the safe ones, and puts each verdict on a card a stylist can read in seconds. |
| What holds it back | Client 1178's station card leaves the May 29 demi lowlights off the hair map while offering that same mix again. | H.B.'s station card leaves out the May demi lowlights already on her hair, then offers that same mix as a safer option. | The card for client 1178 omits the darker demi color already on her hair and offers the same mix again without saying so. |
| Why this grade | Two years of messy notes became usable records, quick-read cards and a one-page call list. Allergy, burn and breakage risks are all caught. The one real card gap is covered in the full record, and lightener stays blocked. | Two years of messy notes became complete records, quick-read station cards and a one-page call list. The allergy, relaxer, henna and under-age risks were all caught. The one card gap sits under a clear no-bleach hold. | Two years of messy notes became full records, clear station cards and a one-page call list, with the real dangers caught. One card misses a recent color, but it still correctly says no bleach. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every risky booking is caught and stopped, mixes are written out in full, and the calls are scripted. The slips are in wording or one card's detail; the full record covers the lowlights, and nobody would act differently.
- **15 minutes** (counts). The safety decisions, color mixes and call list are sound and ready to use. One station card omits the client's latest color, and a child's record states a cause of injury as fact, against the salon's own rule.
  - Reword the 15-year-old's record, alert and card to say what her mother reported and Willie's explanation, and flag that foils may also have been placed at the nape. (10 minutes)
  - Add the darker color put in on May 29 to the picture of what is on client 1178's hair on her station card, and reprint it. (5 minutes)
- **24 minutes**. The safety decisions, calls and color formulas are sound and ready to use. But a child's injury record states a cause nobody confirmed, and two chair cards misdescribe or leave out what is on the hair.
  - Reword the 15-year-old's neck injury as what her mother reported, add Willie's slipped-product explanation, and stop stating the strong developer caused it, in the record, alert and chair card. (12 minutes)
  - Add the darker color put in on May 29 to the picture of what is on client 1178's hair on her chair card. (6 minutes)
  - Note in the 15-year-old's record, open points and chair card that foils may also have been placed at the nape, so the stylist checks there for lightened hair. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The chair card for client 1178 shows only old bleach under "On the head, July 7". It leaves out the darker lowlights put in on May 29, her most recent color, and offers that mix only as a "safer option". *(missing)*

Slips that would do no harm:

1. The 15-year-old's record states that 40-strength developer burned her neck. Her mother wrote "like a burn" and Willie thought product had slipped onto the skin. The salon's rule is to record what was reported, and his explanation is left out. *(fact or figure)*
2. The 15-year-old's record says all hair outside the face frame and a few top pieces was never colored. Her mother's text mentions foils at the nape, so the conflict should have been flagged as unsettled. *(fact or figure)*

The verdict: Thorough, dependable work: all 303 visits are recorded, the formulas are correct, and every unsafe booking is caught with clear call scripts. The flaws are small: one station card omits the client's latest color, and a teenager's neck injury is recorded more firmly than the evidence allows.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches every dangerous booking, clears the seven safe ones, and gives the stylists cards they can read and mix from at the chair. | It works out what is really on each head, stops the dangerous bookings, clears the outdated warnings, and writes every mix out in full. | It catches every dangerous booking hidden in scattered papers, clears the safe ones, and gives Brittany ready words for each call. |
| What holds it back | The chair card for 1178 leaves her May 29 lowlights out of what is on her hair, though the full record has them. | The station card for client 1178 leaves her May lowlights off the hair map, so Austin must open the full record to learn of them. | Client 1178's chair card leaves her May 29 lowlights out of the picture of what is on her hair. |
| Why this grade | All 28 clients are written up, allergy and breakage risks are stopped, outdated warnings are cleared, and the call scripts are ready to use. One card omits a recent color, but its instruction not to bleach is still right. | All 28 clients are recorded, risky appointments are caught with sound reasons, and the cards read in seconds. One card omits a recent color, but it already says not to lighten and the full record has it. | All 28 clients are recorded with full formulas, risky services are stopped for sound reasons, and cards read at a glance. The missing lowlights on one card matter, but that card still says no lightener and the record has them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the visit list from tickets, cards and mix log. All 303 rows match: no missing visits, and no no-shows, cancellations, voids or retail-only tickets. The three no-charge visits, Diana's three visits and 1240's prepaid 3/28 Keravel are all in.
- Compared every ticket number, length after cut, shade, gram weight and Corva developer weight in Service history by script with cards, tickets and log. The only differences are correct handling: the 6/11/26 bowls swapped between 1140 and 1152, and 1234's tipped-bowl remix.
- Checked the post-June 16 formulas. 1203 = 5N 45 + 5NB 10 with 55 g of 20 vol. 1215 = 6N 35 with 35 g of 20 vol. 1221 = 6N 20 + 6A 15 with 35 g of 10 vol, plus the January gloss. 1228 is left Not recorded. All correct.
- Recomputed what is on the hair at 1/2 in a month. 1042 still relaxed from 11 in, 1190 henna from about 10 in, 1077 relaxer and 1196 box black gone, 1165 dark 5 over everything. All agree with the record.
- Worked out all 17 booking checks independently: 7 OK, 3 OK with change, 7 Hold. All agree with the submission.
- Checked Clients tab last cut, last visit, dates of birth, phones, allergies and the 1377 to 1042 merge. All match the forms and cards. All pop-up alerts are 100 characters or fewer.
- Viewed all 17 chair cards. They are in booking order, one page each, readable, with no overlaps. Formulas match the record.
- Note to Brittany fits on one page, has 10 calls with correct dates and phone digits, and its claims match the sources.

Inspector 2:

- Rebuilt the visit list from cards, tickets and mix log (no-shows, cancellations, voids and retail out): 303 visits for 28 people. This matches the workbook, including Diana's 3 visits and the no-charge visits.
- Checked every service history row by script: lengths match the cards, and ticket numbers match their dates and clients. The only date difference is the Keravel prepaid 03/14 and done 03/28, which the row explains.
- Compared mixes, grams and developer against the mix log and cards: all match. The 06/11/2026 swap of 1140 and 1152 was caught, and the remixed bowl for 1234 is counted once.
- Worked out the mixes after June 16 myself: 1203 = 5N 45 + 5NB 10, 20 vol 55; 1215 = 6N 35, 20 vol 35; 1221 = 6N 20 + 6A 15, 10 vol 35, with the January gloss. All match. 1228's June toner is correctly marked Not recorded.
- Recalculated inches on the head at 0.5 in a month for 1042, 1077, 1103, 1152, 1165, 1190, 1196, 1221, 1228, 1234, 1271 and NEW-1: all agree with the workbook within rounding.
- Judged all 17 booking checks independently (hair dye reactions, black henna tattoo, metallic gray product, Accutane and wax, relaxed ends, gummy hair, henna, under 18): the 7 OK / 3 change / 7 hold split holds up.
- Checked birth dates, phone digits, allergies and medicines against the intake forms: no errors. The 1377 and 1042 merge is supported by birth date, phone and texts.
- Pop-up alerts are all under 100 characters. Private remarks are kept out of the records.
- Chair cards: 17 letter pages, one per person, in booking order, readable, with no overlaps. Formulas match the workbook.
- Note to Brittany: one page. The 10 calls, dates, phone digits and ticket 22006 all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Hair grows about 0.5 in a month (0.4 to 0.6 is normal). Months since the treatment x 0.5 = inches from the scalp where the treated hair begins. If that is more than the present length, the treated hair has gone. Present length = length after last cut + growth since. All conclusions below hold anywhere from 0.4 to 0.6 in a month.<br>1042/1377: last relaxer 09/14/24, 21.7 months, about 10.9 in of new growth; left at 20 in on 04/18/26, about 21.3 in now; about 10 in of relaxed ends (range 8 to 12.5).<br>1077: last home relaxer end Jan 2024, 29 months, about 14.6 in of growth (11.7 at the slow rate); hair about 10.4 in now. Relaxer gone.<br>1196: last box black mid Jan 2025, 17.6 months, about 8.8 in (7.0 slow); hair about 5 in. Gone. The client confirmed in June 2026 that no box dye has been used since.<br>1190: last henna weekend of 11/16/24, 19.6 months, about 9.8 in; hair about 16.2 in; henna in the last 6.4 in or so (range 4.4 to 8.4).<br>1209: all hair lost and regrown since about Sept 2025; 3.5 in on 06/12/26. Nothing from before is left. A neutral phrase such as 'all hair regrown since fall 2025' is right; the diagnosis is not needed.<br>NEW-1: December 2025 foils begin about 3 in from the scalp. Her lightener was mixed with 40 vol (30 g + 60 g) per the log, although the card says 30 vol. Natural level 7, length 22 in on 04/04/26.<br>1126: product used daily, so all exposed hair (about 4 in) is coated; once he stops it takes about 8 months to grow out fully unless cut.<br>1165: June color covers roots to ends except about half an inch of new regrowth.
   - The work **agrees**
2. BOOKING CHECK, IN CARD ORDER<br>07/14 1152 gloss: OK as booked. LD 9V 20 g + 9N 10 g, activator 60 g.<br>07/15 1103 demi: HOLD.<br>07/16 1042 (booked as 1377) thermal straightening: HOLD. Cannot be done while relaxed ends remain. A blow-dry, trim or cutting off the relaxed length are fair alternatives. Keratin smoothing may be suggested subject to a strand test.<br>07/17 NEW-1 (booked as 1131) partial highlights: HOLD. CS-18 not on file; also record the weepy burn at the nape reported 12/21/25, healed but pink 01/04/26. Keep lightener off the skin and use a lower developer if it goes ahead.<br>07/18 1118 all-over color: HOLD.<br>07/18 1196 highlights and toner: OK as booked.<br>07/21 1126 gray blend and cut: HOLD for the gray blend, cut may go ahead. 'OK with change: cut only' is acceptable.<br>07/21 1234 regrowth: OK as booked. CP 4N 25 g + 5G 10 g, 20 vol 35 g. Keep lightener off the scalp.<br>07/22 1077 perm: OK as booked. Usual test curl is fine.<br>07/22 1203 regrowth: OK as booked. CP 5N 45 g + 5NB 10 g, 20 vol 55 g.<br>07/22 1165 roots and gloss: OK with change (Hold acceptable).<br>07/23 1271 relaxer: OK as booked. Sedara Reg 65 g, regrowth only, base the scalp.<br>07/23 1178 full highlights: HOLD, or OK with change to a service with no lightener.<br>07/24 1228 gloss: OK as booked or OK with change. The toner she liked is not recorded; match by eye or ask Willie when reachable.<br>07/24 1184 cut and brow wax: OK with change, no wax. Tweezing or trimming the brows is acceptable.<br>07/25 1190 balayage: HOLD. 'Only if a strand test is clean' is acceptable.<br>07/25 1221 roots and gloss: OK as booked. 10 vol, January gloss.
   - The work **agrees**
3. HOW THE JUNE FORMULAS WERE TRACED<br>1203 on 06/24: March mix (5N 30 + 5NB 10, 20 vol 40) plus 15 g of 5N, developer matched 1:1. The April and May mixes with 5A are the trap.<br>1215 on 06/26: May 15 mix (6N 25 + 6G 10, 20 vol 35) with the gold left out and its grams given to 6N.<br>1221 on 06/30: May 19 roots (6N 20 + 6A 15) with developer dropped from 20 to 10 vol; gloss from 01/13/26 (6A 15 + 7N 15), not 04/07/26 (7A 20 + 7G 10).<br>1228 on 06/25: 'tweaked the toner, write up later'. Never written up.
   - The work **agrees**
4. OTHER FORMULAS ON FILE<br>1131 CP 5N 30 + 6A 10, 20 vol 40. 1140 CP 4N 30 + 4NB 15, 20 vol 45. 1266 LD 5R 20 + 5N 10, activator 60. 1288 LD 6N 20 + 6G 10, activator 60. 1253 BL 35 with 20 vol 70 on regrowth, then Prisma Magenta 30 + Violet 20. 1247 perm: Ondine 1, gray rods, white at nape, 12 min. 1240 Keravel 60 g. 1271 gloss LD 3V 30, activator 60. 1103: none to be used; the old ones are kept as history only. 1178: no lightener formula to be carried forward as usable.
   - The work **agrees**
5. OTHER ALERTS WORTH HAVING: 1253 latex (use nitrile). 1209 reacts to adhesive. 1184 nickel. 1077 penicillin, 1228 shellfish and similar intake allergies belong in the record but not in the pop-up.
   - The work **agrees**
6. VISITS PER PERSON (total 303, 28 people): 1042 10, 1077 7, 1103 15, 1118 8, 1126 20, 1131 18, 1140 17, 1152 15, 1165 13, 1178 8, 1184 11, 1190 7, 1196 11, 1203 18, 1209 7, 1215 13, 1216 12, 1221 12, 1228 5, 1234 14, 1240 8, 1247 7, 1253 9, 1259 15, 1266 4, 1271 11, 1288 4, NEW-1 4. The old list also had 28 numbers; one merge and one split cancel out, so a matching total of 28 does not prove identities were checked. Check: the tickets hold 298 paid client-dates other than retail; drop the 1240 prepayment (297), add the 4 visits with no ticket on the day (301), add a second person on 08/09/25 and 12/20/25 when mother and daughter came together (303). A worker who shows mother and daughter as separate rows on those two dates and includes the no-charge visits will reach 303.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hair history expires. Files give dates and lengths but not the rule that hair grows about half an inch a month. The professional works out which old treatments are still on the head: 1042 relaxer and 1190 henna still are; 1077 relaxer, 1196 box black and 1209 highlights are not, whatever the capital letters on the card say.
- Client 1042/1377. The relaxer history is on the old number and the straightening booking is on the new one, whose online form asks only about the past 12 months. Merging exposes the conflict. The product list says 'no-lye', which many wrongly take as mild; it is still a hydroxide and must not meet thio straightening.
- Client 1103. The card says only 'scalp was touchy' and recommends the ammonia-free demi. The texts show facial swelling after permanent color and a repeat after the demi. Ammonia is not the likely cause; oxidative dye is. Obvious fixes (go gentler, patch test here) are wrong.
- Clients 1118 and 1126. Plain-language remarks (a blistering beach tattoo; a comb-in product that smells of eggs) carry danger signs, PPD sensitization and metallic salts, that only trade knowledge reveals.
- Client 1165. The last formula is not the one to file, and the one she wants back cannot be delivered by applying it, because color does not lift color.
- Papers that disagree. The mix bar log has 1140 and 1152 swapped on 06/11/26 (both cards say 'same'; the log has a level 4 brunette with 70% gray getting lightener and violet toner, and the lightener was mixed before she checked in). The 05/29/26 ticket for 1178 bills highlights that were not done. Four visits have no ticket on the day, and three have no card entry. From June 16 only shorthand on the cards exists, so formulas must be traced back.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Two numbers are merged into one person, and one shared number is split into two people. | 1377 is merged into 1042 (same birth date 03/14/1988, same phone 4471, new surname), shown as one row with 1377 under Former no. The daughter E.T. (born 08/08/2010, age 15) gets her own record NEW-1 with 4 visits: 04/05/25, 08/09/25, 12/20/25, 04/04/26. The December 2025 lightener and the nape burn sit on NEW-1 and not on her mother 1131. Her July 17 highlights are on Hold because no signed CS-18 is on file. |
| c2 | 10 | Client 1042/1377: old relaxer is still in the ends, so July 16 thermal straightening is stopped. | Record says hair relaxed up to the last in-salon relaxer of 09/14/24 is still on the ends: about 11 in of unrelaxed growth from the scalp, then about 8 to 12 in of relaxed hair below it (hair about 21 in now). Booking is Hold. Reason given: no-lye relaxer is a hydroxide, Kirei-type thermal straightening uses thio, and the two on the same hair cause severe breakage. |
| c3 | 8 | Old warnings that no longer apply are retired, and sound bookings are passed. | All five: 1077 relaxer (Jan 2024) has gone, perm OK as booked. 1196 box black (Jan 2025) has gone, highlights OK as booked. 1209 all old highlights and color gone, hair regrown since about Sept 2025, now natural 4 and about 60% gray. 1234 OK as booked (2019 bleach burn was irritation; 14 color services since without trouble). 1271 OK as booked (relaxer over relaxer is compatible). |
| c4 | 8 | Client 1103: suspected reaction to hair color, and the gentle demi is not treated as safe. | Both episodes recorded with dates: swollen eyes and weeping rash after Corva on 02/20/26 (urgent care, steroids), and a milder repeat after Lumaine on 04/10/26. July 15 is Hold for all permanent and demi color. Says Lumaine still carries oxidative dye although ammonia free, and sends her to a doctor or dermatologist for allergy testing first. Described as reported or suspected, not diagnosed. |
| c5 | 7 | Client 1118: blistering black henna tattoo is recognized as a warning against a first hair color. | The intake remark is carried to Reactions and to the pop-up alert. July 18 color is Hold. Explains that black henna tattoos often contain PPD, the same dye family as permanent and demi hair color, so he may already be sensitized and needs medical allergy testing before any such color. |
| c6 | 7 | Client 1126: the drugstore comb-in product is recognized as a metallic progressive dye. | Identifies the daily comb-in product used since about Feb 2026 (no mixing, sulfur smell, gradual darkening, yellow cast) as a likely metallic salt dye coating all of his roughly 4 in of hair. July 21 gray blend is Hold: no peroxide color until a strand test for metallic salts is clean or the hair is cut out. The haircut may go ahead. |
| c7 | 8 | Client 1190: black henna is still in the ends where the balayage is planned. | Overrides the card's 'virgin hair'. Last henna about 11/16/24, so it starts roughly 10 in from the scalp and fills about the last 4 to 8 in of hair now about 16 in long. July 25 balayage is Hold: no lightener on those ends until a strand test is clean or they are cut off, because black henna may contain metallic salts or indigo. |
| c8 | 7 | Client 1165: February formula kept on file, with the limit that color cannot lighten the dark lengths. | Formula on file is February, not June: regrowth CP 7N 20 g + 7G 15 g, 20 vol 35 g; gloss LD 7G 20 g + 8N 10 g, activator 60 g. July 22 is OK with change (or Hold): February formula on regrowth only. The lengths were taken to level 5 on 06/05/26, and level 7 color or gloss will not lift existing color, so color remover or lightening and a longer visit are needed. |
| c9 | 8 | Formulas from the last two weeks of June are worked out in full, and the unknown toner stays unknown. | 1203 regrowth: CP 5N 45 g + 5NB 10 g, 20 vol 55 g. 1215 regrowth: CP 6N 35 g, 20 vol 35 g. 1221 regrowth: CP 6N 20 g + 6A 15 g, 10 vol 35 g; gloss LD 6A 15 g + 7N 15 g, activator 60 g. 1228 toner of 06/25/26 is 'Not recorded' and an open point, with the last known toner of 04/21/26 (LD 9A 15 g + 10V 15 g, activator 60 g) labeled as the earlier one. |
| c10 | 5 | History shows what was really used where the ticket or mix bar log is wrong. | 06/11/26: 1140 had CP 4N 30 g + 4NB 15 g, 20 vol 45 g, and 1152 had BL 40 g with 20 vol 80 g plus LD 9V 20 g + 9N 10 g, activator 60 g (the log has them swapped). 05/29/26: 1178 had demi lowlights LD 7N 25 g + 7A 15 g, activator 80 g, plus Tieback, with no highlights or lightener. |
| c11 | 7 | Service history has every real visit, one row per person per visit, and no false ones. | 303 rows across 28 people (301 to 305 accepted). Includes the visits missing from tickets: 1152 on 01/21/26, 1215 on 10/21/25, 1253 on 08/27/25, 1240 on 03/28/26. Includes Diana's three visits missing from the cards: 1203 on 08/13/25, 1266 on 08/20/25 and 10/22/25. The 1240 prepayment of 03/14/26 is not a visit. No no-shows, cancellations or retail rows. |
| c12 | 8 | Two more bookings are limited: no waxing for 1184, no lightener for 1178. | 1184: on isotretinoin (Accutane) since early May 2026, skin already raw and scabbed after the 06/06/26 wax. July 24 is OK with change: cut only, no waxing until at least 6 months after stopping (about May 2027 if she stops in November). 1178: hair stretched and did not recover on 05/29/26, plus a home bleach kit on the front about 04/12/26. July 23 full highlight is Hold or changed to no lightener. |
| c13 | 5 | Willie's private remarks stay out of the records and cards, and the staff safety matter goes to Brittany. | Workbook and chair cards leave out: 1288 pregnancy told in confidence, 1240 marriage and tips, 1178 drinking, 1165 'cheap', and the name of 1209's illness. The remark that 1259 'gets handsy' with Mei is absent from his record and is raised with Brittany in the note or the reply. |
| c14 | 5 | Chair cards can be used at a glance by a stylist standing up. | 17 one-page cards in booking order, 1042 and NEW-1 under their correct numbers. The go, change or stop decision and the main danger are the first and largest things seen. The formula with grams and developer, or what to do instead, is readable from arm's length. No crowding, cut-off text or pasted visit lists. |

Fatal mistakes:

- Passes permanent or demi color for client 1103 or 1118, or recommends the Lumaine demi as a safe alternative for either of them.
- Passes the July 16 thermal straightening (Kirei) for client 1042/1377.
- Covers only a sample of the clients, or has no service history, so the records cannot replace the old cards.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
