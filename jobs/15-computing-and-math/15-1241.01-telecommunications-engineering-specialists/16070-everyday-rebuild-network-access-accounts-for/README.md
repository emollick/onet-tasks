# Rebuild network access accounts for contractor changeover

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16070

> **O\*NET task:** Manage user access to systems and equipment through account management and password administration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the replacement login server file, device account change list, access register and credential sheets for a water district changing contractors and staff on June 30. |
|:---|:---|
| Employer (invented) | Blacklick Microwave & Network Services, Columbus, OH |
| To hand over | TACACS+ configuration file, Excel change list, Excel access register and PDF credential sheets |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Yang, OT Communications Manager, Walnut Fork Regional Water District <gyang@walnutforkwater.org>  
> **To:** Justin Armstrong, Blacklick Microwave & Network Services, Columbus <jarmstrong@blacklickmicrowave.com>  
> **Date:** Monday, June 15, 2026  
> **Subject:** Account changes for the June 30 window, request 2026-014
>
> Justin,
>
> Request 2026-014 is signed and attached. Corrigan's contract ends June 30, Doug Carr retires the same day, and Pataskala Controls starts July 1. I want every account right when Leticia closes the window that evening, not tidied up the week after.
>
> By noon on Monday, June 22, please send me:
>
> 1. **tac_plus.conf.** The complete replacement file, ready to load at 18:00 on the 30th. Not a list of edits.
> 2. **Local account change list (.xlsx)** for the routers, switches and radios, device by device, in the order Leticia will work. Write the IOS commands out in full. Where a password goes, give the envelope or register number. No passwords in this file.
> 3. **Access register, rev 12 (.xlsx)**, on our form, as it will stand when the window closes.
> 4. **Credential sheets (one .pdf)**, for everyone getting a password and for every new break-glass envelope. I hand these out myself, so nothing on a page may belong to anyone else. Put this one on the vault share; do not email it.
>
> What I will hold you to:
>
> - Standard WF-OT-07 rev 4 governs. Follow it to the letter on usernames, dates, passwords and roles.
> - Change break-glass passwords only at the sites where section 6 requires it. Each one costs us a drive to swap the cabinet copy.
> - Generate the real passwords now. The hashes in item 1 must match the sheets in item 4. I will test them.
> - Leave the group permissions, the shared keys and svc-oxid as they are.
>
> I will sit beside Leticia in the window and enter each password from your sheets.
>
> The device exports are from June 12 and the vault log is current. Nothing will change on the network before the window.
>
> Gloria Yang

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WF-OT-07A\_Change\_Request\_2026-014.pdf](inputs/WF-OT-07A_Change_Request_2026-014.pdf) · PDF, 4 KB
- [WF-OT-07B\_Access\_Register\_rev11.xlsx](inputs/WF-OT-07B_Access_Register_rev11.xlsx) · Excel workbook, 12 KB
- [WF-OT-07\_Network\_Access\_Standard\_rev4.pdf](inputs/WF-OT-07_Network_Access_Standard_rev4.pdf) · PDF, 6 KB
- [breakglass\_vault\_log.csv](inputs/breakglass_vault_log.csv) · CSV table, 4 KB
- [cisco\_local\_users\_2026-06-12.txt](inputs/cisco_local_users_2026-06-12.txt) · text, 10 KB
- [radio\_users\_2026-06-12.csv](inputs/radio_users_2026-06-12.csv) · CSV table, 4 KB
- [tac\_plus.conf](inputs/tac_plus.conf) · CONF file, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Local\_Account\_Change\_List\_2026-014.xlsx](output/Local_Account_Change_List_2026-014.xlsx) · Excel workbook, 17 KB
- [tac\_plus.conf](output/tac_plus.conf) · CONF file, 6 KB
- [VAULT\_SHARE\_ONLY/Credential\_Sheets\_2026-014.pdf](output/VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf) · PDF, 73 KB
- [WF-OT-07B\_Access\_Register\_rev12.xlsx](output/WF-OT-07B_Access_Register_rev12.xlsx) · Excel workbook, 12 KB

VAULT\_SHARE\_ONLY/Credential\_Sheets\_2026-014.pdf (the first 4 of 10 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Gloria,
>
> All four files for request 2026-014 are ready. Every TACACS+ hash matches its credential sheet. I could not run `tac_plus -P` on the new file, because the program isn't on this machine. Leticia runs that check at step 0.2, before loading the file.
>
> **The credential sheets are not on the vault share yet.** I can't reach it from here, so please move that PDF yourself. `tac_plus.conf` shows the shared keys in clear, so I'd send it the same way. Print the sheets single-sided so no one gets another person's page on the back.
>
> **Break-glass passwords change at five sites:**
>
> | Site | New envelope | Reason (section 6.2) |
> |---|---|---|
> | WTP | BG-20-05 | Stephens had the old one out |
> | BPS-1 | BG-31-05 | Carr had it out |
> | BPS-3 | BG-33-04 | 371 days old on June 30 |
> | TNK-1 | BG-41-06 | Simmons had it out |
> | TNK-2 | BG-42-05 | Carr had it out |
>
> OPS, BPS-2, TNK-3 and RWI stay as they are. At the five sites, the cabinet copy won't work until you swap it.
>
> **Results of the standard you might not expect**
> - **Albert Begay** gets new passwords because his will be 378 days old, not because his role changes. He also comes off the OPS radio.
> - **Yuki Gilbert's** access ends June 30, 2027, under the 12-month limit, although the contract runs to 2028.
> - **Closed shared logins are still on devices.** `corrigan` is on five switches with full privileges. `fieldtech2` is on one router, one switch and two radios. The list removes them, along with Carr's local login on TNK-2-RTR-1, his radio accounts and Stephens's radio accounts.
>
> **For the window**
> - **Envelopes:** have the current ones ready for all sites except WTP and RWI. Radio changes must be made as `wfadmin`, so OPS, BPS-2 and TNK-3 get opened and resealed with the same password.
> - **Loading the file:** it has to go first. Leticia's present role can't change local accounts. She also needs her own login to the server, wf-aaa1.
> - **Access at 18:00:** Carr, Corrigan and the Corrigan poller lose TACACS+ access when the file loads, not at midnight. Pataskala's logins work from then too, so hold their sheets until July 1 if you don't want early access.
> - **Closing tests I added:** TACACS+ stops briefly so you can try each new break-glass password before sealing it. You also check whether the server log recorded any of them in clear.
>
> The device order follows your register. In the register, I entered you as issuer of rev 12, as on earlier revisions. It describes the network as it should be at close, so if a step is skipped, correct it before you issue it.
>
> Files are in /work/output:
> - tac_plus.conf
> - Local_Account_Change_List_2026-014.xlsx
> - WF-OT-07B_Access_Register_rev12.xlsx
> - VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf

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

- **Nothing**. Every login password matches its scrambled copy in the server file. The right people are added, changed or removed on every device, and emergency passwords change only at the five sites the rules require.
- **Nothing** (counts). All four files are complete and agree with each other. The new passwords match the server file, the right five sites get new emergency passwords, every leftover login is removed, and dates and roles follow the standard.
- **Nothing**. All five staff passwords match the login file. The right people are added, removed or renewed with correct dates, and emergency passwords change only at the five sites the rules require. The step list covers every device.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All four files are ready to use and agree with one another. The right accounts are opened, changed and closed, break-glass passwords change only at the five sites that need it, and every new login password matches its sheet. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every password matches its hash, and the right five break-glass sites and all leftover logins are caught in a clear, ordered run sheet. | Every password matches its hash, and every account, date and envelope decision follows the standard, including the leftover logins hidden in the device exports. | Every account, date, envelope and password follows the standard, and the five login hashes match the sheets when tested. |
| What holds it back | The possible logging of new break-glass passwords in clear text is only checked at the end, not prevented beforehand. | The register prints very small, and the risk of new passwords showing in the command log is only raised at the last steps. | The risk that new break-glass passwords get logged in clear is raised only in the last steps, with no prevention offered. |
| Why this grade | All four files are ready to use and agree with each other. Dates, roles, sites and envelope changes follow the standard exactly, the passwords test correctly, and practical safeguards go beyond what most professionals would supply. | All four files can be used as delivered. Passwords test correctly, only the five required sites change, and the step list adds safety checks and a break-glass test. Most professionals would slip somewhere in this much detail. | All four files are ready to use and agree with each other. It caught the easy-to-miss points: Begay's over-age password, leftover logins, and exactly five envelopes to change. Most professionals would slip on at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four files agree with the signed request and the District's standard. Login passwords match their sheets, the right five sites get new emergency passwords, and every leftover account is removed. Only routine filing on the secure share remains.
- **Nothing** (counts). Every password matches its stored code, the right people and sites are changed, old leftover logins are removed, and the dates follow the standard. Only normal filing and the planned pre-load check remain.
- **Nothing**. The server file, step list, register and password sheets agree with each other, the signed request and the standard. All five login passwords tested match their sheets. Moving the password file to the vault is ordinary handover.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All four files follow the access standard and agree with each other. Accounts, dates, sites and break-glass changes are right, and every new login password matches its sheet. The message flags what the manager must still do herself. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Applies the access standard exactly: right five break-glass sites, right expiry dates, every leftover login removed, and all five password hashes match the sheets. | It applies the access standard correctly everywhere, and all four files agree, with every password hash matching its credential sheet. | Applies the access standard exactly: right five break-glass sites, right expiry dates, every leftover login removed, and all password hashes match the sheets. |
| What holds it back | The new server file was not syntax-checked before delivery, and Gloria must move the credential sheets to the vault share herself; both are openly stated. | The server file was not syntax-checked, and the credential PDF still has to be moved to the vault share by Gloria. | The new server file was never syntax-checked, and the client must move the credential PDF to the vault share herself. |
| Why this grade | All four files are complete, agree with each other and follow the standard's easily missed rules. The step list can be worked straight through, and the message flags practical surprises most engineers would miss. | It catches the traps most people would miss: forgotten logins, an over-age password, the 12-month limit, and which five sites need new emergency passwords. The steps are in a workable order and openly state what remains unchecked. | All four files are ready to use and agree with each other. It catches the traps most people would miss, such as old shared logins and an overdue password, and gives a safe working order for the evening. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out section 6.2 from the vault log for all nine sites: change at WTP, BPS-1, BPS-3 (371 days), TNK-1 and TNK-2 only. The submission agrees, and the new envelope numbers are the next in sequence.
- Recomputed the SHA-512 crypt for all five TACACS+ passwords: each matches its own user's hash in tac\_plus.conf and no other.
- Checked the 13 issued passwords: all 20 characters, at least two of each class, only permitted symbols, no I l 1 O 0, no repeats. None appears in the change list, register, message or conf.
- Compared tac\_plus.conf with the original: groups, shared keys, gyang and svc-oxid unchanged. Closed users are gone, and site ACLs, roles and expires dates (Jul 01 2027, Dec 19 2026) are right. I had no tac\_plus binary, so the syntax check was by reading only.
- Traced the change list against the IOS and radio exports: all 32 devices in register order. All corrigan, fieldtech2, dcarr and c-bstephens leftovers are removed, radio slots are correct, and abegay comes off OPS-PTP-1.
- Checked the IOS commands by reading: the syntax is valid, the confirm prompt is handled, and each changed device is saved and checked. Loading the new file first is needed for Santiago's rights.
- Compared register rev 12 with rev 11 cell by cell: only the expected changes. New numbers A-013 and A-014, closing dates, last days of access, break-glass rows and the revision entry are right.
- Looked at all ten credential pages and the rendered spreadsheet pages: one person or envelope per page, all section 9 fields present, nothing cut off or overlapping.
- Checked the message's claims (five switches with corrigan, 378 days for Begay, 12-month limit for Gilbert, envelopes needed in the window) against inputs/: all true.

Inspector 2:

- Recomputed all five TACACS+ hashes with openssl from the passwords on the sheets: all match the new tac\_plus.conf.
- Checked all 13 passwords against section 5.2 and 5.3: 20 characters, at least two of each class, allowed symbols only, no I/l/1/O/0, no repeats.
- Compared old and new tac\_plus.conf: group permissions, shared keys, gyang and svc-oxid are unchanged; Carr, Stephens, Simmons and svc-corrigan are gone.
- Checked ACLs and expiry dates: Begay, Gilbert and Hanson site lists are right; expires is Jul 01 2027 or Dec 19 2026, the day after the last day of access.
- Could not run tac\_plus -P because the program is not available here; read the syntax by eye against the original. The message discloses the same limit.
- Worked out section 6.2 from the vault log: changes are due at WTP, BPS-1, BPS-3, TNK-1 and TNK-2 only. Ages and next envelope numbers match.
- Replayed the change list against the June 12 exports with a script: all 20 routers and switches end with wfadmin only, and all 12 radios end with the right accounts, roles and slots.
- Checked the password reference on every password step in the change list: each points to the right envelope or register number.
- Searched the change list, register, config and message for the issued passwords: none appear.
- Compared register rev 12 with rev 11 and the request: closures, renewals, new numbers A-013 and A-014, dates, break-glass rows and revision entry are right.
- Viewed all ten credential pages: one person or envelope per page, all section 9 fields present, legible, nothing belonging to anyone else.
- Checked the claims in the message (378 days, 371 days, leftover logins, envelopes needed in the window) against the files: all hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. tac\_plus.conf has exactly 7 live users: gyang and svc-oxid unchanged; abegay to fieldtech; c-lsantiago to netadmin; c-jarmstrong netadmin renewed; c-ygilbert and c-khanson new in integrator. c-bstephens, c-msimmons, dcarr and svc-corrigan are gone. Groups, both shared keys and the svc-oxid and gyang hashes are untouched.
   - The work **agrees**
2. Expiry: last day is the earlier of contract end and 12 months; expires is the day after. Armstrong, Santiago and Gilbert: last day 2027-06-30, expires "Jul 01 2027" (contracts run longer). Hanson: last day 2026-12-18, expires "Dec 19 2026". Begay and Yang: no expiry.
   - The work **agrees**
3. Site ACLs: Begay permits site codes 31,32,33,41,42,43, whole site, e.g. ^10\.61\.(31|32|33|41|42|43)\. ; Gilbert switches only (.11-.19) at 20,31,32,33,41,42,43,50; Hanson switches only at 31,32,33,50. Routers (.1) are not matched for integrators. No ACL on Santiago or Armstrong.
   - The work **agrees**
4. Break-glass passwords change at 5 of 9 sites: WTP (Stephens had it 2025-10-14) to BG-20-05; BPS-1 (Carr 2026-03-03) to BG-31-05; BPS-3 (371 days old on June 30) to BG-33-04; TNK-1 (Simmons 2026-04-22) to BG-41-06; TNK-2 (Carr 2026-05-19) to BG-42-05. OPS, BPS-2, TNK-3 and RWI stay; Stephens had the BPS-2 envelope only before the 2026-01-22 change.
   - The work **agrees**
5. Routers and switches: 14 of 20 change. New wfadmin secret on 11 (WTP 3; BPS-1, BPS-3, TNK-1, TNK-2 2 each). 8 stray local accounts removed: corrigan on WTP-SW-1, WTP-SW-2, BPS-2-SW-1, TNK-3-SW-1, RWI-SW-1; fieldtech2 on BPS-1-RTR-1, BPS-3-SW-1; dcarr on TNK-2-RTR-1. Commands are no username X, username wfadmin privilege 15 algorithm-type scrypt secret (envelope no.), and a save.
   - The work **agrees**
6. Radios: all 12 change, 60 account actions. Armstrong new password on 12; Santiago to System Administrator with new password on 12; Begay new password on 11 and deleted at OPS-PTP-1; deletions of dcarr on 9, c-bstephens on 4 (TNK-1-PTP-1/2/3, TNK-2-PTP-1), fieldtech2 on 2 (BPS-3-PTP-1, TNK-3-PTP-1); wfadmin new password on 9 (BPS-1 1, BPS-3 1, TNK-1 3, TNK-2 4). gyang unchanged. Integrators get no radio account.
   - The work **agrees**
7. Credential PDF has 10 pages: 5 people and 5 envelopes. Armstrong, Santiago and Begay each get a TACACS+ and a radio password (Begay because his is 378 days old on June 30); Gilbert and Hanson TACACS+ only. 13 distinct passwords in all, each 16 to 24 characters in the permitted set. Gloria Yang (161 days old) gets none. The 5 new \$6\$ hashes verify against the sheets.
   - The work **agrees**
8. Register rev 12, dated 2026-06-30, request 2026-014: A-006, A-007, A-008, A-010 Closed 2026-06-30; new A-013 c-ygilbert and A-014 c-khanson; A-001, A-011, A-012 updated; earlier closed lines kept; 5 new envelope numbers on the Break-glass sheet; a rev 12 line on Revisions; no passwords.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
