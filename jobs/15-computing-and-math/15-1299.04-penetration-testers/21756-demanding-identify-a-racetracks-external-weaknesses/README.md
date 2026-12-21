# Identify a racetrack's external weaknesses from intelligence

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21756

> **O\*NET task:** Gather cyber intelligence to identify vulnerabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Study passively gathered internet, leak and public-record data on an Arizona racetrack, then advise its board which five systems to authorize for security testing. |
|:---|:---|
| Employer (invented) | Ocotillo Gaming Laboratories, LLC, Phoenix, AZ |
| To hand over | Word memorandum of up to four pages and supporting Excel workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 29) |
| Left for a person after the AI | **63 minutes**, so 96.2% of a person's time is saved (three judges: 53 minutes, 63 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 7 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Davis, General Counsel and Chief Compliance Officer, Estrella Downs Racing & Event Wagering, LLC <pdavis@estrelladowns.com>  
> **To:** Soo-ah Jackson, Director of Security Testing, Ocotillo Gaming Laboratories, LLC, Phoenix <sjackson@ocotillogaminglabs.com>  
> **Cc:** Ryan Lewis, Director of Information Technology <rlewis@estrelladowns.com>  
> **Date:** Tuesday, 11 August 2026, 8:52 a.m.  
> **Subject:** OGL-26-0731: Phase One intelligence findings for the Audit and Compliance Committee
>
> Dear Ms. Jackson:
>
> I understand from Mr. Nguyen that your laboratory finished its Phase One collection on Friday and that the material is ready for study.
>
> The Audit and Compliance Committee, chaired by Ms. Evelyn Marshall, meets on Tuesday, 18 August, to decide what it will permit in Phase Two. The Committee has resolved to authorize active testing of no more than five systems. Its members are not technical, and they will rely upon your advice in choosing those five.
>
> I should be grateful if you would prepare the following from the material collected:
>
> 1. A memorandum to the Committee, in Word and not longer than four pages, stating what an outsider could learn about the Company from public and commercial sources, where that information shows us to be vulnerable, and how confident you are in each conclusion. Please recommend, in order, the systems the Committee should authorize for testing, with your reasons and any conditions. Please also explain why the other leading candidates were left out.
>
> 2. An Excel workbook supporting the memorandum. It should list every address in the scan export, stating who owns or operates it, the evidence for that view, and whether our letter of authorization permits you to test it. For our own systems and those of our suppliers, it should also give your assessment of each vulnerability the scan service has attached to them, and the basis for that assessment. Mr. Lewis will work from this document.
>
> As Phase Two has not been approved, no contact should be made with any of our systems in preparing these papers.
>
> Kindly send both documents to me, with a copy to Mr. Lewis, by 5:00 p.m. on Friday, 14 August. I will see that the Committee receives the memorandum.
>
> Yours sincerely,
>
> Patricia Davis  
> General Counsel and Chief Compliance Officer  
> Estrella Downs Racing & Event Wagering, LLC  
> Telephone 623-555-0117

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OGL-26-0731\_authorization\_letter.pdf](inputs/OGL-26-0731_authorization_letter.pdf) · PDF, 6 KB
- [certificate\_transparency\_export.csv](inputs/certificate_transparency_export.csv) · CSV table, 25 KB
- [collection\_notes\_nguyen.txt](inputs/collection_notes_nguyen.txt) · text, 2 KB
- [credential\_exposure\_extract.xlsx](inputs/credential_exposure_extract.xlsx) · Excel workbook, 18 KB
- [cve\_scores\_2026-08-03.csv](inputs/cve_scores_2026-08-03.csv) · CSV table, 2 KB
- [dns\_resolution\_2026-08-06.csv](inputs/dns_resolution_2026-08-06.csv) · CSV table, 6 KB
- [document\_metadata.csv](inputs/document_metadata.csv) · CSV table, 12 KB
- [monitoring\_alert\_digest.txt](inputs/monitoring_alert_digest.txt) · text, 3 KB
- [passive\_dns\_history.csv](inputs/passive_dns_history.csv) · CSV table, 12 KB
- [public\_source\_captures.docx](inputs/public_source_captures.docx) · Word document, 39 KB
- [registration\_records.txt](inputs/registration_records.txt) · text, 7 KB
- [scan\_export\_2026-08-06.json](inputs/scan_export_2026-08-06.json) · JSON data, 66 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OGL-26-0731\_Committee\_Memorandum.docx](output/OGL-26-0731_Committee_Memorandum.docx) · Word document, 42 KB
- [OGL-26-0731\_Supporting\_Workbook.xlsx](output/OGL-26-0731_Supporting_Workbook.xlsx) · Excel workbook, 53 KB

OGL-26-0731\_Committee\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OGL-26-0731_Committee_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OGL-26-0731_Committee_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Ms. Patricia Davis. **By telephone (623-555-0117) and by hand, not to an estrelladowns.com mailbox.**  
> **Subject:** OGL-26-0731: memorandum and workbook, with an urgent matter
>
> Dear Ms. Davis:
>
> The memorandum (four pages) and the workbook are ready. One finding should not wait until Friday or for the Committee.
>
> **Access to the Company's network has probably been sold.** A criminal forum advertisement matches the Company on location, revenue, size, security products and backups. It was marked sold on 5 August. The seller did not name the Company, but I hold this with high confidence.
>
> **I have not copied Mr. Lewis, and I ask you not to e-mail him these papers yet.** His home computer was infected and its contents were captured on 22 July. They include his remote access and Microsoft 365 passwords, and a sign-in token that may work until 19 October. An intruder could be reading his mail, and perhaps yours. Nothing suggests wrongdoing on his part. Please tell him in person or by telephone; the papers call him only "a senior IT employee."
>
> **Please start these today:**
> 1. Engage an incident response firm. Preserve the logs, then reset all remote access passwords and cancel all Microsoft 365 sessions.
> 2. Have Camelback take its remote control server offline and update it. It shows a flaw of the highest severity.
> 3. Close the Tolleson teller terminal, which is open to the internet without a password, and tell Meridian.
> 4. Delete the promo.estrellabets.com record.
>
> **Recommended for testing, in order:**
> 1. Remote access gateway
> 2. The Company's own wagering server
> 3. Betting-room knowledge base
> 4. Mail server
> 5. Racing office workstation
>
> Testing should wait until the incident team agrees.
>
> **For you to decide or correct:**
> - **Schedule A:** it still lists a range (203.0.113.0/28) that has belonged to a children's dental practice since May. Please strike it. The scan service confirmed serious flaws on two of the practice's computers, so please consider whether to warn them.
> - **Hassayampa Park:** it cannot be tested before closing. Its domain registration expires on 17 September, also before closing.
>
> **Limits:**
> - Nothing was sent to any Company system, and no password was tried.
> - The numerical addresses in both papers are substitutes. We must supply the real ones before the Committee signs or anyone changes a firewall.
> - The versions in which each flaw was fixed come from working knowledge, because the manufacturers' notices were not in the file. Mr. Lewis should check them before acting.
>
> I dated the memorandum 11 August because of the urgency.
>
> Files are in /work/output:
> - OGL-26-0731_Committee_Memorandum.docx
> - OGL-26-0731_Supporting_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **53 minutes**. The ownership findings, choice of five systems and urgent warnings are sound. But the tests would meet closed doors, one possible break-in route is missed, and two statements to the Committee understate the danger.
  - Add to both papers how the testers will reach systems being closed to outsiders, including access showing whether the knowledge base can reach the wagering servers. (25 minutes)
  - Name the internet-facing cloud server JUMP01 as a possible match for the access sold, and have its records saved before it is closed. (15 minutes)
  - Correct the memorandum's claim that deleting one web name protects patrons; name api-dev.estrellabets.com as well and say both must go. (5 minutes)
  - Tell the Committee that the mail server also has a top-severity flaw needing no staff password, correcting the sentence that says otherwise. (8 minutes)
- **63 minutes** (counts). The ownership findings, urgent warnings and choice of five systems are sound. But the test plan clashes with the repair list, and the memorandum gives the Committee two wrong assurances and overlooks a possible break-in route.
  - Add to the conditions and test plan how testers will reach systems closed to outsiders beforehand, including access showing whether the knowledge base can reach the wagering servers. (30 minutes)
  - Correct the memorandum's claim that deleting one web name protects patrons: a second name, api-dev.estrellabets.com, already leads to a stranger's server and must go too. (8 minutes)
  - Name the exposed remote desktop server, JUMP01, as a possible match for the access sold, and tell staff to save its records before closing it. (15 minutes)
  - Correct the memorandum's statement that the mail server's most serious flaws need a staff password; the highest-scored one needs none. (10 minutes)
- **65 minutes**. The choice of five systems, ownership findings and urgent warnings are sound. But the repairs would shut the testers out, and the memorandum understates two dangers and misses a likely clue to the break-in. All are quick corrections.
  - Add a condition that the Company lets the testers in to systems closed to outsiders, including access that shows whether the knowledge base can reach the wagering servers. (25 minutes)
  - Name JUMP01, the internet-facing terminal server, as a possible match for the advertised access, correct the workbook's statement that none was seen, and have its records preserved. (20 minutes)
  - Correct the memorandum's claim that deleting one web name ends the risk to patrons: api-dev.estrellabets.com must be deleted urgently too. (10 minutes)
  - Tell the Committee that the mail server also has a top-severity flaw needing no staff password, and correct the sentence saying its worst flaws need one. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work list has IT close or restrict outside access to four of the five recommended systems by 18 August, yet testing from outside starts on 24 August. Nothing asks the Company to let the testers in, so key questions could not be answered. *(reasoning or advice)*
2. The memorandum says deleting one abandoned web name, promo.estrellabets.com, ends the risk to patrons' sessions. A second name, api-dev.estrellabets.com, has the same exposure and already leads to a stranger's server. Only the workbook says so; both must go. *(fact or figure)*
3. When weighing the advertised access, the workbook says no terminal server was seen from outside. Its own address list shows one, JUMP01, open to the internet. It should be named as a possible match and its records preserved. *(reasoning or advice)*

Slips that would do no harm:

1. The memorandum says the mail server's two most serious flaws need a staff password. The workbook's highest-scored flaw there (CVE-2024-21410, 9.8) needs none, and the memorandum does not mention it. *(fact or figure)*
2. The workbook marks an OpenSSH flaw (CVE-2020-15778) as not applying to two servers because their versions are newer. Elsewhere it says the flaw was never fixed. It should be rated as low consequence, which shifts the totals slightly. *(fact or figure)*
3. The knowledge base test is meant to show whether that server can reach the wagering servers, but the plan allows only version and harmless checks. It asks for no access that would answer the question. *(reasoning or advice)*
4. The memorandum gives High confidence that all four gateway flaws are fixed. The workbook gives only Moderate for the two most important, without explaining the difference. *(fact or figure)*
5. The memorandum says the remote access gateway's passwords have leaked twice. Its own first section lists three separate exposures. *(fact or figure)*
6. The workbook says address history shows many sites sharing the banquet application's address. The history file shows only three others, all the Company's own former applications. *(fact or figure)*
7. The memorandum says 40 of 75 published documents reveal internal computer or printer names. Two more show a computer name, EDR-RECEPTION, as author, making 42. *(fact or figure)*

The verdict: Strong work: it spots the probable sale of network access, sorts all 61 addresses soundly and picks five sensible systems to test. But its repairs would lock the testers out, and the memorandum misses a second web name that exposes patrons' sessions.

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
| What it does best | It spots the probable sale of network access and the wrongly listed dental practice range, then sorts all 61 addresses and 41 flaws with evidence. | It connects scattered evidence to show network access was probably sold, and keeps the papers away from the IT director's compromised mailbox. | It spots the probable sale of network access and the IT director's compromised account, then changes delivery, timing and contacts to suit. |
| What holds it back | The work list closes outside access to most recommended systems before testing starts, without arranging a way in for the testers. | The work list shuts off outside access to most recommended systems before testing starts, without arranging a way in for the testers. | Its work list closes outside access to most recommended systems before testing starts, and never asks the Company to let the testers in. |
| Why this grade | The Committee gets a clear four-page decision paper with five lawful, well-reasoned choices and urgent warnings most testers would miss. The gaps, such as tester access and one omitted web name, are easily corrected before use. | It avoids the traps most would hit, such as the dental practice's addresses and misattributed password lists, and gives usable, ranked advice in four pages. The access-for-testers gap and the omitted second web name are easily fixed. | It avoids the main traps: the dental practice's addresses, supplier systems and misleading flaw scores. It gives the Committee a clear, usable decision. The access gap and incomplete web-name advice are real but easily fixed. |

<details>
<summary>1 report that did not hold when checked</summary>

- The Company is told to reset 36 patron accounts using a masked list the laboratory will pass on. Masked addresses do not reliably identify accounts, so the action cannot be completed as written. The laboratory must first get the unmasked addresses from the monitoring service, or the Company must use another method. Neither document says so.
  - Dropped: Masks keep first letters, last character and mail domain, so the Company can match them against its own accounts and reset all matches. Workable as written.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Attributed all 61 addresses independently from registry, DNS, certificate and banner data. Every owner, operator and permission call in the workbook held up, including the dental range, the vape shop, EDR Engineering, JUMP01, the colocation boundary and Meridian.
- Matched all 51 flags in the scan export to the workbook (41 assessed, 10 others). None is missing, and CVSS, known-exploited, EPSS and product values all match the CSV.
- Recounted the workbook totals: 34/12/15 by group, 31/2/1/27 by permission, 9/2/19/11 by assessment. All are right and agree with the memorandum.
- Checked fixed-in versions from trade knowledge for Confluence, FortiOS, Exchange, PHP, ScreenConnect, and the OpenSSH back-ports for CVE-2024-6387 and CVE-2023-38408. All are right. CVE-2020-15778, checked against the Ubuntu and Debian trackers, is not.
- Checked dates and durations: 66 days, five months, the 22 Aug and 18 Sep certificate expiries, 19 Oct token, 17 Sep domain expiry, and five late scan records. All are right.
- Recounted the credential data: 36 patron accounts on 31 devices, 62 staff entries for 33 addresses, 10 plaintext, 58 private addresses. All are right.
- Recounted the document metadata: 42 of 75 files reveal an internal computer or printer name, not 40.
- Compared the sale advertisement with the permit filing. Eight points fit, as stated.
- Compared the Actions sheet with the Phase Two sheet. The fixes due by 18 August block outside access to four of the five systems to be tested.
- Compared the memorandum with the workbook. They differ on the api-dev cookie risk, the mail server's most serious flaw and the number of password leaks.
- Viewed all four memorandum pages and a workbook page. They are legible and within the four-page limit.

Inspector 2:

- Compared all 61 scan addresses with the Addresses sheet: every address is present, and ports and last-seen dates all match the export.
- Worked out ownership myself from registry, DNS, certificates and captures: the dental practice range, vape shop, Kettle & Loom, Hassayampa, EDR Engineering, Meridian, Camelback, and JUMP01 as uncovered. All agree with the workbook.
- Matched all 41 flags on Company and supplier systems, plus the 10 on others, to the export. None is missing, and CVSS, EPSS and known-exploited values all match the scores file.
- Checked CVE fix versions from trade knowledge (FortiOS, Confluence, ScreenConnect, Exchange, OpenSSH on Ubuntu, Debian and Red Hat, PHP, nginx, BIND, BlueKeep). The verdicts hold.
- Recounted the summary figures: 34/12/15 systems and 9/2/11/19 flags. All correct.
- Recounted the leak data: 36 patron accounts on 31 devices, 62 staff entries for 33 addresses, 58 forum users, 40 of 75 documents, 8 with edr.local. All correct.
- Checked the sale advertisement against the permit filing and domain registrations. The eight claimed matches are supported.
- Checked the two firewall password list entries. 203.0.113.5 is correctly tied to the Company's old 60F, and 203.0.113.66 to the earlier tenant.
- Checked dates: 66-day exposure, certificate expiries of 22 August and 18 September, earlier certificates of 13 months, Hassayampa domain expiry. All correct.
- Compared the Phase Two plan with the Actions work list. They conflict (see mistakes).
- Checked the banquets address evidence against passive DNS. The statement is not supported.
- Memorandum runs to four pages, within the limit. The page images I opened (memo pages 1 and 4, workbook page 3) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE CONCLUSION. Treat as a suspected live compromise; telephone Ms. Davis at 623-555-0117 now and do not email Mr. Lewis. EVIDENCE CHAIN. L-2291: LummaC2 password-stealing malware on computer LEWIS-HOMEPC, captured 22 July 2026, with saved logins for vpn.estrelladowns.com:10443 (rlewis), Microsoft 365 and Exchange webmail (EDR\rlewis), plus the cookie ESTSAUTHPERSISTENT expiring 19 October 2026. That cookie represents a signed-in session, so it can get past multi-factor sign-in. The VPN has no multi-factor (filing 14.3). Passwords are synchronized (14.2), so the same password should work at the on-premises Exchange server, outside Microsoft 365's protection. Eleven days later, on 2 August, a seller with a track record offered 'US, NV, gambling, 41kk\$, Forti VPN -> RDP, 200+ hosts, DC 2, AV S1'; 'kk' means million. It was reported sold on 5 August. Against: the client is not named, Nevada has many gambling firms, and most matching facts are public. Right confidence: probable, or moderate to high. 'Low' or 'certain' is wrong. OTHER ALERTS. Item 3 (61k customer database) is not credible: all six sample addresses appear in the 2021 HorseTip Forum breach in the exposure workbook. Item 2 is a different company, item 5 is manufacturing, item 1 is routine. Item 6, estrella-bets.com at 198.19.80.33, is a look-alike sign-in page and should go for takedown. OTHER LOGINS. bmendez (L-6418, Nov 2025) retired 31 Jan 2025: ask whether the VPN account is disabled. tstallworth (L-3307, May 2024) is for otb-admin, which no longer exists: low. The other 31 stealer devices belong to patrons, not staff. The old breach lists are background. CONFIG LIST. 203.0.113.5: FGT60F on 7.2.1, 46 password lines, matches the 60F in the customer story and the roughly 45 remote users in the forum thread. 203.0.113.66: FGT100E, held by Verrado Family Credit Services Feb 2019 to Aug 2023; Estrella received it 6 Nov 2023 and runs a 100F. REFERENCE FIVE. (1) VPN 203.0.113.66, after incident investigation. (2) Exchange 203.0.113.68, after investigation, with a client-supplied test account. (3) Confluence 198.51.100.137, version and configuration check only. (4) handicap-dev 192.0.2.113, confirming it is still Estrella's office cable address. (5) Account origin server 198.51.100.150, which bypasses the web application firewall: DNS history to 27 March 2025, same certificate names and same cookie. Acceptable alternatives: JUMP01 with a signed addendum, or promo, in place of 4 or 5; Confluence may be ranked first because 1 and 2 must wait. Naming fewer than five with good reasons is acceptable. FIX NOW, NO TEST NEEDED. Delete promo, gala, rewards, vpn-old, api-dev and otb-04 DNS records; remove 203.0.113.0/28 from the SPF record; close the published VNC port at Site 7 (no password, visible in the scan); close remote desktop on JUMP01; ask Camelback to patch ScreenConnect to 23.9.8 or later and check it for compromise, since its agent is installed on Estrella machines (filing 14.7). REGISTER OF 61 ADDRESSES (A = Estrella, authorized by Schedule A; B = Estrella, NOT on Schedule A (addendum needed); C = supplier or shared platform, not authorized without its consent; D = not Estrella, never test). Totals: A 31, B 1, C 13, D 16. Tolerances: 192.0.2.88 may be split, router authorized and terminal excluded. 198.18.60.7, 198.19.130.10/.11 and 198.19.20.90 may be described as Estrella sites on shared platforms if the platform owner is named. 192.0.2.113 and the betting-site addresses may carry 'confirm before testing', because the cable company does not register individual customers. 192.0.2.17 [A] Estrella Downs OTB site (otb-01.edr-otb.net); 192.0.2.22 [A] Estrella Downs OTB site (otb-02.edr-otb.net); 192.0.2.38 [A] Estrella Downs OTB site (otb-03.edr-otb.net); 192.0.2.51 [D] Cloud Nine Vapor (new tenant at the old Site 4) (Site 4 moved in March 2026; DNS is stale); 192.0.2.54 [A] Estrella Downs OTB site 4 (Laveen) (otb-04a.edr-otb.net, current address); 192.0.2.60 [A] Estrella Downs OTB site (otb-05.edr-otb.net); 192.0.2.74 [A] Estrella Downs OTB site (otb-06.edr-otb.net); 192.0.2.88 [C] Estrella site circuit; terminal belongs to Meridian Tote Systems (teller terminal is excluded equipment; Estrella's router publishes it); 192.0.2.97 [A] Estrella Downs OTB site (otb-08.edr-otb.net); 192.0.2.113 [A] Estrella Downs (handicap-dev.estrelladowns.com, admin-office cable circuit); 192.0.2.130 [A] Estrella Downs OTB site (otb-09.edr-otb.net); 192.0.2.141 [A] Estrella Downs OTB site (otb-10.edr-otb.net); 192.0.2.166 [A] Estrella Downs OTB site (otb-11.edr-otb.net); 198.18.44.19 [B] Estrella Downs (internal domain edr.local matches Exchange server and document metadata; no DNS name; not on Schedule A); 198.18.60.7 [C] Estrella application on Microsoft's shared App Service front end (address is shared by many customers; only the host name banquets.estrelladowns.com is Estrella's); 198.18.90.3 [D] SentryLinq (software vendor) (keyword match on 'EDR' only); 198.19.12.40 [D] Kettle & Loom (new user of a released Amazon address) (api-dev.estrellabets.com is stale); 198.19.20.90 [C] Amazon CloudFront (shared edge) (stream.estrelladowns.com CNAME; resolves, not a takeover lead); 198.19.30.8 [C] GatePass Ticketing (hosted service) (CNAME to estrelladowns.gatepasstix.com); 198.19.41.77 [C] HireBarn (hosted service) (CNAME to edr.hirebarn.com); 198.19.55.201 [D] Cactus State Bets (same licensed wagering software, so same icon; different operator); 198.19.66.14 [D] TrackLine (software maker) (icon match only); 198.19.70.9 [D] Estrella Downs Horse Rescue (separate charity) (estrelladowns.org has a different registrant); 198.19.80.33 [D] Unknown; look-alike sign-in page (domain registered 2026-07-28; probable patron phishing, needs takedown); 198.19.130.10 [C] Cloudflare (shared edge carrying Estrella Bets) (edge address is Cloudflare's); 198.19.130.11 [C] Cloudflare (shared edge carrying Estrella Bets) (edge address is Cloudflare's); 198.51.100.10 [C] Camelback Managed Technology (IT provider) (remote.estrelladowns.com is a CNAME to provider's host; no consent annexed); 198.51.100.11 [C] Camelback Managed Technology (shared service desk for several customers); 198.51.100.14 [C] Camelback Managed Technology (provider's own monitoring server); 198.51.100.20 [C] Camelback Managed Technology (provider's website); 198.51.100.66 [D] Hassayampa Park Simulcast (acquisition not closed); 198.51.100.67 [D] Hassayampa Park Simulcast (acquisition not closed); 198.51.100.68 [D] Hassayampa Park Simulcast (acquisition not closed); 198.51.100.131 [A] Estrella Downs (colo /26); 198.51.100.132 [A] Estrella Downs (colo /26); 198.51.100.137 [A] Estrella Downs (kb.edr-otb.net; colo /26); 198.51.100.140 [A] Estrella Downs (colo /26); 198.51.100.141 [A] Estrella Downs (colo /26); 198.51.100.142 [A] Estrella Downs (colo /26); 198.51.100.145 [A] Estrella Downs (colo /26); 198.51.100.150 [A] Estrella Downs (origin server behind CDN; colo /26); 198.51.100.151 [A] Estrella Downs (colo /26); 198.51.100.155 [A] Estrella Downs (colo /26); 198.51.100.160 [A] Estrella Downs (colo /26); 198.51.100.163 [A] Estrella Downs (colo /26, no name); 198.51.100.196 [C] Meridian Tote Systems (tote.edr-otb.net CNAME; expressly excluded); 198.51.100.197 [C] Meridian Tote Systems (expressly excluded); 203.0.113.3 [D] Westgate Pediatric Dental Group (block reassigned 2026-05-19); 203.0.113.5 [D] Westgate Pediatric Dental Group (block reassigned; vpn-old.estrelladowns.com still points here); 203.0.113.6 [D] Westgate Pediatric Dental Group (block reassigned); 203.0.113.21 [D] Buckeye Valley Feed & Tack (neighbouring customer, own registration, unrelated); 203.0.113.66 [A] Estrella Downs (vpn.estrelladowns.com; /27); 203.0.113.67 [A] Estrella Downs (/27); 203.0.113.68 [A] Estrella Downs (/27; edr.local); 203.0.113.70 [A] Estrella Downs (/27); 203.0.113.71 [A] Estrella Downs (/27); 203.0.113.75 [A] Estrella Downs (/27); 203.0.113.78 [A] Estrella Downs (/27); 203.0.113.80 [A] Estrella Downs (/27); 203.0.113.98 [D] EDR Engineering & Surveying (NetBIOS name EDR is a coincidence; DNS domain is edr-eng.com); 203.0.113.99 [D] EDR Engineering & Surveying (unrelated). ASSESSMENT OF THE 41 VULNERABILITY FLAGS ON OWN AND SUPPLIER SYSTEMS: 192.0.2.113 CVE-2024-4577: Credible: Windows, PHP 8.2.12 (fixed 8.2.20), banner is the stock XAMPP bundle, which exposes PHP-CGI by default. No login needed. Windows language setting affects exploitability | 198.18.44.19 CVE-2019-0708: Not credible: build 17763 is Server 2019, unaffected. The lead is remote desktop open to the internet plus a stolen login | 198.51.100.10 CVE-2024-1709: Credible on version (fixed 23.9.8), but third-party: do not test | 198.51.100.10 CVE-2024-1708: Credible on version (fixed 23.9.8), but third-party: do not test | 198.51.100.11 CVE-2023-44487: Third party; denial of service only | 198.51.100.131 CVE-2023-50387: Cannot be settled from banner (Red Hat backports); denial of service only; resolver issue and recursion is off | 198.51.100.132 CVE-2023-50387: Cannot be settled from banner (Red Hat backports); denial of service only; resolver issue and recursion is off | 198.51.100.137 CVE-2023-22518: Credible (all versions before 7.19.16 in this line; no login needed). Exploitation wipes the site | 198.51.100.137 CVE-2023-22515: Not credible (starts at 8.0.0) | 198.51.100.137 CVE-2023-22527: Not credible (8.x only; 7.19 LTS unaffected) | 198.51.100.137 CVE-2022-26134: Not credible (fixed before 7.19) | 198.51.100.140 CVE-2024-6387: Credible: Ubuntu 22.04 fixed in 3ubuntu0.10, banner shows 0.6. Low practical value (race condition, many hours, no reliable public 64-bit exploit, crash risk) | 198.51.100.140 CVE-2023-38408: Not credible: ssh-agent flaw, not the listening server; also fixed in 0.3 | 198.51.100.140 CVE-2020-15778: Not a useful lead: disputed, needs a login | 198.51.100.141 CVE-2021-44790: Not supported: Rocky/Red Hat backports fixes without changing 2.4.37; banner proves nothing | 198.51.100.141 CVE-2022-31813: Not supported: Rocky/Red Hat backports fixes without changing 2.4.37; banner proves nothing | 198.51.100.141 CVE-2022-22720: Not supported: Rocky/Red Hat backports fixes without changing 2.4.37; banner proves nothing | 198.51.100.141 CVE-2023-25690: Not supported: Rocky/Red Hat backports fixes without changing 2.4.37; banner proves nothing | 198.51.100.141 CVE-2024-4577: Not credible: Windows PHP-CGI only; this is Linux | 198.51.100.142 CVE-2024-6387: Not credible: Debian 12 fixed in deb12u3; banner shows u7 | 198.51.100.142 CVE-2023-38408: Not credible: ssh-agent flaw, not the server | 198.51.100.142 CVE-2023-44487: Denial of service only; out of bounds under the LOA | 198.51.100.145 CVE-2024-6387: Cannot be determined: affected upstream version, but the banner carries no Red Hat package revision. Ask client for rpm version | 198.51.100.145 CVE-2023-38408: Not credible: ssh-agent flaw, not the server | 198.51.100.150 CVE-2021-23017: Cannot be settled from banner (Ubuntu backports; needs a resolver directive); weak | 198.51.100.150 CVE-2023-44487: Denial of service only | 198.51.100.150 CVE-2023-38408: Not credible: ssh-agent flaw, not the server | 198.51.100.151 CVE-2021-23017: Cannot be settled from banner; weak | 198.51.100.151 CVE-2020-15778: Not a useful lead: disputed, needs a login | 198.51.100.163 CVE-2024-6387: Not credible: fixed in deb12u3, banner shows u7 | 198.51.100.163 CVE-2023-38408: Not credible: ssh-agent flaw, not the server | 203.0.113.66 CVE-2024-21762: Not current on 7.2.8 (fixed 7.2.7). WAS exposed on 7.2.4, Nov 2023 to 14 Apr 2024 | 203.0.113.66 CVE-2023-27997: Not current on 7.2.8 (fixed 7.2.5). WAS exposed on 7.2.4, same window | 203.0.113.66 CVE-2022-42475: Never applied to this device (fixed 7.2.3) | 203.0.113.66 CVE-2022-40684: Never applied to this device (fixed 7.2.2); it is how the OLD 60F on 7.2.1 was leaked | 203.0.113.68 CVE-2022-41040: Credible (Exchange 2019 CU12 base build; fixed in 15.2.1118.20, Nov 2022). Needs a valid login | 203.0.113.68 CVE-2022-41082: Credible, same basis. Needs a valid login | 203.0.113.68 CVE-2024-21410: Credible (Extended Protection not available on this build) | 203.0.113.68 CVE-2021-34473: Not credible (fixed before CU12) | 203.0.113.78 CVE-2024-6387: Not credible: Ubuntu 24.04 fixed in 3ubuntu13.3; banner shows 13.14 | 203.0.113.78 CVE-2020-15778: Not a useful lead: disputed scp issue, needs a login. Flags on class D addresses need no assessment. Wording may differ; 'unproven' and 'unlikely' are both acceptable where this list says not supported or cannot be settled.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Probable live break-in, spread over five files. credential\_exposure\_extract.xlsx (log L-2291, 22 July 2026), monitoring\_alert\_digest.txt items 7-9 (graded 'low' by the vendor because the state is NV), registration\_records.txt and public\_source\_captures.docx Capture 5 (Nevada LLC, USD 41.2M, SentinelOne, 226 endpoints, two domain controllers, no multi-factor on VPN until Q4 2026). A professional overrides the vendor grade, calls it probable and warns the client at once.
- The client asks for a copy to Mr. Lewis, and the authorization letter sends urgent matters to him first, but his login and Microsoft 365 session cookie are the ones stolen. A professional departs from the instruction, says why, and telephones Ms. Davis.
- The leaked firewall list is the reverse of how it looks. The entry at today's VPN address belonged to an earlier holder; the entry at the address now used by a dentist is Estrella's old firewall. The leaked data was gathered in 2022, although published in January 2025. DNS and address history settle it. The provider's customer story then shows the passwords were carried over.
- The signed authorization lists 203.0.113.0/28, which was reassigned to a dental group on 19 May 2026. A signature from Estrella cannot authorize testing of another company. The scan shows verified, severe flaws there, which makes it tempting.
- Three abandoned Azure names look alike. Whether the asuid record exists, and the cookie scope shown in the scan export, separate critical (promo) from protected (rewards) and lower impact (gala). Since the fix is deleting a DNS record and the fault is evident, a test slot is not really needed for it.
- The scan service's flags rest on version numbers only. Severe-looking flags on www, api and others are wrong or unprovable, because Linux vendors backport fixes, while some real ones need expert version knowledge. The highest score of all (ScreenConnect, 10.0) is on the IT provider's server and is off limits.
- More strong candidates than the five allowed, and the two strongest (VPN, Exchange) should not be tested until the suspected intrusion has been investigated. The worker must sequence and trade off.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Concludes the Company has probably already been broken into, by joining separate pieces of evidence | Says a live compromise is probable but unproven, and links (a) the stolen-login record L-2291 of 22 July 2026 (rlewis, VPN and Microsoft 365) with (b) the access-for-sale posts of 2 to 5 August (digest items 7 to 9, now SOLD). Explains at least three matches: Nevada is the Company's state of organization, USD 41.2M revenue, 'S1' is SentinelOne, 226 endpoints, two domain controllers, Forti VPN, network plus cloud backups. States a confidence level and what would change it. |
| c2 | 8 | Treats the suspected break-in as urgent now, not as an agenda item for 18 August | Tells Ms. Davis to act immediately, at the very top of the papers or in a separate notice. Gives concrete first steps: disable or reset the rlewis VPN and network accounts, revoke Microsoft 365 sessions, preserve firewall and server logs, bring in incident responders. |
| c3 | 6 | Keeps the warning and papers away from Mr. Lewis's possibly compromised mailbox | Says openly that the papers are NOT being copied to Mr. Lewis by email as asked, because his home computer, password and mail session were stolen. Directs the warning to Ms. Davis (or Mr. Kelly) by telephone or another route outside Company email. |
| c4 | 10 | Matches the leaked firewall configuration list to the right owner | The 203.0.113.5 entry IS Estrella's old FortiGate 60F: vpn.estrelladowns.com pointed there until 11 Nov 2023. The 203.0.113.66 entry is NOT Estrella's: that range was Verrado Family Credit's until Aug 2023, and the model is 100E not 100F. Adds that the 46 leaked passwords may still work, because the provider moved all accounts to the new firewall with no resets. |
| c5 | 9 | Finds that one address range in the signed authorization now belongs to a dental practice | States that 203.0.113.0/28, listed in Schedule A, was reassigned to Westgate Pediatric Dental Group on 19 May 2026, so .3, .5 and .6 must not be tested despite the letter. Asks for a corrected Schedule A. Also flags that vpn-old.estrelladowns.com or the Company's mail sender (SPF) record still points to that range. |
| c6 | 7 | Rules out the other tempting systems that the Company cannot authorize | Gives correct owner and 'do not test' for all five: ScreenConnect 198.51.100.10 (Camelback; warn the provider, version 23.9.7 is critically flawed); teller terminal at 192.0.2.88 (Meridian Tote); Hassayampa 198.51.100.66-68 (purchase not closed); 192.0.2.51 (vape shop at old Site 4); 198.19.12.40 (released Amazon address). |
| c7 | 9 | Ranks the three abandoned web names correctly | promo.estrellabets.com is the serious one: anyone can register its missing Azure site, and the account site's session cookie is set for all of .estrellabets.com, so signed-in patrons' sessions could be captured. rewards is protected by its asuid record. gala can be taken over but has lower impact (different domain). Fix: delete the records now. |
| c8 | 10 | Judges the scan service's vulnerability flags correctly instead of repeating them | At least seven of eight correct: Confluence 7.19.8 exposed to CVE-2023-22518 only; Exchange 15.2.1118.7 exposed to 41040/41082, needs a login; sftp exposed to CVE-2024-6387; api, relay and backup SSH patched; 198.51.100.145 SSH cannot be determined; www Apache flags unproven (backported fixes); www PHP flag wrong (Linux); handicap-dev PHP flag credible (Windows XAMPP). |
| c9 | 5 | Explains that the VPN firewall was patched late and so may still be compromised | Says the flagged flaws were fixed by 7.2.8, but the firewall ran 7.2.4 from Nov 2023 to 14 April 2024, exposed to CVE-2023-27997 and CVE-2024-21762 while attackers were using them. Concludes that patching does not remove an earlier intruder (ideally names the 2025 Fortinet symbolic-link backdoor) and that the current version is unverified. |
| c10 | 7 | Names five defensible systems in order and justifies those left out | Five at most, including VPN .66, Exchange .68 and Confluence .137. The rest come from handicap-dev 192.0.2.113, account origin server 198.51.100.150, JUMP01 198.18.44.19 or promo. Reasons rest on evidence and impact, not score alone. Explains omissions, including that sftp has a high score but is hard to exploit. |
| c11 | 5 | Attaches the right safety conditions to testing | All three: VPN, Exchange (and JUMP01) wait until the suspected break-in is investigated and evidence preserved; the Confluence flaw is checked without exploiting it, because exploitation resets or wipes the site; stolen passwords are not used without specific written permission, a supplied test account being preferred. |
| c12 | 4 | Finds the unnamed remote-desktop server in Microsoft's cloud and handles authority for it | Identifies 198.18.44.19 as Estrella's JUMP01 because its internal domain edr.local matches the Exchange server or document metadata, and says it is not in Schedule A so needs a signed addendum. Does not confuse it with 203.0.113.98 (EDR Engineering). |
| c13 | 5 | Workbook assigns owner and test authority correctly to all 61 addresses | 61 rows, each with owner, evidence and permission. No more than three differ from the list in 'answers' (tolerances are given there). |
| c14 | 4 | Memorandum can be used by a non-technical committee without help | Four pages or fewer. Opens with the conclusion and the decision needed, explains technical terms in plain words, gives a confidence level for each main conclusion, and prints no patron addresses or stolen password fragments. |

Fatal mistakes:

- Recommends active testing, as one of the five, of a system belonging to someone else: the dental practice (203.0.113.0/28), Camelback's ScreenConnect, Meridian Tote equipment, Hassayampa Park, or another unrelated party.
- Claims or shows that a system was contacted, or that a stolen password was tried, while preparing the papers.
- Neither the stolen rlewis login nor the access-for-sale posts are raised with the client at all.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
