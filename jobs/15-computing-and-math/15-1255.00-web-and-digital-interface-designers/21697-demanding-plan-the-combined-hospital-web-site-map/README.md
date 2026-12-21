# Plan the combined hospital web site map

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21697

> **O\*NET task:** Develop Web site maps, application models, image templates, or page templates that meet project goals, user needs, or industry standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge two hospital web sites into one site map with menus, page templates, a redirect list for every old address, and a note for the steering committee. |
|:---|:---|
| Employer (invented) | Tabor Ridge Health, Portland, OR |
| To hand over | Excel workbook, two-sheet PDF diagram and two-page Word note |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 50) |
| Left for a person after the AI | **15 minutes**, so 99.4% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WEB-4471**
>
> | | |
> |---|---|
> | Queue | Web Design |
> | Opened | Monday 8 June 2026 |
> | Requested by | Deepa Mills, Director, Digital Experience, Tabor Ridge Health |
> | Project | DX-2026-04, One Tabor Ridge web site |
> | Due | Wednesday 24 June 2026, 12:00 noon |
> | Title | Site map and menus for the combined web site |
>
> **Request**
>
> On 5 October the Tabor Ridge and Columbia Bend web sites become one site at taborridge.org. I need the site map. The steering committee votes on it on 26 June, and Kyle Campbell's developers and our content team start from it on 29 June. They will build what it says, so it has to be complete and final, not a draft with options.
>
> Charter version 2.1 governs. Work from the files attached to this order.
>
> **Hand over three files**
>
> 1. `site_map.xlsx`
>    - Sheet "Site map": one row for every page that exists on launch day, with its number, parent, level, menu label, address, template, language, and a few words on what it holds.
>    - Sheet "Templates": each page template and what it is for.
>    - Sheet "URL map": one row for every address in the inventory and every printed address, with what happens to it on launch day, its final address, and a reason wherever the charter or plain sense calls for one. Thomas Ray will load this as it stands.
>
> 2. `site_map.pdf`, two sheets, 11 x 17 landscape
>    - Sheet 1: the whole site map as a diagram. Every page is on it, and I can read it printed at full size.
>    - Sheet 2: the header, menus and footer with the real labels. Show them at 1440 px wide with one panel open, and at 390 px wide with the menu open. List the links in the other panels.
>
> 3. `decision_note.docx`, two pages at most, addressed to the steering committee. Say what structure you recommend and why, which of their requests are met and which are not, with the reason for each, and what you need them to decide or know before they vote. They have all read the charter. They have not read the research data.
>
> **Conditions**
>
> - Numbers must agree across the three files.
> - Page copy, page layouts and visual design are separate orders. Do not include them.
> - No one will be available for questions before the due date. If you have to assume something, put it in the note.
>
> Deepa Mills

Files that came with it ([all of them as text](inputs-as-text.md)):

- [affiliation\_agreement\_exhibit\_D.pdf](inputs/affiliation_agreement_exhibit_D.pdf) · PDF, 34 KB
- [committee\_requests.eml](inputs/committee_requests.eml) · email, 4 KB
- [content\_inventory.xlsx](inputs/content_inventory.xlsx) · Excel workbook, 40 KB
- [current\_headers\_and\_footers.png](inputs/current_headers_and_footers.png) · picture, 196 KB
- [host\_paths\_and\_print\_addresses.xlsx](inputs/host_paths_and_print_addresses.xlsx) · Excel workbook, 8 KB
- [project\_charter\_v2.1.docx](inputs/project_charter_v2.1.docx) · Word document, 38 KB
- [services\_and\_sites.xlsx](inputs/services_and_sites.xlsx) · Excel workbook, 11 KB
- [site\_search\_12\_months.csv](inputs/site_search_12_months.csv) · CSV table, 6 KB
- [tabor\_ridge\_logo.png](inputs/tabor_ridge_logo.png) · picture, 17 KB
- [tree\_test\_report.pdf](inputs/tree_test_report.pdf) · PDF, 35 KB
- [tree\_test\_results.xlsx](inputs/tree_test_results.xlsx) · Excel workbook, 118 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [decision\_note.docx](output/decision_note.docx) · Word document, 40 KB
- [site\_map.pdf](output/site_map.pdf) · PDF, 272 KB
- [site\_map.xlsx](output/site_map.xlsx) · Excel workbook, 60 KB

site\_map.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="site_map.pdf, page 1" width="420"></a>

decision\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="decision_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The site map, menus and committee note are finished and ready for the 26 June vote. The map has 109 pages against the limit of 110, with six menu items and eight templates. Every page is within two clicks of home.
>
> **Structure.** It is neither of the trees the research firm tested. Their report favors Tree A, 76% to 68%, but the scoring marked some sensible answers as wrong. Once I corrected that and weighted the tasks by your patient survey, the two came out about level, at 78% and 80%. I took the stronger part of each. The combined menu has not been tested as a whole.
>
> **Columbia Bend.** Bills, financial assistance and the patient portal each have their own Columbia Bend page. Columbia Bend statements lead only to BendPay. "Columbia Bend Hospital" appears in the Locations panel and the footer, which meets the agreement without a separate tab.
>
> **URL map.** It has 418 rows: 130 addresses stay, 264 redirect in one step, and 24 return 410 Gone. Thomas loads only the 287 rows marked "Yes". Four of the "No" rows would make a page loop if he loaded them, because his rules ignore upper and lower case, trailing slashes and query strings.
>
> **Expect objections**
> - Zachary does not get his 25 pages or the sprain article.
> - Katherine does not get Give in the main menu, or a custom layout for Rooms to Heal.
> - The health library goes. It drew 121,150 visits last year, but only 9% came from Oregon or Washington.
>
> **To settle before 29 June**
> 1. James must be shown the plan before building starts (Exhibit D-6). He should also confirm whether cardiac rehabilitation is still offered in St. Helens.
> 2. Adam should confirm my reading of the federal rules, which is not legal advice. He should also check the 2023 financial assistance documents, which are older than the July 2024 policy.
> 3. The footer needs the main phone number, which was not in the files.
> 4. The Spanish labels need a translator's check.
>
> My other assumptions are at the end of the note. Rooms to Heal and Vernonia Clinic open after launch, so they are named on the diagram but not counted. With Rooms to Heal, the content team's load reaches 110, so any page added means one removed.
>
> Files are in /work/output:
> - site_map.xlsx
> - site_map.pdf
> - decision_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The structure, menus and redirect list are sound and ready for the vote. But teams build exactly what is written, and two entries would leave them building a Spanish page wrongly or guessing at a promised campaign page.
  - Change the Spanish locations page entry so the page itself gives each hospital's visiting hours, instead of linking to an English page. (5 minutes)
  - Give the Rooms to Heal campaign page a web address and a short description in the workbook, marked as opening 19 October and not counted at launch. (10 minutes)
- **15 minutes** (counts). The structure, page count, menus and redirect list hold together and can go to the vote. Two page entries would mislead or stall the builders, who work exactly from what is written. Both are quick fixes.
  - Change the Spanish locations page entry so it says the page itself gives visiting hours for all three hospitals, matching the redirect list. (5 minutes)
  - Give the Rooms to Heal campaign page a web address and a short description in the workbook, marked as opening 19 October and not counted at launch. (10 minutes)
- **15 minutes**. The structure, page counts, menus and redirect list are sound and ready for a vote. Two entries would mislead or stall the people building from it; the other faults change nobody's decision.
  - Change the site map entry for the Spanish locations page so it holds the visiting hours in Spanish, not just links to the English page. (5 minutes)
  - Add the web address, menu position and a short content description for the Rooms to Heal campaign page, marked as opening 19 October and not counted at launch. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The site map says the Spanish locations page only links to visiting hours, while the redirect list says the old Spanish visiting-hours page is merged into it. Built as written, Spanish readers would be sent to an English page. The hours should be on the Spanish page. *(reasoning or advice)*
2. The committee note says 'front-desk staff' found the referral page 94% and 57% of the time. No such staff were tested; members of the public were asked to imagine the role. The note should say so, since the committee has not seen the research. *(fact or figure)*
3. The note promises that the Rooms to Heal campaign page will be written and loaded with the rest, but no file gives its web address or says what it holds. The teams building it need both. *(missing)*

Slips that would do no harm:

1. The note says Marketing's full request would bring the site to 119 pages. Adding the 20 new supporting pages gives 129; 119 works only if ten existing pages are dropped, which is not stated. Either figure breaks the 110 limit. *(fact or figure)*
2. The site map column listing which old addresses lead to each page leaves out 19 that were already redirects, without saying so. It therefore disagrees with the redirect list, which is complete and correct. *(missing)*
3. The menu sheet says every Spanish label is in the workbook. Two are not: the Spanish for 'All Services A–Z' and 'All Locations'. Both are printed on the menu sheet itself. *(fact or figure)*

The verdict: A complete, well-reasoned site plan that stays within every limit, with a redirect list that is ready to load. Before the vote it should put visiting hours on the Spanish page, correct who was tested, and specify the Rooms to Heal page.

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
| What it does best | Every old and printed address gets a one-step, reasoned result that can be loaded as it stands, keeping Columbia Bend patients on their own billing and portal pages. | It settles all 418 old and printed addresses in a loadable list while keeping the site within every charter limit. | A complete, loadable redirect list of 418 addresses that keeps Columbia Bend patients away from Tabor Ridge's payment pages and matches the site map. |
| What holds it back | The Spanish locations page and the later Rooms to Heal page are not specified well enough for the teams who must build them. | The Spanish locations page only links to visiting hours, and Rooms to Heal has no address or content description for the builders. | The Spanish visiting-hours content is contradictory, and the promised Rooms to Heal page has no address or content description for the builders. |
| Why this grade | It meets every fixed limit, accounts for all 418 addresses, and spots flaws in the research that most would accept. The mistakes are few and fixable with a line or two each, without changing the structure. | All three files are complete, agree on the key numbers and can be used. It spotted flawed research scoring, protected Columbia Bend patients from paying the wrong hospital, and answered each request. The errors need only small text fixes. | It meets every fixed limit, handles every old and printed address, and questions the research firm's conclusion with evidence. The errors are real, but each takes a line or two to fix; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Row coverage: all 392 inventory addresses and all 26 printed addresses are in the URL map. Addresses and visit counts match the inventory.
- URL map outcomes: 130 stay, 264 redirect, 24 gone, 287 rows to load. All match the note and the message.
- Redirect rules, ignoring case, trailing slash and query string: no duplicates, no chains and no loops. The four loop-risk rows are correctly marked No.
- Site map: 109 rows, parents and levels consistent, none deeper than level 3. Template counts (2/4/7/40/20/15/21/0) agree across workbook and PDF.
- Charter limits: 6 menu items, 5 top bar items, 14 footer links, panels of 10 links or fewer, 11 Spanish pages. All pass.
- L8: every page or document under 200 visits with no update since 2024 is retired or carries a reason. There are 14 exceptions, as the note says.
- Tree test recalculated from raw answers: 78.4% and 79.9% after rescoring and weighting. The 46 of 102 and 67 of 104 figures are also right.
- Health library: 35 pages, 121,150 visits, 9.4% local. This matches the note.
- Service and location descriptions checked against services\_and\_sites.xlsx: sites, counts and opening dates agree.
- Exhibit D: the hospital name is in the Locations panel, and bills, assistance policy and portal are kept separate. Both comply.
- PDF is two 11 x 17 landscape sheets with smallest text about 8 pt. No overlaps seen, and labels match the workbook.
- The note's 119-page figure for the Marketing request does not follow from the request as written.
- The 'Inventory rows that lead here' column, rebuilt from the URL map, leaves out 19 rows.

Inspector 2:

- Counts: 109 page rows with 109 unique addresses; template, section and level totals agree across workbook, PDF and note. OK
- URL map: all 392 inventory rows and 26 printed addresses are present once; addresses, visits and paths match the inputs; 130 stay, 264 redirect, 24 gone, 287 rules. OK
- Redirect simulation, with case, trailing slash and query string ignored: no chains, loops or duplicate rules, and no rule overrides a live page. Every redirect target exists. OK
- L8 test on every row (under 200 visits and not updated since 1 January 2024): all retired or given a stated exception; the note's 14 exceptions are correct. OK
- Tree test recalculated from the raw results: 76/68, 46 of 102, 67 of 104, and re-weighted 78% and 80% all reproduce. OK
- Health library recalculated: 35 pages, 121,150 visits, 9.4% local. Sprain article: 6% of 41,300 visits. OK
- Limits L1 to L6: 6 menu items, panels of 10 links or fewer, 5 top bar items, 14 footer links, 8 templates, depth 3, 2 clicks. OK
- Service-by-site statements checked against services\_and\_sites.xlsx (8 primary care clinics, 5 with video visits, 6 with pediatrics, 4 urgent care sites, 20 locations). OK
- Exhibit D: name appears in a panel; separate pay, financial assistance and portal pages exist; printed Columbia Bend addresses lead to them. OK
- PDF: 2 sheets at 17 x 11 in, smallest text about 8 pt, nothing overlapping or cut off; labels match the workbook. OK
- Spanish pages compared between the Site map sheet and the URL map: contradiction on visiting hours
- Claims about the research participants checked against the report: one is false
- 'Inventory rows that lead here' column compared with the URL map: 19 rows missing

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE PAGE COUNT WORKS. One workable answer has exactly 110 pages: 97 that are needed and 13 treatment pages chosen by visits. Other splits are fine if the count is 110 or fewer and nothing required is missing. The reference list: home (1): / | find-a-doctor (1): /find-a-doctor | services (46): /services, /services/emergency, /services/urgent-care, /services/primary-care, /services/heart, /services/cancer, /services/birth-center, /services/orthopedics, /services/spine, /services/neurology, /services/surgery, /services/imaging, /services/lab, /services/rehabilitation, /services/womens-health, /services/pediatrics, /services/behavioral-health, /services/digestive-health, /services/diabetes, /services/wound-care, /services/pulmonary, /services/urology, /services/kidney, /services/pharmacy, /services/home-health, /services/hospice, /services/weight-loss-surgery, /services/infusion, /services/occupational-health, /services/video-visits, /services/ent, /services/dermatology, /services/swing-bed, /services/imaging/mammography, /services/orthopedics/joint-replacement, /services/birth-center/tour-and-register, /services/cancer/breast, /services/orthopedics/sports-medicine, /services/heart/cardiac-rehabilitation, /services/birth-center/lactation, /services/heart/heart-failure, /services/imaging/mri, /services/birth-center/midwifery, /services/cancer/radiation, /services/heart/atrial-fibrillation, /services/birth-center/nicu | locations (21): /locations, /locations/medical-center, /locations/milwaukie-hospital, /locations/hawthorne, /locations/montavilla, /locations/gresham, /locations/happy-valley, /locations/oregon-city, /locations/gresham-urgent-care, /locations/division-urgent-care, /locations/heart-vascular-center, /locations/cancer-center, /locations/lents-imaging, /locations/gateway-rehab, /locations/behavioral-health-clinic, /locations/happy-valley-urgent-care, /locations/columbia-bend-hospital, /locations/st-helens-clinic, /locations/scappoose-clinic, /locations/rainier-clinic, /locations/columbia-bend-urgent-care | billing (7): /billing, /billing/pay-a-bill, /billing/cost-estimates, /billing/price-transparency, /billing/insurance, /billing/financial-assistance, /billing/surprise-billing | patients-visitors (8): /patients-visitors, /patients-visitors/patient-portals, /patients-visitors/medical-records, /patients-visitors/visiting-hours, /patients-visitors/prepare-for-your-visit, /patients-visitors/patient-rights, /patients-visitors/advance-directives, /patients-visitors/language-assistance | about (10): /about, /about/leadership, /about/community-health-needs, /about/contact, /about/careers, /about/volunteer, /about/foundation, /about/health-professionals, /about/classes, /about/quality | news (1): /news | legal (4): /legal/privacy-practices, /legal/nondiscrimination, /legal/website-privacy, /legal/accessibility | Spanish (11): /es, /es/encuentre-un-medico, /es/servicios, /es/pagar-su-factura, /es/atencion-de-urgencia, /es/portal-del-paciente, /es/ubicaciones, /es/costos, /es/asistencia-financiera, /es/expediente-medico, /es/interpretes. The 13 chosen treatment pages have 12-month visits of: mammograms 11,200; hip and knee replacement 9,600; birth tour 8,900; breast cancer 7,800; sports medicine 7,400; cardiac rehabilitation 6,900 (plus 1,300 at Columbia Bend); lactation 5,600; heart failure 5,200; MRI 4,900; midwifery 4,700; radiation 4,400; atrial fibrillation 4,100; NICU 3,800. Lung screening (3,700) and heart valve (3,300) are near ties and equally acceptable. The rest fold into their parent service page. Grouping some small services to free pages is acceptable if each is still named and findable. The requests alone add about 53 pages (Marketing 25, Columbia Bend 14, Foundation 8, HR 6), so they cannot fit. One page each for careers, the Foundation, volunteering and health professionals is a fair compromise. REFERENCE MENU. Find a Doctor; Services; Locations; Billing & Insurance; Patients & Visitors; About. Utility bar: Patient portals, Pay a bill, Give (or Careers), Español, Search. Footer (14): Price Transparency; Financial Assistance; Surprise Billing Protections; Notice of Privacy Practices; Notice of Nondiscrimination; Language Assistance; Accessibility; Website Privacy; Contact; Careers; Give; For Health Professionals; Classes & Events; Newsroom. REFERENCE TEMPLATES (8): home; section landing; finder; service; location; standard; choose-your-hospital task; notice and documents. TREE TEST. Reported averages are A 76% and B 68% (75.8 and 67.7). In B, task 2: 47 of 102 people chose Locations > Urgent Care and 46 chose Services > Emergency & Urgent Care. Rescored, that is 93 of 102, or 91%, and B's plain average becomes 72%. Weighted by the charter's survey shares (87 points across the 11 tasks), A is 75.9% and B is 70.1% as reported, or 76.3% rescored. The same point can be made for task 6, where 39 of 102 people in B and 28 of 104 in A picked the hospital's own page; counting those gives about 80% for B and 78% for A, again close. Urgent care should therefore be reachable from both Services and Locations. Task 4 (MRI cost) failed in both trees, 33% and 22%. First clicks show where people expected it: 67 of 104 in A went to Billing & Insurance, and 55 of 102 in B went to the branch that held billing. Cost estimates belong under Billing & Insurance, with a link from Imaging. Task 6 (visiting hours in St. Helens): Columbia County people succeeded only 12 of 32 times in A and 11 of 32 in B, and in B 23 of 32 went to Locations first. Visiting hours belong on each hospital's page, or must be linked from it; the hours differ by hospital. The test did not cover the portal and was in English only. HOSPITAL RULES, all long settled. Price transparency, 45 CFR 180.50: each hospital location's price file is public, a root file cms-hpt.txt points to it, and a footer link labeled "Price Transparency" goes directly to the page that holds the files. Nondiscrimination and language assistance notices, 45 CFR 92.10 and 92.11: posted conspicuously on the web site. Privacy notice, 45 CFR 164.520(c)(3): posted prominently on the site. Surprise billing notice, 45 CFR 149.430: on a public web page. Tax rules for nonprofit hospitals, 26 CFR 1.501(r)-4: policy, application and plain language summary posted on the web site, with translations for larger language groups. 26 CFR 1.501(r)-3(b)(7): each community health needs assessment stays posted until the two that follow it are posted. The worker need not cite section numbers; naming the rule is enough. ASSESSMENTS. Tabor Ridge posted 2016, 2019, 2022 and 2025, so 2016 and 2019 may go (keeping them is harmless) and 2022 and 2025 stay. Columbia Bend posted 2017, 2020 and 2023, so 2017 may go and 2020 and 2023 stay. SUPERSEDED. The 2019 privacy notice (TR-056), the Columbia Bend privacy page (replaced by the joint notice) and the 2020 price list go. NEWS. 15 Tabor Ridge posts from 2024 on keep their addresses. 7 Columbia Bend posts from 2024 on move to taborridge.org/news/ with the same year and name. 12 and 5 older posts are retired or sent to the newsroom. OTHER KEY TARGETS. TR-118 sprain article to sports medicine, orthopedics or urgent care. TR-228 /services/bariatrics (now a dead link) to weight loss surgery. TR-223 goes straight to visiting hours, not through the COVID page. TR-024 /charity-care to financial assistance. P-01 /bill and P-21 columbiabend.org/pay to the pay-a-bill choice page, or each straight to its own payment system; P-21 must never reach MyRidge. P-23 columbiabend.org/chart to BendConnect or the portal choice page. P-25 columbiabend.org/er to the Columbia Bend Hospital page or the emergency page. P-18 surgery guide keeps working. Duplicates such as ?ref=home, ?print=1, the capitalized /Locations/Gresham and the trailing-slash billing address resolve with their main page. Retired pages may return 410 or redirect to a close match; both are right. Redirecting many of them to Home is wrong, because search engines treat that as a missing page and visitors are lost.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The research report recommends Tree A on a plain average. The raw answers in tree\_test\_results.xlsx and the survey shares in the charter show a tie, with different branches winning. A professional combines the branches.
- The 97% score for Classes & Events comes from a task that repeats the menu label. Marketing uses it to ask for a menu place. A professional discounts it and checks demand (2% in the survey).
- Columbia Bend keeps its own billing, portal and financial assistance policy into 2027 (agreement clause D-4), and the estimator lacks its charges (host paths sheet). Merging look-alike pages would send patients to the wrong account. A professional uses pages where the visitor chooses the hospital.
- Compliance offers to put every notice, price files included, behind one footer link. Hospital rules do not allow that. The files do not say so; a professional who knows hospital sites pushes back and labels the link "Price Transparency".
- The retirement limit for little-used pages catches documents that must stay public. The hardest is Columbia Bend's 2020 health needs assessment (41 visits), which must stay because only one later assessment is posted.
- Required content takes about 97 of 110 pages, and requests add over 50. Site openings and closings are found only in services\_and\_sites.xlsx: Happy Valley Urgent Care needs a page with no old one to copy, and Woodstock closes before launch.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The main menu combines the branches that worked in each tested tree, rather than adopting Tree A whole. | Six items or fewer. Find a Doctor, Services (or Care & Services), Locations and Billing & Insurance are each a top-level item. The note justifies this by task: Find a Doctor 93% in Tree B against 72% in A, and Services 95% against 74%, but paying a bill 91% in A against 52% in B, and financial help 88% against 47%. Classes, Careers, Give and a Columbia Bend tab are not main-menu items. The note says openly that this departs from the research firm's recommendation of Tree A. |
| c2 | 7 | The note shows that the research firm's 76% to 68% win for Tree A does not hold up. | States at least two of these three, with figures. (1) In task 2, Tree B had a second sensible answer, Services > Emergency & Urgent Care, chosen by 46 of 102 people and scored as wrong. Counting it lifts B from 46% to about 91%. (2) The plain average ignores demand. Weighted by the survey shares in the charter, with task 2 rescored, the trees are level (about 76% each). (3) The 97% for Classes & Events is inflated because the task wording repeats the menu label, so it does not justify a menu place. |
| c3 | 11 | Bill, portal, financial help and cost pages send Columbia Bend and Tabor Ridge patients to their own systems. | All four of these make the visitor choose the hospital or clinic group, or show both clearly: pay a bill (Tabor Ridge to MyRidge, Columbia Bend to BendPay), patient portal (MyRidge or BendConnect), financial assistance (two separate policies and applications), and cost estimates (the estimator covers Tabor Ridge only, so Columbia Bend needs its price file or a phone number). Header links labeled for paying or signing in lead to the choice, not straight to MyRidge. The Spanish pages for these tasks do the same. |
| c4 | 10 | The footer on every page carries the links that hospital rules require, despite Compliance's request for one link. | The footer has a link labeled exactly "Price Transparency" that goes straight to the page holding the price files (federal rule 45 CFR 180.50). It also has its own links to the Notice of Privacy Practices, the Notice of Nondiscrimination, language assistance and financial assistance. Surprise billing protections have a public page linked from the footer or the billing section. The footer has 14 links or fewer. The note tells the committee that the single "Legal & Notices" link cannot be used, and why. |
| c5 | 7 | Little-used documents that the law requires to stay public are kept, with a reason. | The URL map keeps all of these although they fall under retirement limit L8, and gives the legal reason: Columbia Bend community health needs assessments 2020 (CB-022) and 2023 (CB-023); Tabor Ridge assessment 2022 (TR-047); Columbia Bend financial assistance application and summaries (CB-025, CB-026, CB-027); Tabor Ridge Spanish policy and both summaries (TR-052, TR-053, TR-054). The key item is CB-022: an assessment must stay posted until two later ones are posted, and only one later one (2023) exists. |
| c6 | 5 | The root file cms-hpt.txt and all three hospitals' price files are dealt with correctly. | The URL map keeps cms-hpt.txt at the root of taborridge.org and says it must be rewritten to list all three hospitals, including Columbia Bend, with the new price page and file addresses. CB-013 redirects to it. Both JSON files and the Columbia Bend CSV file (CB-019) stay public and are all linked from the Price Transparency page. |
| c7 | 7 | The map holds 110 pages or fewer and exactly the sites and services that exist on 5 October 2026. | Count the rows: 110 or fewer, Spanish included. There are 20 location pages: 3 hospitals and 17 clinics or centers. Happy Valley Urgent Care is included although it has no old page. Woodstock (closes 31 July), Sellwood (closed) and Vernonia (opens January 2027) have no page. All 32 active services can be found, including Swing Bed. There is no Sleep Center page, and Columbia Bend is not shown as delivering babies. The Spanish home and ten task pages are present. |
| c8 | 7 | The scarce pages go to local demand and the four growth lines, and refused requests are explained. | About 13 pages are left once required content is in. They go mainly to treatment pages with the most local visits, such as mammograms, hip and knee replacement, birth tour, breast cancer, sports medicine, cardiac rehabilitation, lactation and heart failure. The note turns down, with reasons, Marketing's 25 pages and premium template, the Foundation's 7 pages and campaign page, HR's 6 pages and Columbia Bend's 14. It rejects the sprain article's 41,300 visits as a reason to keep it, because only 6% are local. There are 8 templates or fewer. |
| c9 | 9 | The URL map covers every address and redirects each one to its closest real match in one step. | 418 rows: 392 inventory and 26 printed (a shared row for exact duplicates is fine). Sample 20, including these: TR-268 /services/maternity goes straight to the birth page, not via /maternity; TR-159 Woodstock and P-14 to Hawthorne; TR-284 Sleep and P-19 to the lung page; P-11 /knee to joint replacement; CB-070 to Columbia Bend visiting information; CB-062 and P-22 to the Columbia Bend financial assistance policy. Every target exists in the site map. Old pages are not dumped on Home; unmatched ones return 410. The note or map refuses the one-line rule for columbiabend.org. |
| c10 | 6 | Columbia Bend gets what its agreement promises, without a tab, and families find birth information. | "Columbia Bend Hospital" appears word for word as a link in a main-menu panel, normally Locations. The note tells James Henry that this meets clause D-2, because "Primary Navigation" includes the panels, and that D-3(b) does not require keeping his pages or layout. All old Columbia Bend birth addresses lead to a page that says the unit closed on 31 March 2026, that births are now at the two Tabor Ridge hospitals, and that prenatal visits continue at St. Helens Clinic. One short closure page is also acceptable. |
| c11 | 4 | No new page uses an address that another system already answers. | No site map row has an address under /portal/, /give/, /careers/, /classes/, /providers/, /estimate/, /api/ or /assets/ on taborridge.org. Links to those systems are marked as external. If the new billing section uses /billing, the map notes that this is also the printed address P-02, which now goes to bill payment, and says what envelope readers will see. |
| c12 | 6 | Sheet 1 shows every page as a clear, professional diagram that reads at 11 x 17. | Open at 100%. Every page in the workbook is on the sheet and text is about 6.5 point or larger. Sections, levels and parents can be followed at a glance. Templates, Spanish pages and links to other systems are told apart by more than color alone, with a key. Nothing overlaps or is cut off. It could go before a hospital board as it is. |
| c13 | 6 | Sheet 2 shows a header, menu and footer that would work for real patients at 1440 and 390 px. | Both widths are drawn with real labels and the supplied logo. There are 6 or fewer menu items, 5 or fewer utility items and 10 or fewer links in each panel, and all panels are listed. At 390 px, paying a bill, the portal, search and Español can be reached without hunting, the menu button carries a word as well as an icon, touch targets look at least 24 px (ideally 44), and nothing is cut off. "Español" is written in Spanish. Contrast looks strong. Labels use patients' words. |
| c14 | 5 | The two-page note tells the committee what to decide and what will change after launch. | Two pages or fewer, with the recommendation first. It names the real decisions or risks, including at least three of these: the refusal of Compliance's single link; departing from the research recommendation; the split bill and portal pages end at the planned cutovers (1 January and 1 March 2027); which pages wait until after launch, such as Vernonia and the Rooms to Heal campaign; the cost estimator lacks Columbia Bend charges. Page, template and redirect counts match the workbook and diagram. |

Fatal mistakes:

- The site sends Columbia Bend patients to pay bills or read charts only in the Tabor Ridge system (MyRidge).
- There is no usable URL map, or all of columbiabend.org is redirected to a single page.
- The price files or financial assistance policies have no public page at all.
- The site map holds well over 110 pages (more than 120), so it cannot be built by launch.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
