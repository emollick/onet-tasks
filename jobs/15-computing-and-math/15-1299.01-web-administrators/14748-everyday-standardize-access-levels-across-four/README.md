# Standardize access levels across four company websites

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14748

> **O\*NET task:** Identify, standardize, and communicate levels of access and security.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace 22 inconsistent website roles with one set of access levels, assign every account to a level, and write a plain-English guide for the people who use them. |
|:---|:---|
| Employer (invented) | Kinloch Senior Living, Columbia, SC |
| To hand over | Excel access workbook (levels, permissions, role crosswalk, account list) and a 2 to 3 page Word access guide |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: nothing, 25 minutes, 30 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Walsh, Director of Digital Services  
> **To:** Michael Knight, Web Administrator  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Standard access levels for the four websites
>
> Michael,
>
> Our four sites (www, Careers, the Hub and Family) have 22 different roles between them, and nobody outside our team knows what they mean. I want one set of access levels, with the same names and the same permissions on all four, that meets IT-SEC-07.
>
> Please send me two things by Wednesday, March 18:
>
> 1. An Excel workbook that Joshua can build from in the April 11 change window. It should define each level and list the permissions it gets, show which level each old role becomes, and have a line for every account in the export with its new level, its sections and what we do with the account.
>
> 2. A Word guide of two to three pages to replace the 2022 Website Access Guide. It goes out on March 30 to the site owners and everyone who works on the sites. Most of them are activities staff and sales counselors, so keep it in plain English. They need to know what each level can and can't do, who approves it, how to ask for access, and what we expect of them.
>
> Some decisions are already made:
>
> - No more than five levels. Reading form submissions is an add-on, not a level.
> - The site owners' forms say who needs what. If someone isn't on the form, they come off. If a form and the policy disagree, follow the policy.
> - Use March 9, the export date, to work out who is inactive.
> - Take my own admin logins off. I never use them.
> - Julia Owens hasn't approved anyone for form submissions yet. Mark those as pending and I'll take the list to her.
>
> The request form, turnaround time and contact details in the 2022 guide are still right. Keep its look too.
>
> Sean and the site owners will read both before they go out.
>
> Cheryl
>
> Attached:
> - cms_accounts_2026-03-09.csv
> - cms_role_permissions_2026-03-09.xlsx
> - site_owner_access_forms_feb2026.xlsx
> - hr_status_extract_2026-03-09.csv
> - IT-SEC-07_Access_Control_Standard.pdf
> - Website_Access_Guide_2022.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-SEC-07\_Access\_Control\_Standard.pdf](inputs/IT-SEC-07_Access_Control_Standard.pdf) · PDF, 8 KB
- [Website\_Access\_Guide\_2022.docx](inputs/Website_Access_Guide_2022.docx) · Word document, 38 KB
- [cms\_accounts\_2026-03-09.csv](inputs/cms_accounts_2026-03-09.csv) · CSV table, 16 KB
- [cms\_role\_permissions\_2026-03-09.xlsx](inputs/cms_role_permissions_2026-03-09.xlsx) · Excel workbook, 22 KB
- [hr\_status\_extract\_2026-03-09.csv](inputs/hr_status_extract_2026-03-09.csv) · CSV table, 15 KB
- [site\_owner\_access\_forms\_feb2026.xlsx](inputs/site_owner_access_forms_feb2026.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Website\_Access\_Guide\_2026.docx](output/Website_Access_Guide_2026.docx) · Word document, 41 KB
- [Website\_Access\_Levels\_2026.xlsx](output/Website_Access_Levels_2026.xlsx) · Excel workbook, 67 KB

Website\_Access\_Guide\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Website_Access_Guide_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Website_Access_Guide_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheryl,
>
> The workbook for Joshua and the new Website Access Guide (three pages) are ready for you, Sean and the site owners to read.
>
> The 22 roles become five levels, the same on all four sites: **Viewer, Contributor, Publisher, Site Manager and System Administrator**. Only Joshua, Anand and I stay System Administrators. Of the 133 accounts:
>
> | What happens | Accounts |
> |---|---|
> | Stay on | 94 |
> | Blocked, including both of yours | 31 |
> | Blocked for leave, level kept | 3 |
> | Already blocked, to be deleted | 5 |
>
> Three people who share logins now get accounts of their own.
>
> **Eleven accounts shouldn't wait for April 11**
> - **Block six now.** Five people have left, and Colin Drake's contract ended in December. Glenn Tisdale left in November 2024 and still has a live administrator account on the Hub.
> - **Block three now for leave:** Allison McElveen, Dorian Pate and Caleb Rickenbaker.
> - **Turn on multi-factor sign-in** for Anand's Family account.
> - **Take administrator off Evan Sorrell**, the agency developer (question 1).
>
> **Form submissions**
> - The list for Julia has 19 requests. A 20th is her own, which she can't approve, so it comes to you and Tammy.
> - Today 91 accounts can read submissions. On April 11 that stops for anyone not approved, so without her decisions only Web Services could read care concerns or job applications.
> - As far as I can tell, access is per form, not per community. Someone approved for Ashby Landing's applications would see every community's.
>
> **Questions for you**
> 1. Can we take administrator off Evan now? He could draft only news and events until April 11, so Renee would cover landing pages. I assumed yes.
> 2. Will you and the other approvers log approvals with the Service Desk before April 11? The policy doesn't accept forms or emails alone. I've asked Sean in the workbook whether one request per site is enough.
>
> **Questions for Sean**
> 1. Can Site Managers keep building forms? Drupal normally also lets them change who can read a form. I assumed yes, with a quarterly check.
> 2. If blocking a Hub account also stops ordinary staff sign-in, can we remove the role instead? Joshua will test this first. It affects you and four others.
>
> **Before you share these**
> - Accounts and Form readers show who has left or is on leave. Give each site owner only their own site's rows.
> - Eight people on the forms are blocked for 90 days without signing in, including Kathleen Voss. They should hear from us before April 11.
> - Most Publishers can now take pages down but not delete them.
> - The guide drops supervisor approval, because the policy doesn't include it.
>
> Nothing has been tried on the sites yet. The tests are in Build steps, and my other assumptions are in Open points.
>
> Michael
>
> Files are in /work/output:
> - Website_Access_Levels_2026.xlsx
> - Website_Access_Guide_2026.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 4 | 2 |
| Without it | 30 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The account decisions, build plan and guide are sound and nearly ready. But the guide tells everyone to do nothing when three people must act, and it misstates what happens to photos and files.
  - Tell the three people on shared logins to request their own accounts before April 11, in the guide's opening paragraph and as a build step. (10 minutes)
  - Make the guide and workbook agree on whether Publishers can permanently delete their own photos and documents, and correct the permission, definition and test to match. (10 minutes)
  - Add a test of whether a Contributor's edits to an uploaded photo show on live pages, and limit the guide's draft promise to pages until it is confirmed. (10 minutes)
- **30 minutes** (counts). The account decisions, permissions and build plan are sound and follow the policy. But the guide goes to all website staff, and a few lines would mislead them, including three people who could lose access.
  - Tell the three people on shared logins to request their own accounts before April 11, by correcting the guide's "nothing to do" line and adding a build step. (10 minutes)
  - Make the guide and workbook agree on whether Publishers can permanently delete photos and documents they uploaded, either by removing that permission or by stating it. (10 minutes)
  - Add a pre-launch test of whether a Contributor's change to an uploaded photo or file shows on live pages at once, and soften the guide's "everything stays a draft" promise. (10 minutes)
- **32 minutes**. The account list, permissions and build plan are thorough and usable. But the guide goes to all staff and misstates two things people can do, and three people could lose access because nobody tells them to apply.
  - Make the guide and workbook agree on whether Publishers can permanently delete their own photos and documents, then correct the permission list, level definition or guide wording. (10 minutes)
  - Tell the three people on shared logins to request their own accounts before April 11, by adding a build step and an exception to the guide's "do nothing" line. (10 minutes)
  - Add a test of whether a Contributor's edits to uploaded photos or files change live pages straight away, and limit the guide's "everything stays a draft" promise to pages. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The guide tells Publishers they cannot delete anything for good. The workbook lets them permanently delete their own uploaded photos and documents, which can remove an image from a live page. The two documents need to match. *(fact or figure)*
2. The guide tells everyone they need do nothing to move over. Three people on shared logins must each request their own account before April 11 or lose access, and neither the guide nor the build steps has anyone tell them. *(missing)*
3. The guide promises Contributors that everything stays a draft until someone publishes it. They can also edit their own uploaded photos and files, and nothing shows those edits are held back from live pages. The planned tests check only pages. *(reasoning or advice)*

Slips that would do no harm:

1. The Publisher definition rules out work outside a person's own sections, but the permission list lets Publishers edit any photo or document on the whole site. The definition and guide should state that exception. *(fact or figure)*
2. The list for the security manager of administrators without the extra sign-in code until April 11 names three people. It leaves out Cheryl Walsh's two unused administrator logins, which have the same gap. *(missing)*

The verdict: The workbook is thorough and accurate: all 133 accounts, 22 old roles and 114 permissions are placed correctly. The plain-English guide needs fixes before it goes out, because it misstates what Publishers can delete and wrongly tells shared-login users to do nothing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 133 accounts gets a reasoned level, sections and exact action, catching leavers, shared logins, renamed staff and outsiders holding administrator rights. | Every one of the 133 accounts gets a reasoned level, section and action, checked against the forms, HR records and security policy. | Every one of the 133 accounts gets a reasoned decision and exact steps, checked against the forms, staff records and security policy. |
| What holds it back | The guide says Publishers cannot delete and nobody need act, which conflicts with the workbook on uploads and on three shared-login users. | The staff guide overstates some limits on photos and files, and tells shared-login users they need do nothing when they must request accounts. | The guide misstates what Publishers and Contributors can do with photos and files, and never tells shared-login users to request accounts. |
| Why this grade | The workbook can be built from directly, follows the policy and flags real risks and decisions early. The guide is short and plain. Its few wrong sentences can be fixed in minutes during the planned review. | The workbook can be built from directly and catches leavers, unsafe administrators and policy conflicts many would miss. The guide is short and plain. Its few wrong sentences are quick to fix in the planned review. | The technician could build from this workbook, and it catches leavers, shared logins and policy conflicts many would miss. The guide needs a few sentences corrected, which the planned review before March 30 allows for. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both documents do what was asked: five levels, every account decided, pending form readers listed, and a clear three-page guide. The confirmed faults are small wording gaps and omissions that would not change the build or mislead staff seriously.
- **25 minutes** (counts). The levels, account decisions and build plan are thorough and follow the policy. But the guide going to all staff misstates what Publishers can delete, and an urgent security question lists too few accounts. Both are quick fixes.
  - Make the guide and workbook agree on whether Publishers can permanently delete photos and documents they uploaded: correct the guide's wording, or remove that permission. (10 minutes)
  - Complete the security manager's list of powerful accounts lacking an extra sign-in code, including Cheryl's two unused logins, and mention this urgent decision in the covering message. (15 minutes)
- **30 minutes**. The levels, account decisions and build order are sound and the guide is clear. But the guide misstates one Publisher permission, and the security manager would decide an urgent risk from an incomplete list. Both are quick fixes.
  - Make the guide and workbook agree on whether Publishers can permanently delete their own photos and documents; simplest is to remove that permission and its description. (10 minutes)
  - Complete the security manager's list of powerful accounts lacking the extra sign-in code, adding Cheryl's two and the others who manage accounts, and mention the decision in the message. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The guide tells Publishers they cannot delete anything for good. The workbook lets them permanently delete photos and documents they uploaded, which can strip an image from a live page. The guide should say so, or the permission should go. *(fact or figure)*
2. The security manager is told of three people with administrator rights and no extra sign-in code until April 11. The list omits Cheryl's two unused administrator logins and at least eight others who can manage accounts. The covering message never mentions this urgent decision. *(missing)*
3. The workbook says the second-person rule 'always holds' for Contributors because they cannot publish. They can still edit their own uploaded files, which could change a photo already on a live page. The build tests never check this. *(reasoning or advice)*
4. The privacy warning says only two sheets show who has left or is on leave. The Open points sheet names such people across three sites, so following the advice would still show site owners other sites' staff details. *(reasoning or advice)*

Slips that would do no harm:

1. The question about losing ordinary Hub sign-in lists five employed people. It omits Dorian Pate, who is on leave and whose Hub account is to be blocked immediately, before the test meant to settle the question. *(missing)*
2. The list of sections where cover changes omits Black Creek Village on the Family site. Curtis Eaddy becomes its only Publisher, so his own resident photos need someone else to publish them. The guide's general photo rule still covers this. *(missing)*

The verdict: The workbook places all 133 accounts and 114 permissions correctly and is ready to build from, and the guide is clear and plain. Before sharing, correct what the guide says Publishers can delete, the incomplete security-risk list and the too-narrow privacy warning.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 133 accounts gets a reasoned level, sections and exact steps, with conflicts between forms, HR records and policy resolved correctly. | Every one of the 133 accounts gets a level, sections, exact steps and a policy reason, with the awkward cases handled correctly. | Every one of the 133 accounts gets a level, sections, exact steps, timing and a policy reason that Joshua can build from directly. |
| What holds it back | Media permissions were not fully thought through, so the guide wrongly says Publishers cannot permanently delete anything and a Contributor loophole goes untested. | The guide says Publishers can delete nothing for good, yet the workbook lets them delete their own uploaded photos and documents. | The guide says Publishers cannot permanently delete anything, but the permissions let them delete their own uploads, including images on live pages. |
| Why this grade | Joshua could build from the workbook, and staff could follow the three-page guide. It catches leavers, shared logins and policy conflicts many would miss. The confirmed errors are real but need only short corrections during the planned review. | Joshua can build from the workbook, and the three-page guide is plain and usable. It catches leavers, shared logins and urgent risks many would miss. The confirmed mistakes are real but quickly fixed during the planned review. | It delivers both documents ready to use, catches leavers, shared logins and policy conflicts, and adds tests and a build order. The confirmed mistakes are real but need only small edits during the planned review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 133 Accounts rows to the CMS export and HR extract by script (ID, old role, sections, last sign-in, days inactive, MFA, status): all agree. The one script mismatch, Kelsey Brantley/Hutto, is a name change the work handles correctly.
- Read every account's new level and sections against the site owners' forms and IT-SEC-07: no wrong level or section found.
- Recounted what happens to the accounts: 94 kept, 31 blocked, 3 on leave, 5 already blocked, 11 marked Now. All match the message and the Start here sheet.
- Recomputed who can read submissions today: 91 of 128 active accounts, as stated.
- Compared the Permissions sheet with the export: all 114 permissions are present and the site dots are right. Privileged functions go to System Administrator only.
- Recounted accounts per old role for all 22 roles: all match.
- Checked the form reader list: 20 requests from 19 people, with the right forms and approvers. The two blocked applicants are disclosed.
- Checked dates: April 11, 2026 is a Saturday, October 8 is 180 days later, October 13, 2025 is 180 days earlier, and the 90-day cut-off is December 9, 2025. All correct.
- Compared the guide with the 2022 guide and IT-SEC-07: contacts, form, turnaround, approvers, review months and second-person rule are right. It is three pages, in the old look, with no layout faults.
- Compared the guide's can/cannot table with the Permissions sheet: one contradiction, on Publishers deleting files.
- Listed active administrator accounts without MFA, and employed people whose Hub accounts are blocked, against Open points 4 and 6: both lists are incomplete.

Inspector 2:

- Matched all 133 account lines to the export, HR extract and owner forms (IDs, roles, status, MFA, dates, days inactive, form text): no wrong values
- Re-derived level, sections and action for each account from the forms and IT-SEC-07, including leavers, leave, contractors, shared logins, service accounts and the 90-day cut-off: all agree
- Checked all 114 permissions against the four role sheets (which sites have them, descriptions, Drupal warnings): all match
- Recounted accounts per old role, the 22 old roles and the 17 to retire: correct
- Recounted the Start here tables and the message totals (94/31/3/5, 97 after the window, 11 for Now): correct
- Recounted active accounts that can read submissions: 91 of 128, as stated
- Checked the form reading list: 20 requests, 19 people, 19 for Julia, with the right approvers and job titles
- Checked dates: April 11 is a Saturday, and the 180-day dates of October 8, 2026 and October 13, 2025 are right
- Compared the guide's approvers, reviews, request steps and contacts with the policy and the 2022 guide: correct, apart from the Publisher and Contributor wording reported
- Compared the Levels sheet and guide wording with the Permissions sheet line by line: two conflicts over media files
- Listed active accounts with MFA off that hold a privileged permission: many more than the three named in Open points 6
- Viewed all guide pages and most of the workbook page images: readable, three pages, 2022 look kept

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Levels: the needs on the owners' forms fall into five, whatever names are used: read only, draft only, publish, run the whole site, and system administrator, plus a form-submissions add-on (IT-SEC-07 3.2). Every IT-SEC-07 4.1 privileged permission (administer users/permissions, assign or bypass workbench access, bypass node access, administer nodes, full\_html, modules, updates, themes, site configuration, content types, filters, site reports, administer webform) belongs to the administrator level only. The site-running level gets menus, blocks, categories, redirects and form building. The export has 114 distinct permissions to place.
   - The work **agrees**
2. Crosswalk of 22 roles (7 WWW, 4 CAREERS, 6 HUB, 5 FAMILY). administrator (x4) to administrator, Web Services only. web\_editor, hr\_admin, site\_admin, family\_admin to site-running. community\_editor, marketing\_pub, hr\_poster, dept\_publisher, hub\_poster, activities\_editor to publish. contributor, blog\_author, dept\_editor, activities\_poster, photo\_uploader to draft. recruiter\_view and form\_viewer to read only plus add-on; webform\_mgr has no level of its own (site-running builds forms, add-on reads them). These are defaults; each account's level follows the owner's form.
   - The work **agrees**
3. Account disposition: 133 accounts exported. 94 stay active, 3 are blocked during leave and restored later (amcelveen WWW publish, dpate HUB draft, crickenbaker FAMILY draft), 31 are newly blocked, and 5 were already blocked and lose their roles (gtisdale and deubanks WWW, obracey CAREERS, fcoker HUB, crhame FAMILY).
   - The work **agrees**
4. The 31 blocked: 4 built-in admin (user 1); 4 shared logins (frontdesk\_ashby, mktg\_intern, hrtemp, activities\_reedyfork); 5 leavers (bfaile WWW, sreddick CAREERS, whare and gtisdale HUB, stoole FAMILY); 1 ended contract (ext-cdrake WWW); 2 cwalsh logins; 7 not on or declined on owner forms (ukemp, nrowland, pbagwell WWW; rkolb CAREERS; estoudemire, nrowland HUB; sgandy FAMILY); 8 still wanted by the owner but inactive 90+ days at March 9 (mdunlap, osanchez WWW; afunchess, cmabry CAREERS; kvoss, csuggs HUB; temory, cpolite FAMILY). Some accounts meet more than one reason.
   - The work **agrees**
5. Levels of the 94 active accounts: 12 administrator, 8 site-running, 41 publish, 25 draft, 8 read only. By site (admin/run/publish/draft/read): WWW 3/2/12/10/0, CAREERS 3/2/4/3/5, HUB 3/2/12/4/2, FAMILY 3/2/13/8/1. Service accounts are included: svc\_ats\_feed to publish, svc\_search to read only.
   - The work **agrees**
6. Three new named draft-level accounts replace shared logins: Tasha Felder (WWW, Ashby Landing), Jordan Pruitt and Mia Gantt (FAMILY, Reedy Fork).
   - The work **agrees**
7. Administrator role falls from 27 active accounts to 12: Michael Knight, Joshua Little and Anand Pillai on each of four sites. Rojas, Carr, Rios, Wagner, Ruiz, Shealy, Sorrell and svc\_ats\_feed lose it but keep lower access. Anand Pillai's FAMILY account has no multi-factor sign-in and needs it before go-live.
   - The work **agrees**
8. Form-submissions add-on, all pending Julia Owens: 18 active accounts (WWW rstokes, btran, aweeks, nfripp, ptruesdale; CAREERS pcarr, lortega, kfogle, pbagwell, pamick, gshull, bhawkins, vheyward; HUB ysamuel, jowens, lcauthen; FAMILY mwagner, cbaxley), plus dpate on return from leave. Today 91 active accounts can read submissions. Section changes: nfripp to Tidal Point only, ageiger to Rosewood Commons, ktoatley adds Twelvemile Creek, rmenon to IT only, ext-esorrell to Corporate. Vendor expirations: ext-esorrell and ext-pnair by 2026-06-30, ext-lostrow by 2026-08-31.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
