# Update a senior living chain's customer accounts

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › everyday assignment for O\*NET task 15711

> **O\*NET task:** Create or maintain database of customer accounts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The people and their mail addresses are invented, although the addresses use the names of real mail services.

| What was asked | Update an online activity-supply store's customer database to match a senior living client's new list of communities and staff, then prepare the client's account list. |
|:---|:---|
| Employer (invented) | Nokomis Activity Supply, Minneapolis, MN |
| To hand over | Two Excel workbooks: account load file and client's account list |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Layla Friedman <layla@nokomisactivitysupply.com>  
> **To:** Business Accounts  
> **Date:** Wednesday, June 10, 2026, 8:31 AM  
> **Subject:** Fwd: our new list, finally!
>
> Can you take this one? This morning's export and our account standards are in the folder with Anna's attachments. I need two Excel files: the load workbook for Friday's load (June 12), and the list Anna asks for, which I'll send her the same day.
>
> Layla
>
> ---------- Forwarded message ----------  
> **From:** Anna Matthews <anna.matthews@prairieharborliving.org>  
> **Date:** Tuesday, June 9, 2026, 4:52 PM  
> **Subject:** our new list, finally!
>
> Hi Layla,
>
> Happy June! Our new year starts July 1 and I finally have everybody in one spreadsheet. Could you get our accounts to match it? There's a tab for the communities and one for the people.
>
> It's been a spring. On June 1 we bought five communities from Cedar Bend (they kept the other two), and the same day we sold Fairmont and Albert Lea, so those two are done with us. Plus two brand new buildings this summer. That makes 32!
>
> Anybody you have for us who isn't on the People tab has left or doesn't need a login, so please shut those off.
>
> I'm pretty sure a few of our directors signed up on their own with a credit card at some point. If you find any, please fold them in with the rest of us.
>
> Oh, and Floyd Knight has taken over payables from Marcy. All invoices should go to ap@prairieharborliving.org from now on, and he'd love to see the cost center on every one. He also signed the new tax certificates you asked for, Minnesota and Wisconsin, both attached. Iowa still pays tax like always.
>
> What I'd love back is an Excel list of the 32 communities, in the same order as mine, with the account number, the ship-to address and phone, and who can order for each one with their email. I'm going to send it around to all the directors, so they can check their own line.
>
> Thank you!! Hope you're getting out to the lake.
>
> Anna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Business account standards.docx](inputs/Business%20account%20standards.docx) · Word document, 39 KB
- [PHSL exemption certificates 2026.pdf](inputs/PHSL%20exemption%20certificates%202026.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [Prairie Harbor communities FY27.xlsx](inputs/Prairie%20Harbor%20communities%20FY27.xlsx) · Excel workbook, 13 KB
- [business\_accounts\_export\_2026-06-10.xlsx](inputs/business_accounts_export_2026-06-10.xlsx) · Excel workbook, 72 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Load workbook 2026-06-12.xlsx](output/Load%20workbook%202026-06-12.xlsx) · Excel workbook, 20 KB
- [Prairie Harbor account list 2026-06-12.xlsx](output/Prairie%20Harbor%20account%20list%202026-06-12.xlsx) · Excel workbook, 9 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Layla,
>
> The load workbook for Friday and Anna's list are ready. After the load, Prairie Harbor has 32 active ship-tos and 45 active logins, the same as Anna's two tabs.
>
> **Load workbook:** 43 account rows (7 new, 36 updated) and 41 contact rows (10 new, 31 updated). The notes column says what changed on each row.
>
> **Anna's list:** the 32 communities in her order. The people who can order are the community's own staff, then the regional director, then Anna. Send it after the load, because the new account numbers don't exist until then.
>
> **Director sign-ups:** I found four accounts opened with a credit card.
> - **Merged:** Maple Commons, Duluth and St. Croix Overlook go into their existing ship-tos.
> - **Attached:** Harbor Day Center had no ship-to, so it keeps its number (B-1172). It moves from card to Prairie Harbor's pricing and NET30 terms.
>
> **Sold or bought June 1:** the old accounts end May 31, and what is owed stays with the old owner.
>
> | Old account | Status | Still open |
> |---|---|---|
> | Fairmont (B-1038) | Closing | \$286.40, owed by Prairie Harbor |
> | Austin (B-1099) | Closing | \$158.20, owed by Cedar Bend |
> | Owatonna (B-1103) | Closing | \$412.75, owed by Cedar Bend |
> | Onalaska (B-1078) | Closing | 1 open order |
> | Albert Lea, Mason City, Northfield | Inactive | Nothing |
>
> These statuses come from this morning's export. If anything posts to these accounts before Friday, check them again.
>
> **Please check before Friday:**
> 1. **Who pays for the open Onalaska order?** It is on Cedar Bend's account, but the building is now Prairie Harbor's Coulee View. I left it with Cedar Bend, as the standards say.
> 2. **Is \$25,000 still enough credit for Prairie Harbor?** Eight more locations will now bill to it. I left the limit alone because changes go through Finance.
> 3. **Should Floyd and Noor see all 32 communities?** I set them up as view-only on every one so they can see the invoices. Marcy's login covered only the corporate account.
> 4. **Which initials do you want on the notes?** I used "BA" for Business Accounts. Find and replace " BA:" if you want someone's own.
>
> Maureen Tighe at Cedar Bend loses ordering for the five sold communities on Friday, so you may want to tell her first.
>
> Files are in output/:
> - Load workbook 2026-06-12.xlsx
> - Prairie Harbor account list 2026-06-12.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Checked against the customer's list, the current export and the company's rules, every account, contact, tax and ownership change is correct. The load file has the required layout, and the customer's list is ready to send.
- **Nothing** (counts). Every community, person, sale, merger and tax certificate in the request is handled as the company's rules require. The load file matches the required layout, and the customer's list is complete, in order and ready to send.
- **Nothing**. Both files are complete and follow the company's rules. Accounts, people, tax certificates, sold and bought sites, and self-opened accounts all match the customer's list. The directors' list can go out as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both files can be used as they are. The load workbook handles the purchases, sales, merged accounts, tax certificates and logins as the company's standards require, and Anna's list shows all 32 communities in her order with correct details. No mistakes were found.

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
| What it does best | Every account and login change follows the company's rules, including ownership changes, merged duplicates, tax certificates, marketing opt-outs and regional ordering rights. | It turns a messy customer email into a load file that follows every house rule, including the hidden card accounts, ownership changes and marketing opt-outs. | Every account and login change follows the house rules, including hidden duplicates, carried-over marketing opt-outs, sold sites and new tax certificates. |
| What holds it back | It gives Layla no short summary of the judgment calls, such as sold accounts that still carry balances or an open order. | No short summary tells Layla about the open balances, the open order, or the sign-up accounts that were folded in. | Nothing points Layla to items worth a look, such as the open Onalaska order or balances left on sold sites, except row notes. |
| Why this grade | I compared the load file with the export, the customer's list and the standards and found no errors. Most professionals would miss at least one of the many small rules. The customer's list is clean and ready to send. | I compared the changes with the export, the customer's list and the standards and found no errors. Most professionals would miss at least one trap here. Both files can be used as they are. | I compared every changed row with the export, the customer's list and the rulebook and found no errors. Most experienced people would miss at least one trap here. Both files can be used as they are. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files match the customer's spreadsheet, that morning's export and the company's written rules on every row checked. The customer list is ready to send, and the questions raised are decisions, not repairs.
- **Nothing** (counts). I compared every changed row with the export, the customer's lists, the tax certificates and the house rules, and they agree. The customer's list is complete and in her order. The open questions are optional confirmations with sensible defaults.
- **Nothing**. I compared both files with the customer's list, the export, the tax certificates and the house rules. Accounts, logins, mergers, sold sites and tax details all match, and the open questions are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load workbook and the customer's list match her spreadsheet and the company's standards on every account, login, address and tax entry checked. The message raises the right questions before Friday, and nothing was found wrong.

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
| What it does best | It applies every account rule correctly across 84 rows, including hidden duplicates, sold buildings, tax certificates and one carried-over marketing opt-out. | Every account and login change follows the house rules, including merges, sold buildings, name changes and marketing opt-outs, with a clear note on each row. | Every changed account and contact row matches the customer's list and the house rules, including merges, ownership changes, tax certificates and marketing opt-outs. |
| What holds it back | Layla still has to settle a few open points, such as the initials on the notes and how much the payables staff can see. | The load workbook is wide and dense with long notes, so checking it by eye before Friday takes some effort. | The message leaves Layla several points to settle before Friday, including a trivial one about which initials to use in the notes. |
| Why this grade | I compared every changed row with the export, the customer's list and the house rules, and found no errors. Most professionals would miss at least one trap. Both files are ready to use, and the message raises the right questions. | Both files are ready to use. I compared the load with the original export and found no wrong changes, though the job had many traps. The message also raises the few decisions Layla must make. | Both files can be used as they are. I compared every changed row with the export and found no errors in a job full of traps, and the message raises the right money and access questions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every field of all 36 updated account rows with the export: only fields that should change did, and full rows were sent
- Checked all 7 new accounts: numbers B-1226 to B-1232 carry on from B-1225 in Anna's order; former\_no, cost centers, addresses, phones and opening-date delivery notes are right
- Checked all 32 communities against Anna's Communities tab for name, address, city, state, ZIP, phone and cost center: all match
- Searched the whole export for card sign-ups by address, ZIP, phone and name: B-1104, B-1111, B-1172 and B-1206 are the only four; the three merges and one attach follow the standards
- Checked sold and bought accounts: Closing or Inactive status, the 2026-05-31 end date, open balances and the open Onalaska order all match the export and the rules
- Checked tax: MN and WI references and 2029-06-04 review dates match the signed certificates; Iowa is TAXABLE with the next two fields blank; the parent is updated
- Checked all 45 people on the People tab: each has exactly one active login with the right name, title, email, phone, role and home account
- Checked logins to shut off: no Prairie Harbor login is left on for anyone not on the list, no login sits on an ended account, and no ended account number remains in also\_orders\_for
- Checked marketing choices: opt-outs were kept, Renata Voss's opt-out carried over to the kept row, and new contacts are Not subscribed
- Checked load format: two sheets, the export's columns in order plus action, real dates shown as yyyy-mm-dd, ZIPs as text, names within 40 characters and delivery notes within 60
- Rebuilt who can order for each community from the loaded contacts: it matches Anna's list on all 32 lines, in her order
- Checked the counts and figures in the message (43 and 41 rows, 32 ship-tos, 45 logins, \$286.40, \$158.20, \$412.75): all correct
- Viewed the account list's page images: all text is readable, with nothing cut off or overlapping

Inspector 2:

- Load workbook structure: two sheets, export columns in the same order with action in front, ZIPs as text, dates shown as yyyy-mm-dd. Passed.
- Counts: 43 account rows (7 new, 36 updated) and 41 contact rows (10 new, 31 updated), as the message says. Passed.
- Field-by-field comparison of every UPDATE row with the export: only intended fields changed, system fields untouched, old notes kept under the new line. Passed.
- State after the load: 32 active Prairie Harbor ship-tos and 45 active logins, matching Anna's two tabs on name, title, email, phone, role and home account. Passed.
- New numbers run from B-1226 and C-2325 in the order of Anna's list; former\_no is correct on the five bought communities. Passed.
- Card sign-ups: searched the export by address, phone, name and email and found the same four accounts; three merged and one attached under the rules. Passed.
- Sold and bought sites: Closing or Inactive status, 2026-05-31 end date, balances and the one open order agree with the export. Passed.
- Ended accounts are gone from every also\_orders\_for list, and no active login sits on an ended or merged account. Passed.
- Tax: MN and WI certificates dated 2026-06-04 with review date 2029-06-04 on every open account they cover; Iowa left TAXABLE. Passed.
- Marketing choices: Renata Voss's opt-out carried over, leavers moved from Subscribed to Not subscribed, existing Unsubscribed kept. Passed.
- Regional directors' account lists match the Metro, North, South and Wisconsin communities. Passed.
- Account names are within 40 characters and delivery notes within 60. Passed.
- Anna's list: 32 rows in her order; account numbers, addresses, phones, people who can order and emails all agree with the load and her tabs. Passed.
- Page images of Anna's list: readable, with no cut-off or overlapping text. Passed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Accounts sheet of the load has 43 rows: 7 NEW and 36 UPDATE. Updates are the parent B-1034, 24 existing ship-tos, 1 attached account, 5 old Cedar Bend accounts, 2 sold communities and 3 merged accounts. Every Prairie Harbor ship-to changes because the cost center goes in customer\_ref.
   - The work **agrees**
2. New ship-tos, numbered on from B-1225 in the order of Anna's list: B-1226 Vermillion Place, B-1227 Straight River (former B-1103), B-1228 Cannon Valley (former B-1116), B-1229 Red Cedar Court (former B-1099), B-1230 North Iowa Commons (former B-1084), B-1231 Coulee View (former B-1078), B-1232 Willow River.
   - The work **agrees**
3. Old accounts ending 2026-05-31: Closing for B-1103 (412.75 owed), B-1099 (158.20 owed), B-1078 (one open order) and B-1038 Fairmont (286.40 owed). Inactive for B-1116, B-1084 and B-1079 Albert Lea. Cedar Bend's B-1069, B-1070 and B-1071 are not touched.
   - The work **agrees**
4. Self-opened card accounts: merge B-1104 into B-1127 (Maple Commons), B-1206 into B-1063 (St. Croix Overlook) and B-1111 into B-1041 (Lake Superior House), end\_date 2026-06-12. Harbor Day Center B-1172 has no ship-to yet, so it is attached under B-1034, keeps its number and has its five billing fields cleared.
   - The work **agrees**
5. Tax: the parent, 24 Minnesota ship-tos and 5 Wisconsin ship-tos are EXEMPT with MN-ST3-20260604 or WI-S211-20260604 and review date 2029-06-04. The 3 Iowa ship-tos (B-1056, B-1230, B-1053) are TAXABLE with blank certificate fields.
   - The work **agrees**
6. Contacts sheet of the load has 41 rows: 10 NEW (C-2325 Floyd Knight to C-2334 Corinne Yang, all Invited and Not subscribed) and 31 UPDATE (15 people who stay with changes, 15 turned off, and Maureen Tighe of Cedar Bend, whose also\_orders\_for drops to B-1070; B-1071). 20 people on the People tab match already and are left out, as is Linda Cho, already off.
   - The work **agrees**
7. Regional directors are homed at B-1034 with every community in their region in also\_orders\_for: Omar Herrera 9 Metro, Linh Cunningham 7 North (no change), Gregory Cruz 11 South including Iowa and without B-1038 and B-1079, Liam Collins 5 Wisconsin. Jesse Burke is homed at B-1090 and also orders for B-1125.
   - The work **agrees**
8. Renata Voss keeps C-2099 (work email), set to Unsubscribed because her Gmail row C-2074 had opted out, and C-2074 is Disabled. Contacts whose email changes (Liam Collins, Thuy Hussain, Heidi Zimmer, Joel Amundson, Gwen Halvorsen, Maribel Santos) and Ruth Anne Beaulieu, back from leave, become Invited and keep their contact numbers.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
