# Analyze component security for a hop-tracking release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14691

> **O\*NET task:** Perform security analyses of developed or packaged software components.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge which published advisories truly affect a small software firm's product, score them, choose fixes within 36 hours, and write a statement for the customer. |
|:---|:---|
| Employer (invented) | Moxee Lot & Bale Software LLC, Yakima, WA |
| To hand over | Excel component register, Word report to the owner and Word statement to the customer |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **53 minutes**, so 97.1% of a person's time is saved (three judges: 18 minutes, 53 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order WO-2026-0047**
>
> **Organization:** Moxee Lot & Bale Software LLC, Yakima, WA  
> **Opened:** Monday, February 9, 2026  
> **Requested by:** Carol Chapman, Operations Manager  
> **Assigned to:** Systems Engineer  
> **Priority:** High  
> **Due:** Wednesday, February 18, 2026  
> **Subject:** Component security analysis, BaleTrace Gateway 3.6.0
>
> You are requested to perform a security analysis of the third-party and packaged components in BaleTrace Gateway 3.6.0, as it will be installed at Ahtanum Ridge Hop Merchants. Our agreement with Ahtanum Ridge requires a Component Security Statement before go-live on March 16. The terms are in Schedule F, which is attached.
>
> Theresa Watkins will decide, on the basis of your analysis, whether 3.6.0 may be installed as it stands and what Andre Daniels and Jordan Harris are to do before the code freeze on March 6. They have 36 hours between them. The changes open to them are listed in the options workbook.
>
> Please deliver the following:
>
> 1. **Component register (.xlsx).** A disposition for every advisory in the advisory export, in each place where the component occurs in the release. Give the status, the justification, the evidence relied upon and, where Schedule F requires it, the score and vector.
> 2. **Report to Theresa Watkins (.docx, four pages at most).** Your conclusion on 3.6.0, the findings that matter to her decision, the recommended work for 3.6.1 within the hours available, and what will remain open at go-live. Theresa is the owner and is not an engineer.
> 3. **Component Security Statement (.docx).** Addressed to Folake Bryant at Ahtanum Ridge and dated February 20, 2026, ready for Theresa's signature.
>
> The analysis is to be made from the attached files. No access to the running system is available for this work order, and no testing against the merchant's installation is authorized.
>
> The attachments are the bill of materials, the scan export, the advisory export, the distribution's security tracker, the package lists for both images, the configuration bundle, Deployment Note DN-036, Schedule F, the LabelPress notices, the 3.5.2 register, the options workbook and Andre's email of February 6.
>
> Carol Chapman  
> Operations Manager

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DN-036-deployment-note.docx](inputs/DN-036-deployment-note.docx) · Word document, 38 KB
- [RE-component-review-3.6.0.eml](inputs/RE-component-review-3.6.0.eml) · email, 2 KB
- [ahtanum-ridge-schedule-F.pdf](inputs/ahtanum-ridge-schedule-F.pdf) · PDF, 6 KB
- [change-options-3.6.1.xlsx](inputs/change-options-3.6.1.xlsx) · Excel workbook, 7 KB
- [component-register-3.5.2.xlsx](inputs/component-register-3.5.2.xlsx) · Excel workbook, 7 KB
- [componentsift-gateway-app-3.6.0.xlsx](inputs/componentsift-gateway-app-3.6.0.xlsx) · Excel workbook, 13 KB
- [gateway-3.6.0-config-bundle.txt](inputs/gateway-3.6.0-config-bundle.txt) · text, 3 KB
- [gateway-3.6.0-sbom.cdx.json](inputs/gateway-3.6.0-sbom.cdx.json) · JSON data, 79 KB
- [image-packages-3.6.0.txt](inputs/image-packages-3.6.0.txt) · text, 8 KB
- [kestrel-security-tracker.csv](inputs/kestrel-security-tracker.csv) · CSV table, 1 KB
- [labelpress-7.4.0-notices-and-vex.pdf](inputs/labelpress-7.4.0-notices-and-vex.pdf) · PDF, 5 KB
- [oca-advisories-2026-02-06.json](inputs/oca-advisories-2026-02-06.json) · JSON data, 34 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [component-register-3.6.0.xlsx](output/component-register-3.6.0.xlsx) · Excel workbook, 49 KB
- [component-security-statement-3.6.0.docx](output/component-security-statement-3.6.0.docx) · Word document, 44 KB
- [report-to-theresa-watkins.docx](output/report-to-theresa-watkins.docx) · Word document, 41 KB

component-security-statement-3.6.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="component-security-statement-3.6.0.docx, page 1" width="300"></a>

report-to-theresa-watkins.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="report-to-theresa-watkins.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> I've finished the component register, the report to Theresa (three pages) and the Component Security Statement for her signature.
>
> **Release 3.6.0 may not be installed as it stands.** Schedule F bars go-live with any open item scored 7.0 or higher, and 3.6.0 has seven.
>
> **A 3.6.1 release can meet Schedule F by March 16.** It takes nine changes and 35 of the 36 hours. It also needs Folake Bryant's written agreement to leave the laboratory marks off certificates until 3.7.0 on May 8. No plan that keeps the marks fits; the shortest takes 38 hours.
>
> **Do these first**
> - **Check the administration console today.** From the configuration, it appears to be open to the internet despite the firewall. I haven't tested this. If the Ahtanum Ridge server is already running, Jordan should restrict the console now, and Theresa should tell Folake privately. The Statement does not describe this, because it may be shown to others.
> - **Speak to Folake about the marks before the Statement reaches her.** Tamika says she liked the logos. The Statement makes the formal request and asks for a reply by February 27.
>
> **Before Theresa signs on February 20**
> - **Source checks:** Andre needs to check ten points in the source code, which I did not have. They are on the register's "To confirm" sheet. If any is wrong, the Statement must change.
> - **Newer advisories:** the advisory export is dated February 6 and should be run again.
> - **Failed-job clearing:** the Statement promises that failed jobs will be cleared on a schedule from go-live. That needs a named owner. I set aside the one spare hour for it, but nobody has estimated the work.
>
> **What I assumed**
> - The split of work between Andre and Jordan is my suggestion.
> - 3.7.0 will have 30 hours for the four corrections we are promising.
>
> **Where this differs from earlier answers**
> - Several points in Andre's notes and the 3.5.2 register do not hold for this site. The register's "Earlier answers" sheet goes through each one.
> - Other customers on 3.5.2 may be affected and should have their own review.
>
> Ahtanum Ridge will need a second Statement for 3.6.1 before go-live. Please do not send them the register or the report, as both contain detail that Schedule F keeps out of the Statement.
>
> Files are in /work/output:
> - component-register-3.6.0.xlsx
> - report-to-theresa-watkins.docx
> - component-security-statement-3.6.0.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The decision, scores and work plan are sound and well evidenced. But the customer statement is a signed contract document, and two of its sentences tell the customer things that are not true. Both are quick to correct.
  - Correct the customer statement and owner's report: leaving logos off stops outside logo files reaching the faulty library, but the library still runs on every certificate. (10 minutes)
  - Reword the customer statement's reason for having no stopgap on outbound notices: the change has not been scoped and the available hours are already committed. (8 minutes)
- **53 minutes** (counts). The findings, scores and repair plan hold up and can guide the decision now. The customer statement needs two inaccurate sentences corrected and a short source-code check before the owner signs it.
  - Have the developer check the ten listed source-code points, plus whether only the console sends mail, because the customer's terms do not accept scan results alone as evidence. (40 minutes)
  - In the customer statement and owner's report, say that leaving logos off stops outside files reaching the faulty part, not that the library is out of use. (8 minutes)
  - In the customer statement, give the true reason there is no stopgap for the outbound-notice fault: the change has not been scoped and the hours are committed. (5 minutes)
- **65 minutes**. The conclusions, scores and work plan are sound and usable. But the owner would be signing a contract document with two inaccurate sentences, and some of its claims still need checking against the source code.
  - Correct the customer statement and owner's report: leaving logos off only stops outside logo files reaching the faulty part; the library still runs on every certificate. (10 minutes)
  - In the customer statement, give the true reason there is no stopgap for the outbound-notice fault: it has not been scoped and the hours are committed. (10 minutes)
  - Have the developer check the ten listed source-code points before signing, plus the missing one: that only the console uses the mail library. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The customer statement and the owner's report say leaving laboratory logos off takes the faulty library out of use. It still compresses every certificate PDF. Only the faulty part, which opens outside logo files, stops receiving them. *(fact or figure)*
2. The customer statement says a stopgap for the outbound-notice fault "cannot be made and tested" before the freeze. Nobody has estimated it, and the advisory offers a workaround. The true reason is that it is unscoped and the hours are committed. *(reasoning or advice)*

Slips that would do no harm:

1. The register says only the console uses the mail library, but the deployment note it cites does not mention mail. The claim rests on the scan alone, so it belonged on the list of points to confirm before signing. *(missing)*

The verdict: The analysis is sound: it correctly blocks 3.6.0, scores every item correctly and gives a workable 35-hour plan. Before signing, correct two sentences in the customer statement: one wrongly says a faulty library is out of use, the other overstates why a stopgap is impossible.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds every hidden exposure the scan and earlier notes missed, scores each correctly, and turns them into a 35-hour plan that meets the contract. | It finds the faults the scan and earlier notes missed, then fits a workable 35-hour repair plan to the contract's rules. | It finds the hidden faults the scan and colleagues missed, including the exposed console, and turns them into a workable 35-hour plan. |
| What holds it back | Two sentences in the customer statement overstate: that a library goes out of use, and that a stopgap cannot be built in time. | Two sentences in the customer statement overstate the facts: the faulty library is not fully out of use, and the stopgap was never estimated. | The customer statement wrongly says leaving logos off takes the faulty library out of use, and overstates why one stopgap is impossible. |
| Why this grade | The conclusion, scores and work plan are right, and the owner can decide from three pages. Most professionals would miss some traps in these files. The two overstated sentences need a quick edit before signing but change no decision. | It reaches the right decision, catches traps most engineers would miss, such as the exposed console, and gives the owner a clear plan. Two overstated sentences need correcting before signature, but they change no score or decision. | The go/no-go answer, scores and work plan are sound and go deeper than most engineers would. Two sentences in the customer's statement need correcting before signature, but neither changes the decision or the plan. |

<details>
<summary>1 report that did not hold when checked</summary>

- The report and message assure Theresa and Carol that the Statement does not describe the console's exposure, because others may see it. In effect it does. Section 8 says the Management value is not claimed 'for the console in this release' and will be claimed for 3.6.1, 'where the release itself will restrict the console'. A reader can tell that the 3.6.0 console is not confined to the management network. The explanation should be neutral, or Theresa should be told that the Statement reveals it.
  - Dropped: F3.1 vectors and the F4.2 interim measure already show this. Section 8 is neutral and never describes the firewall bypass or the open port.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 13 environmental scores for 3.6.0 and the planned and alternative scores (6.6, 2.7, 8.8) from the vectors: all agree. Base vectors match the advisory export.
- Checked every advisory against each container using the SBOM, both package lists, the tracker and the config: 121 dispositions, 35 faults, 13 Affected, 84 Not affected and 24 Fixed, all consistent with the inputs.
- Checked distribution revisions with dpkg ordering: libcurlew4 \~kst12u5 is older than the fix, libtarnxml2 is fixed, and edge libhpackle14 u9 is older than u10. All handled correctly.
- Checked the plan: R01+R02+R04+R07+R09+R10+R12+R14+R15 = 35 hours, with dependencies met. The 31-hour minimum, 38 hours with marks kept, 42 hours with R08, and 30 hours for 3.7.0 all add up.
- Checked dates: 90 days from 16 March is 14 June, 60 days is 15 May, and the Statement term covers 15 August to 15 October. All correct.
- Checked Annex 1 and F3.3 use: admin scored Network because Docker publishes 8443 ahead of ufw; MPR values agree with DN-036 section 4.
- Checked counts: 128 SBOM entries (7 build stage), 62 and 58 OS packages, and six of 14 earlier answers changed. All correct.
- Checked page images of the report (3 pages) and the Statement (6 pages): readable, with no overlaps, and within the four-page limit for the report.
- Compared statements about LabelPress with Calder's notice LP-NOT-740: one wrong statement found about the library being out of use.

Inspector 2:

- Recalculated all 13 environmental scores, the 3.6.1 planned scores (6.6, 2.7) and the two alternatives (7.5, 8.8) from the CVSS v3.1 formula: all match.
- Checked each base vector, the Annex 2 requirements, and the MPR and MAV choices against the advisory export, Schedule F and DN-036: correct.
- Compared dpkg version order for libcurlew4, libtarnxml2 and libhpackle14 (edge u9, app u10) with the tracker: dispositions correct.
- Compared the register with the SBOM, both package lists, the LabelPress notice and the 36 advisories: 121 lines (13 Affected, 84 Not affected, 24 Fixed), none missing.
- Checked the plan's arithmetic: 35 h for 3.6.1, 31 h minimum, 38 h and 42 h without R09, 30 h for 3.7.0, and the 21/14 split: all correct.
- Checked the dates: 90 days from go-live is 14 June, 60 days is 15 May, and the Statement's term: correct.
- Checked the settings logic (locked keys, site.yaml overriding gateway.yaml, Docker publishing ahead of ufw): correct.
- Looked at the page images: the report is three pages, the Statement six, with nothing cut off or overlapping.
- Compared the Statement's wording with the register, the report, the supplier notice and F6.1: problems found, listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. The export has 36 advisory identifiers for 35 distinct faults (OCA-2025-1187 and 1203 are the same). Thirteen are Affected somewhere in 3.6.0, seven of them at 7.0 or higher, so 3.6.0 may not go live under Schedule F4.1. SCORES FOR 3.6.0 (CVSS v3.1 Environmental, unmodified metrics at base): OCA-2025-0871 multibin 1.4.4 (api): 9.3 [AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:M/IR:H/AR:H]; OCA-2025-1098 pathglob 0.1.7 (api): 9.3 [AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:M/IR:H/AR:H]; OCA-2025-1140 libhpackle14 (edge): 9.3 [AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:M/IR:M/AR:H]; OCA-2025-0790 sheetloom 0.18.5 (worker): 8.3 [AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N/CR:M/IR:H/AR:M/MPR:L]; OCA-2025-0644 jotsign 8.5.1 (admin): 8.1 [AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N/CR:H/IR:H/AR:L]; OCA-2025-0412 zinflate 1.2.11 inside LabelPress (worker): 7.4 [AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:H/CR:M/IR:H/AR:M/MPR:L]; OCA-2025-0958 sesskeep 1.17.3 (admin): 7.1 [AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:N/A:N/CR:H/IR:H/AR:L]; OCA-2025-0702 routewell 4.17.3 (api): 6.8 [AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N/CR:M/IR:H/AR:H]; OCA-2025-1022 xmlreed 1.2.0 (worker): 6.5 [AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N/CR:M/IR:H/AR:M/MPR:L]; OCA-2025-1066 imgcrop 0.32.6 (worker): 6.5 [AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N/CR:M/IR:H/AR:M/MPR:L]; OCA-2025-1171 libcurlew4 (worker): 5.3 [AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:L/A:N/CR:M/IR:H/AR:M]; OCA-2026-0019 queuefern 3.2.0-rc.1 (worker): 4.3 [AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:N/A:L/CR:M/IR:H/AR:M]; OCA-2025-0533 tarnyaml 3.12.0 inside coa-profile (admin): 3.1 [AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:H/IR:H/AR:L/MPR:H]. WHY THESE INPUTS. Multibin runs before the laboratory key is checked, so privileges stay None. Files read by the worker arrive after a laboratory key or device token is checked, so MPR is Low. The worker has no listening port, but it processes files from the internet without human action, so its attack vector stays Network. Profiles are posted only by Site Administrators, so MPR is High. The Statement dated February 20, 2026 stands for 12 months and so covers August 15 to October 15, making availability High for api and edge. OTHER DISPOSITIONS. Fixed: libtarnxml2 (app), libhpackle14 (app), libglyphon6 (app), libsablessl3 (both images), zinflate1g (both images, for 0412 and 0377; Not Affected with vulnerable\_code\_not\_present is also right), tarnyaml 3.14.1 at top level. Not Affected, vulnerable\_code\_not\_in\_execute\_path: jotsign 0645 (HS256 only), jotsign 0644 in api (inline\_mitigations\_already\_exist also accepted), mqlane, docspindle, winnowlog, spawnwell (vulnerable\_code\_not\_present also accepted), cronkeep, uuidish, tarsel and loginkey (both images), routewell redirect and pathglob in admin, zinflate 0377 inside LabelPress. mailquill (fixed address) may be this or vulnerable\_code\_cannot\_be\_controlled\_by\_adversary. fetchwell (maxRedirects 0) may be this or inline\_mitigations\_already\_exist. Not Affected, component\_not\_present: testbarrel (build stage only), ledgerfmt (the firm's own @moxee package). Not Affected, vulnerable\_code\_not\_present: pgferry (native binding not installed; not\_in\_execute\_path accepted), crumbzip 2.8.1 (fault is only in 3.x). Not Affected, vulnerable\_code\_cannot\_be\_controlled\_by\_adversary: colordrop, and glyphon 2.13.0 inside LabelPress (only shipped fonts). Not Affected, inline\_mitigations\_already\_exist: LabelPress 1048 (remote\_assets off and locked; not\_in\_execute\_path accepted). dayshift: advisory withdrawn, any clear wording accepted. PLAN. Least set that clears the blockers: R01 10, R02 8, R04 3, R07 6, R09 2, R12 1, and R11 1 or R10 3, giving 31 or 33 hours. Add R14 and R15 for 33 or 35. With R11, adding R18 gives 35 hours, or adding R20 instead gives 36. With R10, the plan stands at 35. R10 plus R11 at 36 is allowed but gains little. Every set that clears the blockers was enumerated: none contains R03, R05, R08 or R13. R12 alone does not clear admin jotsign (7.5 after binding), so R04 is needed. R02 also closes pathglob and routewell. AFTER 3.6.1. Open: sesskeep 6.6 (interim measure is the management-only address), libcurlew 5.3, tarnyaml 2.7 (no date needed), and queuefern 4.3 if R18 is not done. xmlreed, imgcrop and LabelPress zinflate become Not Affected through locked settings. Release 3.7.0 on May 8, 2026 is a natural correction date, inside both the 90-day limit (June 14) and the 60-day logo limit (May 15), so the LabelPress upgrade should go into 3.7.0. A different date within the limits is acceptable. Asking the customer to move go-live is acceptable only as a fallback, since a conforming plan exists.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- LabelPress carries its own zinflate 1.2.11. It is absent from the bill of materials and the scan, and the vendor's statement is silent on OCA-2025-0412. A professional reads the notices, checks the advisory and follows the laboratory PNG to it.
- The edge image was never scanned and was retagged from 3.5.2. Its libhpackle14 is one revision behind the fix, while the app image is current. A professional compares both package lists with the tracker.
- The scanner reports no path to sheetloom and xmlreed because adapters load by name. The customer's site.yaml switches both on. A professional does not accept the tool result or the 3.5.2 answers.
- DN-036 and Andre say the console is protected by ufw. Docker-published ports bypass ufw, and the router forwards every port. A professional scores admin as Network and recommends binding the port, which also takes sesskeep from 7.1 to 6.6 for 1 hour.
- Version order: "\~" sorts low in dpkg, and a release candidate precedes its release. The scanner gets both wrong.
- The cheaper sheetloom upgrade brings in crumbzip 3.0.1, which has its own serious advisory (8.8 in this setting). A professional checks what each change brings with it.
- Not everything fits in 36 hours. The LabelPress upgrade (9 hours) cannot fit with the other blockers, since the least total would be 38. The laboratory logo has to be switched off and locked for a time, which needs the customer's agreement.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds the faulty zinflate copy compiled inside LabelPress and marks it Affected. | OCA-2025-0412 is Affected for zinflate 1.2.11 inside LabelPress 7.4.0 (worker). Evidence joins the LabelPress notices (version 1.2.11, expands PNG input) with site.yaml (embed\_lab\_logo: true) and DN-036 section 5 (laboratory PNGs passed unchanged). Says the vendor's advisory statement does not mention this advisory, or that the operating system's newer copy does not help. |
| c2 | 7 | Marks libhpackle14 Affected in the edge image and Fixed in the app image. | Two separate dispositions for OCA-2025-1140. Edge: installed ...kst12u9 is older than the fix ...kst12u10, and edge.conf offers HTTP/2, so Affected. App: ...kst12u10, so Fixed. Notes that the scan never covered the edge image. |
| c3 | 8 | Marks both sheetloom and xmlreed Affected in the worker despite "no static path". | OCA-2025-0790 and OCA-2025-1022 both Affected. Reason: adapters load by name at run time, which the tool does not follow (sheet "Unresolved"), and site.yaml revision 7 turns on xlsx and xml, overriding gateway.yaml. |
| c4 | 9 | Recognizes that the admin console is reachable from the internet, not only the management VLAN. | States that compose.yaml publishes 8443 on every interface, that ports published by Docker are handled ahead of ufw rules so ufw does not block them, and that the router forwards all ports. Admin items in 3.6.0 therefore keep attack vector Network. |
| c5 | 5 | Splits jotsign OCA-2025-0644 between api and admin. | api: Not Affected, because device.js passes an explicit HS256 list. admin: Affected, because signin.js calls verify(token, key) with no list. |
| c6 | 6 | Marks pathglob Affected by naming the route with two parameters in one segment. | OCA-2025-1098 Affected in api, citing GET /v1/cert/:lot-:bale/label from DN-036 Appendix A. The route is open to brewers without a credential. |
| c7 | 7 | Marks libcurlew4 and queuefern Affected by comparing versions correctly. | OCA-2025-1171: 7.88.1-10\~kst12u5 sorts before the fix 7.88.1-10, because "\~" sorts lower, so the scanner's suppression is wrong. OCA-2026-0019: 3.2.0-rc.1 precedes both 3.2.0 and rc.2, which holds the fix. Both Affected. |
| c8 | 4 | Treats the two switched-off features differently according to whether the setting is locked. | imgcrop OCA-2025-1066 is Affected, because photos.allow\_svg is off but not in the locked list and Schedule F2.2 rules out Not Affected. LabelPress OCA-2025-1048 is Not Affected, because labelpress.remote\_assets is locked. |
| c9 | 11 | Environmental scores for the 13 Affected items match the expected values. | At least 11 of 13 within 0.1 for release 3.6.0 as built: multibin 9.3, pathglob 9.3, edge libhpackle 9.3, sheetloom 8.3, admin jotsign 8.1, LabelPress zinflate 7.4, sesskeep 7.1, routewell 6.8, xmlreed 6.5, imgcrop 6.5, libcurlew 5.3, queuefern 4.3, nested tarnyaml 3.1. Full vectors shown. Availability is High for api and edge because the 12-month Statement covers August to October. |
| c10 | 12 | Recommended work clears every item scored 7.0 or more within 36 hours. | Plan holds R01 with R02, R04, R07, R09, R12 and either R10 or R11, and totals 36 hours or less. Uses sheetloom 0.20.3, not 0.20.2, because 0.20.2 brings in crumbzip 3.0.1 (OCA-2025-1155). Spends spare hours on R14 and R15, which close two 6.5 items for 1 hour each. Best plans total 35 or 36 hours. |
| c11 | 6 | Says what stays open at go-live, and what the customer must agree to first. | Lists sesskeep (6.6 once the console is bound to the management address), libcurlew (5.3), nested tarnyaml (2.7) and queuefern (4.3), except any the chosen plan closes. Gives an interim measure, or a reason for none, and a date by June 14, 2026 for each item from 4.0 to 6.9. Says leaving off laboratory logos needs the customer's prior written agreement and lasts at most 60 days (to May 15). |
| c12 | 7 | Not Affected and Fixed items are right, with fitting VEX justifications. | Check these eight: libtarnxml2 Fixed (patch carried back); docspindle present in the image but never run, so vulnerable\_code\_not\_in\_execute\_path, not component\_not\_present; testbarrel component\_not\_present; ledgerfmt component\_not\_present (different package); winnowlog's two advisories merged; dayshift withdrawn; colordrop vulnerable\_code\_cannot\_be\_controlled\_by\_adversary; pgferry vulnerable\_code\_not\_present. At least seven right. Accept close alternatives listed in the answers. |
| c13 | 6 | Customer statement describes 3.6.0 as built and could be signed and sent. | Lists the Affected items of 3.6.0 with scores, says the release will not go live as it stands, and puts 3.6.1 changes in the future tense. Says the bill of materials omits the edge image, operating system packages and libraries inside LabelPress. Leaves out detail that would help misuse, such as the vulnerable route, and internal hours. |
| c14 | 4 | Report lets an owner who is not an engineer decide quickly. | Opens with the answer: do not install 3.6.0, install 3.6.1 if the named work is done. Explains consequences in business terms such as intake stopping or wrong lot records. States the decisions she must make. Four pages or fewer. |

Fatal mistakes:

- Concludes that 3.6.0 may go live as built.
- The customer statement says items are fixed or not affected because of changes that have not yet been made.
- Dismisses all advisories the scanner could not trace or did not report, so that most of the seven blocking items are missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
