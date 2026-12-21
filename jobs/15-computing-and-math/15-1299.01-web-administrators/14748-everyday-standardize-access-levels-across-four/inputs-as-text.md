# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-SEC-07\_Access\_Control\_Standard.pdf

[Open the file](inputs/IT-SEC-07_Access_Control_Standard.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Kinloch Senior Living   |   IT-SEC-07 Access Control Standard, Rev. 4   |   Internal
Page 1
Access Control Standard
Document
IT-SEC-07
Revision
4
Owner
Sean Ruiz, Information Security Manager
Effective
October 1, 2025
Approved by
IT Governance Committee, September 16, 2025
Next review
September 2026
1. Purpose and scope
1.1
This standard sets how access to Kinloch Senior Living systems is defined, approved, reviewed and removed.
It applies to every system that holds Kinloch information, including all public and internal websites, and to
employees, contractors and vendors.
2. Information classes
Class
What it covers
Website examples
Public
Approved for anyone to see
Community pages, news, job postings
Internal
For employees only
Hub pages, policies, procedures
Confidential
Could harm a resident, relative or employee if it
got out
Resident photographs, family newsletters and calendars
on the Family site
Restricted
Names a person together with health, financial,
employment or complaint details
Anything submitted through a website form: tour and
move-in requests, job applications, leave requests, care
concerns, incident follow-ups
3. Roles
3.1
Access is given through roles, never as single permissions to a person. Each account has one base role on
each system, set at the lowest level that lets the person do the job.
3.2
Access to Restricted information is never part of a base role below system administrator. It is an add-on given
to a named person for a named form or data set.
3.3
For every role the system team keeps a written definition: its name, purpose, what it allows, what it does not
allow, who may hold it, who approves it and how often it is reviewed. Where one team runs several systems of
the same kind, the definitions are the same on all of them.
3.4
A person may be limited to part of a system (a section, community or department). The limit is recorded with
the role.
4. Privileged functions
4.1
These functions are privileged on any website or web application:
•
creating, blocking or changing accounts, and assigning roles or sections
•
changing roles or permissions
•
installing, enabling, updating or configuring modules, plugins and themes
•
changing site configuration, content types or text formats
•
overriding content permissions or section limits
•
entering unfiltered HTML or script
•
reading or clearing system logs
•
administering all forms together with their submissions
4.2
Privileged functions are limited to the system administrator role. On the websites that role is held only by Web
Services staff who build or run the sites, each with an account in his or her own name.

--- page 2 of 3 ---
Kinloch Senior Living   |   IT-SEC-07 Access Control Standard, Rev. 4   |   Internal
Page 2
4.3
Multi-factor authentication must be on for every privileged account before it is used.
4.4
Built-in superuser accounts (on Drupal, user 1) are blocked. The password is sealed with Information Security
for emergencies.
5. Accounts
5.1
Every account belongs to one named person. Shared, generic and team logins are not allowed. Where one
exists it is blocked, and each person who still needs access gets an account of his or her own.
5.2
Service accounts used by another system are allowed if they are on the Information Security service account
register. They get the lowest role that lets the integration work, never the system administrator role, and no
one signs in with them.
5.3
An account with no sign-in for 90 days or more is blocked, even if the person is still employed. The person can
ask for access again through the Service Desk. Service accounts are exempt.
5.4
When someone leaves Kinloch, the account is blocked the same day and its roles are removed.
5.5
When someone is on a leave of absence, the account is blocked for the length of the leave and restored at the
same level on return.
5.6
When someone changes jobs, access from the old job is removed. Access for the new job is requested as
new.
5.7
A contractor or vendor account needs a Kinloch sponsor and an expiration date no later than the contract end
date. It is blocked when the contract ends.
5.8
A blocked account keeps no roles, except during a leave of absence. It is deleted 180 days after it was
blocked.
6. Second-person approval
6.1
The following must be published by someone other than the person who wrote or uploaded it: rates and fees;
clinical, HR and compliance policies and procedures; photographs of residents. Where the system cannot
enforce this, it is stated in the guidance given to users.
6.2
A photograph of a resident may be used only with a signed photo release on file at the community.
7. Requests and approval
7.1
All requests to add, change or remove access go through the Service Desk. Verbal and email approvals are
not enough on their own.
Access requested
Approved by
Any base role limited to one or more sections, or read only
Site owner
A base role covering the running of a whole site
Site owner and Director of Digital Services
System administrator
Director of Digital Services and Information Security
Manager
Restricted information add-on
Site owner and Privacy Officer
Any contractor or vendor access
Kinloch sponsor, in addition to the approvers above
7.2
No one approves his or her own access. The next approver up, or the Director of Digital Services, does it.
8. Review
8.1
System administrator accounts and Restricted information add-ons are reviewed every quarter, in January,
April, July and October. All other website access is reviewed twice a year, in April and October.
8.2
Site owners confirm each name on the list. An account that is not confirmed is blocked.

--- page 3 of 3 ---
Kinloch Senior Living   |   IT-SEC-07 Access Control Standard, Rev. 4   |   Internal
Page 3
8.3
Site owners and supervisors tell the Service Desk the same day when someone leaves, changes jobs or no
longer needs access.
9. Exceptions
9.1
Exceptions are approved in writing by the Information Security Manager, for no more than six months. There
are no open exceptions for the websites as of the effective date.
Revision history
Rev.
Date
Change
4
10/01/2025
Restricted add-on split from base roles (3.2). Service account register added (5.2).
3
08/01/2024
Multi-factor requirement for privileged accounts.
2
07/15/2022
Inactivity limit lowered from 180 to 90 days.
1
03/02/2020
First issue.
```

## Website\_Access\_Guide\_2022.docx

[Open the file](inputs/Website_Access_Guide_2022.docx) · Word document, 38 KB

This guide is for anyone who adds or changes content on a Kinloch website. It covers the kinds of access, how to get access, and the rules for using it.

#### Our websites

| **Site**                 | **Address**               | **Site owner**                      |
|--------------------------|---------------------------|-------------------------------------|
| Main website             | www.kinlochsenior.org     | Christina Rojas, Marketing          |
| Careers                  | careers.kinlochsenior.org | Pedro Carr, Talent Acquisition      |
| The Hub (staff intranet) | hub.kinlochsenior.org     | Tammy Rios, Internal Communications |
| Family site              | family.kinlochsenior.org  | Mei Wagner, Family Engagement       |

#### Types of access

| **Role**                       | **Site**     | **What it is for**               |
|--------------------------------|--------------|----------------------------------|
| Administrator                  | All          | Full access                      |
| Web Editor                     | Main website | Can change all pages             |
| Community Editor               | Main website | Can change pages for a community |
| Contributor                    | Main website | Limited editing                  |
| HR Poster                      | Careers      | Job postings                     |
| Dept. Publisher / Dept. Editor | Hub          | Department pages                 |
| Activities Editor              | Family site  | Calendars and photos             |
| Other roles                    | Various      | Ask Web Services                 |

#### How to get access

1.  Open the Hub and go to Forms \> Service Desk \> Website Access (form WA-1).

2.  Fill in your name, your community or department, the site, and what you need to do there.

3.  Your supervisor and the site owner get the request to approve.

4.  The Service Desk sets you up within two business days of approval and emails you the sign-in link.

Use the same form when your job changes or when someone on your team leaves.

#### Rules

- Do not share your password.

- Check spelling and dates before you publish.

- Do not post resident photos without a signed photo release.

- Accounts not used for six months may be turned off.

#### Help

| **Need**                                                    | **Contact**                                                                                        |
|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Access, sign-in trouble, locked account                     | Service Desk, ext. 4357 or 803-555-0143, servicedesk@kinlochsenior.org, 7 a.m. to 7 p.m. every day |
| Using the website editor, page problems                     | Web Services, webservices@kinlochsenior.org, Monday to Friday, 8 a.m. to 5 p.m.                    |
| Suspicious email or a login you think someone else has used | Service Desk by phone, right away, any hour                                                        |

## cms\_accounts\_2026-03-09.csv

[Open the file](inputs/cms_accounts_2026-03-09.csv) · CSV table, 16 KB

| site | uid | username | display\_name | mail | roles | sections | status | created | last\_login | tfa\_enabled |
|---|---|---|---|---|---|---|---|---|---|---|
| WWW | 1 | admin | admin | webmaster@kinlochsenior.org | administrator | All sections | active | 2019-06-03 | 2026-02-11 16:43 | N |
| WWW | 9 | btran | Bao Tran | btran@kinlochsenior.org | web\_editor | All sections | active | 2019-09-27 | 2026-02-09 09:28 | N |
| WWW | 12 | msturgis | Marcus Sturgis | msturgis@kinlochsenior.org | contributor | Catawba Terrace | active | 2019-10-01 | 2026-02-21 07:33 | N |
| WWW | 14 | mknight | Michael Knight | mknight@kinlochsenior.org | administrator | All sections | active | 2019-11-18 | 2026-03-04 13:33 | Y |
| WWW | 15 | gtisdale | Glenn Tisdale | gtisdale@kinlochsenior.org | administrator | All sections | blocked | 2020-05-14 | 2024-11-12 16:24 | Y |
| WWW | 16 | ipinckney | Isaac Pinckney | ipinckney@kinlochsenior.org | blog\_author | Blog &amp; News | active | 2020-07-20 | 2026-03-01 13:14 | N |
| WWW | 17 | mshuler | Monica Shuler | mshuler@kinlochsenior.org | community\_editor | Edisto Pines | active | 2020-07-28 | 2026-02-10 13:03 | N |
| WWW | 18 | jtripp | Jessica Tripp | jtripp@kinlochsenior.org | community\_editor | Reedy Fork | active | 2020-09-25 | 2026-02-11 11:41 | N |
| WWW | 26 | nfripp | Nathan Fripp | nfripp@kinlochsenior.org | community\_editor | Tidal Point; Quaker Branch | active | 2020-09-26 | 2026-02-22 15:28 | N |
| WWW | 33 | habernathy | Helen Abernathy | habernathy@kinlochsenior.org | blog\_author | Blog &amp; News | active | 2020-10-06 | 2026-02-10 15:16 | N |
| WWW | 39 | jlittle | Joshua Little | jlittle@kinlochsenior.org | administrator | All sections | active | 2020-10-18 | 2026-02-12 15:44 | Y |
| WWW | 40 | aweeks | Amber Weeks | aweeks@kinlochsenior.org | community\_editor | Kalmia Ridge | active | 2021-04-13 | 2026-02-20 10:07 | N |
| WWW | 41 | cwalsh | Cheryl Walsh | cwalsh@kinlochsenior.org | administrator | All sections | active | 2021-07-21 | 2025-06-17 15:48 | N |
| WWW | 42 | pbagwell | Priscilla Bagwell | pbagwell@kinlochsenior.org | community\_editor | Lawson's Fork | active | 2021-09-03 | 2025-12-19 17:27 | N |
| WWW | 50 | ukemp | Ursula Kemp | ukemp@kinlochsenior.org | web\_editor | Corporate | active | 2021-11-22 | 2025-12-29 07:24 | N |
| WWW | 57 | pcastellano | Phil Castellano | pcastellano@kinlochsenior.org | marketing\_pub | Blog &amp; News | active | 2022-01-26 | 2026-02-23 10:09 | N |
| WWW | 58 | klancaster | Kyle Lancaster | klancaster@kinlochsenior.org | community\_editor | Lawson's Fork | active | 2022-02-02 | 2026-02-12 15:27 | N |
| WWW | 64 | crojas | Christina Rojas | crojas@kinlochsenior.org | administrator | All sections | active | 2022-02-28 | 2026-02-10 15:03 | N |
| WWW | 65 | apillai | Anand Pillai | apillai@kinlochsenior.org | administrator | All sections | active | 2022-03-11 | 2026-03-03 15:31 | Y |
| WWW | 70 | amcelveen | Allison McElveen | amcelveen@kinlochsenior.org | community\_editor | Mulberry Court | active | 2022-04-09 | 2026-01-29 17:21 | N |
| WWW | 77 | bfaile | Brittany Faile | bfaile@kinlochsenior.org | community\_editor | Catawba Terrace | active | 2022-06-25 | 2026-02-26 08:10 | N |
| WWW | 83 | frontdesk\_ashby | Front Desk Ashby | frontdesk\_ashby@kinlochsenior.org | community\_editor | Ashby Landing | active | 2022-07-12 | 2026-02-28 07:16 | N |
| WWW | 84 | kbrantley | Kelsey Brantley | kbrantley@kinlochsenior.org | community\_editor | Twelvemile Creek | active | 2022-11-15 | 2026-03-08 09:38 | N |
| WWW | 87 | nrowland | Nate Rowland | nrowland@kinlochsenior.org | blog\_author | Blog &amp; News | active | 2022-12-10 | 2026-01-08 09:47 | N |
| WWW | 88 | mktg\_intern | Marketing Intern | mktg\_intern@kinlochsenior.org | contributor | All sections | active | 2023-02-20 | 2025-08-08 09:08 | N |
| WWW | 89 | ext-pnair | Priya Nair | ext-pnair@kinlochsenior.org | contributor | Corporate | active | 2023-02-24 | 2026-02-14 13:47 | N |
| WWW | 90 | rstokes | Renee Stokes | rstokes@kinlochsenior.org | web\_editor; webform\_mgr | All sections | active | 2023-04-12 | 2026-03-01 16:18 | Y |
| WWW | 91 | hlubkin | Hannah Lubkin | hlubkin@kinlochsenior.org | contributor | Tidal Point | active | 2023-04-12 | 2026-02-23 16:04 | N |
| WWW | 93 | ext-esorrell | Evan Sorrell | ext-esorrell@kinlochsenior.org | administrator | All sections | active | 2023-07-18 | 2026-03-06 12:52 | N |
| WWW | 101 | tardis | Trey Ardis | tardis@kinlochsenior.org | contributor | Mulberry Court | active | 2023-07-21 | 2026-02-24 07:35 | N |
| WWW | 102 | hposton | Heather Poston | hposton@kinlochsenior.org | community\_editor | Black Creek Village | active | 2023-10-02 | 2026-02-17 12:57 | N |
| WWW | 103 | ext-cdrake | Colin Drake | ext-cdrake@kinlochsenior.org | web\_editor | All sections | active | 2024-08-30 | 2025-12-22 14:46 | N |
| WWW | 104 | ptruesdale | Paige Truesdale | ptruesdale@kinlochsenior.org | community\_editor | Quaker Branch | active | 2024-10-11 | 2026-03-02 09:34 | N |
| WWW | 109 | rcothran | Ryan Cothran | rcothran@kinlochsenior.org | community\_editor; webform\_mgr | Reedy Fork | active | 2024-10-17 | 2026-02-14 15:59 | N |
| WWW | 110 | deubanks | Dawn Eubanks | deubanks@kinlochsenior.org | community\_editor | Quaker Branch | blocked | 2024-11-30 | 2025-05-30 13:46 | N |
| WWW | 111 | lmetts | Lauren Metts | lmetts@kinlochsenior.org | community\_editor | Ashby Landing | active | 2024-12-24 | 2026-02-24 09:10 | N |
| WWW | 112 | osanchez | Omar Sanchez | osanchez@kinlochsenior.org | contributor | Twelvemile Creek | active | 2025-03-26 | 2025-10-14 08:34 | N |
| WWW | 113 | scorley | Stacy Corley | scorley@kinlochsenior.org | community\_editor | Rosewood Commons | active | 2025-05-02 | 2026-02-13 17:58 | N |
| WWW | 115 | mdunlap | Marcy Dunlap | mdunlap@kinlochsenior.org | blog\_author | Blog &amp; News | active | 2025-05-22 | 2025-09-22 08:09 | N |
| WWW | 116 | josteen | Jenna Osteen | josteen@kinlochsenior.org | marketing\_pub | All sections | active | 2025-05-31 | 2026-02-17 10:47 | N |
| WWW | 121 | drish | Devin Rish | drish@kinlochsenior.org | community\_editor | Ashby Landing | active | 2025-06-19 | 2026-02-23 15:38 | N |
| CAREERS | 1 | admin | admin | webmaster@kinlochsenior.org | administrator |   | active | 2019-06-03 | 2025-09-03 08:02 | N |
| CAREERS | 2 | pcarr | Pedro Carr | pcarr@kinlochsenior.org | administrator |   | active | 2019-09-15 | 2026-02-22 12:29 | N |
| CAREERS | 3 | bhawkins | Beth Hawkins | bhawkins@kinlochsenior.org | hr\_poster |   | active | 2019-10-02 | 2026-02-25 13:48 | N |
| CAREERS | 7 | hrtemp | HR Temp | hrtemp@kinlochsenior.org | hr\_poster |   | active | 2019-12-02 | 2025-07-25 13:55 | N |
| CAREERS | 11 | nscurry | Nina Scurry | nscurry@kinlochsenior.org | hr\_poster |   | active | 2019-12-05 | 2026-02-28 15:20 | N |
| CAREERS | 19 | obracey | Owen Bracey | obracey@kinlochsenior.org | hr\_poster |   | blocked | 2020-03-23 | 2025-03-14 14:03 | N |
| CAREERS | 23 | sreddick | Simone Reddick | sreddick@kinlochsenior.org | hr\_poster |   | active | 2021-05-08 | 2026-01-15 13:15 | N |
| CAREERS | 24 | jlittle | Joshua Little | jlittle@kinlochsenior.org | administrator |   | active | 2021-07-28 | 2026-03-05 10:15 | Y |
| CAREERS | 25 | lmatthews | Lorraine Matthews | lmatthews@kinlochsenior.org | hr\_poster |   | active | 2021-08-02 | 2026-02-11 17:44 | N |
| CAREERS | 26 | kfogle | Kendra Fogle | kfogle@kinlochsenior.org | hr\_poster |   | active | 2021-10-15 | 2026-02-25 07:38 | N |
| CAREERS | 28 | rkolb | Renata Kolb | rkolb@kinlochsenior.org | recruiter\_view |   | active | 2022-01-24 | 2026-01-13 08:29 | N |
| CAREERS | 36 | afunchess | Angela Funchess | afunchess@kinlochsenior.org | recruiter\_view |   | active | 2022-03-22 | 2025-10-02 12:42 | N |
| CAREERS | 43 | jsprott | Judith Sprott | jsprott@kinlochsenior.org | hr\_admin |   | active | 2022-08-07 | 2026-02-10 12:00 | N |
| CAREERS | 50 | wshealy | Wade Shealy | wshealy@kinlochsenior.org | administrator |   | active | 2022-11-07 | 2026-02-21 12:40 | Y |
| CAREERS | 57 | cmabry | Connie Mabry | cmabry@kinlochsenior.org | recruiter\_view |   | active | 2023-09-16 | 2025-11-20 14:55 | N |
| CAREERS | 58 | svc\_ats\_feed | ATS Feed | webservices@kinlochsenior.org | administrator |   | active | 2023-09-30 | 2026-03-09 02:10 | N |
| CAREERS | 62 | gshull | Gail Shull | gshull@kinlochsenior.org | recruiter\_view |   | active | 2023-12-27 | 2026-03-03 16:25 | N |
| CAREERS | 69 | pamick | Patrice Amick | pamick@kinlochsenior.org | recruiter\_view |   | active | 2024-01-19 | 2026-03-04 07:26 | N |

… (74 more rows in the original file)

## cms\_role\_permissions\_2026-03-09.xlsx

[Open the file](inputs/cms_role_permissions_2026-03-09.xlsx) · Excel workbook, 22 KB

**Sheet: Read me**

- Roles and permissions on the four Kinloch websites
- Exported by Joshua Little, Web Services, March 9, 2026. All four sites run Drupal 10.
- One sheet per site. Each row is a permission, each column after D is a role on that site. X means the role has it.
- The 'authenticated' column is what every signed-in person gets whatever other role they hold. It is not counted as one of the 22 roles.
- 'administrator' is Drupal's built-in admin role and always has everything.
- 'Drupal warning' is Yes where Drupal itself labels the permission as one for trusted roles only.
- Create, edit and delete permissions repeat for each content type. The content types differ from site to site.
- Sections (WWW, HUB, FAMILY): an account with 'use workbench access' can only edit content in the sections it is assigned to. 'All sections' is the top of the section tree and covers everything under it. CAREERS has no sections.
- All four sites use the same editorial workflow: Draft, Published, Archived.
- Forms: each form can also be opened to named accounts one at a time in the form's own access settings, without giving them 'view any webform submission'.
- The account list (cms\_accounts\_2026-03-09.csv) has every account with a role beyond 'authenticated'. Ordinary staff sign in to the Hub through single sign-on, and residents' relatives sign in to the Family site, with no extra role, so they are not on it. Tell me if you need them.
- Site codes: WWW = www.kinlochsenior.org, CAREERS = careers.kinlochsenior.org, HUB = hub.kinlochsenior.org, FAMILY = family.kinlochsenior.org

**Sheet: WWW**

| Permission | Description | Drupal warning | authenticated | administrator | web\_editor | community\_editor | marketing\_pub | contributor | blog\_author | webform\_mgr |
|---|---|---|---|---|---|---|---|---|---|---|
| access content | View published content |   | X | X |   |   |   |   |   |   |
| access user profiles | View other account profiles |   |   | X | X |   |   |   |   |   |
| access toolbar | Use the admin toolbar |   |   | X | X | X | X | X | X | X |
| access administration pages | Use administration pages |   |   | X | X | X | X |   |   | X |
| view the administration theme | See the admin theme |   |   | X | X | X | X | X | X |   |
| access content overview | See the content list page |   |   | X | X | X | X | X | X |   |
| view own unpublished content | View own unpublished content |   |   | X | X | X | X | X | X |   |
| view any unpublished content | View any unpublished content |   |   | X | X | X | X |   |   |   |
| view latest version | View the latest (draft) version of content |   |   | X | X | X | X | X | X |   |
| view all revisions | View revision history |   |   | X | X | X | X |   |   |   |
| revert all revisions | Revert content to an earlier revision |   |   | X | X |   |   |   |   |   |
| use editorial transition create\_new\_draft | Save content as draft |   |   | X | X | X | X | X | X |   |
| use editorial transition publish | Publish content |   |   | X | X | X | X |   |   |   |
| use editorial transition archive | Unpublish (archive) content |   |   | X | X | X | X |   |   |   |
| use editorial transition archived\_published | Restore archived content to published |   |   | X | X |   |   |   |   |   |
| access files overview | See the file list page |   |   | X | X | X | X |   |   |   |
| create media | Upload images and documents |   |   | X | X | X | X | X | X |   |
| update own media | Edit own media items |   |   | X | X | X | X | X | X |   |
| update any media | Edit any media item |   |   | X | X | X | X |   |   |   |
| delete own media | Delete own media items |   |   | X |   | X |   |   |   |   |
| delete any media | Delete any media item |   |   | X | X |   | X |   |   |   |
| use text format basic\_html | Basic HTML (filtered) |   |   | X | X | X | X | X | X |   |
| use text format full\_html | Full HTML (unfiltered, scripts and iframes allowed) | Yes |   | X | X |   | X |   | X |   |
| create url aliases | Set the web address of a page |   |   | X | X | X | X |   |   |   |
| administer redirects | Add, change and delete redirects |   |   | X | X |   | X |   |   |   |
| administer menu | Add, reorder and delete menu links |   |   | X | X |   |   |   |   |   |
| administer blocks | Place and configure blocks in page regions |   |   | X | X |   |   |   |   |   |
| administer taxonomy | Add, change and delete categories and terms |   |   | X | X |   |   |   |   |   |
| access webform overview | See the list of forms |   |   | X | X | X |   |   |   | X |
| create webform | Create forms |   |   | X | X |   |   |   |   | X |
| edit any webform | Change the build and settings of any form |   |   | X | X |   |   |   |   | X |
| administer webform | Administer all forms and all of their submissions | Yes |   | X |   |   |   |   |   | X |
| view any webform submission | Read submissions to any form |   |   | X | X | X |   |   |   | X |
| edit any webform submission | Change submissions to any form |   |   | X | X |   |   |   |   | X |
| delete any webform submission | Delete submissions to any form |   |   | X | X |   |   |   |   | X |
| use workbench access | Work in the sections assigned to the account |   |   | X | X | X | X | X | X |   |
| assign workbench access | Assign accounts to sections | Yes |   | X |   |   |   |   |   |   |
| bypass workbench access | Edit every section whatever is assigned | Yes |   | X | X |   |   |   |   |   |
| administer nodes | Administer content (overrides publishing options and authorship) | Yes |   | X |   |   |   |   |   |   |
| bypass node access | View, edit and delete all content regardless of other permissions | Yes |   | X |   |   |   |   |   |   |
| administer content types | Change content types and fields | Yes |   | X |   |   |   |   |   |   |
| administer filters | Change text formats and filters | Yes |   | X |   |   |   |   |   |   |
| access site reports | Read the system log and status reports | Yes |   | X |   |   |   |   |   |   |
| administer users | Create, block and change accounts | Yes |   | X | X |   |   |   |   |   |
| administer permissions | Change roles and permissions, assign roles | Yes |   | X |   |   |   |   |   |   |
| administer modules | Enable and disable modules | Yes |   | X |   |   |   |   |   |   |
| administer software updates | Run updates | Yes |   | X |   |   |   |   |   |   |
| administer themes | Change themes and theme settings |   |   | X |   |   |   |   |   |   |
| administer site configuration | Change site settings | Yes |   | X |   |   |   |   |   |   |
| create page content | Create page content |   |   | X | X |   | X |   |   |   |
| edit own page content | Edit own page content |   |   | X | X |   | X |   |   |   |
| edit any page content | Edit any page content |   |   | X | X |   | X |   |   |   |
| delete own page content | Delete own page content |   |   | X | X |   | X |   |   |   |
| delete any page content | Delete any page content |   |   | X | X |   | X |   |   |   |
| create community\_page content | Create community page content |   |   | X | X | X | X |   |   |   |
| edit own community\_page content | Edit own community page content |   |   | X | X | X | X |   |   |   |
| edit any community\_page content | Edit any community page content |   |   | X | X | X | X |   |   |   |
| delete own community\_page content | Delete own community page content |   |   | X | X | X | X |   |   |   |
| delete any community\_page content | Delete any community page content |   |   | X | X |   | X |   |   |   |

… (15 more rows in the original file)

**Sheet: CAREERS**

| Permission | Description | Drupal warning | authenticated | administrator | hr\_admin | hr\_poster | recruiter\_view |
|---|---|---|---|---|---|---|---|
| access content | View published content |   | X | X |   |   |   |
| access user profiles | View other account profiles |   |   | X | X |   |   |
| access toolbar | Use the admin toolbar |   |   | X | X | X | X |
| access administration pages | Use administration pages |   |   | X | X | X |   |
| view the administration theme | See the admin theme |   |   | X | X | X |   |
| access content overview | See the content list page |   |   | X | X | X | X |
| view own unpublished content | View own unpublished content |   |   | X | X | X |   |
| view any unpublished content | View any unpublished content |   |   | X | X | X | X |
| view latest version | View the latest (draft) version of content |   |   | X | X | X |   |
| view all revisions | View revision history |   |   | X | X | X |   |
| revert all revisions | Revert content to an earlier revision |   |   | X | X |   |   |
| use editorial transition create\_new\_draft | Save content as draft |   |   | X | X | X |   |
| use editorial transition publish | Publish content |   |   | X | X | X |   |
| use editorial transition archive | Unpublish (archive) content |   |   | X | X | X |   |
| use editorial transition archived\_published | Restore archived content to published |   |   | X | X |   |   |
| access files overview | See the file list page |   |   | X | X | X |   |
| create media | Upload images and documents |   |   | X | X | X |   |
| update own media | Edit own media items |   |   | X | X | X |   |
| update any media | Edit any media item |   |   | X | X | X |   |
| delete own media | Delete own media items |   |   | X |   |   |   |
| delete any media | Delete any media item |   |   | X | X |   |   |
| use text format basic\_html | Basic HTML (filtered) |   |   | X | X | X |   |
| use text format full\_html | Full HTML (unfiltered, scripts and iframes allowed) | Yes |   | X |   |   |   |
| create url aliases | Set the web address of a page |   |   | X | X | X |   |
| administer redirects | Add, change and delete redirects |   |   | X | X |   |   |
| administer menu | Add, reorder and delete menu links |   |   | X | X |   |   |
| administer blocks | Place and configure blocks in page regions |   |   | X | X |   |   |
| administer taxonomy | Add, change and delete categories and terms |   |   | X | X |   |   |
| access webform overview | See the list of forms |   |   | X | X | X | X |
| create webform | Create forms |   |   | X | X |   |   |
| edit any webform | Change the build and settings of any form |   |   | X | X |   |   |
| administer webform | Administer all forms and all of their submissions | Yes |   | X | X |   |   |
| view any webform submission | Read submissions to any form |   |   | X | X | X | X |
| edit any webform submission | Change submissions to any form |   |   | X | X |   |   |
| delete any webform submission | Delete submissions to any form |   |   | X | X | X |   |
| administer nodes | Administer content (overrides publishing options and authorship) | Yes |   | X |   |   |   |
| bypass node access | View, edit and delete all content regardless of other permissions | Yes |   | X |   |   |   |
| administer content types | Change content types and fields | Yes |   | X |   |   |   |
| administer filters | Change text formats and filters | Yes |   | X |   |   |   |
| access site reports | Read the system log and status reports | Yes |   | X | X |   |   |
| administer users | Create, block and change accounts | Yes |   | X | X |   |   |
| administer permissions | Change roles and permissions, assign roles | Yes |   | X |   |   |   |
| administer modules | Enable and disable modules | Yes |   | X |   |   |   |
| administer software updates | Run updates | Yes |   | X |   |   |   |
| administer themes | Change themes and theme settings |   |   | X |   |   |   |
| administer site configuration | Change site settings | Yes |   | X | X |   |   |
| create page content | Create page content |   |   | X | X |   |   |
| edit own page content | Edit own page content |   |   | X | X |   |   |
| edit any page content | Edit any page content |   |   | X | X |   |   |
| delete own page content | Delete own page content |   |   | X | X |   |   |
| delete any page content | Delete any page content |   |   | X | X |   |   |
| create job\_posting content | Create job posting content |   |   | X | X | X |   |
| edit own job\_posting content | Edit own job posting content |   |   | X | X | X |   |
| edit any job\_posting content | Edit any job posting content |   |   | X | X | X |   |
| delete own job\_posting content | Delete own job posting content |   |   | X | X | X |   |
| delete any job\_posting content | Delete any job posting content |   |   | X | X | X |   |
| create career\_story content | Create career story content |   |   | X | X | X |   |
| edit own career\_story content | Edit own career story content |   |   | X | X | X |   |
| edit any career\_story content | Edit any career story content |   |   | X | X | X |   |

… (2 more rows in the original file)

**Sheet: HUB**

| Permission | Description | Drupal warning | authenticated | administrator | site\_admin | dept\_publisher | dept\_editor | hub\_poster | form\_viewer |
|---|---|---|---|---|---|---|---|---|---|
| access content | View published content |   | X | X |   |   |   |   |   |
| access user profiles | View other account profiles |   | X | X | X |   |   |   |   |
| access toolbar | Use the admin toolbar |   |   | X | X | X | X | X | X |
| access administration pages | Use administration pages |   |   | X | X | X | X |   |   |
| view the administration theme | See the admin theme |   |   | X | X | X | X | X |   |
| access content overview | See the content list page |   |   | X | X | X | X | X |   |
| view own unpublished content | View own unpublished content |   |   | X | X | X | X | X |   |
| view any unpublished content | View any unpublished content |   |   | X | X | X | X |   |   |
| view latest version | View the latest (draft) version of content |   |   | X | X | X | X | X |   |
| view all revisions | View revision history |   |   | X | X | X | X |   |   |
| revert all revisions | Revert content to an earlier revision |   |   | X | X | X |   |   |   |
| use editorial transition create\_new\_draft | Save content as draft |   |   | X | X | X | X | X |   |
| use editorial transition publish | Publish content |   |   | X | X | X |   | X |   |
| use editorial transition archive | Unpublish (archive) content |   |   | X | X | X |   | X |   |
| use editorial transition archived\_published | Restore archived content to published |   |   | X | X |   |   |   |   |
| access files overview | See the file list page |   |   | X | X | X | X |   |   |
| create media | Upload images and documents |   |   | X | X | X | X | X |   |
| update own media | Edit own media items |   |   | X | X | X | X | X |   |
| update any media | Edit any media item |   |   | X | X | X | X |   |   |
| delete own media | Delete own media items |   |   | X |   |   | X |   |   |
| delete any media | Delete any media item |   |   | X | X | X |   |   |   |
| use text format basic\_html | Basic HTML (filtered) |   |   | X | X | X | X | X |   |
| use text format full\_html | Full HTML (unfiltered, scripts and iframes allowed) | Yes |   | X | X |   |   |   |   |
| create url aliases | Set the web address of a page |   |   | X | X | X | X | X |   |
| administer redirects | Add, change and delete redirects |   |   | X | X |   |   |   |   |
| administer menu | Add, reorder and delete menu links |   |   | X | X |   |   |   |   |
| administer blocks | Place and configure blocks in page regions |   |   | X | X |   |   |   |   |
| administer taxonomy | Add, change and delete categories and terms |   |   | X | X |   |   |   |   |
| access webform overview | See the list of forms |   |   | X | X |   |   |   | X |
| create webform | Create forms |   |   | X | X |   |   |   |   |
| edit any webform | Change the build and settings of any form |   |   | X | X |   |   |   |   |
| administer webform | Administer all forms and all of their submissions | Yes |   | X |   |   |   |   |   |
| view any webform submission | Read submissions to any form |   |   | X | X |   |   |   | X |
| edit any webform submission | Change submissions to any form |   |   | X |   |   |   |   | X |
| delete any webform submission | Delete submissions to any form |   |   | X |   |   |   |   |   |
| use workbench access | Work in the sections assigned to the account |   |   | X | X | X | X | X |   |
| assign workbench access | Assign accounts to sections | Yes |   | X | X |   |   |   |   |
| bypass workbench access | Edit every section whatever is assigned | Yes |   | X | X |   |   |   |   |
| administer nodes | Administer content (overrides publishing options and authorship) | Yes |   | X | X | X |   |   |   |
| bypass node access | View, edit and delete all content regardless of other permissions | Yes |   | X |   |   |   |   |   |
| administer content types | Change content types and fields | Yes |   | X |   |   |   |   |   |
| administer filters | Change text formats and filters | Yes |   | X |   |   |   |   |   |
| access site reports | Read the system log and status reports | Yes |   | X | X |   |   |   |   |
| administer users | Create, block and change accounts | Yes |   | X | X |   |   |   |   |
| administer permissions | Change roles and permissions, assign roles | Yes |   | X | X |   |   |   |   |
| administer modules | Enable and disable modules | Yes |   | X | X |   |   |   |   |
| administer software updates | Run updates | Yes |   | X |   |   |   |   |   |
| administer themes | Change themes and theme settings |   |   | X |   |   |   |   |   |
| administer site configuration | Change site settings | Yes |   | X |   |   |   |   |   |
| create page content | Create page content |   |   | X | X | X | X |   |   |
| edit own page content | Edit own page content |   |   | X | X | X | X |   |   |
| edit any page content | Edit any page content |   |   | X | X | X | X |   |   |
| delete own page content | Delete own page content |   |   | X | X | X |   |   |   |
| delete any page content | Delete any page content |   |   | X | X | X |   |   |   |
| create announcement content | Create announcement content |   |   | X | X | X |   | X |   |
| edit own announcement content | Edit own announcement content |   |   | X | X | X |   | X |   |
| edit any announcement content | Edit any announcement content |   |   | X | X | X |   |   |   |
| delete own announcement content | Delete own announcement content |   |   | X | X | X |   | X |   |
| delete any announcement content | Delete any announcement content |   |   | X | X | X |   |   |   |

… (5 more rows in the original file)

**Sheet: FAMILY**

| Permission | Description | Drupal warning | authenticated | administrator | family\_admin | activities\_editor | activities\_poster | photo\_uploader |
|---|---|---|---|---|---|---|---|---|
| access content | View published content |   | X | X |   |   |   |   |
| access user profiles | View other account profiles |   |   | X | X |   |   |   |
| access toolbar | Use the admin toolbar |   |   | X | X | X | X | X |
| access administration pages | Use administration pages |   |   | X | X | X |   |   |
| view the administration theme | See the admin theme |   |   | X | X | X | X | X |
| access content overview | See the content list page |   |   | X | X | X | X | X |
| view own unpublished content | View own unpublished content |   |   | X | X | X | X | X |
| view any unpublished content | View any unpublished content |   |   | X | X | X |   |   |
| view latest version | View the latest (draft) version of content |   |   | X | X | X | X | X |
| view all revisions | View revision history |   |   | X | X | X |   |   |
| revert all revisions | Revert content to an earlier revision |   |   | X | X |   |   |   |
| use editorial transition create\_new\_draft | Save content as draft |   |   | X | X | X | X | X |
| use editorial transition publish | Publish content |   |   | X | X | X |   |   |
| use editorial transition archive | Unpublish (archive) content |   |   | X | X | X |   |   |
| use editorial transition archived\_published | Restore archived content to published |   |   | X | X |   |   |   |
| access files overview | See the file list page |   |   | X | X | X |   |   |
| create media | Upload images and documents |   |   | X | X | X | X | X |
| update own media | Edit own media items |   |   | X | X | X | X | X |
| update any media | Edit any media item |   |   | X | X | X |   | X |
| delete own media | Delete own media items |   |   | X |   |   | X |   |
| delete any media | Delete any media item |   |   | X | X | X |   |   |
| use text format basic\_html | Basic HTML (filtered) |   |   | X | X | X | X | X |
| use text format full\_html | Full HTML (unfiltered, scripts and iframes allowed) | Yes |   | X |   |   |   |   |
| create url aliases | Set the web address of a page |   |   | X | X | X |   |   |
| administer menu | Add, reorder and delete menu links |   |   | X | X |   |   |   |
| administer blocks | Place and configure blocks in page regions |   |   | X | X |   |   |   |
| administer taxonomy | Add, change and delete categories and terms |   |   | X | X |   |   |   |
| access webform overview | See the list of forms |   |   | X | X | X |   |   |
| create webform | Create forms |   |   | X | X |   |   |   |
| edit any webform | Change the build and settings of any form |   |   | X | X |   |   |   |
| administer webform | Administer all forms and all of their submissions | Yes |   | X | X |   |   |   |
| view any webform submission | Read submissions to any form |   |   | X | X | X |   |   |
| edit any webform submission | Change submissions to any form |   |   | X |   |   |   |   |
| delete any webform submission | Delete submissions to any form |   |   | X | X |   |   |   |
| use workbench access | Work in the sections assigned to the account |   |   | X | X | X | X | X |
| assign workbench access | Assign accounts to sections | Yes |   | X |   |   |   |   |
| bypass workbench access | Edit every section whatever is assigned | Yes |   | X | X |   |   |   |
| administer nodes | Administer content (overrides publishing options and authorship) | Yes |   | X |   |   |   |   |
| bypass node access | View, edit and delete all content regardless of other permissions | Yes |   | X | X |   |   |   |
| administer content types | Change content types and fields | Yes |   | X |   |   |   |   |
| administer filters | Change text formats and filters | Yes |   | X |   |   |   |   |
| access site reports | Read the system log and status reports | Yes |   | X |   |   |   |   |
| administer users | Create, block and change accounts | Yes |   | X | X |   |   |   |
| administer permissions | Change roles and permissions, assign roles | Yes |   | X |   |   |   |   |
| administer modules | Enable and disable modules | Yes |   | X |   |   |   |   |
| administer software updates | Run updates | Yes |   | X |   |   |   |   |
| administer themes | Change themes and theme settings |   |   | X |   |   |   |   |
| administer site configuration | Change site settings | Yes |   | X |   |   |   |   |
| create activity content | Create activity content |   |   | X | X | X | X |   |
| edit own activity content | Edit own activity content |   |   | X | X | X | X |   |
| edit any activity content | Edit any activity content |   |   | X | X | X |   |   |
| delete own activity content | Delete own activity content |   |   | X | X | X | X |   |
| delete any activity content | Delete any activity content |   |   | X | X | X |   |   |
| create newsletter content | Create newsletter content |   |   | X | X | X |   |   |
| edit own newsletter content | Edit own newsletter content |   |   | X | X | X |   |   |
| edit any newsletter content | Edit any newsletter content |   |   | X | X | X |   |   |
| delete own newsletter content | Delete own newsletter content |   |   | X | X | X |   |   |
| delete any newsletter content | Delete any newsletter content |   |   | X | X | X |   |   |
| create photo\_album content | Create photo album content |   |   | X | X | X | X | X |

… (9 more rows in the original file)

## hr\_status\_extract\_2026-03-09.csv

[Open the file](inputs/hr_status_extract_2026-03-09.csv) · CSV table, 15 KB

| ID | Name | Email | Job Title | Department | Location | Supervisor | Status | Status Date | Contract End | Contract Sponsor |
|---|---|---|---|---|---|---|---|---|---|---|
| E12243 | Helen Abernathy | habernathy@kinlochsenior.org | VP Clinical Services | Clinical Services | Home Office, Columbia SC | Vanessa Ledbetter | Active |   |   |   |
| E11321 | Patrice Amick | pamick@kinlochsenior.org | Business Office Coordinator | Business Office | Ashby Landing, Columbia SC | Marjorie Haigler | Active |   |   |   |
| E11092 | Trey Ardis | tardis@kinlochsenior.org | Sales Counselor | Sales | Mulberry Court, Sumter SC | Denise Brogdon | Active |   |   |   |
| E13323 | Priscilla Bagwell | pbagwell@kinlochsenior.org | Recruiter | Human Resources | Home Office, Columbia SC | Pedro Carr | Active |   |   |   |
| E15538 | Elaine Batson | ebatson@kinlochsenior.org | Executive Director | Community Operations | Reedy Fork, Greenville SC | Vanessa Ledbetter | Active |   |   |   |
| E11069 | Corinne Baxley | cbaxley@kinlochsenior.org | Family Engagement Coordinator | Resident Services | Home Office, Columbia SC | Mei Wagner | Active |   |   |   |
| E12199 | Joyce Blackwell | jblackwell@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Lawson's Fork, Spartanburg SC | Susan Cudd | Active |   |   |   |
| E12879 | Reggie Blount | rblount@kinlochsenior.org | Regional Executive Chef | Dining Services | Home Office, Columbia SC | Marcy Dunlap | Active |   |   |   |
| E12008 | Martha Boykin | mboykin@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Quaker Branch, Camden SC | Thomas Kirkley | Active |   |   |   |
| E18377 | Denise Brogdon | dbrogdon@kinlochsenior.org | Executive Director | Community Operations | Mulberry Court, Sumter SC | Vanessa Ledbetter | Active |   |   |   |
| E15388 | Pedro Carr | pcarr@kinlochsenior.org | Director of Talent Acquisition | Human Resources | Home Office, Columbia SC | Judith Sprott | Active |   |   |   |
| E15917 | Phil Castellano | pcastellano@kinlochsenior.org | Content Strategist | Marketing | Home Office, Columbia SC | Christina Rojas | Active |   |   |   |
| E14992 | Tiffany Caughman | tcaughman@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Twelvemile Creek, Lexington SC | Rhonda Derrick | Active |   |   |   |
| E13953 | Linda Cauthen | lcauthen@kinlochsenior.org | Risk &amp; Safety Manager | Risk Management | Home Office, Columbia SC | Vanessa Ledbetter | Active |   |   |   |
| E12362 | Andre Chisolm | achisolm@kinlochsenior.org | Life Enrichment Assistant | Life Enrichment | Tidal Point, Beaufort SC | Carolyn Polite | Active |   |   |   |
| E12508 | Stacy Corley | scorley@kinlochsenior.org | Director of Sales | Sales | Rosewood Commons, Columbia SC | Harold Dubose | Active |   |   |   |
| E11936 | Ryan Cothran | rcothran@kinlochsenior.org | Director of Sales | Sales | Reedy Fork, Greenville SC | Elaine Batson | Active |   |   |   |
| E13367 | Yolanda Crank | ycrank@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Catawba Terrace, Rock Hill SC | Leon Massey | Active |   |   |   |
| E18037 | Mitchell Crouch | mcrouch@kinlochsenior.org | HR Coordinator | Human Resources | Home Office, Columbia SC | Rosalind Peake | Active |   |   |   |
| E14073 | Susan Cudd | scudd@kinlochsenior.org | Executive Director | Community Operations | Lawson's Fork, Spartanburg SC | Vanessa Ledbetter | Active |   |   |   |
| E16357 | Felicia Dantzler | fdantzler@kinlochsenior.org | Communications Specialist | Communications | Home Office, Columbia SC | Tammy Rios | Active |   |   |   |
| E18177 | Rhonda Derrick | rderrick@kinlochsenior.org | Executive Director | Community Operations | Twelvemile Creek, Lexington SC | Vanessa Ledbetter | Active |   |   |   |
| C16056 | Colin Drake | ext-cdrake@kinlochsenior.org | SEO Consultant | Marketing | Remote | Christina Rojas | Contractor |   | 2025-12-31 | Christina Rojas |
| E12417 | Harold Dubose | hdubose@kinlochsenior.org | Executive Director | Community Operations | Rosewood Commons, Columbia SC | Vanessa Ledbetter | Active |   |   |   |
| E18967 | Carmen Duffie | cduffie@kinlochsenior.org | Purchasing Manager | Purchasing | Home Office, Columbia SC | Kathleen Voss | Active |   |   |   |
| E12683 | Marcy Dunlap | mdunlap@kinlochsenior.org | Corporate Dietitian | Dining Services | Home Office, Columbia SC | Vanessa Ledbetter | Active |   |   |   |
| E18949 | Curtis Eaddy | ceaddy@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Black Creek Village, Florence SC | Samuel Gandy | Active |   |   |   |
| E18914 | Tyler Emory | temory@kinlochsenior.org | Life Enrichment Assistant | Life Enrichment | Lawson's Fork, Spartanburg SC | Susan Cudd | Active |   |   |   |
| E12897 | Brittany Faile | bfaile@kinlochsenior.org | Director of Sales | Sales | Catawba Terrace, Rock Hill SC | Leon Massey | Terminated | 2026-02-27 |   |   |
| E12927 | Tasha Felder | tfelder@kinlochsenior.org | Front Desk Associate | Community Operations | Ashby Landing, Columbia SC | Marjorie Haigler | Active |   |   |   |
| E18645 | Kendra Fogle | kfogle@kinlochsenior.org | Senior Recruiter | Human Resources | Home Office, Columbia SC | Pedro Carr | Active |   |   |   |
| E13620 | Nathan Fripp | nfripp@kinlochsenior.org | Director of Sales | Sales | Tidal Point, Beaufort SC | Carolyn Polite | Active |   |   |   |
| E14576 | Angela Funchess | afunchess@kinlochsenior.org | Business Office Coordinator | Business Office | Edisto Pines, Orangeburg SC | Vernon Zeigler | Active |   |   |   |
| E12754 | Samuel Gandy | sgandy@kinlochsenior.org | Executive Director | Community Operations | Black Creek Village, Florence SC | Vanessa Ledbetter | Active |   |   |   |
| E18004 | Mia Gantt | mgantt@kinlochsenior.org | Life Enrichment Assistant (PT) | Life Enrichment | Reedy Fork, Greenville SC | Elaine Batson | Active |   |   |   |
| E18409 | Alonzo Geiger | ageiger@kinlochsenior.org | Life Enrichment Assistant | Life Enrichment | Rosewood Commons, Columbia SC | Harold Dubose | Active |   |   |   |
| E16516 | Paul Gerrald | pgerrald@kinlochsenior.org | Compliance Analyst | Compliance | Home Office, Columbia SC | Julia Owens | Active |   |   |   |
| E17842 | Latoya Glover | lglover@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Edisto Pines, Orangeburg SC | Vernon Zeigler | Active |   |   |   |
| E16279 | Marjorie Haigler | mhaigler@kinlochsenior.org | Executive Director | Community Operations | Ashby Landing, Columbia SC | Vanessa Ledbetter | Active |   |   |   |
| E15434 | Wesley Hare | whare@kinlochsenior.org | Safety Coordinator | Risk Management | Home Office, Columbia SC | Linda Cauthen | Terminated | 2026-02-13 |   |   |
| E15239 | Ben Harmon | bharmon@kinlochsenior.org | Staff Accountant | Finance | Home Office, Columbia SC | Kathleen Voss | Active |   |   |   |
| E12172 | Beth Hawkins | bhawkins@kinlochsenior.org | Business Office Coordinator | Business Office | Reedy Fork, Greenville SC | Elaine Batson | Active |   |   |   |
| E17267 | Vera Heyward | vheyward@kinlochsenior.org | Business Office Coordinator | Business Office | Tidal Point, Beaufort SC | Carolyn Polite | Active |   |   |   |
| E14381 | Kelsey Hutto | khutto@kinlochsenior.org | Director of Sales | Sales | Twelvemile Creek, Lexington SC | Rhonda Derrick | Active |   |   |   |
| E18981 | Philip Hydrick | phydrick@kinlochsenior.org | Executive Director | Community Operations | Kalmia Ridge, Aiken SC | Vanessa Ledbetter | Active |   |   |   |
| E18523 | Ursula Kemp | ukemp@kinlochsenior.org | Marketing Analyst | Marketing | Home Office, Columbia SC | Christina Rojas | Active |   |   |   |
| E13694 | Thomas Kirkley | tkirkley@kinlochsenior.org | Executive Director | Community Operations | Quaker Branch, Camden SC | Vanessa Ledbetter | Active |   |   |   |
| E14807 | Michael Knight | mknight@kinlochsenior.org | Web Administrator | Web Services | Home Office, Columbia SC | Cheryl Walsh | Active |   |   |   |
| E15774 | Renata Kolb | rkolb@kinlochsenior.org | Business Office Coordinator | Business Office | Mulberry Court, Sumter SC | Denise Brogdon | Active |   |   |   |
| E10896 | Kyle Lancaster | klancaster@kinlochsenior.org | Director of Sales | Sales | Lawson's Fork, Spartanburg SC | Susan Cudd | Active |   |   |   |
| E11609 | Joshua Little | jlittle@kinlochsenior.org | Web Developer | Web Services | Home Office, Columbia SC | Cheryl Walsh | Active |   |   |   |
| E17749 | Hannah Lubkin | hlubkin@kinlochsenior.org | Sales Counselor | Sales | Tidal Point, Beaufort SC | Carolyn Polite | Active |   |   |   |
| E17314 | Dana Lybrand | dlybrand@kinlochsenior.org | Life Enrichment Director | Life Enrichment | Ashby Landing, Columbia SC | Marjorie Haigler | Active |   |   |   |
| E18953 | Connie Mabry | cmabry@kinlochsenior.org | Business Office Coordinator | Business Office | Lawson's Fork, Spartanburg SC | Susan Cudd | Active |   |   |   |
| E15180 | Leon Massey | lmassey@kinlochsenior.org | Executive Director | Community Operations | Catawba Terrace, Rock Hill SC | Vanessa Ledbetter | Active |   |   |   |
| E14202 | Lorraine Matthews | lmatthews@kinlochsenior.org | Business Office Coordinator | Business Office | Black Creek Village, Florence SC | Samuel Gandy | Active |   |   |   |
| E12136 | Allison McElveen | amcelveen@kinlochsenior.org | Director of Sales | Sales | Mulberry Court, Sumter SC | Denise Brogdon | Leave | 2026-02-02 |   |   |
| E15700 | Ravi Menon | rmenon@kinlochsenior.org | Service Desk Lead | Information Technology | Home Office, Columbia SC | Vanessa Ledbetter | Active |   |   |   |
| E13009 | Lauren Metts | lmetts@kinlochsenior.org | Director of Sales | Sales | Ashby Landing, Columbia SC | Marjorie Haigler | Active |   |   |   |

… (54 more rows in the original file)

## site\_owner\_access\_forms\_feb2026.xlsx

[Open the file](inputs/site_owner_access_forms_feb2026.xlsx) · Excel workbook, 14 KB

**Sheet: WWW**

| Website access: who needs what |   |   |   |   |
|---|---|---|---|---|
| Site: www.kinlochsenior.org |   |   |   |   |
| Site owner: Christina Rojas |   |   |   |   |
| Returned: 2/19/2026 |   |   |   |   |
| List everyone who still needs to work on your site and say in a few words what they do there. Anyone you leave off will lose access. Do not list Web Services or the built-in admin account. |   |   |   |   |
| Name | Section(s) | What this person does on the site | Reads form submissions? Which form? | Notes |
| Christina Rojas | All sections | Site owner. Runs the site with Renee: home page, menus, all content. | No |   |
| Renee Stokes | All sections | Runs the site day to day. Menus, home page blocks, redirects, builds the forms, publishes anything. | Yes: Tour Request; Move-In Inquiry |   |
| Phil Castellano | Blog &amp; News | Edits and publishes the blog and news. | No |   |
| Jenna Osteen | All sections | Uploads images, mocks up pages. Does not publish, Renee does. | No |   |
| Bao Tran | All sections | Publishes events and page updates for every community. | Yes: Tour Request |   |
| Helen Abernathy | Blog &amp; News | Writes health articles. Phil edits and publishes. | No |   |
| Marcy Dunlap | Blog &amp; News | Writes nutrition articles. Phil edits and publishes. | No |   |
| Isaac Pinckney | Blog &amp; News | Writes the monthly chaplain column. Phil publishes. | No |   |
| Lauren Metts | Ashby Landing | Updates and publishes the Ashby Landing pages. | No |   |
| Stacy Corley | Rosewood Commons | Keeps up the Rosewood Commons pages and events. Publishes. | No |   |
| Kelsey Hutto | Twelvemile Creek | Publishes for Twelvemile Creek: pages, events, floor plans. | No | Was Kelsey Brantley. Account is still under the old name. |
| Brittany Faile | Catawba Terrace | Updates and publishes the Catawba Terrace pages. | No |   |
| Monica Shuler | Edisto Pines | Keeps up the Edisto Pines pages and events. Publishes. | No |   |
| Allison McElveen | Mulberry Court | Publishes for Mulberry Court: pages, events, floor plans. | No |   |
| Heather Poston | Black Creek Village | Updates and publishes the Black Creek Village pages. | No |   |
| Ryan Cothran | Reedy Fork | Keeps up the Reedy Fork pages and events. Publishes. | No |   |
| Amber Weeks | Kalmia Ridge | Publishes for Kalmia Ridge: pages, events, floor plans. | Yes: Tour Request | Not on the CRM yet, so reads tour requests in the site. |
| Nathan Fripp | Tidal Point | Updates and publishes the Tidal Point pages. | Yes: Tour Request | Not on the CRM yet, so reads tour requests in the site. No longer covers Quaker Branch. |
| Paige Truesdale | Quaker Branch | Keeps up the Quaker Branch pages and events. Publishes. | Yes: Tour Request | Not on the CRM yet, so reads tour requests in the site. |
| Kyle Lancaster | Lawson's Fork | Publishes for Lawson's Fork: pages, events, floor plans. | No |   |
| Devin Rish | Ashby Landing | Drafts events and news for Ashby Landing. Lauren publishes. | No |   |
| Omar Sanchez | Twelvemile Creek | Drafts events and news for Twelvemile Creek. Kelsey publishes. | No |   |
| Marcus Sturgis | Catawba Terrace | Drafts events and news for Catawba Terrace. Renee publishes. | No |   |
| Trey Ardis | Mulberry Court | Drafts events and news for Mulberry Court. Allison publishes. | No |   |
| Jessica Tripp | Reedy Fork | Drafts events and news for Reedy Fork. Ryan publishes. | No |   |
| Hannah Lubkin | Tidal Point | Drafts events and news for Tidal Point. Nathan publishes. | No |   |
| Priscilla Bagwell |   | Not needed. Moved to HR in January. | No |   |
| Evan Sorrell | Corporate | Agency. Builds campaign landing pages as drafts, Renee publishes. | No |   |
| Priya Nair | Corporate | Agency. Drafts landing page layouts. | No |   |
| frontdesk\_ashby (shared) | Ashby Landing | Shared front desk login. Tasha Felder is the only one who still uses it. She drafts event listings, Lauren publishes. | No |   |
| Other comments: Rates pages: the community drafts them and Renee or I publish. |   |   |   |   |

**Sheet: CAREERS**

| Website access: who needs what |   |   |   |   |
|---|---|---|---|---|
| Site: careers.kinlochsenior.org |   |   |   |   |
| Site owner: Pedro Carr |   |   |   |   |
| Returned: 2/24/2026 |   |   |   |   |
| List everyone who still needs to work on your site and say in a few words what they do there. Anyone you leave off will lose access. Do not list Web Services or the built-in admin account. |   |   |   |   |
| Name | Section(s) | What this person does on the site | Reads form submissions? Which form? | Notes |
| Pedro Carr | n/a | Site owner. Runs the site: pages, menus, postings. | Yes: Quick Apply |   |
| Luis Ortega | n/a | Runs it day to day with me. Pages, menus, forms, postings. | Yes: Quick Apply |   |
| Judith Sprott | n/a | Reads only. Checks the job postings now and then. | No |   |
| Wade Shealy | n/a | Watches the ATS feed. Corrects and republishes a posting when the feed gets it wrong. | No |   |
| Kendra Fogle | n/a | Posts, edits and closes jobs. | Yes: Quick Apply |   |
| Priscilla Bagwell | n/a | Posts, edits and closes jobs. | Yes: Quick Apply |   |
| Abby Trotter | n/a | Writes career stories. Luis publishes them. | No |   |
| Patrice Amick | n/a | Reads applications for Ashby Landing. Does not post. | Yes: Quick Apply |   |
| Nina Scurry | n/a | Drafts postings for Rosewood Commons. Kendra checks and posts. | No |   |
| Gail Shull | n/a | Reads applications for Twelvemile Creek. Does not post. | Yes: Quick Apply |   |
| Angela Funchess | n/a | Reads applications for Edisto Pines. Does not post. | Yes: Quick Apply |   |
| Renata Kolb | n/a | Not needed, Kendra handles Sumter now. | No |   |
| Lorraine Matthews | n/a | Drafts postings for Black Creek Village. Kendra checks and posts. | No |   |
| Beth Hawkins | n/a | Reads applications for Reedy Fork. Does not post. | Yes: Quick Apply |   |
| Vera Heyward | n/a | Reads applications for Tidal Point. Does not post. | Yes: Quick Apply |   |
| Connie Mabry | n/a | Reads applications for Lawson's Fork. Does not post. | Yes: Quick Apply |   |
| hrtemp (shared) | n/a | Shared login for temps. Nobody is using it. | No |   |
| svc\_ats\_feed | n/a | Nightly feed from the applicant tracking system. Creates, updates, publishes and closes job postings, nothing else. | No | InfoSec service account register SA-031 |

**Sheet: HUB**

| Website access: who needs what |   |   |   |   |
|---|---|---|---|---|
| Site: hub.kinlochsenior.org |   |   |   |   |
| Site owner: Tammy Rios |   |   |   |   |
| Returned: 2/20/2026 |   |   |   |   |
| List everyone who still needs to work on your site and say in a few words what they do there. Anyone you leave off will lose access. Do not list Web Services or the built-in admin account. |   |   |   |   |
| Name | Section(s) | What this person does on the site | Reads form submissions? Which form? | Notes |
| Tammy Rios | All sections | Site owner. I run the Hub: home page, menus, all sections. | No |   |
| Felicia Dantzler | All sections | My backup. Runs the Hub when I am out and publishes for anyone who cannot. | No |   |
| Rosalind Peake | Human Resources | Publishes HR pages and HR policies. | No |   |
| Mitchell Crouch | Human Resources | Drafts HR pages. Rosalind publishes. | No |   |
| Yvette Samuel | Benefits | Publishes the Benefits section. | Yes: Leave Request |   |
| Dorian Pate | Benefits | Drafts Benefits pages for Yvette to publish. | Yes: Leave Request | Out until May, I think. |
| Kathleen Voss | Finance | Publishes Finance pages. | No |   |
| Ben Harmon | Finance | Posts the month-end calendar and expense forms himself. Today he has to ask us to press Publish and he should not have to. | No |   |
| Helen Abernathy | Clinical Services | Approves and publishes clinical procedures. | No |   |
| Tonya Wilkes | Clinical Services | Drafts clinical procedures and training pages for Dr. Abernathy. | No |   |
| Marcy Dunlap | Dining Services | Publishes Dining pages and diet manuals. | No |   |
| Reggie Blount | Dining Services | Just reads now. Marcy does the posting. | No |   |
| Doug Rentz | Facilities | Publishes Facilities pages and outage notices. | No |   |
| Julia Owens | Compliance | Publishes Compliance pages and policies. | Yes: Privacy Concern |   |
| Paul Gerrald | Compliance | Drafts Compliance pages. Julia publishes. | No |   |
| Natasha Wingard | Learning | Publishes the training calendar and course pages. | No |   |
| Cody Suggs | Learning | Drafts course pages for Natasha. | No |   |
| Sean Ruiz | IT | Publishes security notices in the IT section. | No |   |
| Ravi Menon | IT | Publishes Service Desk articles and outage notices. IT section only. | No |   |
| Linda Cauthen | Risk &amp; Safety | Publishes the safety pages. | Yes: Incident Follow-Up |   |
| Carmen Duffie | Purchasing | Posts vendor and ordering notices. | No |   |
| Anita Rawls | Executive Office | Drafts the CEO letter. Felicia publishes it. | No |   |
| svc\_search | All sections | Search crawler. Reads pages so search works. | No | InfoSec service account register SA-027 |
| Other comments: HR, clinical and compliance policies are always drafted by one person and published by another. The other sections look after themselves. |   |   |   |   |

**Sheet: FAMILY**

| Website access: who needs what |   |   |   |   |
|---|---|---|---|---|
| Site: family.kinlochsenior.org |   |   |   |   |
| Site owner: Mei Wagner |   |   |   |   |
| Returned: 2/26/2026 |   |   |   |   |
| List everyone who still needs to work on your site and say in a few words what they do there. Anyone you leave off will lose access. Do not list Web Services or the built-in admin account. |   |   |   |   |
| Name | Section(s) | What this person does on the site | Reads form submissions? Which form? | Notes |
| Mei Wagner | All sections | Site owner. Runs the site with Corinne. | Yes: Care Concern |   |
| Corinne Baxley | All sections | Runs the site with me. Menus, home page, forms, and she publishes for any community that needs it. | Yes: Care Concern |   |
| Dana Lybrand | Ashby Landing | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Brenda Mims | Rosewood Commons | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Tiffany Caughman | Twelvemile Creek | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Yolanda Crank | Catawba Terrace | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Latoya Glover | Edisto Pines | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Wanda Singletary | Mulberry Court | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Curtis Eaddy | Black Creek Village | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Carla Vaughn | Reedy Fork | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Sonya Toole | Kalmia Ridge | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Gloria Simmons | Tidal Point | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Martha Boykin | Quaker Branch | Drafts the calendar and newsletter. Corinne publishes. | No |   |
| Joyce Blackwell | Lawson's Fork | Posts the calendar, newsletter and photos. Publishes. | No |   |
| Keisha Toatley | Ashby Landing; Twelvemile Creek | Uploads photos and dining menus, drafts calendar items. Dana publishes. | No | Helps Twelvemile Creek as well since they have no assistant. Tiffany publishes there. |
| Alonzo Geiger | Rosewood Commons | Uploads photos and dining menus, drafts calendar items. Brenda publishes. | No | Transferred from Ashby Landing last fall. |
| Ellie Neely | Catawba Terrace | Uploads photos and dining menus, drafts calendar items. Yolanda publishes. | No |   |
| Caleb Rickenbaker | Edisto Pines | Uploads photos and dining menus, drafts calendar items. Latoya publishes. | No |   |
| Shanice Purvis | Black Creek Village | Uploads photos and dining menus, drafts calendar items. Curtis publishes. | No |   |
| Grant Widener | Kalmia Ridge | Uploads photos and dining menus, drafts calendar items. Philip or Sonya publishes. | No |   |
| Andre Chisolm | Tidal Point | Uploads photos and dining menus, drafts calendar items. Gloria publishes. | No |   |
| Tyler Emory | Lawson's Fork | Uploads photos and dining menus, drafts calendar items. Joyce publishes. | No |   |
| Marjorie Haigler | Ashby Landing | Approves and publishes photo albums. | No |   |
| Leon Massey | Catawba Terrace | Only reads. Yolanda does the work. | No |   |
| Philip Hydrick | Kalmia Ridge | Approves and publishes photo albums and the newsletter. | No |   |
| Carolyn Polite | Tidal Point | Approves and publishes photo albums. | No |   |
| Susan Cudd | Lawson's Fork | Approves and publishes photo albums and the newsletter. | No |   |
| Lena Ostrow | All sections | Contract photographer. Uploads event photos for all communities as drafts, never publishes. | No |   |
| activities\_reedyfork (shared) | Reedy Fork | Shared by the two assistants, Jordan Pruitt and Mia Gantt. They upload photos and dining menus, Carla publishes. | No |   |
| Other comments: Photos: where a community has only one person on the site, Corinne or I approve the photos. |   |   |   |   |
