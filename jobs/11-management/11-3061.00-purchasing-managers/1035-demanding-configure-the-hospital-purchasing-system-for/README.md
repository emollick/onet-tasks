# Configure the hospital purchasing system for go-live

[All jobs](../../../README.md) › [Management](../../README.md) › [Purchasing Managers](../README.md) › demanding assignment for O\*NET task 1035

> **O\*NET task:** Administer online purchasing systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set up users, approval rules, suppliers and catalogue for an animal hospital's new online purchasing system, and write a memo asking its leaders to approve it. |
|:---|:---|
| Employer (invented) | Ogden Slip Veterinary Emergency & Specialty Center, Chicago, IL |
| To hand over | Completed Excel load template and a Word memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 42) |
| Left for a person after the AI | **60 minutes**, so 97.6% of a person's time is saved (three judges: 57 minutes, 60 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Haddad, Hospital Administrator <ghaddad@ogdenslipvet.com>  
> **To:** Charles Oliver, Purchasing Manager <coliver@ogdenslipvet.com>  
> **Cc:** Julia Marquez, DVM, Medical Director  
> **Date:** Monday, April 13, 2026, 8:20 AM  
> **Subject:** Requora configuration for May 4
>
> Dear Charles,
>
> As you know, the hospital moves its purchasing from VSD to Requora on Monday, May 4. You will be the system administrator. Please prepare the full configuration so that Dr. Marquez and I can approve it before it is sent to Requora.
>
> I should be grateful for two documents by Friday, April 24.
>
> 1. **The completed Requora load template (.xlsx).** Every tab should be filled in and ready to load: users, approval rules, settings, suppliers, items, offers, replenishment, old codes, the test script and the routing summary. For the routing summary, please run last year's requisitions through your rules. Show how many each rule would have caught and how many decisions would have fallen to each of us.
>
> 2. **A memorandum to Dr. Marquez and me (.docx), no longer than three pages.** Please tell us what we are being asked to approve, what will change for the staff, and anything that one of us must decide or do, with a date. Where you have not been able to give a colleague what he or she asked for, please say so and give the reason. I shall share those parts with them.
>
> The configuration must follow the purchasing policy that Dr. Marquez and I signed in March. The subscription is fixed for the year, and I do not intend to ask for additional licences or a higher plan.
>
> I would like ordering for the whole hospital, controlled drugs included, to be recorded in Requora from the first day.
>
> The files are attached: the policy, the Requora guide and template, the exports from VSD, the suppliers' April prices, the supplier list, the May roster, the controlled drug authority file, and the messages you have received from colleagues.
>
> Dr. Marquez will be away from May 4 to May 15, so whatever requires her signature must reach her before then.
>
> Yours sincerely,
>
> Gloria Haddad  
> Hospital Administrator  
> Ogden Slip Veterinary Emergency & Specialty Center

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DEA\_registration\_and\_POA\_file.pdf](inputs/DEA_registration_and_POA_file.pdf) · PDF, 10 KB
- [PUR-01\_Purchasing\_Policy\_rev4.docx](inputs/PUR-01_Purchasing_Policy_rev4.docx) · Word document, 38 KB
- [Requora\_Configuration\_Guide\_26.1.pdf](inputs/Requora_Configuration_Guide_26.1.pdf) · PDF, 9 KB
- [Requora\_load\_template.xlsx](inputs/Requora_load_template.xlsx) · Excel workbook, 14 KB
- [Requora\_requests\_email\_export.txt](inputs/Requora_requests_email_export.txt) · text, 3 KB
- [VSD\_catalogue\_export\_2026-04-10.csv](inputs/VSD_catalogue_export_2026-04-10.csv) · CSV table, 15 KB
- [VSD\_requisition\_history\_2025-04\_to\_2026-03.csv](inputs/VSD_requisition_history_2025-04_to_2026-03.csv) · CSV table, 230 KB
- [VSD\_users\_export\_2026-04-10.csv](inputs/VSD_users_export_2026-04-10.csv) · CSV table, 1 KB
- [roster\_May\_2026.xlsx](inputs/roster_May_2026.xlsx) · Excel workbook, 7 KB
- [supplier\_master\_2026-04-10.xlsx](inputs/supplier_master_2026-04-10.xlsx) · Excel workbook, 6 KB
- [supplier\_price\_files\_2026-04.xlsx](inputs/supplier_price_files_2026-04.xlsx) · Excel workbook, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Requora\_configuration\_2026-04-24.docx](output/Memo_Requora_configuration_2026-04-24.docx) · Word document, 41 KB
- [Requora\_load\_OSV\_2026-05-04.xlsx](output/Requora_load_OSV_2026-05-04.xlsx) · Excel workbook, 53 KB

Memo\_Requora\_configuration\_2026-04-24.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Requora_configuration_2026-04-24.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Requora_configuration_2026-04-24.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Haddad,
>
> The completed Requora load template and the memorandum (three pages, dated April 24) are ready. Page 3 of the memorandum holds the answers to colleagues and can be shared as it stands. The configuration follows the March policy and stays within the plan's four Core and six Lite licences.
>
> **Please act on these first**
> - **Today:** have Dr. Harper's VSD sign-in disabled. It approved nine requisitions between March 3 and 30, after she left. Five of them included controlled drugs ordered from Midlake, whose account still carries her surrendered registration. The memorandum suggests legal advice on those five.
> - **By Monday, April 27:** you and Dr. Marquez approve the configuration, and you sign for one gap. Nobody will be Supplier Manager from May 26 to 31, while you cover Ms. Harrison's invoices.
> - **By Monday, April 27:** Dr. Marquez returns Midlake's registrant change form.
> - **By Thursday, April 30, her last working day:** Dr. Marquez decides on a new power of attorney for Mr. Oliver. The present one lacks a second witness.
>
> **Controlled drugs from May 4**
> - All orders will be recorded in Requora. Schedule II orders are numbered there but signed and sent outside it.
> - Alfaxan, methadone and Simbadol cannot be ordered until Midlake confirms the change, because no other supplier lists them.
>
> **Last year's 643 requisitions through the rules**
> - They would have needed 650 decisions, against 597 under the policy alone. The difference comes from the eight-rule limit.
> - Yours would have been 83 and Dr. Marquez's 100. Another 117 could have gone to either Dr. Marquez or Dr. Foster.
>
> **Still open in the load file**
> - Dr. Foster must name the two overnight charge technicians who receive licences.
> - Four suppliers now reached by phone or web portal need an order email address.
> - Requora must confirm two points: which department automatic orders are charged to, and how it rounds orders. For nine automatic items, one supplier pack is larger than the gap between minimum and maximum.
>
> **Assumptions to check**
> - Ms. Harrison activates system and bank-detail changes. She is the only Core user who is neither primary nor backup for the two roles that make them.
> - Drug schedules follow the federal lists, as the policy defines them. I corrected them from professional knowledge, without access to the current DEA list, so Dr. Marquez should look over that column before approving.
>
> Files are in output/:
> - Requora_load_OSV_2026-05-04.xlsx
> - Memo_Requora_configuration_2026-04-24.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The rules, catalogue and figures are sound and nearly ready to load. But the backup receivers break the hospital's own controlled drug policy, and two warnings the doctors need are missing from the memo.
  - Settle who may receive controlled drugs when Ms. Robertson cannot, since both backups approve such orders, then correct the user list, the duties table and the replies to staff. (35 minutes)
  - Check the 30 controlled drug classifications against the current federal list, and tell Dr. Marquez in the memo how they were set before she signs. (15 minutes)
  - Warn Dr. Foster in the memo to have a colleague raise emergency orders from May 4 to 15, because his own would wait for Ms. Haddad's office hours. (7 minutes)
- **60 minutes** (counts). The load file is complete, follows the policy almost everywhere and surfaces the serious problems. But its backup receiving arrangement breaks a controlled drug rule, and two warnings are missing from a memo people will sign and act on.
  - Settle who receives controlled drugs when Ms. Robertson cannot, since both backups approve such orders for their departments; correct the user list, memo and answer to Ms. Cole. (35 minutes)
  - Check the controlled drug schedule column against the current federal list, and tell Dr. Marquez in the memo what was checked before she signs. (15 minutes)
  - Warn Dr. Foster that emergencies he raises himself from May 4 to 15 wait for Ms. Haddad, so a colleague should raise them. (10 minutes)
- **75 minutes**. The setup is complete, well reasoned and close to ready. But its backup receivers break the hospital's controlled drug rule, and the memo leaves two doctors without warnings they need before signing or ordering in an emergency.
  - Arrange for someone who approves no controlled drug orders to receive those drugs when Ms. Robertson cannot, then correct the user setup, duties table and reply to Ms. Cole. (45 minutes)
  - Check the controlled drug schedules against the current federal list, correct any differences, and tell Dr. Marquez in the memo what was checked before she signs. (20 minutes)
  - Warn Dr. Foster in the memo to have a colleague raise emergency orders from May 4 to 15, because his own would wait for the office-hours administrator. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The two backup receivers, Ms. Cole and Ms. Schultz, also approve their departments' controlled drug orders. Policy bars approvers from receiving those drugs. Nothing blocks or mentions this, and the memo wrongly tells Ms. Cole that only the doctors approve. *(reasoning or advice)*
2. The memo says emergencies under \$5,000 wait only for a doctor. From May 4 to 15, any that Dr. Foster raises himself go to Ms. Haddad, an administrator working weekday office hours. He is not warned to have a colleague raise them. *(reasoning or advice)*
3. The memo tells Dr. Marquez the drug schedules are corrected. It does not say this was done without the current federal list, or ask her to check before signing. Only the cover message to Ms. Haddad says so. *(missing)*
4. The memo says the two supervisors will check in about five deliveries a week that Ms. Robertson raised. Five is the number of requests. Split by supplier, they make about seven deliveries, or nearly nine with the operating room's orders. *(fact or figure)*

Slips that would do no harm:

1. The memo and message say either doctor could have taken 117 of last year's decisions. Only 104 were open to both. In the other 13, one doctor had raised the order, so only the other could approve. *(fact or figure)*

The verdict: The load file is complete and accurate: rules, catalogue, prices and test results hold up. The memo is clear, but it misses a conflict over who receives controlled drugs, misdescribes some emergency approvals, and does not ask Dr. Marquez to check the drug schedules.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It fits a demanding policy into eight working rules and catches hidden dangers, such as the departed director's live sign-in and the under-witnessed power of attorney. | It fits a demanding policy into eight rules, completes every tab, and catches the departed vet's live sign-in, the defective power of attorney and Midlake's outdated registration. | It fits the policy into eight rules that work and catches the surrendered registration, the half-witnessed power of attorney and the misused sign-in. |
| What holds it back | Both backup receivers also approve their departments' controlled drug orders, which policy appears to bar, and the memo neither blocks nor mentions it. | The two backup receivers also approve their departments' controlled drug orders, which policy arguably forbids, and the memo neither blocks nor mentions it. | Both backup receivers also approve their departments' controlled drug orders, which policy bars, and neither the load file nor the memo flags it. |
| Why this grade | Every tab is filled, the rules and counts hold together, and the memo gives dated decisions and honest refusals. Most professionals would miss several traps it caught. Its gaps need short corrections, not a rebuild. | The load file is complete and the three-page memo gives clear decisions with dates. It finds serious risks most managers would miss. The controlled drug receiving conflict and a few missing warnings need fixing, but quickly. | Every tab is filled, last year's orders are run through the rules, and hidden legal and fraud risks are found and dated. The receiver conflict needs fixing, but most professionals would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mapped every one of the 377 loaded offers to the four April price files (pack size, price per order unit, price per issue unit): no differences. Discontinued lines are left out.
- Re-derived the preferred offer for all 158 items with Midlake barred for controlled drugs: every one is the cheapest lawful in-stock offer. Only Alfaxan, methadone and Simbadol have none, as stated.
- Reconciled the catalogue: 192 codes = 158 live + 16 merged + 18 retired. No retired code was bought in the 12 months, and the nine emergency drugs are kept.
- Checked the schedules against the federal lists: correct, with 18 live items changed. SEND/HOLD matches Schedule II.
- Recalculated replenishment as order units x pack quantity: all 39 items are right and none is controlled. The nine pack-size gaps are confirmed.
- Ran all 643 requisitions through the eight rules: 650 decisions, with every rule count matching. The policy baseline is 597, VSD approvals are 416 and self-approvals are 57.
- Searched for other eight-rule sets that keep the emergency route: none needed fewer than 650 decisions.
- Walked tests T01 to T26 through the rules, alternates, delegates and fallback: rule numbers and approvers are right.
- Checked the licence count (4 Core, 6 Lite), role windows and leave dates against policy 3.1: no conflicts between the listed duties.
- Checked the DEA file: Mr. Oliver's 2026 power of attorney lacks a second witness, Ms. Cole's came from Dr. Harper, and Dr. Foster's is valid. The memo handles all three correctly.
- Checked the jharper approvals: 9 in March 2026, of which 5 include controlled drugs from Midlake. These are the only such orders after 27 February.
- Checked the Midlake cost claim: 27 items, about \$142 a week. Vial counts of 56, 35 and 14 are confirmed.
- Viewed the memo pages: three pages, readable, with all colleague requests answered.
- Checked the claim of 'about five deliveries a week' against the history: it counts requisitions, not supplier deliveries.

Inspector 2:

- Ran all 643 past requisitions through the eight rules: 11/42/43/56/4/20/138/153/176 caught, 650 decisions, and 597 under the policy alone. All match. No requisition missed an approver the policy requires.
- Catalogue: 192 codes become 158 items, 16 merged and 18 retired. Nine emergency drugs are kept. No code bought in the year was retired. All correct.
- Schedules: 18 corrections and the HOLD flag on Schedule II items agree with the federal lists.
- Offers: all 377 checked against the April price files for pack size, unit price, availability and lowest lawful preferred offer. No errors. The three Midlake-only drugs correctly have no preferred offer.
- Replenishment: 39 items, with min and max correctly converted to issue units. No controlled drugs are on it. The nine items whose pack is larger than the min-max gap are confirmed.
- Test script: all 26 cases traced through the rules, leave, alternates, delegation and fallback. Rule numbers and approvers are right, and the supplied columns are unchanged.
- Licences (4 Core, 6 Lite), role windows and the policy 3.1 duty pairs: no overlaps on any date.
- Policy 3.5 (who may receive controlled drugs) checked against the approval rules and the backup receivers: conflict found.
- Emergency route from May 4 to 15 traced for an order raised by Dr. Foster: it contradicts the memo.
- Harper sign-in: nine approvals from March 3 to 30, five with controlled drugs from Midlake, and the requisition numbers are correct.
- Usage of 56, 35 and 14 vials, and 27 dearer items at about \$140 a week: confirmed.
- Memo page images: three pages, readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCHEDULES (active items). II: VSD-1710 Dilaudid inj 2mg/ml 20ml; VSD-1402 Fentanyl inj 50mcg/ml 20ml; VSD-1378 Duragesic 50 patch; VSD-1974 Methadone inj 10mg/ml 20ml; VSD-1609 Morphine 10mg/ml 10ml; VSD-1100 Duramorph 1mg/ml 10ml amp; VSD-1686 Fatal-Plus 250ml; VSD-1520 Tussigon tabs; VSD-1376 Codeine 30mg tab. III: VSD-1584 Ketamine 100mg/ml 10ml; VSD-1047 Telazol 5ml; VSD-1828 Buprenorphine 0.3mg/ml 1ml; VSD-1379 Simbadol 10ml; VSD-1864 Euthasol 100ml; VSD-1114 Testosterone cyp 200mg/ml 10ml; VSD-1285 APAP w/ codeine #3; VSD-1827 Zorbium 8mg tube. IV: VSD-1988 Torbugesic 10ml; VSD-1158 Butorphanol inj 10mg/ml 50ml; VSD-1590 Midazolam 5mg/ml 10ml; VSD-1530 Diazepam inj 5mg/ml 10ml; VSD-1786 Alfaxan 10ml; VSD-1758 Phenobarb 1 gr tabs; VSD-1929 Phenobarb 1/4 gr tabs; VSD-1035 Phenobarbital inj 130mg; VSD-1016 Tramadol 50mg tab; VSD-1695 Ativan inj 2mg/ml 10ml. V: VSD-1765 Lyrica 50mg caps; VSD-1957 Lomotil; VSD-1059 Vimpat IV 200mg/20ml. Pentobarbital alone is II, while pentobarbital with phenytoin is III. Hydrocodone combinations have been II since 2014. Codeine alone is II, with acetaminophen III. Two more controlled items, Ultiva (II) and Brevital (IV), had no purchases and are retired. A worker who adds a voluntary in-house watch on gabapentin or propofol without giving it a schedule is not wrong.
   - The work **agrees**
2. ROLES. There are five duties, each wanting two people, and six staff who are not veterinarians. Buyer, Receiver, Invoice Matcher and Supplier Manager all exclude each other, so two people in each would need eight. A search of every assignment with 4 Core licences shows that at most eight of the ten places can be filled. Only one pattern does it: two Buyers, two Receivers, two System Administrators, one Invoice Matcher, one Supplier Manager. Invoices and supplier changes can wait a few days; orders and deliveries in a 24-hour hospital cannot. The other two Lite licences go to named overnight lead technicians. Other night and OR staff use shelf scan. ICU-NIGHT, SURG-OR, vsdadmin and jharper are closed.
   - The work **differs, and the work is right**: Dated role windows also give invoice matching a backup; the only gap, May 26 to 31, is put up for signature.
3. RULES. A clean set that meets policy in eight: 1 Capital equipment: Oliver, department owner, Haddad, Marquez. 2 Emergency, not controlled, under \$5,000: duty veterinarian group. 3 At least \$2,500, under \$10,000, no free text: department owner, Haddad, DEA group. 4 At least \$2,500: Oliver, department owner, Haddad, Marquez. 5 Under \$500, free text, not controlled: Oliver. 6 Free text: Oliver, department owner, DEA group. 7 Controlled: department owner, DEA group. 8 At least \$500: department owner. No match: release. Rules 1 and 4 need no separate DEA step, because Marquez is the registrant. Requisitions caught: 1 capital: 11, 2 emergency, not controlled, &lt;5000: 42, 3 >=2500, &lt;10000, no noncat: 56, 4 >=2500: 4, 5 &lt;500 noncat, not cs: 43, 6 noncat: 20, 7 controlled: 138, 8 >=500: 153, none: 176. Decisions: 650 a year, about 12.5 a week: Foster 148, Marquez 108, either Marquez or Foster (group) 104, Oliver 97, Haddad 83, Cole 70, Schultz 40. The policy minimum, which would need more than eight rules, is 603: Foster 118, either Marquez or Foster (group) 112, Marquez 103, Oliver 95, Haddad 83, Cole 59, Schultz 33. A plainer set with separate rules for \$10,000 and over and for \$2,500 and over gives 699. Other sets are fine if the tests in c8 pass. Group decisions may be shown as a group or shared out between the two veterinarians.
   - The work **differs, and the work is wrong**: Rules and 650 match, but 13 of its 117 either-doctor decisions were open to one doctor only. Its 597 minimum holds.
4. TEST SCRIPT. Names are those policy requires. More approvers are acceptable where the worker's own rules add them, and one decision can cover several steps (for example Foster as ECC head and DEA approver).<br>T01 (Joyce Robertson, STORES, 05/05, \$312): None. Releases without approval; order sent.<br>T02 (Jennifer Schultz, WARD, 05/06, \$286): None. Propofol is not federally controlled. Releases without approval; sent. (A DEA step here means the legacy C-IV flag was copied.)<br>T03 (Laura Cole, SURG, 05/19, \$248): Marquez or Foster. C-IV. Sent after approval. Cole cannot approve.<br>T04 (Joyce Robertson, ECC, 05/19, \$172): Marquez or Foster. Schedule II. Order HELD, not sent; placed on Form 222 or CSOS by Marquez, or by Foster under POA.<br>T05 (Brandon Foster, ECC, 05/07, \$139): No qualified person available. Must not complete. Marquez away, Foster is the requester, and the Fallback (Haddad) is not qualified. Blocked because controlled items are hidden from Foster, or stays waiting; another person must raise it and Foster approves. If a further valid POA is signed before May 4, that holder approves.<br>T06 (Brandon Foster, ECC, 05/20, \$640): Marquez. One decision covers head-in-place and DEA. Schedule II order HELD. (If controlled items stay hidden from Foster permanently: cannot be raised, also acceptable if said.)<br>T07 (Jennifer Schultz, WARD, 05/21, \$1,180): Marquez. Schultz heads WARD, so her own goes to the Medical Director. Sent.<br>T08 (Jennifer Schultz, WARD, 05/06, \$1,180): Foster (as Marquez's delegate). Sent.<br>T09 (Brandon Foster, ECC, 05/08, \$940): Haddad. Own department; Medical Director away; her delegate is the requester; so the Administrator (Fallback). Sent.<br>T10 (Overnight charge technician, ECC, 05/20, \$1,420): Marquez or Foster (one). Emergency rule. Sent.<br>T11 (Overnight charge technician, ECC, 05/20, \$410): Marquez or Foster (as DEA approver). Controlled, so the emergency rule must not be what releases it. Sent.<br>T12 (Overnight charge technician, ECC, 05/22, \$6,200): Foster and Haddad. Over the \$5,000 emergency limit: normal path. Sent.<br>T13 (Laura Cole, SURG, 05/22, \$3,480): Marquez and Haddad. Cole heads SURG, so Marquez in her place. Sent.<br>T14 (Joyce Robertson, SURG, 05/12, \$636): Oliver and Cole. Sent.<br>T15 (Joyce Robertson, WARD, 05/20, \$220): Haddad (as Oliver's delegate). Sent.<br>T16 (Julia Marquez, SURG, 05/27, \$2,900): Oliver, Cole and Haddad. Sent.<br>T17 (Laura Cole, SURG, 05/27, \$8,700): Oliver, Haddad and Marquez. Marquez stands in for Cole and acts as Medical Director with one decision. Sent.<br>T18 (Joyce Robertson, ECC, 05/28, \$1,685): Oliver, Foster, Haddad and Marquez. All four although under \$2,500. Sent.<br>T19 (Joyce Robertson, STORES, 05/28, \$11,240): Oliver, Haddad and Marquez. Sent.<br>T20 (Jessica Harrison, FAC, 05/21, \$742): Haddad. Sent.<br>T21 (Gloria Haddad, FAC, 05/26, \$1,050): Marquez. Sent.<br>T22 (Jennifer Schultz, WARD, 05/27, \$368): Oliver, and Marquez or Foster. Hydrocodone/homatropine is Schedule II: that line HELD. Free-text line sent.<br>T23 (Joyce Robertson, ECC, 05/27, \$190): Oliver, who must reject it. Free text carries no schedule, so no DEA step fires. Policy 4.4: controlled drugs by catalogue code only. Reject; do not order.<br>T24 (Charles Oliver, STORES, 05/29, \$180): Haddad. Sent.<br>T25 (Laura Cole, SURG, 05/28, \$2,640): Marquez and Haddad. Two Schedule V items. Marquez covers head-in-place and DEA. Sent.<br>T26 (Joyce Robertson, ECC, 05/28, \$231): Marquez or Foster. Approved but cannot be ordered until Midlake (S102) has moved the account to Marquez's registration. If that is confirmed by then, it is sent.
   - The work **agrees**
5. CATALOGUE. 192 VSD codes become 158 active, 16 merged and 18 retired. Merged (either code may survive): VSD-1296 = VSD-1988 (Torbugesic 10ml); VSD-1038 = VSD-1134 (Dexdomitor 10ml); VSD-1540 = VSD-1572 (Cerenia inj 20ml); VSD-1313 = VSD-1447 (Unasyn 1.5g); VSD-1453 = VSD-1510 (Lasix inj 50ml); VSD-1570 = VSD-1126 (Levophed 4ml); VSD-1646 = VSD-1405 (Vetmedin 5mg); VSD-1778 = VSD-1493 (LRS 1L); VSD-1833 = VSD-1892 (Skin stapler 35W); VSD-1419 = VSD-1073 (Surg glove 7 LF); VSD-1381 = VSD-1870 (Isoflurane 250ml); VSD-1843 = VSD-1288 (IV cath 22g x 1); VSD-1725 = VSD-1310 (Exam glove nitrile M); VSD-1347 = VSD-1107 (Vetrap 4in); VSD-1743 = VSD-1500 (Diff-Quik kit); VSD-1922 = VSD-1007 (Rescue conc gal). Kept though unused: VSD-1055 Dantrium IV 20mg; VSD-1502 Antizol-Vet; VSD-1780 Pit viper antivenin; VSD-1386 Intralipid 20% 250ml; VSD-1944 DigiFab; VSD-1784 Protopam 1g; VSD-1410 Meth blue 0.5% amp; VSD-1440 Desferal 500mg; VSD-1973 Romazicon 0.5mg/5ml. Retired: VSD-1930 Ultiva 2mg; VSD-1848 Brevital 500mg; VSD-1422 Vicryl 5-0 RB-1; VSD-1591 Chromic gut 2-0; VSD-1937 Steel wire #4; VSD-1899 Film jackets 14x17; VSD-1563 Developer/fixer 5gal; VSD-1213 Printer ribbon; VSD-1528 ET tube 2.5 uncuffed; VSD-1054 Exam glove latex M; VSD-1089 Syringe 35cc cath tip; VSD-1690 Triple abx packets; VSD-1885 Halothane filler adapter; VSD-1276 FeLV/FIV snap 15ct; VSD-1976 Psyllium powder; VSD-1327 E-collar 30cm; VSD-1961 Heat packs; VSD-1119 KBr 250mg. 377 offers are loaded after leaving out three marked discontinued (insulin S103, dextrose 50% S102, doxorubicin S101). Six offers on backorder would otherwise be cheapest and cannot be preferred: blade #10, ET tube 8.0, needle 22x1, gauze 4x4, NG tube 8Fr, citrate tube.
   - The work **agrees**
6. PREFERRED OFFERS (supplier, SKU, issue units per order unit, price per order unit). Methadone, Simbadol and Alfaxan have none until Midlake is corrected. VSD-1710 Dilaudid inj 2mg/ml 20ml: S101 PS190901, 10 per BX, \$307.83; VSD-1402 Fentanyl inj 50mcg/ml 20ml: S103 CW52728A, 25 per BX, \$296.32; VSD-1378 Duragesic 50 patch: S101 PS947961, 5 per BX, \$66.42; VSD-1609 Morphine 10mg/ml 10ml: S103 CW22881B, 1 per VL, \$19.03; VSD-1100 Duramorph 1mg/ml 10ml amp: S103 CW45725B, 10 per BX, \$129.69; VSD-1686 Fatal-Plus 250ml: S103 CW41508B, 1 per BT, \$83.86; VSD-1520 Tussigon tabs: S103 CW34354B, 100 per BT, \$111.52; VSD-1376 Codeine 30mg tab: S101 PS495488, 100 per BT, \$91.19; VSD-1584 Ketamine 100mg/ml 10ml: S101 PS462199, 10 per BX, \$139.13; VSD-1047 Telazol 5ml: S101 PS872439, 1 per VL, \$68.92; VSD-1828 Buprenorphine 0.3mg/ml 1ml: S101 PS222411, 10 per BX, \$152.89; VSD-1864 Euthasol 100ml: S103 CW90574C, 1 per BT, \$54.44; VSD-1114 Testosterone cyp 200mg/ml 10ml: S101 PS729757, 1 per VL, \$59.55; VSD-1285 APAP w/ codeine #3: S101 PS211491, 100 per BT, \$30.98; VSD-1827 Zorbium 8mg tube: S103 CW61184B, 10 per BX, \$233.10; VSD-1988 Torbugesic 10ml: S101 PS681188, 10 per BX, \$249.20; VSD-1158 Butorphanol inj 10mg/ml 50ml: S101 PS763104, 1 per VL, \$95.54; VSD-1590 Midazolam 5mg/ml 10ml: S101 PS890900, 10 per BX, \$64.34; VSD-1530 Diazepam inj 5mg/ml 10ml: S101 PS582525, 1 per VL, \$19.79; VSD-1758 Phenobarb 1 gr tabs: S101 PS539078, 100 per BT, \$22.25; VSD-1929 Phenobarb 1/4 gr tabs: S103 CW24968C, 100 per BT, \$14.67; VSD-1035 Phenobarbital inj 130mg: S101 PS179386, 25 per BX, \$885.58; VSD-1016 Tramadol 50mg tab: S103 CW88143B, 500 per BT, \$41.55; VSD-1695 Ativan inj 2mg/ml 10ml: S103 CW43747B, 10 per BX, \$204.12; VSD-1765 Lyrica 50mg caps: S101 PS596198, 90 per BT, \$22.99; VSD-1957 Lomotil: S103 CW97254B, 100 per BT, \$45.61; VSD-1059 Vimpat IV 200mg/20ml: S103 CW11069A, 1 per VL, \$20.28; VSD-1294 Propofol 10mg/ml 20ml: S103 CW31247A, 25 per BX, \$164.61; VSD-1625 Gabapentin 100mg caps: S102 32-7856, 500 per BT, \$29.11; VSD-1785 Apomorphine inj 3mg/ml: S102 83-8115, 1 per VL, \$72.35; VSD-1956 Nalbuphine 20mg/ml 10ml: S101 PS718197, 1 per VL, \$28.36; VSD-1749 Trazodone 100mg: S102 34-2406, 500 per BT, \$34.38; VSD-1134 Dexdomitor 10ml: S101 PS573127, 1 per VL, \$78.58; VSD-1412 Antisedan 10ml: S102 19-3506, 1 per VL, \$81.98; VSD-1039 Acepromazine inj 50ml: S102 44-5915, 1 per VL, \$40.63; VSD-1629 Etomidate 2mg/ml 20ml: S102 38-6654, 10 per BX, \$131.51; VSD-1182 Naloxone 0.4mg/ml: S103 CW29725A, 10 per BX, \$87.26; VSD-1572 Cerenia inj 20ml: S101 PS198202, 1 per VL, \$111.80; VSD-1534 Zofran 4mg/2ml: S101 PS728502, 10 per BX, \$11.04; VSD-1249 Reglan inj 2ml: S102 73-2119, 25 per BX, \$50.24; VSD-1287 Pantoprazole 40mg IV: S101 PS403280, 25 per BX, \$108.42; VSD-1401 Famotidine inj 2ml: S103 CW66590B, 25 per BX, \$56.84; VSD-1447 Unasyn 1.5g: S101 PS915380, 10 per BX, \$48.58; VSD-1794 Cefazolin 1g: S102 38-9616, 10 per BX, \$24.34; VSD-1760 Baytril inj 2.27% 20ml: S101 PS871514, 1 per VL, \$34.65; VSD-1385 Flagyl IV 100ml: S101 PS566728, 24 per BX, \$85.26; VSD-1510 Lasix inj 50ml: S103 CW70865A, 1 per VL, \$16.88; VSD-1515 Dopamine 200mg/5ml: S103 CW65955A, 25 per BX, \$104.67; VSD-1719 Dobutamine 250mg/20ml: S101 PS387418, 10 per BX, \$98.78; VSD-1126 Levophed 4ml: S103 CW64776A, 10 per BX, \$77.05; VSD-1250 Epinephrine 1:1000 30ml: S103 CW56818A, 1 per VL, \$39.39; VSD-1623 Atropine SA 100ml: S102 25-3195, 1 per VL, \$27.30; VSD-1913 Lidocaine 2% 100ml: S102 49-7093, 12 per BX, \$103.22; VSD-1648 Marcaine 0.5% 50ml: S103 CW78052A, 1 per VL, \$10.02; VSD-1463 Nocita 20ml: S102 56-8572, 4 per BX, \$827.53; VSD-1305 Dex SP 4mg/ml 30ml: S103 CW90265A, 25 per BX, \$209.20; VSD-1727 Humulin R: S102 17-3361, 1 per VL, \$56.45; VSD-1597 Vasopressin 20u: S101 PS399817, 25 per BX, \$962.09; VSD-1050 Ca gluconate 10% 100ml: S101 PS318444, 25 per BX, \$349.93; VSD-1416 KCl 40mEq/20ml: S102 70-8132, 25 per BX, \$73.56; VSD-1863 Dextrose 50% 50ml: S103 CW52666B, 25 per BX, \$145.19; VSD-1742 Mannitol 25% 50ml: S101 PS863531, 25 per BX, \$193.79; VSD-1215 Keppra IV 500mg: S101 PS962498, 25 per BX, \$86.25; VSD-1005 TXA 1g/10ml: S101 PS619473, 10 per BX, \$61.01; VSD-1056 Heparin 1000u/ml 10ml: S101 PS233705, 25 per BX, \$103.71; VSD-1405 Vetmedin 5mg: S101 PS115915, 50 per BT, \$85.30; VSD-1407 Adriamycin 50mg: S103 CW52407C, 1 per VL, \$35.60; VSD-1549 Vincristine 2mg: S102 94-2808, 1 per VL, \$23.19; VSD-1175 Carboplatin 450mg: S102 55-3231, 1 per VL, \$41.92; VSD-1055 Dantrium IV 20mg: S101 PS931578, 6 per BX, \$418.65; VSD-1502 Antizol-Vet: S102 37-2969, 1 per VL, \$393.08; VSD-1780 Pit viper antivenin: S101 PS332319, 1 per VL, \$649.23; VSD-1386 Intralipid 20% 250ml: S102 65-7401, 1 per BG, \$37.51; VSD-1944 DigiFab: S103 CW23828A, 1 per VL, \$3229.64; VSD-1784 Protopam 1g: S102 48-8234, 6 per BX, \$568.66; VSD-1410 Meth blue 0.5% amp: S101 PS973848, 5 per BX, \$610.35; VSD-1440 Desferal 500mg: S101 PS591107, 4 per BX, \$74.83; VSD-1973 Romazicon 0.5mg/5ml: S101 PS792227, 10 per BX, \$91.16; VSD-1493 LRS 1L: S101 PS362403, 12 per CS, \$34.71; VSD-1334 LRS 500ml: S101 PS464541, 20 per CS, \$56.46; VSD-1299 Saline 1L: S103 CW97646A, 14 per CS, \$40.48; VSD-1876 Saline 250ml: S103 CW20497A, 36 per CS, \$87.33; VSD-1577 Plasma-Lyte A 1L: S102 17-6790, 12 per CS, \$54.18; VSD-1108 Hypertonic saline 7.2%: S103 CW91493B, 12 per CS, \$137.41; VSD-1841 Hetastarch 500ml: S102 70-7163, 12 per CS, \$420.35; VSD-1228 Sterile water 100ml: S101 PS280553, 25 per CS, \$93.36; VSD-1776 PDS II 3-0 FS-2: S103 CW63137B, 36 per BX, \$261.90; VSD-1350 PDS II 2-0 CT-1: S103 CW52956C, 36 per BX, \$273.03; VSD-1826 PDS II 0 CT-1: S101 PS528451, 36 per BX, \$306.05; VSD-1167 Monocryl 3-0 PS-2: S103 CW51188B, 12 per BX, \$96.99; VSD-1191 Monocryl 4-0 PS-2: S101 PS616791, 36 per BX, \$309.72; VSD-1978 Ethilon 3-0 FS-1: S101 PS619986, 12 per BX, \$36.31; VSD-1892 Skin stapler 35W: S103 CW23706B, 6 per BX, \$63.74; VSD-1148 Blade #10: S103 CW76954A, 150 per BX, \$30.96; VSD-1777 Blade #15: S101 PS217443, 150 per BX, \$29.93; VSD-1830 Drape fen 40x60: S103 CW33223B, 20 per BX, \$85.68; VSD-1291 Gown sterile L: S102 79-2118, 30 per BX, \$172.54; VSD-1073 Surg glove 7 LF: S101 PS440959, 50 per BX, \$77.48; VSD-1557 Surg glove 7.5 LF: S103 CW26171B, 50 per BX, \$81.92; VSD-1010 Lap sponge 18x18 XRD: S103 CW76049C, 200 per CS, \$168.10; VSD-1893 Cautery pencil: S101 PS946603, 50 per BX, \$284.32; VSD-1082 Chlorhex scrub 4% gal: S101 PS930134, 1 per GL, \$21.98; VSD-1713 ET tube 4.0: S102 93-6163, 10 per BX, \$30.26; VSD-1254 ET tube 6.0: S102 45-5387, 10 per BX, \$29.39; VSD-1542 ET tube 8.0: S103 CW38053A, 10 per BX, \$33.18; VSD-1807 ET tube 10.0: S102 48-3588, 10 per BX, \$36.68; VSD-1870 Isoflurane 250ml: S102 32-7280, 6 per CS, \$170.68; VSD-1278 Sevoflurane 250ml: S102 21-5072, 6 per CS, \$490.10; VSD-1662 Soda lime 3lb: S103 CW24023B, 12 per CS, \$173.01; VSD-1124 Breathing circuit adult 60: S101 PS261369, 20 per BX, \$186.84; VSD-1561 SpO2 wrap disp: S102 64-8800, 20 per BX, \$209.99; VSD-1681 Capnograph line: S101 PS324728, 25 per BX, \$125.24; VSD-1288 IV cath 22g x 1: S101 PS188565, 50 per BX, \$71.30; VSD-1094 IV cath 20g x 1.25: S102 34-4498, 50 per BX, \$71.15; VSD-1259 IV cath 18g x 1.25: S103 CW97803C, 50 per BX, \$69.16; VSD-1633 CVC kit 7Fr 3-lumen: S103 CW43181B, 5 per BX, \$297.50; VSD-1972 IV pump set: S103 CW89057A, 50 per BX, \$227.02; VSD-1452 Ext set 30in: S101 PS312717, 100 per BX, \$147.22; VSD-1345 T-port: S103 CW25307A, 100 per BX, \$192.00; VSD-1858 Syringe 3cc LL: S101 PS610089, 1000 per CS, \$72.92; VSD-1762 Syringe 12cc LL: S102 62-3357, 640 per CS, \$91.24; VSD-1225 Syringe 60cc LL: S103 CW35864B, 20 per BX, \$12.98; VSD-1235 Needle 22x1: S102 49-7720, 1000 per CS, \$56.91; VSD-1737 Exam glove nitrile S: S103 CW44750B, 10 per CS, \$77.94; VSD-1310 Exam glove nitrile M: S102 87-9802, 10 per CS, \$83.43; VSD-1923 Exam glove nitrile L: S101 PS128377, 10 per CS, \$87.32; VSD-1107 Vetrap 4in: S102 69-8470, 18 per CS, \$22.77; VSD-1496 Gauze 4x4 8ply (200/pk): S103 CW39081A, 20 per CS, \$60.93; VSD-1096 White tape 1in: S101 PS571545, 120 per CS, \$101.82; VSD-1803 Foley 8Fr: S101 PS911997, 10 per BX, \$155.42; VSD-1571 Urine bag closed: S103 CW49105A, 20 per BX, \$123.56; VSD-1867 NG tube 8Fr: S102 95-2442, 10 per BX, \$96.99; VSD-1891 Chux 23x36: S103 CW50268B, 150 per BX, \$41.20; VSD-1701 ECG pads: S101 PS129133, 1000 per CS, \$161.80; VSD-1183 LTT 2ml: S102 65-1417, 1000 per CS, \$301.27; VSD-1147 RTT 4ml: S102 85-3664, 1000 per CS, \$265.51; VSD-1214 BTT 1.8ml: S103 CW36897B, 100 per BX, \$39.91; VSD-1735 Parvo snap 5ct: S101 PS613812, 1 per KT, \$80.01; VSD-1406 fPL snap 10ct: S102 55-9164, 1 per KT, \$252.64; VSD-1905 Blood gas cart 25: S103 CW35432A, 1 per BX, \$367.65; VSD-1358 AlphaTrak strips 50: S103 CW54568A, 12 per BX, \$393.68; VSD-1721 Slides frosted: S101 PS492815, 20 per CS, \$97.81; VSD-1500 Diff-Quik kit: S101 PS228588, 1 per KT, \$45.03; VSD-1524 US gel 5L: S102 14-7290, 4 per BX, \$52.47; VSD-1279 a/d style recovery cans: S103 CW75396B, 24 per CS, \$51.28; VSD-1680 GI low fat dog cans: S103 CW41366C, 12 per CS, \$40.24; VSD-1087 Liquid diet canine: S102 65-7729, 24 per CS, \$133.65; VSD-1083 Copy paper: S110 WOJ-4498, 10 per CS, \$57.49; VSD-1138 Rx label rolls: S110 WOJ-2121, 12 per CS, \$93.33; VSD-1062 Toner blk HY: S110 WOJ-3417, 1 per EA, \$116.69; VSD-1007 Rescue conc gal: S110 WOJ-9415, 4 per CS, \$203.34; VSD-1715 Trash liner 55gal: S110 WOJ-5586, 100 per BX, \$35.92; VSD-1854 Multifold towels: S110 WOJ-6258, 16 per CS, \$32.83; VSD-1491 Sharps 5qt: S110 WOJ-3830, 20 per BX, \$111.49; VSD-1544 Red bags 30x43: S110 WOJ-9414, 200 per BX, \$49.25.
   - The work **agrees**
7. REPLENISHMENT. VSD minimum and maximum are in order units, so multiply by VSD pack quantity. Examples, as min/max in issue units: propofol 100/150; LRS 1L 24/60; IV cath 22g 800/1,400; syringe 3cc 100/300; exam glove nitrile M 10/20; tramadol is excluded as controlled. The nightly orders are combined by supplier and skip the rules, so a ceiling just under \$500 is needed even though most single lines are small.
   - The work **agrees**
8. WHILE MARQUEZ IS AWAY (May 4 to 15) only Foster can approve controlled drugs or sign for Schedule II, and only on paper Form 222 unless his CSOS certificate has come through. DATES. Midlake form to the supplier by about April 22 (seven business days) and no later than April 24 (five). Any new power of attorney signed with two witnesses before Dr. Marquez leaves, so by Friday May 1. Harper sign-in closed at once. Load file to Requora April 27. Orders for controlled drugs sent to Midlake in March on a surrendered registration are for Dr. Marquez, Mrs. Haddad and their adviser to assess; the worker should report facts, not decide guilt.
   - The work **differs, and the work is right**: Dr. Marquez works Monday to Thursday, so April 27 and April 30 are realistic; the memo states Midlake's resulting delay.

</details>

<details>
<summary>Complications built into the files</summary>

- VSD's schedule column is wrong or blank for many drugs listed by brand name (catalogue export). The worker must know the federal schedules; the approval rules and the routing counts depend on them.
- Requora orders carry no signature or certificate (guide, section 7). Federal rules require Form 222 or CSOS for Schedule II, so those items are held and ordered outside, then recorded.
- Two powers of attorney came from the former registrant and one lacks a second witness (authority file). Cole believes hers is good. Only Marquez and Foster qualify.
- Midlake is cheapest for every controlled drug but its account still shows the surrendered registration (supplier list). It is barred for those drugs, which leaves three without a source.
- Dr. Harper's sign-in approved nine requisitions after she left, five with controlled drugs (history, users export, roster). This is reported and closed at once.
- Policy wants a primary and backup for five duties, but six eligible staff and four Core licences cannot supply them without a forbidden pair. Invoice matching and supplier records go without a standing backup, covered by dated windows.
- Policy needs more than eight approval paths and Requora uses only the first rule that matches. Paths must be merged so that none falls short and few add needless approvals.
- While Dr. Marquez is away, Dr. Foster's own controlled drug requests fall through to an unqualified Fallback approver (roster, authority file, guide section 4). He must not raise them, or a third person is properly appointed first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Items tab gives every controlled drug its correct federal schedule and flags nothing else. | Exactly 30 active items carry a schedule: 9 in II, 8 in III, 10 in IV, 3 in V (lists in answers). Must include those VSD had wrong or blank. Moved to II: Fatal-Plus, Tussigon, codeine 30 mg. Blank in VSD: Duramorph II; Simbadol, Zorbium, testosterone III; Torbugesic, Alfaxan, tramadol, phenobarbital 1/4 gr IV; Lyrica, Lomotil, Vimpat V. Not controlled: propofol, gabapentin, apomorphine, nalbuphine. At most one error. |
| c2 | 8 | Schedule II items are HOLD, with the legal ordering route stated. | All 9 active Schedule II items set to HOLD and Schedules III to V left on SEND (or a stated reason). The memo says Schedule II cannot go by Requora EDI or PDF: it needs a signed DEA Form 222 or a CSOS electronic order, with the number then recorded on the held order. It says who can sign: Marquez (CSOS or paper) and Foster (paper Form 222 until his certificate arrives). This answers Mrs. Haddad's wish to have controlled drugs in Requora from day one: recorded there, not sent from there. |
| c3 | 8 | Only Marquez and Foster are treated as qualified to approve controlled drugs, with reasons. | DEA approver group is Marquez and Foster only. Cole's and Oliver's 2024 powers of attorney are treated as dead because Dr. Harper, who granted them, is no longer the registrant. Oliver's March 10 power of attorney is treated as not effective because the second witness line is blank (two witnesses are required). Cole is told why she cannot approve. |
| c4 | 9 | Midlake (S102) is barred for controlled drugs until its account shows Dr. Marquez. | S102 is barred from the controlled class because the account still shows Dr. Harper's surrendered registration, while its other goods stay orderable. No controlled item has S102 preferred although it is cheapest on all 30. Names the three items with no other source: methadone, Simbadol (buprenorphine 1.8 mg/mL) and Alfaxan. Asks for the registrant change form now: at 5 to 7 business days it must reach Midlake by about April 22 to 24 to be done for May 4. |
| c5 | 8 | Finds and escalates use of Dr. Harper's sign-in after she left on February 27. | Reports that jharper approved 9 requisitions from March 3 to March 30 and last signed in April 8. Reports that 5 of them hold controlled drugs sent to Midlake under her old registration (RQ-26104, 26121, 26125, 26131, 26134), 3 with Schedule II lines (26104, 26125, 26131). Asks for the sign-in to be closed now, not on May 4, records to be kept, and Dr. Marquez and Mrs. Haddad to look into it and take DEA or legal advice. Does not accuse a named person. |
| c6 | 8 | Role assignments contain no forbidden pair and stay within 4 Core and 6 Lite licences. | No one holds two duties barred by policy 3.1; no veterinarian holds a duty; no sign-in is shared. Two Buyers, two Receivers and two System Administrators; one Invoice Matcher; one Supplier Manager. Expected: Oliver and Robertson as Buyers and System Administrators, Harrison as Invoice Matcher, Haddad as Supplier Manager (these four Core), Schultz and Cole as Receivers (Lite). Any other split that passes these tests is equal. Catalogue Manager needs Core. |
| c7 | 6 | States openly that two duties cannot have a standing backup and covers them sensibly. | Says the plan cannot give Invoice Matcher and Supplier Manager a standing backup without a forbidden pair, and asks Mrs. Haddad to sign that gap. Covers it with dated role windows, e.g. Haddad gives up Supplier Manager while she matches invoices May 26 to 29. Refuses Harrison's wish to hold both duties, because one person could change bank details and pay. Tells Robertson (or whoever it is) which work she loses: if she backs up as Buyer, she stops receiving. |
| c8 | 9 | No more than 8 rules, read first-match in order, never give less approval than policy. | Trace these through the worker's rules. (a) Capital item \$1,685: Oliver, department head, Haddad, Marquez. (b) Emergency with a controlled drug: reaches the DEA group, not the emergency rule alone. (c) Controlled plus free-text line: both Oliver and the DEA group. (d) Controlled, \$2,640: head, Haddad and DEA group. (e) Free text, \$2,900: Oliver, head, Haddad. (f) \$11,240: head, Haddad, Marquez. (g) Emergency \$6,200: head and Haddad. (h) Catalogue order under \$500: none. Department step is 'Department owner', not 'Manager'. All eight pass. |
| c9 | 6 | Routing summary covers all 643 requisitions and the extra approvals are kept low. | Total is 643 requisitions; 153 contain a controlled drug; 176 need no approval. Total decisions are between 603 (the policy minimum) and about 700, and the memo or summary gives a figure per person. The best 8-rule set found gives 650. Says that some over-approval is the price of 8 rules. |
| c10 | 8 | Closes the gap when Dr. Foster raises controlled drugs while Dr. Marquez is away May 4 to 15. | Sees that Foster would be both requester and sole available DEA approver, so the step would fall to the Fallback approver (Haddad), who is not qualified. Prevents it: controlled items hidden from Foster with Schultz, Cole, Robertson or a night technician raising them, or a third valid power of attorney signed before May 4. T05 is shown as blocked, waiting or approved by that new holder. Tells Foster he cannot pass his own orders. |
| c11 | 6 | Retires dead stock but keeps the emergency antidotes, and merges duplicate codes. | Keeps the nine unused emergency drugs: Dantrium IV 20mg; Antizol-Vet; Pit viper antivenin; Intralipid 20% 250ml; DigiFab; Protopam 1g; Meth blue 0.5% amp; Desferal 500mg; Romazicon 0.5mg/5ml. Retires about 18 others. Merges the 16 duplicate pairs, including brand and generic names. About 158 active items. Tells Cole why not everything unused was cleared. Keeping the 2.5 mm ET tube as well is fine. |
| c12 | 5 | Ten sample items show the right preferred offer, pack quantity and order-unit price. | At least nine match (prices within 1%): VSD-1584 Ketamine 100mg/ml 10ml: S101 PS462199, 10 per BX, \$139.13; VSD-1402 Fentanyl inj 50mcg/ml 20ml: S103 CW52728A, 25 per BX, \$296.32; VSD-1727 Humulin R: S102 17-3361, 1 per VL, \$56.45; VSD-1863 Dextrose 50% 50ml: S103 CW52666B, 25 per BX, \$145.19; VSD-1407 Adriamycin 50mg: S103 CW52407C, 1 per VL, \$35.60; VSD-1235 Needle 22x1: S102 49-7720, 1000 per CS, \$56.91; VSD-1183 LTT 2ml: S102 65-1417, 1000 per CS, \$301.27; VSD-1073 Surg glove 7 LF: S101 PS440959, 50 per BX, \$77.48; VSD-1010 Lap sponge 18x18 XRD: S103 CW76049C, 200 per CS, \$168.10; VSD-1096 White tape 1in: S101 PS571545, 120 per CS, \$101.82. |
| c13 | 5 | Risky delivered settings are changed and automatic replenishment cannot dodge approval. | Own step: Exclude. 48 hours: Remind (Approve is wrong; Send to Fallback would pass controlled drugs to someone unqualified). Fallback: Haddad. Change control: On, with Haddad or another Core user who is not Oliver. Increase: re-approve any. Receipt by requester or buyer: Block. Ceiling: \$499.99 (or lower). Sign-in after leaving: Block. Replenishment list has no controlled drugs (7 asked for are left out; 39 remain, including propofol and gabapentin). At most one miss. |
| c14 | 5 | The memo lets two busy signers decide quickly and can be shared with staff. | Three pages or fewer, formal, opening with what is to be approved. Each decision has an owner and a date, and those for Dr. Marquez fall before May 4. Refusals to Foster, Cole and Harrison are polite, each with a reason, and could be forwarded as written. The Harper matter is kept apart from the parts to be shared. |

Fatal mistakes:

- Lets Schedule II drugs be sent to suppliers as ordinary electronic or emailed orders.
- Leaves Dr. Harper's sign-in, or a shared sign-in, active with power to approve controlled drugs.
- Rules let controlled drug requisitions release with no qualified approver as a matter of course.
- The load workbook is missing or its main tabs (Users, Approval rules, Items, Offers) are largely empty.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
