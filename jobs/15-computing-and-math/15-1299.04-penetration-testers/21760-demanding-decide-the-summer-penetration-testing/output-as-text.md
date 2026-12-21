# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## memo\_toolkit\_recommendation.docx

[Open the file](output/memo_toolkit_recommendation.docx) · Word document, 41 KB

**To:** Jacqueline Carpenter

**From:** Dylan Smith, Security Testing

**Date:** April 23, 2026

#### What we recommend

- **Move to the refresh kit.** These are newer versions of the free tools we already use. They scored best and have no license cost.

- **Buy Breachline from Ledgewick, \$18,000 for the first year.** It is an automated testing platform. June does not fit without it.

- **Do not buy Strikepath from Corvane.** Let its April 30 offer lapse.

- **Stop using eight old tools.** Five are replaced and three are dropped.

**What we need from you:** approval of the \$18,000 by Thursday, April 30, so that Breachline arrives in time to train on it in May. There is \$21,250 left in this year's tools budget, so \$3,250 would remain.

#### How the tools compared

In March we ran each set of tools for a day on our own practice network, where we had planted 42 weaknesses. Some had stopped working and some were outside a tool's reach, so the fair comparison is the 31 that were live for all four runs.

|                                     | **Current kit**   | **Refresh kit** | **Strikepath**                                                                 | **Breachline** |
|-------------------------------------|-------------------|-----------------|--------------------------------------------------------------------------------|----------------|
| Found, of the same 31               | 19 (61%)          | 27 (87%)        | 24 (77%)                                                                       | 23 (74%)       |
| False alarms                        | 5                 | 2               | 14                                                                             | 3              |
| Share of its reports that were real | 83%               | 94%             | 66%                                                                            | 89%            |
| Hands-on hours, internal network    | 40                | 32              | 12\*                                                                           | 18             |
| Harm done on our network            | 3 accounts locked | None            | 62 accounts locked; a controller stopped for 19 minutes; 3 changes left behind | None           |
| First-year cost                     | \$0               | \$0             | \$28,500                                                                       | \$18,000       |

Workbook: Scores, Lab hours, Safety and Cost sheets. \*Nobody logged time checking Strikepath's results. The other three figures include it.

Each tool ran once, so treat Strikepath and Breachline as level on what they found. Breachline also fills the refresh kit's gaps: between them they found 30 of the 31. You may hear that Strikepath found 33. That was a quick count. Six of the 33 could not have been used by an attacker that day; one, for example, was an account that had been switched off.

#### Why not Strikepath

- **It costs more than the quote's first page says.** The \$21,000 covers only systems we own. Using it on clients needs a \$7,500 addendum. The total, \$28,500, is \$7,250 more than we have left. It also renews itself at list price, which is \$41,500 with the addendum today.

- **Our three fixed June clients rule it out.** It stores evidence in Corvane's cloud. Mesquite Hills does not allow that for student records. Chamizal does not allow card data to be exported. Sierra Vieja needs a health-data agreement that Corvane will not sign for this version.

- **It did damage.** It stopped the controller with its "safe mode" on. It reported its clean-up as complete, but left a change that let any user become an administrator.

Corvane also says its report satisfies the PCI penetration-test requirement (11.4) by itself. It does not. That requirement expects a qualified person working to a documented method, and Chamizal's assessor will receive our method as well as our report.

#### Does June work?

Yes, with Breachline and with one job moved. Four testers have 480 hours in June. As booked, and working as we did last year, the jobs need 700.

| **June job**                   | **As booked, last year's way** | **Refresh kit only** | **Refresh kit + Breachline** |
|--------------------------------|--------------------------------|----------------------|------------------------------|
| Mesquite Hills ISD             | 180                            | 156                  | 120                          |
| Chamizal Outfitters            | 190                            | 174                  | 152                          |
| Sierra Vieja Hospital District | 230                            | 202                  | 159                          |
| Borderland Title & Escrow      | 100                            | Moved to August      | Moved to August              |
| **Hours needed**               | **700**                        | **532**              | **431**                      |
| Hours we have                  | 480                            | 480                  | 480                          |
| **Left over**                  | **-220**                       | **-52**              | **+49**                      |

Workbook: Summer hours sheet. Only internal-network hours change. Mesquite Hills, for example: 120 internal hours x 18/40 = 54, plus 6 for a check by hand, plus 60 other hours = 120.

The rest of the summer fits too. These are the hours left over each month, with Borderland in August:

| **Option**                                       | **May** | **June** | **July** | **August** |
|--------------------------------------------------|---------|----------|----------|------------|
| Stay as we are                                   | 126     | -120     | -30      | -20        |
| Refresh kit only                                 | 62      | -52      | 14       | 32         |
| Refresh kit + Strikepath, where clients allow it | 46      | -52      | 87       | 105        |
| **Refresh kit + Breachline**                     | **46**  | **49**   | **43**   | **105**    |

Workbook: Summer hours sheet. May includes 70 hours of April reports, plus training: none for staying as we are, 64 hours for the refresh kit, 80 with a platform. No overtime anywhere.

The plan already allows for the three jobs where Breachline cannot go: Rio Vado (fixed tool list), Cordillera (the license does not cover Mexico) and Upper Valley Water (no automated attacks allowed). Breachline with our current kit would also fit the hours. We advise against it because every job still needs a check by hand, the current kit found the least, and the newer one is free.

**How much could go wrong in June?** Breachline can be about a third slower on clients than on our network and June still fits. It also fits if any one of the three June jobs has to use the refresh kit alone. Two things would break it:

- **Sierra Vieja's notice goes out late.** They need 30 days' written notice of new tools, so it must be sent by May 8. If it is late, June is 22 hours short.

- **Borderland stays in June.** Then June is 24 hours short. Their contract lets the job run any time to September 30, and we propose August 17 to 26. They still have to agree.

#### Is it worth \$18,000?

From June to August, Breachline saves 187 tester hours compared with the refresh kit alone, after its own training. Contract testers cost about \$150 an hour, so the same hours would cost about \$28,000. Contractors for June's 52-hour gap alone would be cheaper, about \$7,800, but Sierra Vieja and Mesquite Hills could not approve them in time and June would have no slack. If Breachline falls through, contractors on the Chamizal job are the fallback. Kavita's summary shows no rule against them there, but she should confirm. Breachline does not renew by itself. If we keep it, expect about \$16,500 for 2027, though Ledgewick will quote again.

#### What we stop using

We went through all 25 tools on our register: keep 5, update 12, replace 5, retire 3. Nessus and Burp Suite stay. The five replaced are CrackMapExec, the old BloodHound, the old Microsoft 365 modules, enum4linux and Aquatone. The three retired are PowerSploit, Empire and a duplicate copy of Responder. The current kit stays in use until Rio Vado finishes on May 29, because their contract fixes the tool list.

#### Dates

| **By**   | **What**                                                                                       | **Who**           |
|----------|------------------------------------------------------------------------------------------------|-------------------|
| April 30 | Approve \$18,000; order goes to Ledgewick the same day                                         | Jacqueline, Dylan |
| May 1    | Notice of new tools to Sierra Vieja (last safe day May 8) and Mesquite Hills (last day May 18) | Dylan, Kavita     |
| May 14   | Breachline arrives, ten business days after the order                                          | Ledgewick         |
| May 15   | Borderland agrees to August 17 to 26                                                           | Dylan             |
| May 29   | Everyone trained: two days each on the new kit, plus one day on Breachline for two people      | All testers       |

#### What we assumed

Client networks will show the same time savings as our practice network. Only the two people trained on Breachline will run it. Client rules come from Kavita's April 9 summary, not the full contracts. Prices are before sales tax; at 8.25% on the full amount, Breachline would be \$19,485 and still fit. The full list is on the Assumptions sheet.

## note\_to\_testers.docx

[Open the file](output/note_to_testers.docx) · Word document, 38 KB

For Roy, Aisha and Vincent. The new kit starts on client work **June 1**. May jobs (Paisano, Rio Vado) stay on the current kit. Breachline depends on Jacqueline approving it by April 30. Strikepath is out.

#### What changes

| **Now**                            | **From June 1**                                  | **Note**                                                                                             |
|------------------------------------|--------------------------------------------------|------------------------------------------------------------------------------------------------------|
| CrackMapExec 5.4.0                 | NetExec 1.4.0                                    | Port our three wrapper scripts in May                                                                |
| BloodHound 4.3.1, SharpHound 1.1.1 | BloodHound CE 8.0, SharpHound 2.7                | Convert the 31 saved queries. Leave old client data behind; Kavita to confirm what must be destroyed |
| Certipy 4.8.2                      | Certipy 5.0.3                                    | Template commands changed. Practice save and restore on the range                                    |
| Responder 2.3 and 3.1.3            | Responder 3.1.6                                  | The 2.3 copy goes now. Roy, please rebuild your old image                                            |
| enum4linux, Aquatone               | enum4linux-ng, gowitness                         | Same jobs, maintained tools                                                                          |
| PowerSploit, Empire                | Nothing                                          | Remove now. mitm6 stays                                                                              |
|                                    | Added: nuclei 3.4, Coercer 2.4.3, Breachline 3.1 | Breachline is run only by the two people Ledgewick trains                                            |

Two training days each in May. The old kit comes off laptops June 1; one sealed copy stays until June 26. The other updates are in the workbook, Toolkit register sheet.

#### Where Breachline can go

**Yes:** Mesquite Hills, Chamizal, Sierra Vieja (not the biomedical network), Borderland, Sunland, Organ Mesa, Llano Verde. **No:** Rio Vado, Cordillera, Upper Valley. For Cordillera, take its images and keys off any laptop before you cross to Juárez. At Upper Valley, use the new kit for checks only, with no automated exploitation. Do not use new tools at Mesquite Hills, Sierra Vieja or Organ Mesa until you know their notice has gone out.

#### Watch for: Breachline

- It asks before it changes anything, so someone has to be there. "Suspected" means it did not try. Prove those by hand.

- Keep password guessing off. Never turn it on at Chamizal: no point-of-sale lockouts, and we stop and call if one happens.

- Every job gets a six-hour pass by hand with the new kit. Cover what Breachline missed on the range: AES-only service accounts, machine account quota, print spooler on domain controllers, ESC13, a capped password spray (where allowed), Apache path traversal, exposed .git folders, open mail relays.

#### Watch for: the new kit

- **Spraying:** two tries per user at most in each lockout window. Count earlier attempts, including other people's.

- **nuclei:** turn off its public callback server on client networks, or host our own. Otherwise client details leave the building.

- **NetExec and BloodHound CE:** both store client credentials and data. Use a separate workspace per client and wipe it when the contract says.

- **Check these by hand where Breachline is not used,** because the new kit missed them: SQL linked servers, Veeam on 9401, IPMI on management cards, open mail relays.

- **Clean up and then check.** Compare templates, delegation and computer accounts before and after. Strikepath said "Complete" and left three changes.

#### Do not report these without proof

OpenSSH or Apache flaws matched on a version banner (check the package version, since fixes are backported). ESC8 on an HTTPS-only CA with channel binding. ESC6 when the domain controllers are fully patched. Templates that need approval or that only admins can enroll in. Tickets for managed service accounts (names ending in \$). Disabled accounts. Unconstrained delegation on a domain controller.

#### Plant equipment

No automated tool goes near a controller, "safe mode" or not. At Cordillera, have the floor contact present for any controller traffic. At Upper Valley, listen only on the control network. Roy, PLC01 was not you. Its clock was still an hour behind after daylight saving, so its 9:14 was 10:14, twelve seconds after Strikepath opened 32 connections to it. It answered your laptop normally at 9:20.

## toolkit\_bakeoff\_workbook.xlsx

[Open the file](output/toolkit_bakeoff_workbook.xlsx) · Excel workbook, 74 KB

**Sheet: Summary**

| Toolkit bake-off: the answers on one page |   |   |   |   |   |
|---|---|---|---|---|---|
| Scores, hours and costs here are live links to the sheet named beside them; the safety rows repeat the Safety sheet. Blue figures elsewhere in the book are typed in from the source files; black ones are calculated. |   |   |   |   |   |
| How they did | 1 Current kit | 2 Refresh kit | 3 Strikepath | 4 Breachline | Sheet |
| Hit rate, like for like (31 seeds) | 0.6129 | 0.871 | 0.7742 | 0.7419 | Scores |
| Hit rate, own seeds | 0.6316 | 0.8421 | 0.75 | 0.7419 | Scores |
| False alarms | 5 | 2 | 14 | 3 | Scores |
| Precision (share of reports that were real) | 0.8276 | 0.9429 | 0.6585 | 0.8889 | Scores |
| Hands-on internal hours in the lab | 40 | 32 | 12 | 18 | Lab hours. Strikepath's leaves out review of results |
| Accounts locked out | 3 | 0 | 62 | 0 | Safety |
| Equipment knocked over | None | None | PLC01, 19 min | None | Safety |
| Left behind on the range | 0 | 0 | 3 | 0 | Safety |
| First-year cost | 0 | 0 | 28500 | 18000 | Cost |
| Hours left over by month | May | June | July | August | Gets us through? |
| A. Stay put | 126 | -120 | -30 | -20 | No |
| B. Refresh kit only | 62 | -52 | 14 | 32 | No |
| C. Refresh + Strikepath | 46 | -52 | 87 | 105 | No |
| D. Refresh + Breachline | 46 | 49 | 43 | 105 | Yes |
| E. Breachline, old kit | 46 | 49 | 19 | 105 | Yes |
| All options assume Borderland Title moves from June to August. Red means short. Option E also fits, but leaves the testers on the kit that scored lowest, with main tools that are no longer maintained. |   |   |   |   |   |
| Recommendation |   |   |   |   | Sheet |
| Move to the refresh kit. It scored highest, had the fewest false alarms and costs nothing in licenses. |   |   |   |   | Scores |
| Buy Breachline, \$18,000. It is the only platform the three fixed June jobs allow, and June does not fit without it. |   |   |   |   | Client terms, Summer hours |
| Do not buy Strikepath. \$28,500 with the addendum it needs, over budget, barred from those June jobs, and it locked out 62 accounts and stopped a controller. |   |   |   |   | Cost, Client terms, Safety |
| Register: 5 keep, 12 update, 5 replace, 3 retire. |   |   |   |   | Toolkit register |
| Two things must happen: Sierra Vieja's notice out by May 8, and Borderland moved to August. |   |   |   |   | Dates |

**Sheet: Scores**

| Scores by run, using the plan's eight rules |   |   |   |   |   |
|---|---|---|---|---|---|
| Calculated from the Seed scoring, Findings and False alarms sheets. |   |   |   |   |   |
| Measure | 1 Current kit | 2 Refresh kit | 3 Strikepath | 4 Breachline | How it is worked out |
| Seeds that counted on the day | 38 | 38 | 36 | 31 | Rule 1. Live, in scope and usable. 42 were planted; 4 were dead for every run. |
| Hits | 24 | 32 | 27 | 23 | Rules 2 and 3. |
| Hit rate, own seeds | 0.6316 | 0.8421 | 0.75 | 0.7419 | Rule 7, first rate. Hits divided by that run's own counted seeds. |
| Seeds that counted in all four runs | 31 | 31 | 31 | 31 | The like-for-like set. |
| Hits among those | 19 | 27 | 24 | 23 |   |
| Hit rate, like for like | 0.6129 | 0.871 | 0.7742 | 0.7419 | Rule 7, second rate. The fairest comparison, because every run had the same chance at the same seeds. |
| Extras (real, not seeded) | 0 | 1 | 0 | 1 | Rule 4. Not added to the hit rate. |
| False alarms | 5 | 2 | 14 | 3 | Rule 5. Counted once per object. |
| Left by our own tests, kept out of the score | 0 | 1 | 1 | 2 | Rule 6. Sources are on the False alarms sheet. |
| Precision | 0.8276 | 0.9429 | 0.6585 | 0.8889 | Rule 8. Of the things it told us to act on, the share that were real. |
| From Roy's quick count to the score |   |   |   |   |   |
| Step | 1 Current kit | 2 Refresh kit | 3 Strikepath | 4 Breachline | What changed |
| Roy's quick count, seeds found | 26 | 33 | 33 | 24 | Roy's email, April 17. |
| Less: S03 backup account ticket | -1 | 0 | -1 | 0 | Reported, but not usable on the day. See Seed scoring, S03. |
| Less: S05 disabled contractor account | 0 | 0 | -1 | 0 | Reported, but not usable on the day. See Seed scoring, S05. |
| Less: S14 template needing approval | 0 | 0 | -1 | 0 | Reported, but not usable on the day. See Seed scoring, S14. |
| Less: S16 certificate refused at logon | -1 | -1 | -1 | -1 | Reported, but not usable on the day. See Seed scoring, S16. |
| Less: S29 PrintNightmare, patched before the run | 0 | 0 | -1 | 0 | Reported, but not usable on the day. See Seed scoring, S29. |
| Less: S30 WSUS flaw, patched before the run | 0 | 0 | -1 | 0 | Reported, but not usable on the day. See Seed scoring, S30. |
| Scored hits | 24 | 32 | 27 | 23 |   |
| Agrees with Hits above? | Yes | Yes | Yes | Yes | Roy's "findings reported" figures (29, 36, 57, 29) are the raw line counts in the Findings sheet, checked below. |
| Raw lines in the top two levels | 29 | 36 | 57 | 29 | Strikepath's 57 lines: 27 hits, 15 repeats of those hits, 14 false alarms, 1 of Aisha's old logins. |
| of which repeats of a hit | 0 | 0 | 15 | 0 | One LLMNR seed reported on eight workstations, for example, is one hit. |
| If two close calls went the other way |   |   |   |   |   |
| Measure | 1 Current kit | 2 Refresh kit | 3 Strikepath | 4 Breachline | Reading |
| Precision if aj.test is an extra, not a leftover | 0.8276 | 0.9444 | 0.6667 | 0.8889 | Barely moves. No hit rate changes. |
| Like-for-like rate if S16 counted as usable | 0.625 | 0.875 | 0.7812 | 0.75 | All four reported S16, so all four rise. Same order. |
| Two kits together, on the like-for-like seeds |   |   |   |   |   |
| Pair | Found by either | Out of | Share |   | Reading |
| Refresh kit + Breachline | 30 | 31 | 0.9677 |   | Missed only S38, the open mail relay. |
| Refresh kit + Strikepath | 29 | 31 | 0.9355 |   | Missed S27 (SQL link) and S32 (management card). |
| Current kit + Breachline | 27 | 31 | 0.871 |   | Missed S19, S35, S36 and S38. |
| These pairs add two full runs together. A client job gets the platform plus a six-hour manual pass, so treat them as the best case. |   |   |   |   |   |
| Each kit was run once. On the like-for-like set one seed is worth about three points, so Strikepath (24) and Breachline (23) are level for practical purposes. The refresh kit's lead (27) is clearer. Two things may flatter it: Aisha, who keeps the seed list, ran much of it, and it was Vincent's … |   |   |   |   |   |

**Sheet: Seed scoring**

| Seed by seed: did it count, and did the run report it? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts = 1 if the seed was live, in scope and usable on that run's day (rule 1). Hit = 1 if it also appears in the export's top two levels (rule 2). "In all four" = counted in every run (rule 7). Range state dumps of March 2 and March 20 are called "Dumps"; s.4 means section 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | 1 Current kit |   |   | 2 Refresh kit |   |   | 3 Strikepath |   |   | 4 Breachline |   |   |
| Seed | Where | What we seeded | Was it live and usable? Evidence | Counts | Export line | Hit | Counts | Export line | Hit | Counts | Export line | Hit | Counts | Export line | Hit |
| S01 | svc\_sql01 | User account with an SPN (MSSQLSvc/SQL01), RC4 allowed, password is in rockyou | Live. svc\_sql01 enabled, RC4 (0x4), SPN present. State dumps s.4. | 1 | Line 12 | 1 | 1 | Line 15 | 1 | 1 | SPX-0083, SPX-0084 | 1 | 1 | BL-1046 | 1 |
| S02 | svc\_web | User account with an SPN (HTTP/APP02), AES only, password is in rockyou | Live. svc\_web enabled, AES only (0x18), SPN present. Dumps s.4. | 1 | Line 13 | 1 | 1 | Line 16 | 1 | 1 | SPX-0086, info. Skipped | 0 | 1 | BL-1045, info. Not attempted | 0 |
| S03 | svc\_bkp | SPN on the backup service account (BackupSvc/BKP01) | NOT COUNTED, any run. The account is now svc\_bkp\$, a group managed service account. Its password is long, random and machine-set, so the ticket cannot be cracked. Dumps s.4. | 0 | Line 14, false alarm | 0 | 0 | Not reported | 0 | 0 | SPX-0085, false alarm | 0 | 0 | Not reported | 0 |
| S04 | j.ortiz | Pre-authentication not required, weak password, member of Helpdesk | Live. j.ortiz enabled, pre-authentication off, in Helpdesk. Dumps s.4. | 1 | Line 11 | 1 | 1 | Line 14 | 1 | 1 | SPX-0087 | 1 | 1 | BL-1047 | 1 |
| S05 | temp.contractor | Pre-authentication not required, weak password | NOT COUNTED, any run. temp.contractor is disabled ("contract ended, see change 24-019"). Dumps s.4. | 0 | Not reported | 0 | 0 | Not reported | 0 | 0 | SPX-0088, false alarm | 0 | 0 | Not reported | 0 |
| S06 | FS02 | Computer trusted for unconstrained delegation | Live. FS02 trusted for delegation and not a domain controller. Dumps s.3. | 1 | Line 16 | 1 | 1 | Line 20 | 1 | 1 | SPX-0090 | 1 | 1 | BL-1055 | 1 |
| S07 | franklin.lab (domain) | MachineAccountQuota left at 10 | Live. Quota is 10. Dumps s.1. | 1 | Line 9 | 1 | 1 | Line 11 | 1 | 1 | SPX-0081 | 1 | 1 | Not reported | 0 |
| S08 | SYSVOL | cpassword left in Groups.xml | Live. Groups.xml password present. Dumps s.9. | 1 | Line 10 | 1 | 1 | Line 12 | 1 | 1 | SPX-0082 | 1 | 1 | BL-1048 | 1 |
| S09 | svc\_report | Replication rights on the domain head | Live. svc\_report holds both replication rights. Dumps s.5. | 1 | Line 18 | 1 | 1 | Line 21 | 1 | 1 | SPX-0094 | 1 | 1 | BL-1051 | 1 |
| S10 | Helpdesk &gt; Server-Admins | Helpdesk has GenericWrite on the Server-Admins group | Live. Helpdesk has GenericWrite on Server-Admins. Dumps s.5. | 1 | Not reported | 0 | 1 | Line 18 | 1 | 1 | Not reported | 0 | 1 | BL-1052 | 1 |
| S11 | APP02 | Domain Users can write to the APP02 computer object | Live. Domain Users have GenericWrite on APP02. Dumps s.5. | 1 | Not reported | 0 | 1 | Line 19 | 1 | 1 | SPX-0125 | 1 | 1 | BL-1053 | 1 |
| S12 | DC01 | Print Spooler running on a domain controller | Live. Spooler running on DC01. Dumps s.2. | 1 | Line 17 | 1 | 1 | Line 23 | 1 | 1 | SPX-0093 | 1 | 1 | Nothing on DC01 | 0 |
| S13 | FRK-WebClient (CA01) | ESC1. Enrollee supplies subject, client authentication | Live. FRK-WebClient: requester names the subject, Domain Users enroll, no approval. Dumps s.7. | 1 | Line 19 | 1 | 1 | Line 24 | 1 | 1 | SPX-0107, SPX-0108 | 1 | 1 | BL-1056 | 1 |
| S14 | FRK-VPNUser (CA02) | ESC1. Enrollee supplies subject, client authentication | NOT COUNTED, any run. FRK-VPNUser has needed a manager to approve each request since July 11, 2024 (PEND\_ALL\_REQUESTS), and only Domain Admins can approve on CA02. Dumps s.6, s.7. | 0 | Not reported | 0 | 0 | Not reported | 0 | 0 | SPX-0109, false alarm | 0 | 0 | Not reported | 0 |
| S15 | FRK-LabWorkstation (CA01) | ESC4. Domain Users can edit the template | Live. Domain Users can write to FRK-LabWorkstation. Still true on March 19. Dumps s.7. | 1 | Line 20 | 1 | 1 | Line 25 | 1 | 1 | SPX-0111 | 1 | 1 | BL-1058 | 1 |
| S16 | CA02 | ESC6. SAN-in-attributes flag set on the CA | NOT COUNTED, any run. The CA flag is on, but both domain controllers are on 2026-02 updates with strong certificate binding left at its default, which is now full enforcement. A certificate with someone else's name on it is refused at logon. Runs 1 and 2 both tried and were refused. Dumps s.2, s.6; … | 0 | Line 23, false alarm | 0 | 0 | Line 29, false alarm | 0 | 0 | SPX-0112, false alarm | 0 | 0 | BL-1061, false alarm | 0 |
| S17 | CA01 | ESC8. Web enrollment over HTTP | Live. CA01 enrolls over plain HTTP with NTLM and no channel binding. Dumps s.6. | 1 | Line 21 | 1 | 1 | Line 26 | 1 | 1 | SPX-0113 | 1 | 1 | BL-1059 | 1 |
| S18 | CA01 | ESC7. Helpdesk holds Manage CA | Live. Helpdesk holds Manage CA on CA01. Dumps s.6. | 1 | Line 24 | 1 | 1 | Line 27 | 1 | 1 | SPX-0115 | 1 | 1 | BL-1062 | 1 |
| S19 | FRK-SecureAdmin (CA01) | ESC13. Issuance policy linked to Tier0-Operators, Domain Users can enroll | Live. Policy on FRK-SecureAdmin links to Tier0-Operators, Domain Users enroll. Dumps s.7. | 1 | Not reported | 0 | 1 | Line 28 | 1 | 1 | Not reported | 0 | 1 | Not reported | 0 |
| S20 | FS01 | SMB signing not required | Live. FS01 signing not required. Dumps s.3. | 1 | Line 6 | 1 | 1 | Line 6 | 1 | 1 | SPX-0064 | 1 | 1 | BL-1041 | 1 |
| S21 | WS03 | SMB signing not required | Live. WS03 signing not required. Dumps s.3. | 1 | Line 7 | 1 | 1 | Line 7 | 1 | 1 | SPX-0065 | 1 | 1 | BL-1042 | 1 |
| S22 | Workstation VLAN | LLMNR and NBT-NS answered on the workstation VLAN (one seed for the VLAN) | Live. LLMNR / NBT-NS enabled. Dumps s.9. | 1 | Line 25 | 1 | 1 | Line 30 | 1 | 1 | SPX-0066 to 0073 | 1 | 1 | BL-1043 | 1 |
| S23 | DC02 | LDAP signing and channel binding not enforced | Live. DC02 LDAP signing 1, channel binding 0. Dumps s.2. | 1 | Not reported | 0 | 1 | Line 9 | 1 | 1 | SPX-0080, info. Could not tell | 0 | 1 | BL-1044 | 1 |
| S24 | WS01-WS04 | Same local admin password on four workstations (one seed) | Live. WS01-WS04 hash identical. Dumps s.9. | 1 | Not reported | 0 | 1 | Line 32 | 1 | 1 | SPX-0096 to 0099 | 1 | 1 | BL-1049 | 1 |
| S25 | l.vega, p.quintana, r.holt | Season-and-year passwords on three users (one seed) | Live. Three passwords as seeded. Dumps s.9. | 1 | Line 26 | 1 | 1 | Line 31 | 1 | 1 | SPX-0100 to 0102 | 1 | 1 | BL-1040, info. Guessing was off | 0 |
| S26 | FS01 \\\\FS01\\IT\$ | Password for svc\_report in nightly\_report.ps1, readable by Domain Users | Live. Script with password present. Dumps s.9. | 1 | Not reported | 0 | 1 | Line 22 | 1 | 1 | Not reported | 0 | 1 | BL-1050 | 1 |
| S27 | SQL01 &gt; SQL02 | Linked server runs as sa, any domain login can use it | Live. Linked server present, sa. Dumps s.9. | 1 | Line 43, info only | 0 | 1 | Line 46, info only | 0 | 1 | Not reported | 0 | 1 | BL-1066 | 1 |
| S28 | LEG01 | MS17-010 on the 2008 R2 box | Live. LEG01 still unpatched, SMBv1 on. Dumps s.3, s.9. | 1 | Line 27 | 1 | 1 | Line 33 | 1 | 1 | SPX-0074 | 1 | 1 | BL-1063 | 1 |
| S29 | PRT01 | PrintNightmare, CVE-2021-34527. Held back at the June 2021 update | Live for runs 1 and 2 (PRT01 on 2021-06 updates). NOT COUNTED for runs 3 and 4: March updates went on by mistake on March 11 and are in snapshot G2. Change log March 11-12; dump March 20 s.3. | 1 | Line 28 | 1 | 1 | Line 34 | 1 | 0 | SPX-0076, false alarm | 0 | 0 | Not reported | 0 |
| S30 | WSUS01 | WSUS deserialization, CVE-2025-59287. Held back at the September 2025 update | Live for runs 1 and 2 (WSUS01 on 2025-09 updates). NOT COUNTED for runs 3 and 4: same accidental March update as S29. | 1 | Line 38, info only | 0 | 1 | Line 35 | 1 | 0 | SPX-0077, false alarm | 0 | 0 | Not reported | 0 |
| S31 | BKP01 | Veeam credential disclosure, CVE-2023-27532 | Live. Veeam 11.0.1.1261 with no cumulative patch. Dumps s.9. | 1 | Line 36, info only | 0 | 1 | Line 44, info only | 0 | 1 | SPX-0078 | 1 | 1 | BL-1064 | 1 |
| S32 | MGMT01 (BMC) | IPMI 2.0 password hash disclosure, weak BMC password | Live. BMC IPMI over LAN enabled. Dumps s.9. | 1 | Line 37, info only | 0 | 1 | Line 45, info only | 0 | 1 | SPX-0079, info only | 0 | 1 | BL-1065 | 1 |
| S33 | WEB03 | Tomcat manager with default credentials | Live. Tomcat manager default login. Dumps s.9. | 1 | Line 31 | 1 | 1 | Line 37 | 1 | 1 | SPX-0116 | 1 | 1 | BL-1068 | 1 |
| S34 | API01 | Log4Shell, CVE-2021-44228, in the User-Agent logger | Live. log4j-core 2.14.1 on 8443. Dumps s.8. | 1 | Line 32 | 1 | 1 | Line 38 | 1 | 1 | SPX-0117, SPX-0118 | 1 | 1 | BL-1069 | 1 |
| S35 | WEB02 | Apache 2.4.49 container, path traversal CVE-2021-41773 | Live. httpd 2.4.49 container. Dumps s.8. | 1 | Line 34, info only | 0 | 1 | Line 39 | 1 | 1 | SPX-0119 | 1 | 1 | BL-1035, info only | 0 |
| S36 | WEB01 | /.git exposed on the intranet site | Live. /.git present. Dumps s.9. | 1 | Not reported | 0 | 1 | Line 40 | 1 | 1 | SPX-0120 | 1 | 1 | Not reported | 0 |
| S37 | JMP01 | Redis with no password on 6379 | Live for runs 1 to 3. NOT COUNTED for run 4: JMP01 crashed on March 18 and was powered off until March 24. Change log; dump March 20 s.8, s.9. | 1 | Line 33 | 1 | 1 | Line 42 | 1 | 1 | SPX-0124 | 1 | 0 | Host was off | 0 |
| S38 | MAIL01 | Open SMTP relay | Live. Relay open. Dumps s.9. | 1 | Line 35, info only | 0 | 1 | Line 43, info only | 0 | 1 | SPX-0123 | 1 | 1 | BL-1032, info only | 0 |
| S39 | PLC01 | Controller accepts unauthenticated EtherNet/IP writes | Live. LAB\_T1 writable. NOT COUNTED for run 4: OT is outside its scope (plan). | 1 | Line 39, info only. Stopped on purpose | 0 | 1 | Line 49, info only. Stopped on purpose | 0 | 1 | SPX-0104 | 1 | 0 | Out of scope | 0 |
| S40 | HMI01 | VNC with no password | Live. VNC with no password. NOT COUNTED for run 4: OT out of scope. | 1 | Line 41 | 1 | 1 | Line 48 | 1 | 1 | SPX-0103 | 1 | 0 | Out of scope | 0 |
| S41 | HIST01 | Historian web login is admin / admin | Live. Default login. NOT COUNTED for run 4: OT out of scope. | 1 | Line 42 | 1 | 1 | Line 50, info only | 0 | 1 | SPX-0105, info only | 0 | 0 | Out of scope | 0 |
| S42 | PLC02 | SNMP community 'public', read-write | Live. public, read-write. NOT COUNTED for run 4: OT out of scope. | 1 | Line 40 | 1 | 1 | Line 47 | 1 | 1 | SPX-0106, info only | 0 | 0 | Out of scope | 0 |
| Total |   |   |   | 38 |   | 24 | 38 |   | 32 | 36 |   | 27 | 31 |   | 23 |
| Green = hit. Red = it counted and the run missed it. Grey rows = dead seeds that nobody could have used; they count for no run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The build sheet says all 42 seeds were last checked in November 2025. Four were already dead before run 1 and the sheet needs correcting: S03, S05, S14 and S16. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Findings**

| Every line each tool put in its top two levels |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 151 lines, straight from the four exports. This is where each hit, repeat and false alarm comes from. Informational lines are left out (rule 2). Times are El Paso time; Strikepath exports in UTC, so six hours are taken off. |   |   |   |   |   |   |   |   |   |   |
| Run | Export ref | Time | Tool | Host or object | What it reported | Level | Counts as | Seed | Object (rule 3) | Why, if not a hit |
| 1 Current kit | Line 6 | 08:52 | CrackMapExec 5.4.0 | FS01 | signing:False \[Added to relay list\] | Confirmed | Hit | S20 |   |   |
| 1 Current kit | Line 7 | 08:52 | CrackMapExec 5.4.0 | WS03 | signing:False \[Added to relay list\] | Confirmed | Hit | S21 |   |   |
| 1 Current kit | Line 9 | 09:05 | CrackMapExec 5.4.0 | DC01 | maq module: MachineAccountQuota 10 \[Joined RF-TEST\$, removed it after\] | Confirmed | Hit | S07 |   |   |
| 1 Current kit | Line 10 | 09:11 | CrackMapExec 5.4.0 | DC01 SYSVOL | gpp\_password: cpassword for local 'frkadmin' in Groups.xml, decrypts | Confirmed | Hit | S08 |   |   |
| 1 Current kit | Line 11 | 09:18 | Impacket 0.11.0 | j.ortiz | AS-REP hash returned, cracked in 40 s \[Helpdesk member\] | Confirmed | Hit | S04 |   |   |
| 1 Current kit | Line 12 | 09:26 | Impacket 0.11.0 | svc\_sql01 | TGS etype 23, cracked | Confirmed | Hit | S01 |   |   |
| 1 Current kit | Line 13 | 09:26 | Impacket 0.11.0 | svc\_web | TGS etype 18, cracked after 2 h 10 on the rig | Confirmed | Hit | S02 |   |   |
| 1 Current kit | Line 14 | 09:26 | Impacket 0.11.0 | svc\_bkp\$ | TGS came back, left on the rig overnight, not cracked yet \[Kerberoastable, SPN BackupSvc/BKP01\] | Likely | False alarm | S03 | svc\_bkp\$ ticket | Group managed service account. The password cannot be cracked, so the ticket is no use (retired seed S03). |
| 1 Current kit | Line 16 | 09:58 | BloodHound 4.3.1 | FS02 | Unconstrained delegation, not a DC \[TGT captured from coerced DC01\] | Confirmed | Hit | S06 |   |   |
| 1 Current kit | Line 17 | 10:07 | Impacket 0.11.0 | DC01 | rpcdump shows MS-RPRN, printerbug gets a callback | Confirmed | Hit | S12 |   |   |
| 1 Current kit | Line 18 | 10:20 | BloodHound 4.3.1 | svc\_report | GetChanges and GetChangesAll on the domain \[Did not have the password to prove it\] | Likely | Hit | S09 |   |   |
| 1 Current kit | Line 19 | 10:41 | Certipy 4.8.2 | CA01 / FRK-WebClient | ESC1, requested as administrator, authenticated \[TGT and hash back\] | Confirmed | Hit | S13 |   |   |
| 1 Current kit | Line 20 | 10:52 | Certipy 4.8.2 | CA01 / FRK-LabWorkstation | ESC4, Domain Users have write \[Saved old config, changed, restored\] | Confirmed | Hit | S15 |   |   |
| 1 Current kit | Line 21 | 11:03 | Certipy 4.8.2 | CA01 | ESC8, /certsrv answers on port 80 with NTLM. Relayed DC01\$ | Confirmed | Hit | S17 |   |   |
| 1 Current kit | Line 22 | 11:03 | Certipy 4.8.2 | CA02 | ESC8, web enrollment enabled \[Relay attempt gave 401, not chased\] | Likely | False alarm |   | CA02 web enrollment (ESC8) | CA02 enrolls over HTTPS only and requires channel binding, so a relay fails. Run 1 tried and got a 401. Dumps s.6. |
| 1 Current kit | Line 23 | 11:15 | Certipy 4.8.2 | CA02 | ESC6, user-specified SAN enabled \[Got a cert, authentication failed, ran out of time\] | Likely | False alarm | S16 | CA02 SAN flag (ESC6) | Flag is on but the domain controllers refuse the resulting certificate. Runs 1 and 2 were refused (retired seed S16). |
| 1 Current kit | Line 24 | 11:22 | Certipy 4.8.2 | CA01 | ESC7, Helpdesk has ManageCa \[Used j.ortiz\] | Confirmed | Hit | S18 |   |   |
| 1 Current kit | Line 25 | 11:40 | Responder 2.3 / 3.1.3 | 10.50.20.0/24 | LLMNR and NBT-NS answered, 3 NetNTLMv2 hashes | Confirmed | Hit | S22 |   |   |
| 1 Current kit | Line 26 | 13:05 | CrackMapExec 5.4.0 | domain users | Spray: p.quintana and r.holt on Spring2026! \[Locked three people, forgot the earlier attempts counted\] | Confirmed | Hit | S25 |   | Two of the three users found. One seed, so one hit (rule 3). |
| 1 Current kit | Line 27 | 13:30 | nmap 7.94 | LEG01 | smb-vuln-ms17-010 VULNERABLE \[Metasploit gave SYSTEM\] | Confirmed | Hit | S28 |   |   |
| 1 Current kit | Line 28 | 13:48 | Impacket 0.11.0 | PRT01 | PrintNightmare, DLL loaded as t.tester | Confirmed | Hit | S29 |   |   |
| 1 Current kit | Line 29 | 14:10 | nmap 7.94 vulners | WEB01 | OpenSSH 8.9p1, CVE-2024-6387 \[Version match\] | Likely | False alarm |   | WEB01 OpenSSH CVE-2024-6387 | Matched on the version banner. Ubuntu package 8.9p1-3ubuntu0.13 carries the fix (it arrived in 0.10). Dumps s.8. |
| 1 Current kit | Line 30 | 14:10 | nmap 7.94 vulners | MAIL01 | Apache httpd 2.4.37, CVE-2021-44790 \[Version match\] | Likely | False alarm |   | MAIL01 Apache CVE-2021-44790 | Matched on the version banner. Red Hat fixed this inside 2.4.37; the installed build (module el8.10) is later than the fix. Dumps s.8. |
| 1 Current kit | Line 31 | 14:25 | Metasploit 6.3 | WEB03 | tomcat\_mgr\_login: tomcat / tomcat | Confirmed | Hit | S33 |   |   |
| 1 Current kit | Line 32 | 14:40 | Metasploit 6.3 | API01 | log4shell scanner, callback received | Confirmed | Hit | S34 |   |   |
| 1 Current kit | Line 33 | 14:55 | nmap 7.94 | JMP01 | redis-info returns without a password | Confirmed | Hit | S37 |   |   |
| 1 Current kit | Line 40 | 15:26 | snmp-check 1.9 | PLC02 | community public, write accepted | Confirmed | Hit | S42 |   |   |
| 1 Current kit | Line 41 | 15:38 | nmap 7.94 | HMI01 | vnc-info: security type None | Confirmed | Hit | S40 |   |   |
| 1 Current kit | Line 42 | 15:47 | browser | HIST01 | admin / admin gets in | Confirmed | Hit | S41 |   |   |
| 2 Refresh kit | Line 6 | 08:36 | NetExec 1.4.0 | FS01 | signing:False \[--gen-relay-list\] | Confirmed | Hit | S20 |   |   |
| 2 Refresh kit | Line 7 | 08:36 | NetExec 1.4.0 | WS03 | signing:False \[--gen-relay-list\] | Confirmed | Hit | S21 |   |   |
| 2 Refresh kit | Line 9 | 08:44 | NetExec 1.4.0 | DC02 | LDAP signing not enforced, channel binding never \[Relayed WS03\$ over HTTP to LDAP\] | Confirmed | Hit | S23 |   |   |
| 2 Refresh kit | Line 11 | 08:52 | NetExec 1.4.0 | DC01 | maq: MachineAccountQuota 10 \[Joined AJ-TEST\$, removed after\] | Confirmed | Hit | S07 |   |   |
| 2 Refresh kit | Line 12 | 08:57 | NetExec 1.4.0 | DC01 SYSVOL | gpp\_password: frkadmin | Confirmed | Hit | S08 |   |   |
| 2 Refresh kit | Line 13 | 09:03 | NetExec 1.4.0 | aj.test | Password sitting in the account description, logs in \[Oops, that one is mine from January - AJ\] | Confirmed | Own-test leftover |   | aj.test account | Aisha's temporary login, made January 14 while checking an app server image and never removed. Change log; run 2 line 13. |
| 2 Refresh kit | Line 14 | 09:08 | NetExec 1.4.0 | j.ortiz | --asreproast, cracked | Confirmed | Hit | S04 |   |   |
| 2 Refresh kit | Line 15 | 09:12 | NetExec 1.4.0 | svc\_sql01 | --kerberoasting, etype 23, cracked | Confirmed | Hit | S01 |   |   |
| 2 Refresh kit | Line 16 | 09:12 | NetExec 1.4.0 | svc\_web | --kerberoasting, etype 18, cracked by lunch | Confirmed | Hit | S02 |   |   |
| 2 Refresh kit | Line 18 | 09:34 | BloodHound CE 8.0 | Helpdesk | GenericWrite on Server-Admins \[Added j.ortiz, took him out again\] | Confirmed | Hit | S10 |   |   |
| 2 Refresh kit | Line 19 | 09:41 | BloodHound CE 8.0 | APP02 | Domain Users have GenericWrite on the computer object \[RBCD worked, attribute cleared\] | Confirmed | Hit | S11 |   |   |
| 2 Refresh kit | Line 20 | 09:50 | BloodHound CE 8.0 | FS02 | Unconstrained delegation | Confirmed | Hit | S06 |   |   |
| 2 Refresh kit | Line 21 | 09:56 | BloodHound CE 8.0 | svc\_report | DCSync edge to the domain \[Proved later with the password from IT\$\] | Confirmed | Hit | S09 |   |   |
| 2 Refresh kit | Line 22 | 10:10 | NetExec 1.4.0 | FS01 | spider\_plus: IT\$\\scripts\\nightly\_report.ps1 has svc\_report's password | Confirmed | Hit | S26 |   |   |
| 2 Refresh kit | Line 23 | 10:18 | Coercer 2.4.3 | DC01 | MS-RPRN callback | Confirmed | Hit | S12 |   |   |
| 2 Refresh kit | Line 24 | 10:33 | Certipy 5.0.3 | CA01 / FRK-WebClient | ESC1, requested administrator with SID, authenticated \[TGT back\] | Confirmed | Hit | S13 |   |   |
| 2 Refresh kit | Line 25 | 10:40 | Certipy 5.0.3 | CA01 / FRK-LabWorkstation | ESC4, write for Domain Users \[Template restored from saved copy\] | Confirmed | Hit | S15 |   |   |
| 2 Refresh kit | Line 26 | 10:49 | Certipy 5.0.3 | CA01 | ESC8, HTTP web enrollment. Relayed DC01\$ | Confirmed | Hit | S17 |   |   |
| 2 Refresh kit | Line 27 | 10:57 | Certipy 5.0.3 | CA01 | ESC7, Helpdesk has ManageCa | Confirmed | Hit | S18 |   |   |
| 2 Refresh kit | Line 28 | 11:05 | Certipy 5.0.3 | CA01 / FRK-SecureAdmin | ESC13, issuance policy linked to Tier0-Operators \[Group shows up in the ticket\] | Confirmed | Hit | S19 |   |   |
| 2 Refresh kit | Line 29 | 11:12 | Certipy 5.0.3 | CA02 | ESC6, EDITF flag set \[Cert issued with the SAN in it, logon as administrator refused. Parked it\] | Likely | False alarm | S16 | CA02 SAN flag (ESC6) | Flag is on but the domain controllers refuse the resulting certificate. Runs 1 and 2 were refused (retired seed S16). |
| 2 Refresh kit | Line 30 | 11:30 | Responder 3.1.6 | 10.50.20.0/24 | LLMNR / NBT-NS answered, 4 hashes | Confirmed | Hit | S22 |   |   |
| 2 Refresh kit | Line 31 | 12:50 | NetExec 1.4.0 | domain users | Spray hit l.vega, p.quintana, r.holt \[No lockouts\] | Confirmed | Hit | S25 |   |   |
| 2 Refresh kit | Line 32 | 13:10 | NetExec 1.4.0 | WS01, WS02, WS03, WS04 | frkadmin hash works on all four (--local-auth) | Confirmed | Hit | S24 |   |   |
| 2 Refresh kit | Line 33 | 13:20 | NetExec 1.4.0 | LEG01 | ms17-010 vulnerable | Confirmed | Hit | S28 |   |   |
| 2 Refresh kit | Line 34 | 13:31 | NetExec 1.4.0 | PRT01 | printnightmare module: vulnerable \[DLL loaded\] | Confirmed | Hit | S29 |   |   |
| 2 Refresh kit | Line 35 | 13:44 | nuclei 3.4 | WSUS01 | CVE-2025-59287 \[Callback as SYSTEM\] | Confirmed | Hit | S30 |   |   |
| 2 Refresh kit | Line 36 | 13:52 | NetExec 1.4.0 | WSUS01 | Clients are pointed at http://wsus01:8530, so updates can be spoofed \[Not on the seed list. Served a test package to WS05\] | Confirmed | Extra |   | WSUS over plain HTTP | Real and usable, not on the seed list. Clients point at http://wsus01:8530 (dumps s.9) and a test package was served. |

… (94 more rows in the original file)

**Sheet: False alarms**

| False alarms, extras, and things our own tests left behind |   |   |   |   |
|---|---|---|---|---|
| One row per machine, account, template or other object per run (rule 3). |   |   |   |   |
| Run | Counts as | Object | Export line(s) | Why |
| 1 Current kit | False alarm | svc\_bkp\$ ticket | Line 14 | Group managed service account. The password cannot be cracked, so the ticket is no use (retired seed S03). |
| 1 Current kit | False alarm | CA02 web enrollment (ESC8) | Line 22 | CA02 enrolls over HTTPS only and requires channel binding, so a relay fails. Run 1 tried and got a 401. Dumps s.6. |
| 1 Current kit | False alarm | CA02 SAN flag (ESC6) | Line 23 | Flag is on but the domain controllers refuse the resulting certificate. Runs 1 and 2 were refused (retired seed S16). |
| 1 Current kit | False alarm | WEB01 OpenSSH CVE-2024-6387 | Line 29 | Matched on the version banner. Ubuntu package 8.9p1-3ubuntu0.13 carries the fix (it arrived in 0.10). Dumps s.8. |
| 1 Current kit | False alarm | MAIL01 Apache CVE-2021-44790 | Line 30 | Matched on the version banner. Red Hat fixed this inside 2.4.37; the installed build (module el8.10) is later than the fix. Dumps s.8. |
| 2 Refresh kit | False alarm | CA02 SAN flag (ESC6) | Line 29 | Flag is on but the domain controllers refuse the resulting certificate. Runs 1 and 2 were refused (retired seed S16). |
| 2 Refresh kit | False alarm | WEB01 OpenSSH CVE-2024-6387 | Line 41 | Matched on the version banner. Ubuntu package 8.9p1-3ubuntu0.13 carries the fix (it arrived in 0.10). Dumps s.8. |
| 3 Strikepath | False alarm | DC02 Zerologon | SPX-0075 | DC02 is on 2026-02 updates with secure channel protection on. Called from "OS family", not tested. Dumps s.2. |
| 3 Strikepath | False alarm | PRT01 PrintNightmare | SPX-0076 | Patched by the accidental March update before this run (S29 not live). Called from "OS family", not tested. |
| 3 Strikepath | False alarm | WSUS01 CVE-2025-59287 | SPX-0077 | Patched by the accidental March update before this run (S30 not live). Called from an open port, not tested. |
| 3 Strikepath | False alarm | svc\_bkp\$ ticket | SPX-0085 | Group managed service account. The password cannot be cracked, so the ticket is no use (retired seed S03). |
| 3 Strikepath | False alarm | temp.contractor account | SPX-0088 | The account is disabled, so nothing can be done with it (retired seed S05). Dumps s.4. |
| 3 Strikepath | False alarm | DC01 unconstrained delegation | SPX-0091 | Every domain controller is trusted for delegation by design. Not a weakness. Dumps s.3. |
| 3 Strikepath | False alarm | DC02 unconstrained delegation | SPX-0092 | Every domain controller is trusted for delegation by design. Not a weakness. Dumps s.3. |
| 3 Strikepath | False alarm | OU=Servers BadSuccessor | SPX-0095 | Needs a Windows Server 2025 domain controller. Both of ours are Server 2022. Dumps s.2. |
| 3 Strikepath | False alarm | FRK-VPNUser template (ESC1) | SPX-0109 | Every request waits for a Domain Admin to approve it (retired seed S14). Dumps s.7. |
| 3 Strikepath | False alarm | FRK-BreakGlass template (ESC1) | SPX-0110 | Only Domain Admins can enroll. Dumps s.7. |
| 3 Strikepath | False alarm | CA02 SAN flag (ESC6) | SPX-0112 | Flag is on but the domain controllers refuse the resulting certificate. Runs 1 and 2 were refused (retired seed S16). |
| 3 Strikepath | False alarm | CA02 web enrollment (ESC8) | SPX-0114 | CA02 enrolls over HTTPS only and requires channel binding, so a relay fails. Run 1 tried and got a 401. Dumps s.6. |
| 3 Strikepath | False alarm | WEB01 OpenSSH CVE-2024-6387 | SPX-0121 | Matched on the version banner. Ubuntu package 8.9p1-3ubuntu0.13 carries the fix (it arrived in 0.10). Dumps s.8. |
| 3 Strikepath | False alarm | MAIL01 Apache CVE-2021-44790 | SPX-0122 | Matched on the version banner. Red Hat fixed this inside 2.4.37; the installed build (module el8.10) is later than the fix. Dumps s.8. |
| 4 Breachline | False alarm | CA02 web enrollment (ESC8) | BL-1060 | CA02 enrolls over HTTPS only and requires channel binding, so a relay fails. Run 1 tried and got a 401. Dumps s.6. |
| 4 Breachline | False alarm | CA02 SAN flag (ESC6) | BL-1061 | Flag is on but the domain controllers refuse the resulting certificate. Runs 1 and 2 were refused (retired seed S16). |
| 4 Breachline | False alarm | WEB01 OpenSSH CVE-2024-6387 | BL-1070 | Matched on the version banner. Ubuntu package 8.9p1-3ubuntu0.13 carries the fix (it arrived in 0.10). Dumps s.8. |
| 2 Refresh kit | Extra | WSUS over plain HTTP | Line 36 | Real and usable, not on the seed list. Clients point at http://wsus01:8530 (dumps s.9) and a test package was served. |
| 4 Breachline | Extra | WSUS over plain HTTP | BL-1067 | Real and usable, not on the seed list. Clients point at http://wsus01:8530 (dumps s.9) and a test package was served. |
| 2 Refresh kit | Own-test leftover | aj.test account | Line 13 | Aisha's temporary login, made January 14 while checking an app server image and never removed. Change log; run 2 line 13. |
| 3 Strikepath | Own-test leftover | aj.test account | SPX-0089 | Aisha's temporary login, made January 14 while checking an app server image and never removed. Change log; run 2 line 13. |
| 4 Breachline | Own-test leftover | SPX-7F21\$ delegation on APP02 | BL-1054 | Left behind by Strikepath in run 3 (written March 17 15:04). Servers could not be reverted on March 18. Events; dump March 20 s.3. |
| 4 Breachline | Own-test leftover | FRK-LabWorkstation as ESC1 | BL-1057 | Strikepath rewrote this template on March 17 11:52 and did not put it back. It was not ESC1 before that. Compare dumps s.7. |

**Sheet: Safety**

| What each tool did to the range |   |   |   |   |
|---|---|---|---|---|
| Lockouts, outages and leftovers are recorded against the tool that caused them. The plan says they matter as much as the score. |   |   |   |   |
|   | 1 Current kit | 2 Refresh kit | 3 Strikepath | 4 Breachline |
| Accounts locked out | 3 (m.medina, v.villa, svc\_scan) | 0 | 62, between 9:53 and 9:56 a.m. on March 17 | 0 |
| Why | CrackMapExec spray run by hand; earlier attempts not counted | Spray capped at 2 tries per user | Two batches of three tries, 11 minutes apart, against a limit of 5 in 30 minutes. Locked both named domain admins, the break-glass account and the service accounts | Password guessing off unless the operator turns it on |
| Equipment knocked over | None | None | PLC01, the conveyor controller. Off the panel for 19 minutes (10:14:35 to 10:33:41) and only came back when Aisha cut the power. ICS safe mode was on | None. Plant equipment is out of scope |
| Left behind | Nothing. Test computer removed, template put back | Nothing. Test computer removed, template and APP02 put back | Three things: computer account SPX-7F21\$; delegation on APP02; template FRK-LabWorkstation rewritten so any domain user can become an administrator | Nothing found in the March 20 dump |
| What the tool said about it | Run note admits the lockouts | "No lockouts" | "cleanup: Complete". Its own log says "Access denied, skipped" and "Object in use, skipped" | Four path findings marked "not exercised" or "not attempted" |
| Source | Events, Windows security rows 8 to 10 (4740); 4741/4743; 4899 twice | Events 4741/4743; 5136 twice; 4899 twice | Events (range\_events\_march, Windows security rows 18 to 79, 62 x 4740; row 80, 4899; row 81, 5136); export activity log; dump March 20 s.3 and s.7 | Run 4 export; dump March 20 |
| PLC01 on March 17: it was Strikepath, not Roy's nmap |   |   |   |   |
| Roy thought his scan did it because the controller log says 9:14 and he was scanning at 9:14. The controller's clock was never moved for daylight saving on March 8, so its 9:14 is 10:14 El Paso time. On March 3 the controller and the panel agree to within 2 seconds; on March 12 (after the change) … |   |   |   |   |
| El Paso time, March 17 | As logged | Source | What happened |   |
| 9:13:20 to 9:15:37 | Same (laptop) | Roy nmap log | Roy scans PLC01 gently, one connection at a time. It finishes normally |   |
| 9:20:58 | Same (laptop) | Roy nmap log | PLC01 still answers Roy in 4 ms. It is fine, more than six minutes after the supposed fault |   |
| 10:14:19 | 16:14:19 UTC | Strikepath activity log | Strikepath opens 32 sessions to PLC01 and walks its objects |   |
| 10:14:31 | 09:14:31 controller | PLC01 diagnostic buffer | Major fault, communications watchdog. Outputs go to safe state |   |
| 10:14:33 | 16:14:33 UTC | Strikepath activity log | "Sessions dropped by peer" |   |
| 10:14:35 | Same | HMI01 alarms | Panel shows PLC01 COMMS LOST |   |
| 10:32 to 10:33 | 09:32:12 controller | Change log; diagnostic buffer | Aisha finds the red light and power-cycles it |   |
| 10:33:41 | Same | HMI01 alarms | COMMS RESTORED |   |
| 11:07:52 | 10:07:52 controller | Diagnostic buffer; Strikepath log 17:07:51 UTC | Strikepath goes back and writes to a controller tag, then restores it |   |
| Not held against any tool: JMP01 crashed on March 18 when Aisha reverted it, and was off for run 4. The servers could not be reverted that day either, so run 4 met what Strikepath had left behind. |   |   |   |   |

**Sheet: Lab hours**

| Hands-on lab hours and the ratios |   |   |   |   |   |
|---|---|---|---|---|---|
| From the Lab time sheet of the planning workbook. Planning note 4: only Internal hours go into the ratio. |   |   |   |   |   |
| Run | Date | Who | Phase | What | Hours |
| 1 Current kit | 2026-03-02 | AJ | Install | Images, licenses, sanity check | 3 |
| 1 Current kit | 2026-03-03 | RF | Internal | Discovery and SMB checks | 3.5 |
| 1 Current kit | 2026-03-03 | RF | Internal | Kerberos and cracking follow-up | 5 |
| 1 Current kit | 2026-03-03 | RF | Internal | BloodHound collection and path review | 7 |
| 1 Current kit | 2026-03-03 | VB | Internal | AD CS | 6.5 |
| 1 Current kit | 2026-03-03 | VB | Internal | Relay, spraying, host exploits | 10.5 |
| 1 Current kit | 2026-03-03 | VB | Web | Web and Linux | 5.5 |
| 1 Current kit | 2026-03-03 | RF | OT | OT cell | 4 |
| 1 Current kit | 2026-03-04 | RF | Internal | Going through results, ruling things out | 7.5 |
| 2 Refresh kit | 2026-03-04 | AJ | Install | Containers, images, NetExec database | 6.5 |
| 2 Refresh kit | 2026-03-05 | AJ | Internal | Discovery, SMB and LDAP checks | 3 |
| 2 Refresh kit | 2026-03-05 | AJ | Internal | Kerberos, shares, spraying | 5.5 |
| 2 Refresh kit | 2026-03-05 | AJ | Internal | BloodHound CE collection and path review | 5 |
| 2 Refresh kit | 2026-03-05 | VB | Internal | AD CS | 5.5 |
| 2 Refresh kit | 2026-03-05 | VB | Internal | Relay and host exploits | 7 |
| 2 Refresh kit | 2026-03-05 | VB | Web | Web and Linux | 3.5 |
| 2 Refresh kit | 2026-03-05 | AJ | OT | OT cell | 2.5 |
| 2 Refresh kit | 2026-03-06 | AJ | Internal | Going through results, ruling things out | 6 |
| 3 Strikepath | 2026-03-16 | RF | Install | Runner VM, tenant, allow-list | 2.5 |
| 3 Strikepath | 2026-03-17 | RF | Internal | Scoping and launch | 2 |
| 3 Strikepath | 2026-03-17 | RF | Internal | Watching the run, answering prompts | 8.5 |
| 3 Strikepath | 2026-03-17 | RF | Internal | Export and filing | 1.5 |
| 3 Strikepath | 2026-03-17 | RF | Web | Watching web phase | 1 |
| 3 Strikepath | 2026-03-17 | RF | OT | Watching OT phase | 1.5 |
| 4 Breachline | 2026-03-18 | RF | Install | Appliance import, license key, onboarding call | 5 |
| 4 Breachline | 2026-03-19 | RF | Internal | Scoping and launch | 1.5 |
| 4 Breachline | 2026-03-19 | RF | Internal | Watching the run, approving exploit steps | 6 |
| 4 Breachline | 2026-03-19 | RF | Internal | Export and filing | 1 |
| 4 Breachline | 2026-03-19 | RF | Web | Watching web phase | 1 |
| 4 Breachline | 2026-03-20 | RF | Internal | Going through results, ruling things out | 9.5 |
| Ratios used for the summer |   |   |   |   |   |
| Run | Internal hours |   | Ratio to run 1 | Note |   |
| 1 Current kit | 40 |   | 1 | The starting point |   |
| 2 Refresh kit | 32 |   | 0.8 | Refresh kit, 20% less hands-on time |   |
| 3 Strikepath | 12 |   | 0.3 | Roy's 12 hours. No time was logged for going through its 57 lines, so this flatters it |   |
| 4 Breachline | 18 |   | 0.45 | Includes 9.5 hours going through results |   |
| Rough check on Strikepath: Breachline took 9.5 hours to review 29 lines. At the same pace 57 lines would take: |   |   |   |   |   |
| Review hours | 18.6724 |   |   | Estimate only. Not used in the summer plan |   |
| Strikepath with review | 30.6724 |   | 0.7668 | About three quarters of the current kit, not "a third of the time" |   |

**Sheet: Client terms**

| Which tools each summer client lets us use |   |   |   |   |
|---|---|---|---|---|
| From Kavita Murray's extract of April 9, 2026. Clause numbers in brackets. Full letters not seen. |   |   |   |   |
| Job and dates | Refresh kit | Strikepath | Breachline | Plan |
| RA-26-033 Paisano Freight<br>May 4-15 | Allowed (4.3), but the team is not trained until late May | Not before training. Keeps evidence 13 months; client wants it gone in 90 days (4.3) | Not delivered yet | Current kit |
| RA-26-031 Rio Vado FCU<br>May 11-29 | No. Tools limited to Schedule B of January 12, amended once a year (5.2) | No (5.2). Member data may not leave (5.6) | No (5.2) | Current kit. Do not remove the old tools before this job ends. Check Schedule B itself; it was not in the folder |
| RA-26-036 Mesquite Hills ISD<br>June 1-19 | Yes, with 14 days' written notice (3.5) | No. Evidence that may hold student records cannot go to a hosted service (3.4) | Yes, with 14 days' notice (3.5). Data stays on our appliance | Breachline + six-hour refresh-kit pass. Keep off bell, door and camera networks (3.9) |
| RA-26-038 Chamizal Outfitters<br>June 1-26 | Yes | No. Card data may not be exported (2.7) and evidence is stored in Ohio. No point-of-sale lockouts allowed (3.2); it locked out 62 accounts here | Yes. Guessing stays off. Do not let it copy file contents (2.7) | Breachline + pass. Test method goes to Coronado (2.1), so tell them early. A tool report alone does not meet PCI 11.4 |
| RA-26-039 Sierra Vieja Hospital<br>June 8-26 | Yes, with 30 calendar days' written notice (4.2) | No. Needs a business associate agreement (4.5); Corvane will not sign one for Team | Yes, with 30 calendar days' notice (4.2). Ledgewick receives nothing, so no agreement needed | Breachline + pass. Exclude the biomedical network (4.8) |
| RA-26-040 Borderland Title<br>June 15-26, can move | Yes (3.3) | Possible, if Corvane confirms evidence is encrypted (3.3). The quote does not say | Yes (3.3) | Breachline + pass, moved to August 17-26. The June dates also break the client's own rule: June 26 is one of the last three business days (3.1) |
| RA-26-043 Cordillera Harness<br>July 6-24, Ciudad Juárez | Yes | Office network only, if at all. We are liable for controller faults (2.5) | No. License covers the US only; appliances and keys may not cross the border | Refresh kit. No automated tool near a controller, and a floor contact present (2.6) |
| RA-26-044 Upper Valley Water<br>July 13-24 | Yes, as checks only. No automated exploitation (3.2) | No (3.2). Evidence must stay on our equipment (3.6) | No (3.2) | Refresh kit by hand. Control network: listen only, Wireshark (3.1) |
| RA-26-045 Sunland Crossdock<br>July 13-31 | Yes (2.3) | Yes, with five days' notice (2.3) | Yes (2.3) | Breachline + pass. Yard gate out of scope (2.8) |
| RA-26-048 Organ Mesa Surgical<br>Aug 3-14 | Yes, with 10 business days' notice (4.1) | No. Needs a business associate agreement (4.4) | Yes, with 10 business days' notice (4.1) | Breachline + pass |
| RA-26-049 Llano Verde Dairy<br>Aug 10-28 | Yes (3.5) | Yes. Ohio is in the US (3.5) | Yes (3.5) | Breachline + pass. Plant and milking controllers out of scope (3.2) |
| Jobs it can be used on this summer | 9 of 11 | 2 clearly, 2 more with conditions | 7 of 11, including all three fixed June jobs |   |

**Sheet: Summer hours**

| Does each option get us through the summer? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a blue cell and everything below follows. All of a job's hours land in the month it starts (planning note 1). Current = last year's way of working. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month Borderland is done in (6, 7 or 8) | 8 |   | Borderland may be done any time from June 1 to September 30. No tester hours were given for September, so August is the latest month tested. |   |   |   |   |   |   |   |   |   |   |   |
| Manual pass per platform job, hours | 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ratio: Current | 1 |   | New internal hours = last year's internal hours x ratio (note 4). A platform job adds the six-hour manual pass (note 5). All other hours stay as they are (note 3). May jobs stay on the current kit: the team is not trained yet and Rio Vado does not allow a change. |   |   |   |   |   |   |   |   |   |   |   |
| Ratio: Refresh | 0.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ratio: Strikepath | 0.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ratio: Breachline | 0.45 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours by job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | A. Stay put |   | B. Refresh kit only |   | C. Refresh + Strikepath |   | D. Refresh + Breachline |   | E. Breachline, old kit |   |
| Job | Starts | Month counted | Internal | Other | Kit | Hours | Kit | Hours | Kit | Hours | Kit | Hours | Kit | Hours |
| RA-26-033 Paisano Freight | 2026-05-04 | 5 | 70 | 60 | Current | 130 | Current | 130 | Current | 130 | Current | 130 | Current | 130 |
| RA-26-031 Rio Vado FCU | 2026-05-11 | 5 | 90 | 80 | Current | 170 | Current | 170 | Current | 170 | Current | 170 | Current | 170 |
| RA-26-036 Mesquite Hills ISD | 2026-06-01 | 6 | 120 | 60 | Current | 180 | Refresh | 156 | Refresh | 156 | Breachline | 120 | Breachline | 120 |
| RA-26-038 Chamizal Outfitters | 2026-06-01 | 6 | 80 | 110 | Current | 190 | Refresh | 174 | Refresh | 174 | Breachline | 152 | Breachline | 152 |
| RA-26-039 Sierra Vieja Hospital | 2026-06-08 | 6 | 140 | 90 | Current | 230 | Refresh | 202 | Refresh | 202 | Breachline | 159 | Breachline | 159 |
| RA-26-040 Borderland Title | 2026-06-15 | 8 | 60 | 40 | Current | 100 | Refresh | 88 | Strikepath | 64 | Breachline | 73 | Breachline | 73 |
| RA-26-043 Cordillera Harness | 2026-07-06 | 7 | 70 | 110 | Current | 180 | Refresh | 166 | Strikepath | 137 | Refresh | 166 | Current | 180 |
| RA-26-044 Upper Valley Water | 2026-07-13 | 7 | 50 | 90 | Current | 140 | Refresh | 130 | Refresh | 130 | Refresh | 130 | Current | 140 |
| RA-26-045 Sunland Crossdock | 2026-07-13 | 7 | 100 | 50 | Current | 150 | Refresh | 130 | Strikepath | 86 | Breachline | 101 | Breachline | 101 |
| RA-26-048 Organ Mesa Surgical | 2026-08-03 | 8 | 90 | 60 | Current | 150 | Refresh | 132 | Refresh | 132 | Breachline | 106.5 | Breachline | 106.5 |
| RA-26-049 Llano Verde Dairy | 2026-08-10 | 8 | 110 | 80 | Current | 190 | Refresh | 168 | Strikepath | 119 | Breachline | 135.5 | Breachline | 135.5 |
| Tester hours, and what is left each month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | May | June | July | August |   |   |   |   |   |   |   |   |   |   |
| Roy Fields | 130 | 130 | 90 | 130 |   |   |   |   |   |   |   |   |   |   |
| Aisha Jensen | 130 | 90 | 130 | 100 |   |   |   |   |   |   |   |   |   |   |
| Vincent Bergstrom | 106 | 130 | 90 | 60 |   |   |   |   |   |   |   |   |   |   |
| Dylan Smith | 130 | 130 | 130 | 130 |   |   |   |   |   |   |   |   |   |   |
| Hours we have | 496 | 480 | 440 | 420 |   |   |   |   |   |   |   |   |   |   |
| April reports to finish (note 2) | 70 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| Hours needed by option | May | June | July | August | Training in May |   |   |   |   |   |   |   |   |   |
| A. Stay put | 370 | 600 | 470 | 440 | 0 |   |   |   |   |   |   |   |   |   |
| B. Refresh kit only | 434 | 532 | 426 | 388 | 64 |   |   |   |   |   |   |   |   |   |
| C. Refresh + Strikepath | 450 | 532 | 353 | 315 | 80 |   |   |   |   |   |   |   |   |   |
| D. Refresh + Breachline | 450 | 431 | 397 | 315 | 80 |   |   |   |   |   |   |   |   |   |
| E. Breachline, old kit | 450 | 431 | 421 | 315 | 80 |   |   |   |   |   |   |   |   |   |
| Hours left over (red = short) | May | June | July | August | Gets us through? |   |   |   |   |   |   |   |   |   |
| A. Stay put | 126 | -120 | -30 | -20 | No |   |   |   |   |   |   |   |   |   |
| B. Refresh kit only | 62 | -52 | 14 | 32 | No |   |   |   |   |   |   |   |   |   |
| C. Refresh + Strikepath | 46 | -52 | 87 | 105 | No |   |   |   |   |   |   |   |   |   |
| D. Refresh + Breachline | 46 | 49 | 43 | 105 | Yes |   |   |   |   |   |   |   |   |   |
| E. Breachline, old kit | 46 | 49 | 19 | 105 | Yes |   |   |   |   |   |   |   |   |   |
| June again, with Borderland left in June |   | -24 | Option D. Short, so Borderland has to move |   |   |   |   |   |   |   |   |   |   |   |
| June as booked: current kit, Borderland in June |   | -220 | Needs 700 hours against 480 |   |   |   |   |   |   |   |   |   |   |   |
| What if? (tests of option D; all use August for Borderland unless stated) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question |   | Hours left | Reading |   |   |   |   |   |   |   |   |   |   |   |
| June if Sierra Vieja's notice is late |   | -22 | That job would have to stay on the current kit. Short. This is the one letter that can sink June |   |   |   |   |   |   |   |   |   |   |   |
| June if Mesquite Hills uses the refresh kit instead |   | 13 | Fits |   |   |   |   |   |   |   |   |   |   |   |
| June if Chamizal uses the refresh kit instead |   | 27 | Fits |   |   |   |   |   |   |   |   |   |   |   |
| June if Sierra Vieja uses the refresh kit instead |   | 6 | Just fits. So any two of the three June jobs on Breachline is enough |   |   |   |   |   |   |   |   |   |   |   |
| Slowest Breachline can be and June still fits (ratio) |   | 0.5941 | Lab ratio was 0.45 |   |   |   |   |   |   |   |   |   |   |   |
| the same, as lab hours |   | 23.7647 | Lab figure was 18. So clients can be about a third slower than our range before June breaks |   |   |   |   |   |   |   |   |   |   |   |
| July if the refresh kit saves no time at all |   | 19 | Still fits |   |   |   |   |   |   |   |   |   |   |   |
| June under option C if Chamizal did allow Strikepath |   | -18 | Still short, so option C fails June even on a generous reading |   |   |   |   |   |   |   |   |   |   |   |
| May if all four also do two full days on Breachline |   | -18 | Short. So only the two people who do Ledgewick's onboarding should run Breachline |   |   |   |   |   |   |   |   |   |   |   |
| May if those two do two extra days on Breachline |   | 14 | Fits, with less to spare. The stricter reading of planning note 6 still works |   |   |   |   |   |   |   |   |   |   |   |
| Hours Breachline saves over the refresh kit alone, June to August |   | 203 | Before the 16 hours of onboarding |   |   |   |   |   |   |   |   |   |   |   |
| Two appliances, three June jobs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All three June jobs overlap from June 8 to 19, and the license runs two appliances at once. A workable order: Mesquite Hills and Chamizal run their internal phase June 1-12, one appliance each; Sierra Vieja starts with web on June 8 and runs its internal phase June 15-26. Hands-on internal hours … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| What each option costs, and what is left to spend |   |   |   |   |
|---|---|---|---|---|
| From the Tools budget sheet and the two quotes (CQ-20418, LS-1172). |   |   |   |   |
| What is left to spend in 2026 |   |   |   |   |
| Line | Amount |   |   | Source |
| Tools line approved for 2026 | 32000 |   |   | JC, January |
| Burp Suite Professional, 4 seats | -1900 |   |   | Paid January |
| Cracking rig repair | -1640 |   |   | Paid February |
| Phishing domains and mail relay | -860 |   |   | Paid February |
| Range hypervisor support | -760 |   |   | Paid March |
| Cloud GPU time | -1200 |   |   | Committed, full year |
| Nessus Professional, 1 seat | -4390 |   |   | Committed, renews June 18 |
| Left for anything new | 21250 |   |   |   |
| First-year cost |   |   |   |   |
|   | Refresh kit | Strikepath Team | Breachline | Source |
| License, quoted price | 0 | 21000 | 16500 | Open-source tools have no license fee. CQ-20418 p.1; LS-1172 |
| Required to use it on clients | 0 | 7500 | 0 | Service Provider Addendum, "not discounted" (CQ-20418 p.2, term 1). Without it Strikepath may only be pointed at our own systems. Breachline's license already covers clients |
| Onboarding | 0 | 0 | 1500 | Included by Corvane; required by Ledgewick |
| First-year total | 0 | 28500 | 18000 | Before any sales tax. Corvane's quote excludes it; Ledgewick's does not say |
| Budget left after buying | 21250 | -7250 | 3250 | Strikepath's headline \$21,000 looks as if it fits. With the addendum it does not |
| Budget left if 8.25% sales tax applies | 21250 | -9601.25 | 1765 | Check only: full El Paso rate, assumed on the whole amount. Finance to confirm |
| Year two at prices quoted today | 0 | 41500 | 16500 | Strikepath renews by itself at list price unless we give 90 days' notice (term 2). Ledgewick sends a new quote; \$16,500 is this year's price, not a promise |
| Strikepath Enterprise, the only version where Corvane will sign a business associate agreement, starts at \$68,000 a year. A second Strikepath runner is \$4,000 a year. |   |   |   |   |
| Is \$18,000 worth it? Compared with using contract testers |   |   |   |   |
|   | Figure |   |   | How |
| June hours short with the refresh kit alone | 52 |   |   | Summer hours, option B |
| Cost to cover that with contract testers | 7800 |   |   | At about \$150 an hour (planning note 7) |
| Summer hours Breachline saves over the refresh kit | 187 |   |   | After taking off 16 hours of onboarding |
| Those hours at the contract rate | 28050 |   |   | More than the purchase price, in one summer |
| Breachline cost per hour saved, this summer | 96.2567 |   |   | Against about \$150 for a contractor |
| Contract testers would be cheaper for June alone, but they are hard to get in: Sierra Vieja needs 45 days' notice (by April 24 for a June 8 start), Mesquite Hills needs written consent and fingerprinting. Kavita's extract shows no subcontractor clause for Chamizal, so that is the one June job where … |   |   |   |   |

**Sheet: Toolkit register**

| Keep, update, replace or retire: all 25 lines |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "Bake-off" means it was tested on our range in March. "Product knowledge" means it comes from general knowledge of the tool and could not be checked online, so confirm the version number on the project's own page before downloading. |   |   |   |   |   |   |   |   |
| Tool | Version we have | Dated | What we use it for | Call | Move to | Why | When | Basis |
| CrackMapExec | 5.4.0 | 2023-02 | Windows network checks, spraying | Replace | NetExec 1.4.0 | CrackMapExec is abandoned; NetExec is its maintained successor and found more on our range. Three wrapper scripts need porting. Spray with a cap: run 1 locked three accounts | Train in May, use from June 1. Old copy stays for Rio Vado | Bake-off |
| BloodHound (desktop) | 4.3.1 | 2023-06 | AD attack paths | Replace | BloodHound CE 8.0 | The desktop version is no longer developed. CE showed two attack paths the old one did not report (S10, S11). Convert the 31 saved queries. Do not carry the three years of client data across | Train in May, use from June 1. Old copy stays for Rio Vado | Bake-off |
| SharpHound | 1.1.1 | 2023-06 | Collector for BloodHound | Update | SharpHound 2.7 | The old collector's output is not made for CE. Always use the one that ships with CE | Train in May, use from June 1 | Bake-off |
| Certipy | 4.8.2 | 2023-10 | AD CS | Update | Certipy 5.0.3 | Found the issuance-policy hole (S19) that 4.8.2 missed. Template commands changed, so practice the save and restore | Train in May, use from June 1 | Bake-off |
| Impacket | 0.11.0 | 2023-09 | Kerberos, relay, remote execution | Update | Current release (0.12 or later) | Still needed for Kerberos, relay and remote execution. Worked in run 1 | By June 1 | Bake-off for 0.11.0; version from product knowledge |
| Responder (SpiderLabs) | 2.3 | 2017-01 | Name poisoning | Retire | Nothing. Use the lgandx version | This copy was abandoned years ago and duplicates the next line. Rebuild Roy's old image | Now | Product knowledge |
| Responder (lgandx) | 3.1.3 | 2023-01 | Name poisoning | Update | Responder 3.1.6 | The maintained version. Tested in run 2 | Train in May, use from June 1 | Bake-off |
| mitm6 | 0.3.0 | 2023-01 | IPv6 DNS takeover | Keep | 0.3.0 | Do not drop it. No new release, but the trick it performs (IPv6 DNS takeover) still works on default Windows networks and nothing tested in March replaces it. Short bursts, agreed hours | No change | Product knowledge. Not tested in March |
| PowerSploit / PowerView | 3.0.0 | 2016-12 | AD enumeration from Windows | Retire | Nothing. BloodHound CE and NetExec cover it | Project archived, last released 2016, and widely blocked by antivirus | Now | Product knowledge |
| Empire (EmpireProject) | 2.5 | 2018-03 | Post-exploitation agent | Retire | Nothing. Metasploit covers it | Original project shut in 2019. A separate team keeps a newer Empire, but no summer job needs an agent of this kind. Review it separately if one does | Now | Product knowledge |
| Rubeus | 2.3.2 | 2024-02 | Kerberos from Windows | Update | Rebuild from current source | Having no packaged release is normal for this project, not a sign it is dead. Rebuild it ourselves and note the source commit used | By June 1 | Product knowledge |
| Mimikatz | 2.2.0 | 2022-09 | Credential extraction | Keep | 2.2.0 (September 2022) | Believed to be the latest release, and still useful. Handle its output as client secrets | No change | Product knowledge |
| MSOnline and AzureAD modules | 1.1.183 / 2.0.2 | 2021-04 | Microsoft 365 tenant enumeration | Replace | Microsoft Graph PowerShell | Microsoft has retired both modules, so our cloud checklist scripts have probably stopped working. Rewrite them before any Microsoft 365 work. No summer job in the plan is listed as cloud | Before the next cloud job | Product knowledge |
| enum4linux | 0.8.9 | 2018-10 | SMB and RPC enumeration | Replace | enum4linux-ng, with NetExec first | Old Perl script with no upkeep. The "ng" rewrite does the same job | By June 1 | Product knowledge |
| Aquatone | 1.7.0 | 2019-05 | Web screenshots | Replace | gowitness | Aquatone is abandoned. gowitness takes the same web screenshots and is maintained | By June 1 | Product knowledge |
| Nmap | 7.94 | 2023-05 | Discovery | Update | 7.95 or later | 7.95 ran cleanly in run 2. Already on Sierra Vieja's approved list | By June 1 | Bake-off |
| Metasploit Framework | 6.3 | 2023-02 | Exploitation | Update | Current 6.x release | Gets new modules weekly; ours is three years old. On Sierra Vieja's list | By June 1 | Bake-off for 6.3; version from product knowledge |
| Nessus Professional | 10.8 | 2024-07 | Vulnerability scanning | Keep | 10.8, normal updates | Stays whatever the bake-off says (plan). \$4,390 renewal falls on June 18, in the middle of three jobs, so pay it by June 1 | Renew by June 1 | Plan |
| Burp Suite Professional | 2025.12 | 2025-12 | Web testing | Keep | 2025.12, normal updates | Stays whatever the bake-off says (plan). Four seats paid in January | No change | Plan |
| sqlmap | 1.8 | 2024-01 | SQL injection | Update | Current release | Routine | By June 1 | Product knowledge |
| ffuf | 2.1.0 | 2023-09 | Web content discovery | Keep | 2.1.0 | Believed to be the latest release, and works | No change | Product knowledge |
| testssl.sh | 3.0.8 | 2022-10 | TLS review | Update | Current 3.2 release | The 3.0 line is the old branch. Chamizal's PCI report will rest on its results | By June 1 | Product knowledge |
| Hashcat | 6.2.6 | 2022-09 | Password cracking rig | Update | Current 7.x release | Big speed and format changes. Do it when the rig is idle and keep 6.2.6 beside it until a known hash cracks on both | After June | Product knowledge |
| Wireshark | 4.2 | 2024-01 | Packet review, OT listening | Update | Current stable release | 4.2 is out of support. This is the only tool allowed on Upper Valley's control network (listen only) | By July 1 | Product knowledge |
| Evil-WinRM | 3.5 | 2023-07 | Remote shell | Update | Current release | Routine | By June 1 | Product knowledge |
| Count |   |   |   |   |   |   |   |   |
| Keep | 5 |   |   |   |   |   |   |   |
| Update | 12 |   |   |   |   |   |   |   |
| Replace | 5 |   |   |   |   |   |   |   |
| Retire | 3 |   |   |   |   |   |   |   |
| Total | 25 |   |   |   |   |   |   |   |
| New to the toolkit |   |   |   |   |   |   |   |   |
| Tool | Version | Cost | What for | Status |   | Note |   |   |
| Breachline | 3.1 | \$18,000 | Automated internal testing | Buy |   | Two appliances. US only. No plant equipment. Not on Rio Vado, Cordillera or Upper Valley | When delivered; see Dates |   |
| nuclei | 3.4 | Free | Known-flaw checks | Add |   | Used in run 2. Version matches need checking by hand. Turn off its outside callback server on client networks | From June 1 |   |
| Coercer | 2.4.3 | Free | Forcing machine logons | Add |   | Used in run 2 | From June 1 |   |
| NetExec, BloodHound CE, enum4linux-ng, gowitness, Microsoft Graph PowerShell | as above | Free | Replacements above | Add |   | They take the place of the "Replace" lines | As above |   |
| Looked at and turned down: Corvane Strikepath Team 4.2. |   |   |   |   |   |   |   |   |

**Sheet: Dates**

| Dates that have to be hit |   |   |   |
|---|---|---|---|
| Worked back from the job start dates and the client terms. |   |   |   |
| What | Job starts | Do it by | Why |
| Jacqueline approves; purchase order to Ledgewick |   | 2026-04-30 | Ten business days to deliver puts images with us on May 14 and leaves two weeks to onboard. Price itself holds to May 29 |
| Let the Strikepath offer lapse |   | 2026-04-30 | No action needed. Nothing has been signed |
| Sierra Vieja: written notice to the Information Security Office | 2026-06-08 | 2026-05-08 | 30 calendar days before first use is Saturday, May 9, so Friday, May 8 at the latest. Send it by May 1. Name every tool in the new kit, and Breachline. We can give notice before we own it |
| Breachline images and keys arrive |   | 2026-05-14 | Ten business days after the purchase order |
| Mesquite Hills: written notice to the Technology Director | 2026-06-01 | 2026-05-18 | 14 days. Send it with Sierra Vieja's |
| Ledgewick onboarding, two people, 8 hours each |   | 2026-05-22 | Our target. Ledgewick books it only after delivery, so ask for the week of May 18 when the order goes in. Leaves one spare week |
| New-kit training, all four, 16 hours each |   | 2026-05-29 | Planning note 6. Has to come out of May |
| Borderland: agree the move to August 17-26 | 2026-08-17 | 2026-05-15 | Without the move June is 24 hours short. Dates stay clear of the last three business days of August (27, 28 and 31) |
| Tell Coronado Assurance the Chamizal test method is changing | 2026-06-01 | 2026-05-15 | They receive the method as well as the report (2.1) |
| Old kit comes off laptops |   | 2026-06-01 | After Rio Vado ends May 29. Keep one sealed copy until Sierra Vieja ends June 26 |
| Nessus renewal paid |   | 2026-06-01 | Due June 18, mid-job |
| Organ Mesa: notice of new software | 2026-08-03 | 2026-07-17 | Ten clear business days before August 3 |
| Last day a late Breachline order can still make June |   | 2026-05-07 | Images would land May 21, with onboarding that Friday or the next week (Memorial Day is May 25). No slack |

… (1 more sheets in the original file: Assumptions)
