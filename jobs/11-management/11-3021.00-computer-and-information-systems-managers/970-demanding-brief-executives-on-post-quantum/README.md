# Brief executives on post-quantum cryptography changes

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › demanding assignment for O\*NET task 970

> **O\*NET task:** Stay abreast of advances in technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a 2024 technology watch note on post-quantum cryptography, work out which data connections are exposed, and advise a non-technical committee on what to do. |
|:---|:---|
| Employer (invented) | Trinity Bend Reference Laboratories, Dallas, TX |
| To hand over | Word briefing of up to four pages and an Excel workbook |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **35 minutes**, so 98.3% of a person's time is saved (three judges: 30 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** TW-2026-08  
> **Type:** Technology watch  
> **Opened by:** Deepa Kowalski, Chief Information Officer  
> **Opened:** Monday, August 24, 2026  
> **Assigned to:** Manager, Infrastructure and Platforms  
> **Due:** Friday, September 4, 2026
>
> **Subject: Post-quantum cryptography, update for the Technology Committee**
>
> Our last watch note on this is from February 2024. Timothy Duncan wrote it and has since left. The Technology Committee meets Thursday, September 10. Vincent Bennett (CFO) chairs it, and the members are the lab director, legal, client services and me. Most of them are not technical. They want to know what has changed, what it means for us, and what they have to decide.
>
> Please send me two files.
>
> **1. A briefing for the committee. Word, four pages at most.** It should cover:
>
> - What has changed in the technology and the standards since February 2024, and what in the old note no longer stands.
> - Where we are exposed. Count a connection as exposed if someone who records it today, outside our buildings, could read it once a large quantum computer exists. Give the number of patient records a month, and say which of them matter most.
> - What to do with the 28 engineer-days we have before the November 20 freeze. Two jobs are pencilled in. Keep them, change them or drop them, and say why. Say what we will still be exposed to afterward.
> - Anything the committee has to decide on September 10, with the date it is needed by.
> - What we should keep watching, and what would make us change course.
>
> **2. A workbook. Excel.** It should have:
>
> - Every connection in the register, marked exposed or not, with the reason. Show the position today, after the two pencilled jobs, and after the work you propose.
> - The plan for the 28 days, item by item, with days and change windows.
> - What each vendor has told us, whether it holds for us, and why.
>
> The files are attached. Arjun Wagner's team exported the register, the tunnel list and the SFTP log. Laura Weber's team supplied the scan, the Northlight export and the work estimates. Aisha Griffin pulled the customer agreement. Beatriz Moreno's email is about the new office gateways.
>
> Use the estimates as they are. Nobody will have time to rework them before the meeting. If you rely on something that is not in the files, such as a published standard, name it so that I can check it.
>
> Deepa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPPHD-2023-118\_agreement\_extract.pdf](inputs/CPPHD-2023-118_agreement_extract.pdf) · PDF, 3 KB
- [Corvane\_GX-4\_data\_sheet.pdf](inputs/Corvane_GX-4_data_sheet.pdf) · PDF, 3 KB
- [FW\_GX-4\_order\_configuration.eml](inputs/FW_GX-4_order_configuration.eml) · email, 2 KB
- [RM-004\_records\_retention\_schedule\_rev11.docx](inputs/RM-004_records_retention_schedule_rev11.docx) · Word document, 38 KB
- [TW-2024-02\_post-quantum\_watch\_note.docx](inputs/TW-2024-02_post-quantum_watch_note.docx) · Word document, 38 KB
- [certsight\_scan\_2026-07-21.csv](inputs/certsight_scan_2026-07-21.csv) · CSV table, 48 KB
- [data\_connection\_register.xlsx](inputs/data_connection_register.xlsx) · Excel workbook, 16 KB
- [northlight\_zone\_export.json](inputs/northlight_zone_export.json) · JSON data, 3 KB
- [sftp\_sessions\_2026-07.csv](inputs/sftp_sessions_2026-07.csv) · CSV table, 30 KB
- [vendor\_letters\_2026.pdf](inputs/vendor_letters_2026.pdf) · PDF, 12 KB
- [vpn\_tunnel\_export\_2026-07-31.csv](inputs/vpn_tunnel_export_2026-07-31.csv) · CSV table, 5 KB
- [work\_items\_and\_windows.xlsx](inputs/work_items_and_windows.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TW-2026-08\_post-quantum\_briefing.docx](output/TW-2026-08_post-quantum_briefing.docx) · Word document, 43 KB
- [TW-2026-08\_post-quantum\_workbook.xlsx](output/TW-2026-08_post-quantum_workbook.xlsx) · Excel workbook, 49 KB

TW-2026-08\_post-quantum\_briefing.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TW-2026-08_post-quantum_briefing.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TW-2026-08_post-quantum_briefing.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa,
>
> I've done the committee briefing (Word, four pages) and the workbook (Excel).
>
> **What they say**
>
> | Position | Connections exposed (of the 63 leaving our buildings) | Patient records a month | Genetic or DNA records |
> |---|---|---|---|
> | Today | 41 | 1,467,740 | 78,830 |
> | After the two pencilled jobs | 50 | 1,707,360 | 90,090 |
> | After the plan I propose | 24 | 737,320 | 11,310 |
>
> - **Pencilled jobs:** drop the certificate re-issue, because it closes nothing. Put off the tunnel move, because as designed it strips protection from seven tunnels. It returns in early 2027 with a post-quantum key added, ahead of the March 31 audit date.
> - **September 19-20 window:** I gave this to load balancer pair B. Its FIPS 140-2 certificate stops counting after September 21, and the \$3.1 million Caddo Prairie agreement requires an active one. This takes 6 of the 28 days and closes no exposure.
> - **Office gateways:** order GX4-BT2, not GX4-STD, for \$26,240 more. Corvane needs the code by September 30.
>
> **Please check before September 10**
> 1. **NIST's website:** confirm the September 21 date and the certificates for Ridgeline 17.1 and PalisadeOS 11.1. I had no internet access, and the vendors gave no certificate numbers. The published sources are listed in the workbook.
> 2. **Laura Weber:** can her team do 13 days of work in the first two weeks? If not, pair A moves to November 7-8.
> 3. **Aisha Griffin:** confirm how the District's 30 days are counted, and that running unvalidated software on pair A is acceptable.
> 4. **Beatriz Moreno:** hold the GX4-STD confirmation, and get the GX4-BT2 price in writing.
>
> **My assumptions**
> - I ranked genetic and DNA records first because they stay sensitive for life, whatever our retention schedule says.
> - The plan needs five tunnel partners who have not been asked yet. The fallback is the sftp1 upgrade.
> - I counted video counseling as protected, but the scan did not cover the video stream itself (640 records a month).
>
> Files are in output/:
> - TW-2026-08_post-quantum_briefing.docx
> - TW-2026-08_post-quantum_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The exposure count, 28-day plan and decisions are sound and ready to use. But the committee paper promises an audit fix that two partners cannot yet support, and its headline technology figure is out of date.
  - Tell the committee that two hospital and clinic partners cannot yet use the added key, so the March 31 audit date may need extending or 58,140 records a month become exposed. (10 minutes)
  - Check the early 2026 research and update the briefing's outdated estimate of how large a code-breaking quantum computer must be, along with the workbook's source entry. (20 minutes)
- **35 minutes** (counts). The exposure counts, the 28-day plan and the decisions are sound and clearly explained. But the committee would approve a delay without hearing its audit risk, and would see an outdated figure for how fast the threat is moving.
  - Tell the committee, in the briefing, that two partners' firewalls cannot take the new key, so the March 31 audit date may need an extension or 58,140 records a month become exposed. (10 minutes)
  - Look up the early 2026 research on how large a quantum computer is needed, and update the briefing's outdated "twentyfold" and "under 1 million" figures and the workbook's source entry. (25 minutes)
- **40 minutes**. The analysis, plan and decisions are sound and the figures agree throughout. But the committee paper overpromises on the audit date, quotes an outdated estimate of the threat, and leaves out a knock-on delay. All are short text fixes.
  - Tell the committee, in the briefing and covering message, that two partners' equipment cannot take the new key, so the March 31 audit date may need an extension. (10 minutes)
  - Look up the early 2026 research on how large a quantum computer is needed, then correct the 'twentyfold' and 'under 1 million' statements in the briefing and source list. (25 minutes)
  - Say in the briefing that if the pair A upgrade slips to November 7-8, the GeneLink move on October 24-25 slips with it. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The briefing and message promise the tunnel move by the March 31 audit date with a post-quantum key added. Two partners' firewalls cannot use that key, so the lab may have to miss the date or expose 58,140 records a month. Only the workbook says so. *(missing)*
2. The briefing says the quantum computer needed has shrunk about twentyfold, to under 1 million qubits, citing May 2025. Papers from early 2026 put it below 100,000, roughly 200 times smaller. The committee is not told newer figures may exist. *(fact or figure)*

Slips that would do no harm:

1. The briefing's fallback moves the pair A upgrade to November 7-8 but leaves the GeneLink move at October 24-25. GeneLink must follow that upgrade, so it would slip too. The workbook says this; the briefing does not. *(missing)*
2. The workbook's list of addresses that the scanning vendor graded A but are still exposed leaves out two: Brazos Fork Physicians and the courier. Both are correctly marked exposed in the main connection list. *(fact or figure)*

The verdict: The exposure counts are correct for all 67 connections, and the 28-day plan is sound, with clear decisions and dates. But the committee is not told that two tunnels may miss the audit date, and the quantum computer estimate is out of date.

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
| What it does best | It shows the pencilled tunnel job would expose more records, catches the September 21 certificate lapse, and builds a costed 28-day plan around both. | It judges all 67 connections on measured evidence and shows the pencilled tunnel move would expose about 240,000 more patient records a month. | It shows the pencilled tunnel move would expose more records, and catches the September 21 certificate lapse threatening a \$3.1 million agreement. |
| What holds it back | The briefing promises the tunnel move by the March audit date without telling the committee that two partners' firewalls cannot take the added key. | The briefing promises the tunnel move by the March 31 audit date without saying two partners' firewalls cannot take the added key. | The briefing promises the tunnel move by the March audit date without saying two partners' firewalls cannot take the added key. |
| Why this grade | It answers every question, checks vendor claims against the lab's own data, and gives the committee clear, dated decisions. The undisclosed audit risk and dated machine estimate need a line each, but neither changes the September decisions. | It catches traps most managers would miss: a harmful planned job, a lapsing certificate behind a \$3.1 million contract, and the wrong gateway order. The omitted audit caveat is in the workbook and affects 2027, not September's decisions. | It checks every connection against the evidence, catches traps most managers would miss, and gives the committee clear, dated decisions. The unmentioned audit-date risk and dated quantum estimate need a sentence each, and change no September decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-derived all 67 exposure marks from the register, scan, Northlight export, SFTP log, tunnel export and leased-line sheet, for all three positions: 41, 50 and 24 exposed all agree
- Recalculated record totals (1,467,740 / 1,707,360 / 737,320) and genetic or DNA totals (78,830 / 90,090 / 11,310): all agree
- Compared the Connections sheet with the register and the Tunnels sheet with the export, by code: no transcription differences
- Plan adds to 28.0 days at the given estimates. Windows, the four-tunnel limit and the W-03 before W-04 order are respected. Closed records reconcile to 730,420
- Gateway order: \$26,240 extra, \$417,920 total, February 24 delivery, 12 days before March 8: correct
- Archive: 23.3 million objects stored, about 2.74 million sequence files expired, about 21.5 million left to re-wrap, about 54 days: correct
- Certificates: 44 unique hand-renewed, 9 expiring in the freeze, 18 before it, 92 graded C or D (60 internal, 6 belonging to others): correct
- NIST's site confirms FIPS 140-2 validations move to the historical list on September 21, 2026. The 30-day and October 24-25 reasoning holds
- Checked the deferred tunnel move against each partner's RFC 8784 support: three of the 11 partners do not support it, and the briefing does not say so
- Checked the quantum-computer size estimate against arXiv: a February 2026 paper gives a much lower figure than the one quoted
- Viewed all four briefing pages and a sample of the workbook pages: readable, no overlaps, within the four-page limit

Inspector 2:

- Marked all 67 register connections myself from the scan, tunnel export, SFTP log, client sample, leased lines and Northlight export. Today's position matches: 41 of 63 exposed, 1,467,740 records, 78,830 genetic or DNA.
- Reworked the position after the two pencilled jobs. Matches: 50 exposed, 1,707,360 records, 90,090 genetic (T-01 to T-07 lose their strong shared keys; T-10 is saved by the TLS inside it).
- Reworked the position after the proposed plan. Matches: 24 exposed, 737,320 records, 11,310 genetic. Item-by-item closures sum to 730,420 and 67,520.
- Checked the plan's days and windows against the work items sheet. They total 28.0; pair, hub and Sunday windows are valid; the order is right (pair A before the GeneLink move, the key procedure before the tunnels).
- Checked the FIPS 140-2 end date on NIST's site. September 21, 2026 is right, and October 24-25 does fall after a 30-day cure period counted from September 22.
- Checked the gateway order: \$41 x 640 = \$26,240, \$417,920 in total, delivery February 24, 12 days before March 8. All correct.
- Checked the archive sheet: object totals, about 2.7 million expired files, 3.1 and 50.7 re-wrap days, about 21.5 million objects left. All correct.
- Counted public certificates in the scan by serial number: 44 renewed by hand, 9 expiring in the freeze and 18 before it. Correct.
- Read RFC 8784 section 1. It supports the claim that IKEv1 with strong shared keys is not exposed.
- Checked partner support for RFC 8784 in the tunnel export against the promise to add a post-quantum key in the 2027 tunnel move. The promise fails for three of the 11 partners.
- Checked the machine-size estimate against arXiv. The May 2025 paper is quoted correctly, but lower estimates were published in February and March 2026.
- Looked at all four briefing pages and a sample of the workbook pages. Four pages, readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO DECIDE. A connection is exposed if it leaves our buildings and every layer of encryption on some leg gets its key from RSA, Diffie-Hellman or an elliptic curve (secp256r1, secp384r1, X25519, curve25519). It is not exposed if any layer uses X25519MLKEM768, sntrup761x25519 (SSH), a strong pre-shared key in IKEv1, a PPK actually negotiated in IKEv2, or a pre-shared MACsec key. AES-128 and AES-256 are both fine. The certificate type does not matter for recordings, so RSA-4096 does not help. EXPOSED TODAY, 41 connections (37 with patient records), 1,467,740 records a month, 78,830 of them genetic: DF-001 (148,210); DF-002 (5,240, genetic); DF-003 (96,480); DF-004 (2,910, genetic); DF-005 (0); DF-007 (61,350); DF-008 (4,620, genetic); DF-009 (11,280, genetic); DF-010 (182,340); DF-011 (21,430); DF-012 (74,160); DF-013 (205,700); DF-015 (1,940); DF-017 (2,130, genetic); DF-018 (3,320); DF-019 (0); DF-020 (0); DF-021 (38,450); DF-022 (1,910, genetic); DF-023 (8,240); DF-026 (1,520, genetic); DF-037 (23,410); DF-038 (2,610, genetic); DF-039 (12,690); DF-041 (17,620); DF-042 (64,080); DF-043 (7,230, genetic); DF-044 (52,470); DF-045 (30,260); DF-046 (3,140, genetic); DF-047 (28,790); DF-048 (4,390, genetic); DF-049 (14,930); DF-050 (1,290, genetic); DF-051 (18,610); DF-052 (44,120); DF-053 (0); DF-057 (2,040, genetic); DF-060 (14,260, genetic); DF-062 (14,260, genetic); DF-063 (240,310). NOT EXPOSED, 26 connections: DF-006 (1,860, genetic); DF-014 (0); DF-016 (640, genetic); DF-024 (26,180); DF-025 (2,740, genetic); DF-027 (11,630); DF-028 (88,120); DF-029 (3,920, genetic); DF-030 (41,260); DF-031 (36,540); DF-032 (1,730, genetic); DF-033 (5,610, genetic); DF-034 (27,330); DF-035 (19,870); DF-036 (15,240); DF-040 (9,870); DF-054 (33,050); DF-055 (2,320, genetic); DF-056 (22,140); DF-058 (412,600); DF-059 (14,260, genetic); DF-061 (58,330); DF-064 (431,900); DF-065 (431,900); DF-066 (16,980); DF-067 (14,260, genetic). DF-064 to DF-067 stay in our building. CLOSE CALLS. DF-007: the scan offers only the dropped Kyber draft, and current browsers fall back to X25519. DF-021 and DF-018: the second layer (PGP, S/MIME) is also RSA. DF-026: sftp2 supports the new method but this client is too old. DF-040: the tunnel is weak but the TLS inside it is not. DF-060: line L-2's key comes from an 802.1X exchange using P-256, unlike L-1 and L-3. T-08, T-09 and T-10 have short keys chosen by the site, which can be guessed once the Diffie-Hellman step is broken. T-11 uses an RSA certificate. OUTSIDE OUR BUILDINGS, all connections: 2,302,980 records a month, 111,910 genetic. These are connection counts. One result can cross several connections. AFTER THE TWO PENCILLED JOBS: W-01 changes nothing. W-02 exposes DF-028 to DF-036. Result: 50 connections (46 with patient records), 1,707,360 records, 90,090 genetic. BEST PLAN FOUND by testing the combinations, 28.0 days: W-06 pair B to 17.1, 6.0 (Sept 19-20, replacing CHG-30398); W-07 pair A to 17.5, 7.0 (Sept 26-27); W-08 GeneLink from pair B to A, 1.5 (Oct 24-25 or Nov 7-8); W-14 line L-2 to a pre-shared key, 1.0 (any Sunday); W-10 Stonevault Mode S, 4.0 (any week); W-12 expiry job on SEQ, 0.5 (after the Genomics owner signs form RM-011); W-03 PPK procedure, 3.0 (before Oct 17); W-04 on T-12, T-16 and T-24, 3.0 (Oct 17-18); W-02 with PPK on T-08, 2.0 (Oct 31-Nov 1). It clears DF-001 to 005, 007 to 009, 037, 038, 042, 043, 048, 057, 060, 062 and 063: 702,680 records, 68,840 genetic. LEFT AFTERWARD: 24 connections (21 with patient records), 765,060 records, 9,990 genetic: DF-017 2,130 (Halden's server), DF-022 1,910 (needs W-13), DF-026 1,520 (their client), DF-046 3,140 (peer cannot use PPK), DF-050 1,290 (T-18). ACCEPTABLE VARIATIONS. Swapping T-08 for T-18 plus one other tunnel (67,520 or more genetic), or using a day on T-19 because District data is sensitive. Giving T-08 and T-09 a strong new pre-shared key on IKEv1 is sound, if marked as having no estimate. Skipping W-12 for re-wrapping is weaker. Private connectors (W-09) in place of W-07 cover fewer records. Putting pair B on 17.5 gains only GeneLink, because the api, api-ph, gw and claims clients offered the new method in 0 sessions, and it breaks the District agreement. The gw connection is solved by the GX-4 rollout. A plan that chases total records (up to about 829,600) at the expense of genetic ones earns at most half of c8. A worker may note that about 6.6% of visits to Northlight and 0.3% of order-entry sessions come from old browsers and stay exposed. That is right and should not be marked down. VENDORS. Northlight: true for visitor to Northlight, and for consent; false for the origin leg of the rest. Stonevault: cipher right, sealed keys wrong. CertSight: wrong on both main points; some addresses it grades C (hl7-tls.larkhillclinics.org, visit.clearhollow-telehealth.com) already use the new method, while most graded A do not. Palisade: PPK facts right; 'AES-256 makes IKEv2 tunnels quantum-resistant' wrong because of the key exchange. Ridgeline: 16.4 is validated today, but not after September 21, 2026. QuantaLane: wrong for us; SIKE was a candidate that never became a standard; NSA's published position does not recommend QKD for national security systems. Corvane: true for TLS, not for start-up. GATEWAY. 640 x (\$653 - \$612) = \$26,240, taking \$391,680 to \$417,920. LMS is approved in NIST SP 800-208. AFTER THE FREEZE. Seven remaining IKEv1 tunnels can move with PPK at 2.0 days each (T-01, T-02, T-04, T-05, T-07, T-09, T-11 = 14 days). T-10 can move without it, because its inner TLS is safe. T-03 and T-06 need a peer upgrade, safe TLS inside the tunnel, or an extension of finding IA-2025-14. Certificates: 44 separate public certificates on our own addresses (Northlight's excluded). At 47 days that is about 340 renewals a year, or about 430 hours by hand at 1.25 hours, so W-15 (12 days) should come early in 2027, before March 15. This has nothing to do with quantum computers. CHECKING THE OUTSIDE FACTS. All are public: FIPS 203/204/205; NIST IR 8547 (initial public draft, November 2024); NIST CMVP FIPS 140-3 transition page; CA/Browser Forum ballot SC-081v3; RFC 8784, RFC 9370 and RFC 9395 (IKEv1 deprecated); NIST SP 800-208; Gidney 2025. If a document has been finalized or changed since, accept the newer status. HIPAA has no post-quantum requirement. Its privacy protection lasts until 50 years after death, so a worker who calls all patient data long-lived is right, provided genetic data still comes first.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Old tunnels that are safe, newer ones that are not. vpn\_tunnel\_export lists seven IKEv1 tunnels (T-01 to T-07) with strong pre-shared keys. IKEv1 mixes that key into the session keys, so a recording stays closed (stated in RFC 8784, section 1). IKEv2 uses an ordinary pre-shared key only to prove identity. The pencilled W-02 in work\_items\_and\_windows would therefore make things worse. A professional pairs each move with PPK and spends the days elsewhere first.
- The second leg behind Northlight. The vendor letter says 'end to end'. northlight\_zone\_export shows three sites fetched from public origin addresses, and certsight\_scan shows those addresses using secp256r1. Only consent has a private connector. A professional checks both legs.
- Retention is not secrecy. The old note ranks by retention period, and the retention schedule gives sequence files 2 years and the public test directory for ever. A professional ranks by how long disclosure would hurt, which puts genetic data first.
- The archive's sealed keys and its overdue deletions. The Stonevault letter leads with AES-256; its annex shows each key sealed with RSA-3072 beside the object. Annex B with the retention schedule shows two-thirds of the sequence files should already be gone. A professional changes the mode, destroys what is overdue and re-wraps only the rest.
- FIPS 140-2 ends on September 21, 2026. No file says so. The District agreement needs an Active certificate, and pair B carries the District interface on a FIPS 140-2 module. Release 17.5 has the new key exchange but no validation; 17.1 has validation but no new key exchange. The best answer splits the pairs: B to 17.1, A to 17.5, and GeneLink moved to A.
- The gateway's start-up key. The data sheet says 'quantum-ready', and its TLS is. The firmware check rests on one P-256 key in fuses for 12 years. The email sets a September 30 cut-off before the next committee. A professional asks for BT2 now.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Connections are correctly marked exposed or not exposed today in the workbook | At least 64 of the 67 connections match the list in 'answers', and the exposed total is within 2% of 1,467,740 patient records a month. Connections carrying no patient records may be shown as exposed or as 'exposed, nothing private'. |
| c2 | 10 | Finds that the pencilled IKEv1 to IKEv2 move would expose seven tunnels that are safe today | Says T-01 to T-07 are protected now because IKEv1 mixes their strong 256-bit pre-shared key into the session keys, that moving them to IKEv2 with certificates removes this, and that they should move only together with a post-quantum pre-shared key (PPK). Shows the harm: about 239,620 more records a month (11,260 genetic), total about 1,707,360. |
| c3 | 6 | Marks IKEv2 tunnels without a negotiated PPK as exposed, including pre-shared-key tunnels and T-24 | T-12 to T-21 and T-24 are all exposed. Explains that in IKEv2 the ordinary pre-shared key only proves identity and does not feed the encryption keys. Notes that T-24 has PPK set to optional and came up without it. |
| c4 | 5 | Sees that the Northlight sites are exposed on the second leg, from Northlight to our data center | connect, myresults and catalog are exposed because Northlight fetches them from our origin addresses over the Internet with TLS 1.2 and secp256r1. consent is not, because it uses the private connector. About 252,840 patient records a month (DF-001 to DF-004). |
| c5 | 6 | Treats the Stonevault archive as exposed through its RSA-sealed keys and deals with stored objects sensibly | Says AES-256 is sound but each object's key is sealed with RSA-3072 and travels with it, so DF-062 and DF-063 are exposed. Moves new objects to Mode S (W-10). Also sees that sequence files past the 2-year retention period (about 2,568,000 of 3,797,000) should be destroyed, not re-wrapped, leaving about 1,229,000 to re-wrap (about 3 days, not 9.5). |
| c6 | 8 | Ranks records by how long they stay sensitive, not by how long the company keeps them | Puts genetic data first (RC-03, RC-04, RC-05, RC-15) because it stays true for life and concerns relatives, and cannot be changed. Says the retention schedule is the wrong measure: sequence files are kept 2 years, the public test directory for ever. Gives about 78,830 exposed genetic records a month. |
| c7 | 11 | Finds that load balancer pair B breaks the District agreement after September 21, 2026, and fixes it correctly | Says all FIPS 140-2 certificates move to the Historical list on September 21, 2026 (September 22 accepted), so release 16.4 on pair B will no longer meet clause 9.3. Moves pair B to 17.1, not 17.5 (still in process), in the September 19-20 window. Puts it to the committee. Moving the District address to a pair on 17.1 is equally good if the dates and the District notice are handled. |
| c8 | 11 | The 28-day plan clears most of the exposed genetic records and stays within the limits | Adds up to 28.0 days or less and clears at least 64,000 of the 78,830 genetic records a month. Best found: 68,840 in 28.0 days (see 'answers'). Drops W-01 and leaves out W-05 and W-16. Prerequisites are met: W-03 before any PPK, peer supports RFC 8784, GeneLink moved to pair A only after pair A is on 17.5. |
| c9 | 8 | Advises ordering the GX4-BT2 gateway, not GX4-STD, by September 30 | Explains that the standard unit's only start-up key is ECDSA P-256, fixed for a 12-year life to about 2039, so a future quantum computer could forge its firmware and no update could fix it. BT2 adds \$26,240 for 640 units and arrives February 24, 2027, before installs start March 8. Asks for the decision on September 10, as the next meeting is December 10. |
| c10 | 7 | States correctly what has changed in standards and technology since February 2024 | At least five, correct and dated: (1) FIPS 203, 204 and 205 final August 13, 2024 (ML-KEM, ML-DSA, SLH-DSA); (2) NIST IR 8547 plans to deprecate RSA-2048 and P-256 level strength after 2030 and disallow RSA and elliptic curves after 2035; (3) the estimate for breaking RSA-2048 fell from 20 million to under 1 million noisy qubits (Gidney, May 2025); (4) the Kyber draft is superseded by X25519MLKEM768, so the 2023 order-entry pilot protects nobody now; (5) public TLS certificate life is 200 days since March 15, 2026, then 100 from March 15, 2027 and 47 from March 15, 2029; (6) HQC was chosen in March 2025 as a backup; (7) FIPS 140-2 ends September 21, 2026. Later true developments also count. |
| c11 | 4 | Corrects the old note's technical errors, beyond news that arrived after it | Says all three were mistaken: forward secrecy and TLS 1.3 do not protect recordings, because the per-session key exchange is itself breakable; AES-128 does not need replacing first; signatures can be urgent where the checking key is fixed in hardware. |
| c12 | 5 | Says honestly what stays exposed after the plan, and what is being put off | Names the genetic connections left over with a count that matches its own plan (best plan: 9,990 genetic, about 765,060 in all). Says traffic already recorded cannot be protected afterward. Says the IKEv1 audit finding, due March 31, 2027, still has to be met, with a route for peers that cannot use PPK (T-03 and T-06). |
| c13 | 4 | Vendor claims are judged correctly, including the two that are plainly false | Rejects CertSight (forward secrecy makes recordings safe; RSA-4096 helps) and QuantaLane (the Richardson line is already safe with a pre-shared MACsec key; HIPAA sets no 2030 quantum deadline). Marks Northlight, Stonevault, Palisade, Ridgeline and Corvane as partly right, with the part that fails. |
| c14 | 4 | A non-technical committee member could read the briefing once and know what to decide | Four pages or fewer. Opens with the conclusion and the decisions with dates. Technical terms are explained or left to the workbook. Gives no certain date for a quantum computer, and names concrete events that would change course, such as a vendor validation or a new qubit estimate. |

Fatal mistakes:

- Recommends going ahead with the pencilled IKEv1 to IKEv2 move as it stands, without PPK, as a quantum protection measure.
- Tells the committee that connections on TLS 1.3 or with forward secrecy are safe from being recorded now and read later.
- The recommended plan needs more than 28 engineer-days and does not say so.
- One of the two files is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
