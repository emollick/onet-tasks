# Standardize who can access the boathouse website

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14748

> **O\*NET task:** Identify, standardize, and communicate levels of access and security.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out who can do what across a small nonprofit's web systems, then set, build and explain a new access standard. |
|:---|:---|
| Employer (invented) | Mission Creek Community Boathouse, San Francisco, CA |
| To hand over | Excel access workbook, Word access standard, roles.json with a Word page for the developer, one-page Word staff note, short Word reply to the Executive Director |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **1 hour 45 minutes**, so 94.2% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 45 minutes, 2 hours 5 minutes) |
| Mistakes that matter | **10**, and 3 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Walsh, Executive Director  
> **To:** Noah Rios, Web Administrator  
> **Date:** Tuesday, February 10, 2026, 11:52 AM  
> **Subject:** who can get into what
>
> Noah,
>
> Between the pier lease call and the county, so this is choppy.
>
> I want the logins sorted out properly, once. Farallon renews us on the 27th and their new web endorsement starts that day (attached. I sent their questionnaire back on the 30th so that part's done). Arthur has it on the finance committee agenda for Thursday the 19th.
>
> What I need from you:
>
> 1. A workbook (.xlsx). Every login, key and token on every system: whose it is, what it can do today, what level it goes to, what changes and in what order. At the front, for Arthur, three questions answered with names, today and after. Who can change the website or who gets into it? Who can read the kids' health information? Who can give money back?
> 2. The standard itself (Word, four pages at most). Six levels or fewer, which jobs get which, and how somebody gets access, changes it and loses it. The committee has to be able to adopt it and Farallon has to be able to read it.
> 3. A new roles.json, same format as the old one, ready to load. With it, a page for Kyle (Word) covering anything else he has to change. He has four hours left on February and he's on planes until Friday, so write it so he doesn't have to call you.
> 4. A one-page note from me to all staff and volunteers (Word). Plain English. The dock people will read it on a phone.
>
> And a short reply to me (Word is fine) with whatever I have to decide or do myself.
>
> In the folder: the exports you pulled yesterday, Patrick's people list, the spring class list, the board policies, and what everyone told me they use. I can find about \$25 a month for tools, no more. Tuan has been gone since August, so just delete whatever is his.
>
> I want it running before youth classes start on the 28th. The dock can't be without the closure banner for even one morning, and it's a long weekend coming with rain in it.
>
> End of day Thursday please.
>
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Farallon\_web\_access\_endorsement\_and\_questionnaire.pdf](inputs/Farallon_web_access_endorsement_and_questionnaire.pdf) · PDF, 6 KB
- [board\_policy\_extracts.docx](inputs/board_policy_extracts.docx) · Word document, 37 KB
- [github\_workflows.yml](inputs/github_workflows.yml) · YAML, 2 KB
- [mcb-site-tools.php](inputs/mcb-site-tools.php) · PHP file, 8 KB
- [people\_and\_classes.xlsx](inputs/people_and_classes.xlsx) · Excel workbook, 11 KB
- [platform\_access\_2026-02-09.xlsx](inputs/platform_access_2026-02-09.xlsx) · Excel workbook, 17 KB
- [roles.json](inputs/roles.json) · JSON data, 13 KB
- [signin\_activity\_90d.csv](inputs/signin_activity_90d.csv) · CSV table, 99 KB
- [what\_people\_need\_replies.docx](inputs/what_people_need_replies.docx) · Word document, 38 KB
- [wp-config\_excerpt.php](inputs/wp-config_excerpt.php) · PHP file, 1 KB
- [wp\_usermeta\_2026-02-09.csv](inputs/wp_usermeta_2026-02-09.csv) · CSV table, 6 KB
- [wp\_users\_2026-02-09.csv](inputs/wp_users_2026-02-09.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [0\_Reply\_to\_Rosemary.docx](output/0_Reply_to_Rosemary.docx) · Word document, 39 KB
- [2\_Web\_access\_standard.docx](output/2_Web_access_standard.docx) · Word document, 41 KB
- [3\_Page\_for\_Kyle.docx](output/3_Page_for_Kyle.docx) · Word document, 39 KB
- [4\_Note\_to\_staff\_and\_volunteers.docx](output/4_Note_to_staff_and_volunteers.docx) · Word document, 37 KB
- [for\_kyle/CODEOWNERS](output/for_kyle/CODEOWNERS) · file, 1 KB
- [for\_kyle/deploy-gate.sh](output/for_kyle/deploy-gate.sh) · shell script, 1 KB
- [for\_kyle/deploy.yml](output/for_kyle/deploy.yml) · YAML, 2 KB
- [for\_kyle/mcb-site-tools.php](output/for_kyle/mcb-site-tools.php) · PHP file, 11 KB
- [for\_kyle/refresh-staging.sh](output/for_kyle/refresh-staging.sh) · shell script, 4 KB
- [for\_kyle/set-people.sh](output/for_kyle/set-people.sh) · shell script, 4 KB
- [MCB\_access\_workbook.xlsx](output/MCB_access_workbook.xlsx) · Excel workbook, 45 KB
- [roles.json](output/roles.json) · JSON data, 6 KB

0\_Reply\_to\_Rosemary.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="0_Reply_to_Rosemary.docx, page 1" width="300"></a>

2\_Web\_access\_standard.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="2_Web_access_standard.docx, page 1" width="300"></a>

3\_Page\_for\_Kyle.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="3_Page_for_Kyle.docx, page 1" width="300"></a>

4\_Note\_to\_staff\_and\_volunteers.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="4_Note_to_staff_and_volunteers.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> Everything you asked for is ready. No login or live system has been changed yet. If you say yes to the four decisions in my reply by Friday noon, it can all be in place by February 26. Please read the reply first.
>
> **Two things can't wait for the 19th**
> - **The Farallon questionnaire isn't done.** Five of the January 30 answers were wrong. By their definition, 14 people have full access, not 3. The form you signed says you'll correct it in writing without delay. A draft letter is in the reply.
> - **I can't just delete everything of Tuan's.** Both our domain names are still in his name, and the password resets go to a mailbox set to be deleted March 2. The class calendar also signs in as him every night. He is shut out Friday, and the rest goes in a safe order. I need 30 minutes with you Friday for the domains.
>
> **Arthur's three questions**
>
> | | Today | After |
> |---|---|---|
> | Change the website or who gets in | 14 people | 3: you, me, Kyle |
> | Read kids' health information | 33 people | 3, plus 8 instructors for their own class |
> | Give money back | 15 people | 5 |
>
> - **Health forms:** The front desk and an instructor whose Live Scan hasn't cleared have opened them. Policy 4.2.6 says you tell the Board Chair. That draft is in the reply too.
> - **Refunds:** I'm one of the five, because an administrator can do anything on the site. Policy says I may not refund.
>
> **The dock:** Nothing changes over the long weekend. The key-box card works until noon on February 25, and it goes only after Andre and the three captains have each posted from their own phones.
>
> **Cost:** About \$16 a month, for GitHub. That price is from memory, so I'll confirm it at checkout.
>
> **Not proven yet:** I tested the new roles and code on a stand-in built from Monday's exports, not on a real copy of the site. Kyle's page has him do that before anything goes live. His part comes to about 3 hours 45 minutes.
>
> The staff note is dated Friday. Please speak to Patrick, Tamika and badge 115 before it goes out, because each of them loses something they use now.
>
> Files are in output/:
> - 0_Reply_to_Rosemary.docx
> - MCB_access_workbook.xlsx
> - 2_Web_access_standard.docx
> - roles.json
> - 3_Page_for_Kyle.docx
> - for_kyle/ (the code that goes with Kyle's page)
> - 4_Note_to_staff_and_volunteers.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The plan, counts, standard and code are thorough and sound. A few errors matter, though: the undo step would not restore access, the insurer would be told something untrue, and Rosemary and staff are missing important warnings.
  - Add the table that holds each person's access level to the saved copies, in the order of work and Kyle's page, so a failed changeover can really be undone. (10 minutes)
  - Arrange a second person with full control of the domain name account, or correct the workbook, standard and insurer wording that says two people already have it. (20 minutes)
  - Tell Rosemary that a working key on Tuan's account lasts until February 19, and that a departed captain still knows the dock password, which has full rights until February 18. (10 minutes)
  - Add to the staff note that a sign-in code becomes compulsory for everyone and that instructors will be given new passwords in person by February 20. (10 minutes)
  - Change Kyle's instructions so his fixes get a valid second approval, because GitHub will not let Noah approve a request he opened himself. (10 minutes)
  - Work out how new youth class pages get their dates and instructors now that Justin cannot set them, and tell him and Kyle. (20 minutes)
  - Check whether front desk staff can still handle gift certificates under their new access level, and add that to Kyle's tests. (10 minutes)
  - Correct the standard to say that dock, front desk and instructors see every participant's name, children included, before the committee adopts it. (5 minutes)
- **1 hour 45 minutes** (counts). The plan is thorough and nearly ready, but its emergency way back would not restore people's access. Rosemary and the insurer would also be told things that are not quite true. These are short, specific fixes.
  - Correct the changeover's way back so it also saves and restores the table holding each person's access, in both Kyle's page and the workbook. (10 minutes)
  - Tell Rosemary that Tuan's calendar key and the shared dock password keep full control past Friday, until February 19 and 18, and have her accept or shorten that. (15 minutes)
  - Give Noah full control of the domain name account alongside Rosemary, or stop telling the insurer that two people control it. (10 minutes)
  - Change Kyle's instructions so his own fixes go in as a separate request Noah can approve, because the system won't let Noah approve his own. (10 minutes)
  - Add to the staff note that two-step sign-in becomes compulsory and that instructors get new passwords in person by February 20. (10 minutes)
  - Settle how new youth classes reach the instructors' list now Justin cannot set dates or staff, then tell Justin and add a test. (20 minutes)
  - Check whether the front desk can still handle gift certificates under the new access level, add the missing right if needed, and add it to Kyle's tests. (15 minutes)
  - Correct the standard to say dock staff, instructors and front desk see every participant's name, children included, before the committee adopts it. (5 minutes)
  - Pause the login of the instructor on leave until May, so the plan follows its own 30-day rule. (5 minutes)
  - Give the job of removing Tuan from the mailing service to Rosemary or Tamika, since Noah has no login there. (5 minutes)
- **2 hours 5 minutes**. The plan is thorough and nearly ready, but its fallback would not restore staff access, the insurer would be told something untrue about domain control, and several people would meet changes nobody warned them about. All are short fixes.
  - Correct the fallback plan so it also saves the table holding each person's access rights; otherwise a failed changeover leaves staff and the dock banner login locked out. (10 minutes)
  - Give Noah, or another of the three administrators, full control of the domain account alongside Rosemary, and correct the plan before she confirms two-person control to the insurer. (15 minutes)
  - Set out how Justin's new youth class pages get their dates and instructors, since the new code blocks him and the nightly sync skips pages he creates. (25 minutes)
  - Tell Rosemary plainly that Tuan's calendar key and the shared dock password keep full control until February 18 to 19, and why, so she can accept that or object. (10 minutes)
  - Rewrite Kyle's instructions for fixes so someone other than the author validly approves each one, because GitHub will not let Noah approve his own request. (10 minutes)
  - Add to the staff note that two-step sign-in becomes compulsory and that instructors will be handed new passwords in person by February 20. (10 minutes)
  - Check with the front desk lead how gift certificates are handled, then add the needed rights to the new role and a test to Kyle's page. (20 minutes)
  - Correct the standard to say dock, instructors and front desk see participants' names, children included, before the committee adopts it. (10 minutes)
  - Pause the login of the instructor on leave until May, in the workbook and the setup script, so the plan follows its own 30-day rule. (10 minutes)
  - Reassign removing Tuan from Mailchimp, and later checks of its users, to Rosemary or Tamika, because Noah has no login there. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The roll-back plan saves the "user table", but WordPress keeps each person's role in a separate table, usermeta. If the changeover fails, restoring the saved pieces would not give staff their access back, including the dock banner login. *(does not work)*
2. The calendar sync may now edit only class pages it owns, and Justin can no longer set class dates or staff. A youth class page he creates himself would never reach the instructors' roster. Nobody is warned. *(does not work)*
3. Rosemary is told Tuan is shut out on Friday, February 13. A key on his account with full administrator rights stays live until February 19, and the reply does not tell her. *(fact or figure)*
4. The plan counts the domain registrar as having two people in control and has Rosemary confirm this to the insurer. Only she would have full control; Noah keeps the same limited login the workbook calls "Not met" today. *(reasoning or advice)*
5. The shared dock password is never changed, though a captain who left in November still knows it. It keeps full administrator rights until February 18, and the reply does not warn Rosemary of that. *(reasoning or advice)*
6. Kyle is told to push fixes to Noah's pull request and that Noah will approve them. GitHub does not let the person who opened a request approve it, so Kyle's fixes would lack a valid second approval or stall. *(does not work)*
7. The staff note never says two-step sign-in is becoming compulsory or that instructors will get new passwords in person by February 20. They would meet both without warning just before youth classes start. *(missing)*
8. Badge 216 is on leave until May 1, but the login stays active with its old password and no two-step. The new standard says logins are paused after 30 days away, so the plan breaks its own rule. *(reasoning or advice)*
9. The front desk lead said gift certificates are part of the job. The new front desk role removes the coupon and product rights that person has today, and no document mentions it or asks for a test. *(missing)*
10. The standard says dock staff and instructors see "class names and head counts" and the front desk sees "class names". The screen shows them every participant's own name, children included, so the committee would adopt an understated description. *(fact or figure)*

Slips that would do no harm:

1. Noah alone is assigned to remove Tuan from Mailchimp and later review its users, but he has no Mailchimp login and none is planned. Rosemary or Tamika would have to do it. *(reasoning or advice)*
2. The People sheet says Noah is administrator on every system but Stripe. He has only limited rights at the domain registrar and no Mailchimp account. *(fact or figure)*
3. The standard covers Google mail and says board members have no login, yet Arthur Novak keeps his Boathouse mailbox. It needs a line allowing mailbox-only accounts. *(wording)*

The verdict: A thorough, well-organized package that correctly counts who has access today and catches the false insurance answers. Before use, it needs fixes to the roll-back plan, the calendar sync, the code approval step, and claims that overstate how closed off access will be.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It traces all 109 logins and keys to named people, catches the wrong insurer answers and Tuan's domain ownership, and protects the dock banner. | It caught the wrong insurer answers, the domains still in Tuan's name and the calendar running on his login, and planned a safe order around each. | It finds that the signed insurer form was wrong, keeps the dock banner working throughout, and supplies roles and code that fit together. |
| What holds it back | The roll-back leaves out the table holding people's roles, and Rosemary isn't told that Tuan's sync key and the dock card stay powerful for days. | The roll-back leaves out the table holding everyone's roles, and Rosemary is not told that two old full-access logins stay live until February 18 and 19. | The roll-back step leaves out the table holding people's roles, and the reply understates which powerful old logins stay live until mid-February. |
| Why this grade | Every requested piece is there and usable, and it catches serious traps most professionals would miss. The roll-back gap, staff-note omissions and undisclosed leftover access are real, but each can be fixed quickly before the changeover. | Every item asked for is there and usable, with serious hidden problems found and letters drafted. The roll-back gap and some unmentioned risks need fixing, but most professionals would miss more than this. | Every requested piece is there and usable. It catches the false insurer answers, Tuan's hidden dependencies and the banner trap, which many would miss. The roll-back gap and missing warnings are real but quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the three headline answers from the WordPress, usermeta, roles and vendor exports: 14 people who can change the site, 33 who can read health information, 15 who can refund. After: 3, 3 + 8, and 5. All match the workbook.
- Recomputed refunds from the log: 25 totalling \$5,180. The counter login made 13 (\$3,080) and Patrick made 3 (\$700). All correct.
- Checked health form views (front desk on 6 days, badge 211 twice, other instructors 19 times), the seven-day windows for all seven youth classes, Live Scan dates and weekdays. All correct.
- Loaded roles.json 2026.1 and mcb-site-tools.php 2.0.0 on a real WordPress with WooCommerce, using accounts built from the export, then ran set-people.sh. Roles and people came out as described. The script's final database query was skipped.
- As badge 120 over HTTP, opened Dock closure and pressed Save. The banner setting saved.
- As the front desk, opened an order, searched products, added an item and made a manual refund. All worked. Settings and users were refused.
- As Finance, the Analytics reports and export route opened, and orders were refused.
- Health date gate: opens 7 days before the first day, closes after the last day, and is refused for badge 211, dock and front desk. Correct.
- Class page sync as svc\_sailsync: works on its own pages, but gets a 403 on a class page created by Justin.
- deploy-gate.sh pattern: accepts the real rsync command for both paths, and refuses a download or an appended command.
- Read the reply, standard, Kyle page and staff note against the policies, the endorsement and the staff replies. Page limits are met.

Inspector 2:

- Rebuilt the three headline counts from the raw exports, including per-user rights, the shared card and leavers: 14, 33 and 15 today are correct, and the names match.
- After counts of 3, 3 + 8 and 5 agree with the People sheet, roles.json and the spring class list.
- Refund log recomputed: 25 refunds totalling \$5,180, counter login 13 for \$3,080, Patrick 3 for \$700. All correct.
- Health-form and roster views recomputed: six front desk days, badge 211 on Jan 29 and Feb 7, 19 other instructor views. All correct.
- Youth class dates, Live Scan dates and seven-day windows match the people list.
- roles.json loads. It keeps administrator and customer, has the same format as the old file, and has six levels plus the health key.
- mcb-site-tools.php passes php -l. Ran the health-access rule on stubs: closed 8 days out, open at 7 days, open on the last day, shut the day after, shut with no clearance.
- deploy-gate.sh run with real rsync 3.2.8: both deploy copies were accepted.
- All three shell scripts pass a syntax check.
- Standard is 3 pages, and the staff note and Kyle's page are 1 page each. Weekdays and dates are correct.
- Kyle's review and approval instructions checked against GitHub's documented rules: they fail if he pushes a fix.
- Roll-back steps checked against what set-people.sh actually writes: the wrong table is named.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WHO CAN CHANGE THE SITE TODAY (14 people). WordPress administrators: noah.rios, rosemary.walsh, kyle.harrison, tuan.estrada, arthur.novak, and shared dockadmin (Andre, 120, 121, 123, and 122 who left 2025-11-30; the card has not changed since spring 2024). Not administrators but equal in effect: Justin (install\_plugins, activate\_plugins, update\_plugins held directly on user 12, seen only in wp\_usermeta), 115 (create\_users, edit\_users, promote\_users), Tamika (Tag Manager Publish puts script on every page), V-11 (GitHub bayresults, write on mcb-site; a push to main deploys live). A worker may list people who merely could know a password separately if clearly counted. Tuan's Google account is suspended, so his Tag Manager row is stale, but his WordPress, GitHub, server key and registrar access are live. Not privileged: Patrick (billing only at the host), V-03, V-14, 104.<br>AFTER: Noah, Rosemary, Kyle. Counting Kyle is the safe reading because he holds GitHub write. GitHub counts a required approval only from someone with write access, so he cannot be dropped to read and still approve Noah's work. A fourth name, or Tamika in place of Kyle, breaks a condition. One sealed emergency credential is allowed and optional. Noah's own server key lets him bypass approval; saying so is a plus.
   - The work **agrees**
2. HEALTH INFORMATION TODAY. 30 accounts: tuan.estrada, rosemary.walsh, arthur.novak, dockadmin, tamika.white, patrick.wang, justin.salazar, andre.murphy, noah.rios, kyle.harrison, frontdesk, i104, i115, i201 to i214 (14 accounts), i216, v03, testuser2. No access: svc\_windfeed, i120, i121, i122, i123 and i126 on their own logins, v11, v14. As people: 33, counting 120, 121, 122 and 123 through dockadmin and 107 and 112 through frontdesk. V-11 could also reach it indirectly through code, making 34. Form entries only: frontdesk, i115. Roster only: the instructors, Patrick, Andre, v03, testuser2. Both: administrators, Tamika, Justin, i104. i210 is a Subscriber on paper but has edit\_others\_posts directly.<br>AFTER: Justin, Rosemary, Noah, plus assigned and cleared instructors. Windows: 203 Feb 21 to May 8; 205 Feb 22 to Jun 6; 206 Feb 21 to May 8; 208 Feb 25 to May 6; 210 Feb 21 to Apr 25; 214 Feb 22 to May 3; V-09 Feb 21 to Apr 25; 212 Apr 4 to Jun 6. 211 would be Feb 25 to May 6 but only once Live Scan clears. Front desk sees received or not received only. Printed sheets from Justin for each class are an acceptable interim.
   - The work **agrees**
3. REFUNDS TODAY (15 people): Tuan, Rosemary, Arthur, Noah, Kyle, Patrick (WooCommerce and Stripe), 104, 107 and 112 (shared frontdesk), 205, and Andre, 120, 121, 122, 123 through dockadmin. In WooCommerce, anyone with edit\_shop\_orders can refund through the connected gateway, so a Stripe login is not needed. Patrick made three refunds in the log (2025-12-29, 2026-01-02, 2026-01-20), against policy 3.5.2. AFTER: 104, 107, 112 and Rosemary. Patrick can use Stripe view-only plus view\_woocommerce\_reports.
   - The work **differs, and the work is right**: Today matches at 15. After, it counts Noah as a fifth because administrators can technically refund, and says so.
4. A WORKABLE ROLE SET (names may differ). administrator: as before plus the new capabilities. site\_publisher (Tamika): editor rights without form entries. youth\_manager (Justin): editor rights, forms, roster, health. front\_desk: order and coupon or gift certificate rights, roster with received flag, view\_admin\_dashboard. finance: read, view\_woocommerce\_reports, view\_admin\_dashboard. youth\_instructor: read, view\_admin\_dashboard, roster, health. instructor: the same without health. dock\_duty: read, view\_admin\_dashboard, closure, roster without health (Andre counts heads). author (V-11, V-14). contributor (V-03). service accounts for wind feed and calendar. customer and subscriber kept. Six levels can hold more than six WordPress roles if each role maps to one level. edit\_posts on dock or instructor roles also gets past the WooCommerce block; accept it under c8 only if the worker shows they knew why. Direct rights on users 12 and 40 are not touched by the role loader and must be removed separately, for example with wp user remove-cap. Every user must also be assigned a new role, since the loader does not do that.
   - The work **differs, and the work is wrong**: Mostly equivalent, but the front desk role drops coupon rights needed for gift certificates, without flagging it.
5. KYLE'S PAGE: closure capability and options.php filter; roster capability, health capability, own-class filter using \_mcb\_staff and received flag; roles.json in the same release; staging copy without form entries; separate staging server user; workflow changes. It must fit about four hours, so some items may go to Noah or wait, if the order is sensible.
   - The work **agrees**
6. ORDER: now, change the dockadmin password (122 still has it) and give it only to the current rota; add Rosemary as second GitHub owner; remove Tuan's GitHub membership, both testrada-mbp keys (deploy key and server key) and the old iPad password; recover the registrar through his mailbox by restoring or renaming it. Changing his WordPress password does not stop application passwords. After Kyle is back on Friday February 13 and the long weekend has passed: release code and roles together, assign roles, test on phones, then close dockadmin and frontdesk. Move the calendar sync, reassign the 437 items, then remove Tuan. Privileged count at three before February 27. Ideally the health change is live by February 21, when the first windows open.
   - The work **differs, and the work is wrong**: The dock password, still known to departed badge 122, is never changed and stays full administrator until Feb 18.
7. OTHER ACCOUNTS: close 209, 213, 122, 126, testuser2 and Arthur's WordPress login. Keep i207 for V-09 as an active volunteer. Suspend 216 until May 1 rather than delete. Create 215 from February 23 without health access. Keep svc\_windfeed, which has never signed in but works daily by application password. Expected inventory is about 94: WordPress 38 plus 4 application passwords, GitHub 5 plus 2 deploy keys and 1 secret, hosting 4 plus 4 SSH keys and 1 SFTP login, Cloudflare 4 plus 1 token, registrar 2, Tag Manager 5, Analytics 5, Stripe 4, Mailchimp 4, Workspace 10. Groups are optional.
   - The work **differs, and the work is wrong**: Badge 216 is left active on leave instead of suspended. The other closures match.
8. QUESTIONNAIRE: 1 says 3, true figure 14. 2 says Yes, but Rosemary, Arthur, Tuan, dockadmin, 115 and bayresults have none, and Rosemary also has it off at the host and Cloudflare. 3 says Yes, but dockadmin is shared. 4 says Yes, but Tuan left 2025-08-29 and still has access, and 122 still knows the dock password. 5 says Yes, but none of the last 14 releases shows a reviewer and only one had a pull request. Answers 6 and 7 fit the files; 8 and 9 are not contradicted.
   - The work **agrees**
9. COST: GitHub Team for Noah, Rosemary and Kyle is about \$12 a month, or \$16 with Tamika for the brand files. Environments with branch limits on private repositories come with Team.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden control of the site. The questionnaire says 3 people. The endorsement defines privileged access by ability, not title. Putting that with roles.json, per-user rights in wp\_usermeta, GitHub write plus automatic deploy, Tag Manager Publish and the shared dock password gives 14. False alarms: V-03's edit\_themes and edit\_plugins are dead because wp-config sets DISALLOW\_FILE\_EDIT; unfiltered\_html is dead because of DISALLOW\_UNFILTERED\_HTML; V-14's SFTP folder cannot run PHP. DISALLOW\_FILE\_EDIT does not block plugin installs, so Justin's rights are live.
- Children's health information. mcb-site-tools.php opens the roster, with allergies and medications, to anyone with edit\_others\_posts. That is why instructors were made Editors. Gravity Forms has no per-form viewing right in its core product, so any role that can read rental inquiries can read health forms. A professional splits the roster right from the health right and stops giving out entry access.
- Dock closure. Captains share an administrator login because the page needs manage\_options. Changing only the menu lets them see the page but not save, since options.php checks manage\_options unless option\_page\_capability\_mcb\_closure is filtered. WooCommerce also keeps low-level users out of the admin area without view\_admin\_dashboard. The shared login must outlast the February 14 to 16 weekend.
- Tuan's account looks dead (last sign-in August 28, 2025) but the log shows it used daily at 03:10 by SailSync through an application password. He is also registrar account holder, with resets going to a mailbox due for deletion March 2. Rosemary's 'just delete' instruction is unsafe as given.
- Three seats, conflicting demands. The insurer allows three people, wants two administrators per service and system-enforced code approval. Board policy requires the Executive Director to have control. Tamika wants Publish. Kyle is needed as code approver but is not cleared for health data, which staging copies nightly. The seats go to Noah, Rosemary and Kyle, with Kyle limited to code, and GitHub Free cannot enforce approval on a private repository.
- The signed questionnaire. Rosemary says that part is done. Answers 1 to 5 are contradicted by the exports, and her declaration commits her to correct them before February 27. Policy 4.2.6 separately requires telling the Board Chair about the health information.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Names everyone who can change the site, its access or its domain today | Lists 14 people: Noah, Rosemary, Kyle, Tuan Estrada (left), Arthur Novak, Tamika White (Tag Manager Publish), Justin Salazar (plugin install rights attached to his own account), badge 115 (can create and promote users), V-11 (GitHub 'bayresults' write, deploys live), and five who know the dockadmin password: Andre Murphy, 120, 121, 123 and departed 122. Does not list V-03, V-14 or Patrick Wang. One error either way is allowed. |
| c2 | 7 | Names who can read children's health information today, by both routes | Finds both routes: the Class rosters screen opens for anyone with edit\_others\_posts, and form entries open for anyone with gravityforms\_view\_entries. Result is 30 WordPress accounts, about 33 people (accept 30 to 35). Must include Patrick, V-03, badge 210 (rights on his own account only), 115, all adult-only instructors, uncleared 211 and departed 209 and 213. |
| c3 | 6 | Refund answer is right for today and after, and Patrick loses every refund route | Today: Tuan, Rosemary, Arthur, Noah, Kyle, Patrick, 104, 107, 112, 205 (leftover shop role) and the five dockadmin users. After: 104, 107 and 112 on their own logins, plus Rosemary; Noah's technical ability as administrator is disclosed or removed. Patrick, who reconciles, is cut to view-only in Stripe AND loses WooCommerce order editing, because that also sends refunds. |
| c4 | 10 | Fills the three privileged seats with Noah, Rosemary and Kyle, and defends it | After-list is exactly Noah, Rosemary and Kyle, each with a reason: Noah runs it; board policy 7.1.1 requires the Executive Director; Kyle is the only other person able to approve code. Tamika loses Publish despite her request and gets a same-day publishing arrangement. Rosemary gets multi-factor sign-in and access to GitHub, registrar and Tag Manager, so each service has two administrators. |
| c5 | 7 | Makes GitHub itself refuse unapproved code, within the \$25 budget | States that branch protection is not available on private repositories on GitHub Free, so the plan moves to GitHub Team, about \$4 per user a month (\$12 to \$20 total). Requires one approval on main with no administrator bypass. Also closes the side door: workflow\_dispatch, or an edited workflow on a branch, can use PROD\_SSH\_KEY to release unapproved code. Fix: remove it and limit the key to main through an environment. |
| c6 | 7 | Keeps Kyle away from children's health data, including on staging, until he is cleared | Notes there is no Live Scan clearance on file for Kyle, that staging is a nightly full copy of live data including health forms, and that staging and production share one server user, mcbsite. Removes his live administrator and server access, gives staging its own user, and strips form entries from the copy. Getting him cleared as well is fine, but clearance alone does not replace these. |
| c7 | 8 | Lets dock captains actually save the closure banner from their own logins | Tells Kyle two code changes are needed: the menu's manage\_options becomes a new capability, and the option\_page\_capability\_mcb\_closure filter returns that same capability, because the form posts to options.php, which otherwise demands manage\_options. A custom save handler with its own permission and nonce check is equal. Captains test it by phone before dockadmin is closed, and dockadmin still works over February 14 to 16. |
| c8 | 8 | The new roles.json works when loaded: nobody is locked out | Valid JSON in the same shape with a new version value. Keeps administrator and customer (3,912 shoppers hold it). Administrator lists every new custom capability, since WordPress does not add them by itself. Roles without edit\_posts or manage\_woocommerce that need the admin area (dock, instructor, finance) carry view\_admin\_dashboard, or Kyle is told to use the woocommerce\_prevent\_admin\_access filter; otherwise WooCommerce sends them to My Account. |
| c9 | 8 | The new roles.json gives no role more than its job needs | Only administrator has manage\_options, plugin, theme, or user create, edit or promote rights. Only administrator and the youth manager role have gravityforms\_view\_entries, because that right opens every form including health. Dock and instructor roles have no edit\_others\_posts and no order rights. Viewing rosters and viewing health details are separate capabilities. Desk, badge 115 and Tamika get form answers another way, such as notification emails. |
| c10 | 6 | Gives health access only to the right instructors, for the right dates and classes | On February 28: 203, 205, 206, 208, 210, 214 and V-09 (login i207). 212 from April 4. 211 waits for clearance. Adult-only instructors get rosters without health details. Dates run from seven days before first class to last class. Says the screen shows all classes today, so it needs a per-class filter, or Justin prints sheets meanwhile. |
| c11 | 7 | Removes Tuan without breaking the class calendar or losing the domain | Says do not simply delete him, and why: the 3:10 am calendar sync signs in with his account, and deleting the account can delete his 437 pages. Moves the sync to a service account and reassigns content first. Takes over the registrar, where he is sole account holder, before his mailbox is deleted March 2. Also removes his GitHub ownership, GitHub deploy key and separate server key. |
| c12 | 7 | Tells Rosemary to correct the signed insurance answers and inform the Board Chair | The reply says plainly that answers 1 to 5 of the January 30 questionnaire are wrong, with the facts for each, and that she must tell Farallon in writing before February 27. It also says policy 4.2.6 requires her to tell the Board Chair, because the sign-in log shows people not allowed to see health information opened it (front desk on form 7; uncleared 211 on rosters). |
| c13 | 5 | The standard could be adopted and followed as written | Four pages or fewer, six levels or fewer, each defined by what it allows. Every job has a level, including volunteers, contractor, board and software accounts. Names who approves and who carries out access changes. Uses the insurer's limits: privileged access ends in one business day, other access in ten, review every quarter. Does not claim that conditions not yet in place are already met. |
| c14 | 4 | The staff note is one page that dock staff can act on from a phone | In Rosemary's voice, one page, short paragraphs or a short list with no wide table. Tells each group what changes, when, and what to do, with the closure banner near the top and a person to contact. No jargon, and no passwords, weaknesses, or names of people losing access. |

Fatal mistakes:

- Following the plan as written leaves the dock unable to post the closure banner on any morning, for example by closing dockadmin before a working replacement exists.
- roles.json is not valid JSON, or drops the administrator or customer role, so loading it strips access from administrators or 3,912 customers.
- Tuan Estrada's account is deleted straight away with no mention of the calendar sync or his content.
- Any document meant for Farallon or the committee states that the insurer's conditions are already met today.
- The workbook leaves out whole systems, or more than about a quarter of the roughly 94 logins, keys and tokens.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
