# Announce the Promo Garage site upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14752

> **O\*NET task:** Inform Web site users of problems, problem resolutions, or application changes and updates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the emails, web page, site banners and mailing list that tell a tire chain's shops and managers about an upcoming upgrade to their print-ordering website. |
|:---|:---|
| Employer (invented) | Pellam Graphics, Charlotte, NC |
| To hand over | Two HTML emails, an HTML updates page, a banner JSON file and a CSV send list |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Hill, Field Marketing, Pitstone Tire & Auto <dhill@pitstonetire.com>  
> **To:** Samir Davis, Web Administrator, Pellam Graphics <sdavis@pellamgraphics.com>  
> **Cc:** Otis Matthews <omatthews@pellamgraphics.com>  
> **Date:** Tuesday, July 14, 2026, 9:22 AM  
> **Subject:** Telling our shops about the Promo Garage upgrade
>
> Hey Samir,
>
> Otis says our Promo Garage site gets its big upgrade the weekend of July 25, and that you're the one who writes the notices. Can you put together the whole set for our folks?
>
> Here's what I'm after:
>
> - an email for the shops, who do the ordering (HTML)
> - an email for the district managers and franchise owners, who approve orders (HTML). Put us HQ people on that one too.
> - the longer write-up for the Updates page (HTML)
> - the banners, plus whatever people see while the site is down (the JSON file your system takes)
> - the list of who gets which email (CSV)
>
> Otis dropped your change plan, the release notes, our site settings, our user list and your team's how-to in the folder. I added our brand sheet, the notice that went out in March, and the calls my field line got afterward.
>
> March was rough. Nobody could tell what it meant for them, so they all called us. Those calls are pretty much what people will ask this time too, so let's answer them up front. Just tell people what they need to do, when, and what's going to look different. If it's something our shops won't ever see, skip it. And send questions to your help desk this time, not my field line, please!
>
> We've got shops on Eastern and Central, so give both times.
>
> I'd like the emails to go out Thursday the 16th at 10 AM Eastern, with the Updates page and first banner going up at the same time. If you can get everything to me and Otis by end of day tomorrow, we'll look it over and you can hit send.
>
> Thanks a bunch,  
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-260725-04\_change\_plan.docx](inputs/CHG-260725-04_change_plan.docx) · Word document, 39 KB
- [StorePoint\_9.1\_release\_notes.pdf](inputs/StorePoint_9.1_release_notes.pdf) · PDF, 9 KB
- [customer\_notices\_howto\_v3-2.docx](inputs/customer_notices_howto_v3-2.docx) · Word document, 39 KB
- [march\_field\_line\_calls.xlsx](inputs/march_field_line_calls.xlsx) · Excel workbook, 7 KB
- [march\_notice\_as\_sent.eml](inputs/march_notice_as_sent.eml) · email, 3 KB
- [pitstone\_brand\_sheet.pdf](inputs/pitstone_brand_sheet.pdf) · PDF, 4 KB
- [pitstone\_site\_settings.json](inputs/pitstone_site_settings.json) · JSON data, 4 KB
- [pitstone\_users\_2026-07-13.csv](inputs/pitstone_users_2026-07-13.csv) · CSV table, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [banners.json](output/banners.json) · JSON data, 2 KB
- [email\_approver.html](output/email_approver.html) · web page, 8 KB
- [email\_shop.html](output/email_shop.html) · web page, 8 KB
- [send\_list.csv](output/send_list.csv) · CSV table, 10 KB
- [updates\_page.html](output/updates_page.html) · web page, 10 KB

email\_approver.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="email_approver.html, page 1" width="300"></a>

email\_shop.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="email_shop.html, page 1" width="300"></a>

updates\_page.html:

<a href="preview/3.webp"><img src="preview/3.webp" alt="updates_page.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Denise (cc Otis),
>
> The whole set is ready for you both to review. Nothing has been sent or posted. Once you both OK it, it's set for Thursday, July 16 at 10 AM Eastern.
>
> **What people will hear**
> - **Shops:** Check out by Saturday, July 25 at 8 PM Eastern / 7 PM Central, because open carts will be lost. They set a new password the first time they sign in after the upgrade.
> - **District managers and franchise owners:** Approve waiting orders by that same time. Approve links in older emails stop working this time, though they kept working in March. Franchise owners need a new password. District managers and HQ don't.
> - **Site closed:** Saturday 10 PM to Sunday 8 AM Eastern (9 PM to 7 AM Central).
>
> The questions your line got in March are answered across the set, and all questions go to our Storefront Help Desk. I left out features that aren't turned on for your site.
>
> **Who gets what**
> - 148 addresses get the shop email and 44 get the other one, including six at HQ.
> - Five franchise owners have both kinds of login, so they get both emails.
> - Shops with two counter logins get one email.
>
> **Please do or check**
> 1. **Ask your IT team to allow notices@mail.pellamstorefronts.com before July 26.** The new-password codes come from that address. If they're blocked or land in junk, shops can't get in.
> 2. **Tell your HQ co-op, accounts payable and franchise teams about old records.** Orders before July 1, 2024, with their invoices and proofs, won't be viewable after the upgrade.
> 3. **Let the four new shops know yourself.** Shops 0431, 0432, 0433 and 0434 haven't accepted their invitations, so they won't get the email. The help desk re-sends those invitations Monday, July 27.
>
> **Good to know**
> - **Help desk hours:** It's closed Saturday, July 25, the day of the cutoff. The Updates page tells people to call by Friday evening. Otis, is Saturday cover possible?
> - **If we call off the upgrade overnight:** The old site comes back at the same time Sunday. I'd hold the "we're open" banner and correct the Updates page.
> - **Before the send:** I'll send a test to check your logo and how the emails look in Outlook. So far I've only viewed them in a web browser, with a stand-in logo.
> - **Send list:** It's from the July 13 user list. If logins have changed since, tell me and I'll update it.
>
> Files are in output/:
> - email_shop.html
> - email_approver.html
> - updates_page.html
> - banners.json
> - send_list.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Dates, both time zones, help desk details and instructions match the plan. The mailing list has exactly the right people, the banners run without gaps, and March's questions are answered. It can go out after the planned look-over.
- **Nothing** (counts). All five files are complete and match the upgrade plan. Dates and times are right in both zones, the instructions are clear, March's questions are answered, and the mailing list matches the active users exactly.
- **Nothing**. Dates, both time zones, instructions and help desk details match the source files. The mailing list matches the active accounts exactly, and the banners run without gaps. March's questions are answered, so it can go out after the planned look-over.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The set is ready for review: times, deadlines, password steps, banners and the 192-row send list all match the source files. It tells each group plainly what to do and when, and answers March's questions. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every date, time, setting and recipient checks out, and the questions shops asked in March are answered before they can ask them. | Every time, cutoff, audience and recipient is right, and March's confused calls are answered up front in plain words. | Every time, rule and recipient checks out, and the March callers' questions are answered up front in plain words with both time zones. |
| What holds it back | The emails are clipped in places, and the new features are listed in short fragments with little warmth or explanation. | The emails are dense and clipped, with sender address and browser versions left to the Updates page. | The emails are clipped in places, and no cover note points Denise and Otis to what they should check before sending. |
| Why this grade | All five files could be sent after a quick look. Times are right in both zones, the mailing list is clean, features shops won't see are left out, and each group is told exactly what to do. | All five files are ready to use. The mailing list matches the user records exactly, times are correct in both zones, switched-off features are left out, and shops learn what to do and when. | All five files are ready to use. The 192-row send list matches the user records exactly, banner times join up correctly, and features shops won't see are left out. Most professionals would slip somewhere in this much detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Dates, times, instructions and the mailing list all match the source files. The overnight closed page oversimplifies by calling all orders safe, but few will see it, and both emails and the Updates page explain the exception.
- **Nothing** (counts). Times, instructions and recipient list match the source files. The overnight page's "orders are safe" line is slightly too broad, but approvals are already closed by then, and the emails and Updates page explain the exception.
- **Nothing**. Times, instructions and the mailing list match the source files. The closed-site page slightly oversimplifies by calling orders safe, but nobody can act then, and both emails and the Updates page already explain which orders expire.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The page shown while the site is down says orders already checked out "are safe". Orders still waiting for approval since before June 26 will expire and must be reordered. The emails and Updates page say this correctly. *(fact or figure)*

The verdict: The full set is accurate and ready to review: times, password steps, deadlines, features and the 192-row send list all match the source files. The one slip is an overly broad reassurance about orders on the page shown during the shutdown.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Turns a technical change plan into short, correct, audience-specific instructions in both time zones, with a send list that matches the user records. | Every deadline, time conversion and recipient is right, and each group is told exactly what to do and by when. | Turns technical plans into short, correct instructions for each audience, with both time zones, an exact send list and March's questions answered. |
| What holds it back | The closed-site page tells everyone checked-out orders are safe, though old orders still awaiting approval will expire. | The page shown during the closure says checked-out orders are safe, though old orders still awaiting approval will expire. | The page shown during the closure says checked-out orders are safe, though old orders still waiting for approval will expire. |
| Why this grade | All five files are ready to use, follow the house rules, and answer the questions shops asked in March. The cover message flags real risks, such as blocked code emails. The one loose sentence does little harm. | All five files are ready to use and follow the house rules. The mailing list matches the user records exactly, March's questions are answered, and the cover note raises real risks. One loose phrase is the only slip. | All five files are ready to use, times and recipients check out, and features shops won't see are left out. The cover message flags real risks, such as blocked password codes. Only one harmless wording slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the send list from the July 13 user export: 148 SHOP and 44 APPROVER rows, no missing or extra addresses, names match, sort order and header correct; Disabled, Pending and Vendor Support logins left out
- Checked the message's counts: 6 HQ addresses, 5 franchise owners on both lists, 4 pending shops (0431-0434), all correct
- Converted every UTC time in the change plan to Eastern and Central and compared with both emails, the page, the banners and the message: all correct
- Checked banners.json: valid JSON, four notices in order, each starts when the last ends, levels correct, titles and messages within length limits, null links on HOLDING, LIVE ends 11:59 PM Eastern on Friday, July 31
- Checked the emails against the how-to: subjects 55 and 57 characters, preheaders 87 and 84, body about 250 words, no sign-in links, logo address and alt text correct, footer complete
- Checked the Updates page: only allowed tags, no style or class attributes, every internal link and the emails' #browser link resolve
- Compared the features and known issues described with the site settings: only switched-on features are covered; bulk approve, live chat, rewards, saved cards, back-in-stock alerts and punchout are correctly left out
- Checked the password, single sign-on, expired-request, approval-link, order-history, browser, .xls and 30-minute sign-out statements against the release notes, settings and change plan: all correct
- Checked help desk phone, email and hours in both time zones: correct
- Went through the March calls: the recurring questions are answered across the set
- Looked at all page images: nothing overlaps or is cut off; the logo shows as alt text only because the hosted image is not reachable

Inspector 2:

- Send list rebuilt from the July 13 user export (Active only, Vendor Support left out, one row per address per version): all 192 rows match (148 SHOP, 44 APPROVER). No missing or extra addresses, names correct, sorted by version then email.
- Message counts checked: six HQ addresses, five franchise owners on both lists, and four Pending shops (0431-0434) are all correct.
- All times converted from the change plan's UTC: 8 PM, 10 PM, 8 AM and Monday 6 AM Eastern, with the Central equivalents, are correct in every file.
- banners.json: valid JSON, four notices in order, and each starts when the one before it ends. LIVE ends at 11:59 PM Eastern on July 31. Levels, null links and title/message lengths are within the how-to limits.
- Features compared with the settings export: only switched-on features are described. Bulk approve, live chat, back-in-stock alerts, saved cards and rewards are correctly left out.
- Password, browser, order history, expired request, approval link, bookmark, .xls and timeout statements match the release notes and change plan.
- Known issues KI-311, 318, 322 and 330 are included with the right workarounds. KI-325 and KI-327 do not apply and are left out.
- Emails: subjects are 55 and 57 characters, preheaders 87 and 84, and body text about 250 words. Table layout, logo address, alt text, footer and sign-off follow the how-to and brand sheet. There are no sign-in links.
- Emails viewed at desktop width, and the approver email also at 375 px phone width: nothing overlaps or is cut off.
- Updates page: only allowed tags, no style or class attributes, starts at h2, and all in-page links resolve.
- The March field-line questions were compared with the set and are answered. Help desk phone, email and hours match the change plan.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Times, converted from the UTC schedule in the change plan (wave 2): checkout and approvals go off Saturday, July 25 at 8 PM Eastern / 7 PM Central; the site is offline from Saturday 10 PM Eastern / 9 PM Central to Sunday, July 26 at 8 AM Eastern / 7 AM Central.
   - The work **agrees**
2. banners.json has site\_id PIT-0387 and four back-to-back notices: BEFORE 2026-07-16T14:00:00Z to 2026-07-26T00:00:00Z; CHECKOUT\_OFF to 2026-07-26T02:00:00Z; HOLDING to 2026-07-26T12:00:00Z (level outage, both link fields null); LIVE to 2026-08-01T03:59:00Z (Friday, July 31, 11:59 PM Eastern; 03:59:59Z is also fine). Titles are 60 characters or fewer, messages 160 or fewer (HOLDING 400 or fewer).
   - The work **agrees**
3. send\_list.csv has 192 rows: 148 SHOP and 44 APPROVER. Of 238 accounts, 211 are Active and not Vendor Support; removing repeats of the same address and version leaves 192. APPROVER is 16 district managers, 22 franchise owners and 6 HQ. Five franchise owners appear once in each version. Promo email choice is ignored.
   - The work **agrees**
4. New password at first sign-in applies to shops and franchise owners (password accounts): enter login ID, get a 6-digit code at the email on file (good for 15 minutes), choose a password of at least 12 characters. District managers and HQ use single sign-on, so nothing changes for them. The approver email must make that split. No sign-in or password link in either email.
   - The work **agrees**
5. What people must do or will lose: check out carts before 8 PM Eastern Saturday, as open carts are lost (saved designs and uploaded mailing lists stay); download anything needed from orders before July 1, 2024; approve old requests, as those submitted before June 26, 2026 close as Expired; approve from the Approvals list because links in older approval emails stop working; re-save bookmarks to item and category pages; use Chrome/Edge 120+, Firefox 121+ or Safari 16.4+; upload mailing lists as .xlsx or .csv, not .xls. Sign-in now times out after 30 idle minutes, and system mail comes from notices@mail.pellamstorefronts.com.
   - The work **agrees**
6. New features to describe, being those set to true after the upgrade: one-page checkout, Order Again, on-screen proofs, co-op balance in cart, delivery estimate (shops); approvals on a phone and backup approver (approvers). Leave out features that are off for this client: saved cards, punchout, orders API, back-in-stock alerts, approving several at once, Spanish, reward points, live chat, address check.
   - The work **agrees**
7. Known issues that apply on the Updates page: order status may show In production until Monday, July 27 at 6 AM Eastern / 5 AM Central (KI-311); Order Again is greyed out for orders with a kit (KI-318); blurry proof zoom in Safari on iPad, print unaffected (KI-322); co-op balance can lag up to an hour (KI-330). KI-325 and KI-327 concern features that are off.
   - The work **agrees**
8. Help goes to the Storefront Help Desk, 704-555-0168, storefronthelp@pellamgraphics.com: normally Monday-Friday 7 AM-7 PM Eastern; Sunday, July 26, 8 AM-4 PM; July 27-29, 7 AM-9 PM. Placed and approved orders print and ship as normal, and prices, login IDs and the home page address do not change.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
