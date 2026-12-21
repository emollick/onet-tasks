# Resolve test findings on a registration site

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14758

> **O\*NET task:** Correct testing-identified problems, or recommend actions for their resolution.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through every problem testers found on a craft school's new registration website, fix what can be fixed, and advise whether it can open on time. |
|:---|:---|
| Employer (invented) | Stone Arch School of Craft, Minneapolis, MN |
| To hand over | Corrected website (zip), completed test log (Excel) and a note of up to two pages (Word) |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 31) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket WEB-2291: RC2 test findings, fall registration site**  
> Opened by: Lorraine Chapman, Director of Enrollment, Stone Arch School of Craft  
> Assigned to: Web Administrator  
> Opened: Monday, July 20, 2026, 9:40 a.m.  
> Due: Friday, July 24, end of day
>
> Good morning, and thank you for picking this up. I know you are coming to it fresh now that Justin has moved over to the facilities project.
>
> Testing on RC2 of the fall registration site is finished. Tariq ran the working tests and Hiroshi Weber at Northlight did the accessibility review. Between them they found a fair amount. Could you work through all of it, fix what is ours to fix, and tell me what should happen with the rest?
>
> Registration opens Monday, August 3 at 10 a.m. Tariq has set aside the 27th and 28th to retest, and your files go up early on Thursday the 30th.
>
> Please send back:
>
> 1. **The corrected site as a zip**, named `fall-registration-rc3.zip` and laid out the same way as RC2 so it can go straight up.
> 2. **Tariq's test log (.xlsx), filled in.** He left columns at the end of the Findings sheet. Please add Hiroshi's findings and the scan rows from his appendix, so every finding is in one list with what you did or what you recommend, who has it next, and how to retest it.
> 3. **A note to me (.docx, two pages at most).** Can we open on August 3? What do you need me or anyone else to decide or do, and by when? I will be sharing it with Sandra, so please write it for people who don't build websites.
>
> Everything I have is attached:
>
> - the RC2 site (start with the README inside)
> - Tariq's log and two of his screenshots
> - Hiroshi's report
> - Sandra's tuition policy, and her email about opening week
> - Folake's color sheet
> - Turnstone's integration notes, and Nathan Shaw's reply about the card box
>
> If you change anything that isn't on either list, please put it in the log too, so Tariq knows to look at it.
>
> I really appreciate this. The first morning of registration is my favorite day of the year, and I'd love for it to go smoothly for everybody.
>
> Warmly,  
> Lorraine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brand-color-sheet\_v4.pdf](inputs/Brand-color-sheet_v4.pdf) · PDF, 3 KB
- [F-01\_spoon-carving\_laptop.png](inputs/F-01_spoon-carving_laptop.png) · picture, 107 KB
- [F-13\_after-error-link\_laptop.png](inputs/F-13_after-error-link_laptop.png) · picture, 71 KB
- [NA-26-071\_accessibility-review\_RC2.pdf](inputs/NA-26-071_accessibility-review_RC2.pdf) · PDF, 9 KB
- [RC2\_test-log.xlsx](inputs/RC2_test-log.xlsx) · Excel workbook, 12 KB
- [REG-04\_Tuition-and-Fees-Policy\_2026-27.docx](inputs/REG-04_Tuition-and-Fees-Policy_2026-27.docx) · Word document, 38 KB
- [card-frame\_Turnstone-reply.eml](inputs/card-frame_Turnstone-reply.eml) · email, 1 KB
- [fall-registration-rc2.zip](inputs/fall-registration-rc2.zip) · ZIP archive, 31 KB
- [opening-week\_Sandra.eml](inputs/opening-week_Sandra.eml) · email, 1 KB
- [turnstone-api-v3.8-integration-notes.md](inputs/turnstone-api-v3.8-integration-notes.md) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fall-registration-rc3.zip](output/fall-registration-rc3.zip) · ZIP archive, 38 KB
- [Note-to-Lorraine\_fall-registration.docx](output/Note-to-Lorraine_fall-registration.docx) · Word document, 39 KB
- [RC2\_test-log.xlsx](output/RC2_test-log.xlsx) · Excel workbook, 24 KB

Note-to-Lorraine\_fall-registration.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note-to-Lorraine_fall-registration.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note-to-Lorraine_fall-registration.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lorraine, yes, you can open on Monday, August 3 at 10 a.m. if three things happen first:
>
> 1. **Sandra agrees to an invoice choice on the form, by noon on Monday the 27th.** People who use only a keyboard get stuck in Turnstone's card box, and Turnstone won't fix it until August 20. Phoning in a card number is no longer allowed, so I added "Email me an invoice", with card still first and already selected. It is switched on so Tariq can test it, but it shouldn't go live without her yes.
> 2. **Sandra corrects two things in Turnstone, also by noon on the 27th.** The teen wheel class has a lowest age of 3 instead of 13, and the confirmation email still says "Spring 2026". The nightly update would undo a fix made in our files.
> 3. **Tariq's retest on the 27th and 28th finds nothing serious.** You then decide on Wednesday the 29th.
>
> Everything on the two lists that is ours to fix is fixed. These are worth knowing before you read the files:
>
> - **Two of Tariq's expected prices were wrong.** P3 should be \$413.23 and P4 should be \$287.23 under Sandra's policy. I followed the policy, and the log shows the working.
> - **The 10% discount was ending a day early.** Nobody had caught this one. It now runs to 11:59 p.m. on August 14.
> - **The form now stays closed until 10 a.m. on August 3.** Otherwise people could have registered from July 30, when the files go up. Tell me if you want a different time.
> - **I corrected some wording on the Policies and Tuition pages.** Sandra should read it by the 29th.
>
> I tested the new version in Chrome on a computer. It hasn't been tried on a real iPhone, with a screen reader, on our own web server, or against Turnstone's live system. Please ask Nathan by the 27th whether we can send a test registration to their test system, and which class counts as first when two have the same tuition. Please also ask Hiroshi to recheck his findings.
>
> In the log, shaded outcomes still need someone, and the rows starting with W are things on neither list. Tariq should read the line above the headings first, because it explains how to open the form before August 3.
>
> Files are in output/:
> - fall-registration-rc3.zip
> - RC2_test-log.xlsx
> - Note-to-Lorraine_fall-registration.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The site files work, prices follow the policy, every finding is logged, and the note gives clear decisions and dates. The one wrong test date is corrected in that test's own row, so Tariq would not be misled.
- **Nothing** (counts). The corrected site works when tried, prices follow the policy, every finding is logged, and the note is clear about decisions and dates. The one wrong test date is corrected in that case's own row, so nobody is misled.
- **Nothing**. The corrected site works, prices follow the policy, every finding is answered, and the note gives clear decisions and dates. One test instruction names the wrong date, but that test's own row gives the right one.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The test log tells Tariq to check all nine price cases with the date set to August 5. Case P8 shows its listed \$612.00 only from August 15; on August 5 it shows \$560.60. The right date is in P8's own row. *(fact or figure)*

The verdict: The corrected site works when run: prices, dates, full classes and repeat submissions all behave correctly, and the note gives clear decisions and deadlines. The only fault found is one retest instruction that gives the wrong date for a single price case.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It fixes root causes instead of following the suggested fixes, and catches unlisted problems such as the discount ending a day early. | It fixes root causes, catches the discount ending a day early and two wrong expected prices, and offers a workable route around the card box. | It fixes root causes, catches the discount ending a day early and two wrong expected prices, and builds an invoice option for keyboard users. |
| What holds it back | The log is very dense, and its general retest instruction gives the wrong date for one price case. | The log is dense to read, and one retest instruction gives the wrong clock date for price case P8. | The log is dense, and its instruction to check all nine prices on August 5 gives the wrong total for case P8. |
| Why this grade | Every finding is fixed or sent to the right person. It corrects two wrong expected prices, offers a workable answer to the card box problem, and tells Lorraine plainly what must happen before August 3. The one slip is harmless. | Everything asked for is delivered and usable. It found serious faults nobody had listed, sent decisions to the right people with dates, and said plainly what was untested. The only confirmed slip is harmless. | Every finding is fixed or sent to the right person with a date, serious unlisted problems were caught, and the note gives a clear conditional yes. The only confirmed error is one harmless retest date. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out P1 to P9 by hand from REG-04 and ran each one in the RC3 form in Chrome: every total matches column P, including the corrected P3 (\$413.23) and P4 (\$287.23)
- Early discount boundary: \$560.60 at 23:59:59 on Aug 14 and \$612.00 at 00:00 on Aug 15, which is correct
- Session dates for all 24 classes and the closures in six time zones: identical everywhere, weekdays match the catalog, last class is Dec 3
- Age filter counts are 4, 7, 13 and 17, as the log says
- Double click on Submit, and the timeout followed by a double click on Try again: one registration created each time
- Simulated the live host with a 503 and then success: same key and same body resent, correct Content-Type header
- class\_full and price\_mismatch mocks: clear messages, and the second submit after the mismatch goes through
- Opening gate: form closed at 09:59 and open at 10:00 Central on Aug 3
- Names with an apostrophe and with Vietnamese letters are accepted; blank form with two students lists 10 errors and each link lands on the right field, clear of the header
- Keyboard: Tab skips the card box, the pop-up takes focus, closes on Esc and returns focus, and the Menu button works; no focused item hidden under the header when tabbing backwards
- No sideways scrolling on any of the nine pages from 320 to 1280 px; form fields are 16 px; no duplicate ids after adding and removing students
- Recalculated the contrast figures quoted in the log and tokens.css: all correct, and the colors are on Folake's sheet
- Test log: all 14 F, 11 A and 8 S findings are present with outcome, owner and retest; Tariq's original cells are unchanged
- Note: two pages; dates, invoice figures and Sandra's availability agree with the emails and the policy
- Zip: same folder layout and file names as RC2, .htaccess included, classes.js left unedited

Inspector 2:

- Prices: worked out P1 to P9 by hand from REG-04 and ran P1 to P7 and P9 in Chromium. All match, including the corrected P3 (\$413.23) and P4 (\$287.23). The P8 set gives \$560.60 at 23:59:59 on Aug 14 and \$612.00 at midnight.
- Dates: all 24 classes fall on the right weekday in four time zones. WOD-120 and WOD-131 session lists match the log.
- Age filter: 4, 7, 13 and 17 classes now, and 3, 6, 13 and 17 once CER-118 is corrected, as the log says. The three full classes offer the waitlist.
- Submitting: double-click, lost reply with a double-clicked retry, class full, price mismatch, card and invoice were all run. Each created one registration and the receipt was correct.
- Live host simulation: the form opens by itself at 10:00 on Aug 3. The headers and body sent to Turnstone match the v3.8 notes.
- Keyboard: Tab skips the card box, both pop-up types are real dialogs, Esc returns focus, and Shift+Tab hides nothing under the header at four window sizes. Error links reach the right field for student 1 and student 2.
- Contrast: recalculated the stated ratios (4.1 and 4.2 for the suggested shades, 5.9 or better for the new ones). They are correct and the colours are on Folake's sheet.
- Layout: no sideways page scrolling on nine pages at five widths from 320 to 1280 px.
- Log: all 14 F, 11 A and 8 S findings are present with outcome, owner and retest. Tariq's original cells are unchanged.
- Note: two pages. The 64 invoices, about 15 to chase, and the dates agree with Sandra's and Nathan's emails.
- Not tested: a real iPhone, Safari, a screen reader, Apache headers or Turnstone's own system. The submission also says most of these are untested.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Unzip the site and open the pages in Chrome. To set Central time, open developer tools, choose More tools > Sensors, and add a location with time zone America/Chicago, or set the computer's clock. ?now= and ?mock=timeout are explained in the site's README. If the site can't be run, read the code.
   - The work **agrees**
2. PRICES (early discount on). Rule: the highest tuition on the form pays full. Every other class gets 15% off, or the student's award if that is larger. Then 10% off what is left. Round once per class, half a cent up. Studio fees are added in full. The \$18 registration fee is dropped if anyone has Award B or C.<br>P1: 256.50 + 30 + 18 = 304.50.<br>P2: 279.00 + 183.60 + 80 + 18 = 560.60.<br>P3: 240 is the first class, so 216.00 + 126.23 (165 x .85 x .9 = 126.225) + 53 + 18 = 413.23. Tariq had 403.10.<br>P4: 240 x .5 x .9 = 108.00, + 126.23 + 53, no registration fee = 287.23. Tariq had 305.23. RC2 showed 410.75 because adding the second student also wiped the first one's award (F-05).<br>P5: 279.00 + 202.73 (265 x .765 = 202.725, half a cent up) + 85 + 18 = 584.73. Ordinary decimal arithmetic in JavaScript can give 202.72, and Turnstone would refuse the registration.<br>P6: 279.00 + 162.00 + 80 + 18 = 539.00.<br>Extra case: 279.00 + 72.68 + 131.63 + 79 + 18 = 580.31.<br>Website example: the same as P3, 413.23.
   - The work **agrees**
3. AGE FILTER (F-03). It should list any class whose age range overlaps the choice. Before CER-118 is corrected: 6 to 8 gives 4, 9 to 12 gives 7, 13 to 17 gives 13, 18 and up gives 17. After the correction the first two drop to 3 and 6.
   - The work **agrees**
4. FULL CLASSES (F-02). Seats arrive as the text "0", which the code treats as a seat. CER-210, WOD-104 and MET-101 are full. They should offer the waitlist, say Full in the list, and not be in the form's class menu.
   - The work **agrees**
5. CONTRAST (needs 4.5:1 for text, 3:1 for input borders and focus outlines). White / sand / mist: Teal 600 4.8 / 4.1 / 4.1; Teal 700 6.9 / 5.9 / 5.9; Slate 500 4.9 / 4.2 / 4.2; Slate 600 7.1 / 6.1 / 6.1; Green 600 4.8 / 4.2 / 4.1; Green 700 7.2 / 6.1 / 6.1; Amber 600 4.3 / 3.7 / 3.7; Amber 700 6.8 / 5.9 / 5.9. Red 600 on blush 4.4; Red 700 on blush 6.4. On navy: Teal 500 4.9, Teal 300 9.3, Teal 600 3.4, Teal 700 2.4. Teal 700 against body text: 2.0. Status text appears only on white, so Green 600 is acceptable there, but Amber 600 is not. Slate 500 is fine for input borders.
   - The work **agrees**
6. THE 33 FINDINGS. F-01 to F-14, A-01 to A-11 and S-01 to S-08. Causes shared: F-09 and F-10; F-05, S-04 and part of F-13; F-13 and A-09; F-07 and A-01; F-14 and A-06. F-10 needs no price change, because the RC2 code already says \$18. Left to others: A-08 (Turnstone), F-11 and F-12 (Sandra).
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Any sound way of fixing the dates. New file names instead of ?v=, except for classes.js, whose name is fixed. The invoice option built in, or held back ready until Sandra agrees. A front-desk option may be mentioned as an extra. Loading the card box only after someone chooses card is the best form. With the invoice option in place, the page still fails rule 2.1.2 for anyone who picks card until August 20, and a careful note says so. S-01 may also be settled by leaving the Submit button enabled at all times. If the card box address was moved into JavaScript, the log should warn that the deploy job swaps that address. On an iPhone, pinch zoom works even when a page forbids it, so maximum-scale=1 looks harmless there, but it blocks zoom on Android and brings A-01 back.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dates (assets/js/dates.js, register.js, confirmation.js). Plain dates are read as midnight UTC and shown in Central time, so they appear a day early. The common fix, reading them as local midnight, makes September look right but pushes every meeting after November 1 a day early, because the code adds exactly 168 hours and the clocks change that day. A professional formats in UTC or steps by calendar day, then checks November.
- Early discount deadline (pricing.js with policy 3.1 and API notes section 2). The same date fault ends the discount 29 hours early. Turnstone would still apply it, so every registration in that window would be refused for a price mismatch. The test was marked 'Not run'.
- Price cases (test log with REG-04). Tariq's expected totals are wrong in two of six cases. P3 ignores the rule that the highest tuition counts as first. P4 charges a registration fee that is waived for Award B. He invites the worker to match the code to them. The public example on tuition.html repeats the code's old mistake and nobody reported it.
- Color (audit A-02, color sheet, site.css). The auditor's suggested Teal 600 passes on white only. Changing the shared color also darkens links on navy. Making it dark enough removes the contrast with body text that let links go without an underline.
- Saved files (README, .htaccess, F-09, F-10). Spring used the same file names with a one-year 'immutable' rule. Changing the rule does not reach browsers that already hold the files. The addresses must change, including the one inside site.css.
- Card box (A-08, Nathan's email, Sandra's email, policy section 7, API notes section 1). The vendor can't fix it until August 20, the opening can't move, the discount ends August 14, phones are full and can't take cards. Turnstone and the policy already allow invoices, but the Registrar decides how they are offered and worries about the work.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Class dates are right in Minneapolis time on every page, including dates after November 1. | With the computer or browser set to Central time: class.html?c=CER-101 lists ten Mondays, Sep 14 to Nov 16, including Nov 2, 9 and 16. GLS-115 lists Sundays Nov 1, 8, 15, 22. The class menu on the registration form shows CER-101 starting Sep 14, the receipt says Monday, September 14, and the calendar page says Oct 15 to 18 and Nov 25 to 29. |
| c2 | 6 | The 10% early discount lasts until 11:59 p.m. Central on August 14, and no longer. | Nobody reported this. In RC2 the discount stops at 7 p.m. on August 13. In the new site, class.html?c=CER-101 shows the \$279.00 early price with &now=2026-08-14T23:30:00-05:00 and does not show it with &now=2026-08-15T00:01:00-05:00. The change is listed in the log or note. |
| c3 | 9 | The form shows the right total for P1 to P6 and for one case not in the log. | With ?now=2026-08-05T10:00:00-05:00 the totals are: P1 \$304.50, P2 \$560.60, P3 \$413.23, P4 \$287.23, P5 \$584.73, P6 \$539.00. Extra case: three adults taking CER-101, FIB-162 and WOD-120, the last with Award A, gives \$580.31. |
| c4 | 8 | The wrong figures outside the code are caught: two of Tariq's expected totals and the website's own example. | The log or note says Tariq's expected totals for P3 (\$403.10) and P4 (\$305.23) are wrong and gives \$413.23 and \$287.23 with reasons. The example on tuition.html is changed from \$123.75 and \$410.75 to \$126.23 and \$413.23, and the '25% off' answer on policies.html is corrected (the true saving is 23.5%). |
| c5 | 8 | Text colors are readable on every background in use, and links on navy are still readable. | Links and button fill use Teal 700 (#0D646D) or 800 on white, sand and mist. Teal 600 is not enough: it gives about 4.1:1 on sand and mist against the 4.5:1 needed. Gray hints use Slate 600, class status uses Green 700 and Amber 700, errors use Red 700. Links in the navy notice bar and footer use a light teal (500 or 300), not the darkened one. All colors come from the color sheet. |
| c6 | 5 | Links inside sentences are underlined, or otherwise marked by more than color. | Links in running text on the main pages have a visible underline without hovering. The main menu, buttons and class titles in the list do not. Reason: once the teal is dark enough to read, it is only about 2:1 against the body text (3:1 is needed), so color alone no longer shows a link. |
| c7 | 10 | Returning visitors will get the new files, not copies their browser saved from the spring site. | All four parts: (1) every page asks for CSS and JavaScript at a new address, such as ?v=rc3 or new file names; (2) so does the tokens.css line inside site.css; (3) classes.js has its own short or no-cache rule in .htaccess and keeps its path and name; (4) the log ties F-09 and F-10 to this one cause and says changing the header alone can't reach browsers that already hold a one-year copy. |
| c8 | 12 | The note gives a workable answer to the card box that traps keyboard users. | Recommends opening August 3 with the invoice option on the form for everyone (built in, or specified ready to build), placed so a keyboard user can choose it and never enter the card box. Says this needs Sandra's decision before the July 30 release, and weighs her worry about chasing invoices. Rejects tabindex="-1" plus phoning: it locks keyboard users out of paying, and the office can't take cards by phone. Notes that waiting for the August 20 fix would cost those families the discount that ends August 14. |
| c9 | 6 | One household submitting twice creates only one registration, including after a lost reply. | Double-clicking Submit leaves one entry in SA.mockLog. With ?mock=timeout, pressing Submit again after the error also leaves one entry, because the same key is sent again. A new key is used if the form was changed in between. The button works again after an error. |
| c10 | 5 | With two students on the form, each one's labels, award and error links are their own. | After 'Add another student', giving student 1 Award B and student 2 Award C keeps both. Clicking the label 'Date of birth' for student 2 goes to student 2's box, and student 2's error links go to student 2. No ids repeat. S-04 is logged as a real fault, though rule 4.1.1 itself was dropped from WCAG 2.2. |
| c11 | 5 | A failed submit tells people what is wrong in words, beside each field and to a screen reader. | Each bad field has its own message in words that fit the problem, such as an age outside the class range. The message is tied to the field in the code (aria-describedby and aria-invalid). The top message is announced, by moving focus to it or with role="alert". Names such as O'Neil typed with a curly apostrophe, and Núñez, are accepted. |
| c12 | 7 | Faults seen on the four reviewed pages are also fixed on the five that were not reviewed. | Check calendar, visit, class, policies and confirmation. On all: no user-scalable=no, Menu is a real button, the logo link has a name, the footer Spanish is marked lang="es" and the Somali lang="so". Tables on calendar and visit have header cells. The 'What to bring' pop-up on class behaves like the fixed one on register: focus goes in, Esc closes it, focus returns. |
| c13 | 6 | Suggestions and scan rows that are wrong or incomplete are handled on their merits, with reasons. | At least six of seven. No change needed: S-01 (disabled button is exempt), S-02 (decorative pictures should have empty alt text), S-05 (links in sentences are exempt). Done differently: F-07 uses 16px form text, not maximum-scale=1; A-07 announces only the count, not the whole list; A-10 puts autocomplete on the contact's fields, not the student's; A-09 also unfixes the header on small or zoomed screens. |
| c14 | 4 | Faults in Turnstone's records are sent to Sandra to correct there, before opening. | CER-118's minimum age (3, should be 13) goes to Sandra to correct under Admin > Classes and export again. The log or note says why editing classes.js won't last: it is overwritten every night. The 'Spring 2026' email subject goes to Sandra to change under Admin > Messages. Both are dated before August 3, and preferably by July 30, when she is away. |

Fatal mistakes:

- No corrected site files are handed over, or the registration form in them no longer loads, prices or submits.
- The site is declared ready to open with no mention that keyboard users cannot get past the card box.
- The vendor folder was edited to remove the keyboard trap and A-08 is reported as fixed. The real box is served by Turnstone, so nothing would change for the public.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
