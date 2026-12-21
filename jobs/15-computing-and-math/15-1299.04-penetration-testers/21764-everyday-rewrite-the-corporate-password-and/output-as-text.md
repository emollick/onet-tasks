# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_IS-00-A\_Policy\_Change\_Record\_IS-07\_v5.0.docx

[Open the file](output/Form_IS-00-A_Policy_Change_Record_IS-07_v5.0.docx) · Word document, 52 KB

Submit with the clean policy. See IS-00 section 7. Add rows as needed.

#### Part A Policy details

| **Policy number and title**                       | IS-07 Authentication and Credential Policy                                                                                                                                                                                                                                                                                                                                          |
|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Current version**                               | 4.1                                                                                                                                                                                                                                                                                                                                                                                 |
| **Proposed version**                              | 5.0                                                                                                                                                                                                                                                                                                                                                                                 |
| **Policy owner (role)**                           | Chief Information Security Officer                                                                                                                                                                                                                                                                                                                                                  |
| **Prepared by**                                   | Curtis Harris, Offensive Security                                                                                                                                                                                                                                                                                                                                                   |
| **Committee date**                                | March 24, 2026                                                                                                                                                                                                                                                                                                                                                                      |
| **Proposed effective date**                       | May 1, 2026                                                                                                                                                                                                                                                                                                                                                                         |
| **Next review date**                              | May 1, 2027                                                                                                                                                                                                                                                                                                                                                                         |
| **Latest comply-by date in the text**             | October 12, 2026 (clause 5.10). The limit is October 28, 2026, 180 days after the effective date.                                                                                                                                                                                                                                                                                   |
| **Reason for the revision (3 sentences at most)** | The January 2026 penetration test reached domain administrator rights twice without a software exploit, and most of what it used was allowed by v4.1. Version 4.1 also falls below PCI DSS v4.0.1 and the terms of the June 1, 2026 insurance renewal. Version 5.0 answers all 11 findings tagged IS-07 with clauses that each have one requirement, a responsible role and a test. |

#### Part B Clause changes

| **Clause** | **Change (Amended / New / Retired)** | **What changes**                                                                                                                                                                                                                                                                                                         | **Source (finding, external requirement or decision)** | **Evidence for testing**                                                                                                    |
|------------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Section 3  | Amended                              | Definitions: 27 terms added. Multi-factor authentication and Privileged account reworded.                                                                                                                                                                                                                                | IS-00 2.5                                              | Read against the clauses.                                                                                                   |
| 4.1        | Amended                              | Adds a review interval. Approval of exceptions moves to 12.4 (one requirement per clause).                                                                                                                                                                                                                               | IS-00 2.2, 2.4, 5.4                                    | Control block dates. Committee minutes of the last review.                                                                  |
| 4.2        | Amended                              | Wording: “in line with” becomes a “must” that can be tested.                                                                                                                                                                                                                                                             | IS-00 2.1                                              | Exported settings of each managed system compared with the clauses that apply.                                              |
| 4.3        | Amended                              | Ties the Service Desk role to the new issue and identity rules.                                                                                                                                                                                                                                                          | F-02, F-04; IS-00 2.4                                  | Sample of reset tickets compared with 5.8 and section 10.                                                                   |
| 4.4        | Amended                              | Removes “as far as practical”. A system now either complies or has an exception on the register.                                                                                                                                                                                                                         | IS-00 2.1, 2.4; F-11                                   | IT asset inventory list of these systems, each with a settings check or an exception ID.                                    |
| 4.5        | Amended                              | First half of old 4.5, made testable. The second half becomes 4.7.                                                                                                                                                                                                                                                       | IS-00 2.2, 2.4                                         | Sample of account requests compared with the reporting line in the HR system.                                               |
| 4.6        | Amended                              | “Is responsible for” becomes a rule that can be tested.                                                                                                                                                                                                                                                                  | F-11; PCI 8.2.1; IS-00 2.4                             | Sign-in logs: one account in use in two places at once. Incident records.                                                   |
| 4.7        | New                                  | Second half of old 4.5, with a time limit. The 4-hour limit in 11.2 cannot be met without it.                                                                                                                                                                                                                            | F-13; Decision 9; IS-00 2.2                            | HR system or ticket time stamp compared with the end of the last shift.                                                     |
| 5.1        | Amended                              | Minimum length goes from 8 to 15 for everyone, year-round and seasonal. Only 2 of the 3,652 recovered passwords had 15 or more. Windows sign-in is password only, so the NIST value for a password used alone applies. The interim text keeps the PCI minimum of 12 in force when PCI-CFG-04 is withdrawn.               | F-03; PCI 8.3.6; NIST-1; Decisions 1 and 3             | Directory password policy by group. Report of password-last-set dates: none before May 4 after May 29.                      |
| 5.2        | Amended                              | The three-of-four composition rule ends. 98.5% of recovered passwords met it. Letters and numbers stay only where PCI DSS requires them.                                                                                                                                                                                 | F-03; PCI 8.3.6; NIST-2; Decision 1                    | Password filter settings for the card data scope group and the general group. Property management system password settings. |
| 5.3        | Amended                              | Routine expiry ends for the general workforce and stays for the 61 settlement accounts. Their password is the only factor, the vendor does not support MFA and we have no dynamic analysis.                                                                                                                              | F-03; PCI 8.3.9; NIST-3; Decision 2                    | Password policy on the settlement group. Password age report for the 61 accounts: none over 90 days.                        |
| 5.4        | Amended                              | Wording only: names who must act. 12 is kept because it exceeds the PCI minimum of 4.                                                                                                                                                                                                                                    | PCI 8.3.7; IS-00 2.3                                   | History setting in the directory and in each system that keeps its own passwords.                                           |
| 5.5        | Amended                              | Replaces “strong” and “not easy to guess” with a list that can be checked. The list matches what the recovered passwords were built on.                                                                                                                                                                                  | F-03, F-04; NIST-2; IS-00 2.4                          | Try one test password of each kind: all must be refused. Results of the next password audit.                                |
| 5.6        | Amended                              | 5 attempts is kept (PCI allows up to 10) and matches the point-of-sale PIN. The counting window goes from 15 to 30 minutes. Unlocking moves to 5.14. Service accounts are left out, because a lockout would stop the systems that use them.                                                                              | PCI 8.3.4; F-04; Decision 8; IS-00 2.2                 | Lockout settings by group and by system. Test lockout on one account per system.                                            |
| 5.7        | Amended                              | Replaces “should not be written down” with one approved place. The text is clear about seasonal staff because there are 2,900 licenses and none for them.                                                                                                                                                                | F-11, F-15; NIST-4                                     | Desk and counter checks. Results of the searches under 5.20.                                                                |
| 5.8        | Amended                              | Ends the standard format for issued passwords. Change at first sign-in moves to 5.11.                                                                                                                                                                                                                                    | F-03, F-04; PCI 8.3.5; IS-00 2.2                       | Service Desk procedure. Output of the password generator. Sample of 25 tickets.                                             |
| 5.9        | Amended                              | 30 minutes becomes 15 and the responsible team is named.                                                                                                                                                                                                                                                                 | F-11; PCI 8.2.8                                        | Group policy setting and the report of workstations that have applied it, less those under EX-2024-003.                     |
| 5.10       | New                                  | The system accepts 14 characters at most, so it cannot meet 5.1 before the upgrade. It can meet 12, so the PCI fallback of 8 is not available. October 12 is 164 days after the effective date (limit 180).                                                                                                              | F-03; PCI 8.3.6; NIST-1; Decision 1                    | Until October 12: minimum length setting. After: single sign-on live and separate passwords removed.                        |
| 5.11       | New                                  | Second half of old 5.8. “Should” becomes “must” and the system enforces it.                                                                                                                                                                                                                                              | F-04; PCI 8.3.5; IS-00 2.2                             | “Change at next sign-in” setting on a sample of new and reset accounts in each system.                                      |
| 5.12       | New                                  | Makes the system enforce 5.5. The filter is live on all domain controllers. The property management system has no blocked list, so the clause is limited to the Company network account, which that system joins on October 12.                                                                                          | F-03, F-04; NIST-2                                     | Filter settings and version on each domain controller. Refusal log. Test passwords.                                         |
| 5.13       | New                                  | Keeps the list current with new years, seasons, teams and property names.                                                                                                                                                                                                                                                | F-03; NIST-2                                           | Dated versions of the list, no more than 6 months apart.                                                                    |
| 5.14       | New                                  | Second half of old 5.6. 15 minutes was below the PCI minimum of 30.                                                                                                                                                                                                                                                      | PCI 8.3.4; IS-00 2.2                                   | Lockout duration settings. Unlock tickets with an identity check recorded.                                                  |
| 5.15       | New                                  | Covers the minutes before the automatic lock. Front desk workstations were found open and unattended.                                                                                                                                                                                                                    | F-11                                                   | Spot checks at front desks and offices, with results recorded.                                                              |
| 5.16       | New                                  | Replaces scheduled change with change on evidence.                                                                                                                                                                                                                                                                       | F-01, F-03, F-04; PCI 8.6.3; NIST-3                    | Incident or alert time compared with the password-last-set time.                                                            |
| 5.17       | New                                  | Lockout does not see one attempt per account. Proposed trigger for the procedure: failures on 20 or more accounts from one source in 60 minutes, or single failures on 100 or more accounts company-wide in 60 minutes. The test produced about 640 failures an hour. The values stay out of the policy under IS-00 3.2. | F-04; left for the draft on March 4                    | Rule status and change history. Monitoring procedure with the trigger values.                                               |
| 5.18       | New                                  | The test ran for 11 hours and nobody was told. 1 hour leaves time to act while an attempt is still running.                                                                                                                                                                                                              | F-04                                                   | Alert time compared with the time the case was opened.                                                                      |
| 5.19       | New                                  | Shows that the rule still works after changes to sign-in systems.                                                                                                                                                                                                                                                        | F-04                                                   | Dated test records with the alert that each test raised.                                                                    |
| 5.20       | New                                  | Checks that 5.7 and 8.8 are kept.                                                                                                                                                                                                                                                                                        | F-15                                                   | Dated search reports and removal tickets.                                                                                   |
| 5.21       | New                                  | Permission, so that long passwords are easy to use.                                                                                                                                                                                                                                                                      | NIST-4                                                 | None needed (permission). Sign-in pages tested for paste.                                                                   |
| 5.22       | New                                  | Sets the longest password we have to accept. The directory takes 127.                                                                                                                                                                                                                                                    | NIST-1                                                 | Test account set with a 64-character password.                                                                              |
| 6.1        | Amended                              | Extends the old VPN clause to all remote access, including vendors.                                                                                                                                                                                                                                                      | F-06; PCI 8.4.3; INS-1; Decision 4                     | VPN and vendor access gateway settings. Sample of remote sign-ins showing two factors.                                      |
| 6.2        | Amended                              | Text, voice and email codes end. 1,310 people still use text messages. No new registrations are allowed in May, so the number can only fall. Administrators are covered by 7.6.                                                                                                                                          | F-10; PCI 8.5.1; NIST-5; Decisions 4 and 5             | Tenant method settings after May 29. Report of registered methods: no text, voice or email.                                 |
| 6.3        | Amended                              | “Should” becomes “must”. Reporting is added in 6.10.                                                                                                                                                                                                                                                                     | F-10; IS-00 2.1                                        | MFA log: prompts denied. Results of prompt tests.                                                                           |
| 6.4        | New                                  | Closes the gap that let a password alone open webmail from the internet. Live for all users on April 20.                                                                                                                                                                                                                 | F-04, F-06; INS-1; Decision 4                          | Cloud sign-in rules with no excluded users. Sign-in log filtered for single-factor success: none.                           |
| 6.5        | New                                  | Covers the two CDE jump hosts. Live April 3.                                                                                                                                                                                                                                                                             | F-06; PCI 8.4.1, 8.4.2                                 | Settings on both hosts. Sign-in log sample.                                                                                 |
| 6.6        | New                                  | Covers all nine properties. The last four go live April 17. This is also why its passwords do not need 90-day expiry (PCI 8.3.9).                                                                                                                                                                                        | F-06; PCI 8.4.2                                        | Application gateway rule for each of the 9 properties. Sign-in log sample.                                                  |
| 6.7        | New                                  | Puts the commitment in the policy text, as HR asked.                                                                                                                                                                                                                                                                     | Decision 4                                             | Onboarding materials. Grievance log.                                                                                        |
| 6.8        | New                                  | The alternative to a personal phone. 5 business days is set in this draft.                                                                                                                                                                                                                                               | F-06; INS-1; Decision 4; EX-2022-005                   | Token request tickets: request date, issue date, no charge.                                                                 |
| 6.9        | New                                  | Ends prompts that show only Approve and Deny. On from April 20.                                                                                                                                                                                                                                                          | F-10; PCI 8.5.1                                        | Number matching setting. Screenshot of a test prompt.                                                                       |
| 6.10       | New                                  | An unexpected prompt usually means that someone has the password. The report starts 5.16.                                                                                                                                                                                                                                | F-10                                                   | Service Desk tickets compared with denied prompts in the MFA log.                                                           |
| 6.11       | New                                  | Carries the PCI rule on bypass. Any bypass needs an exception under section 12.                                                                                                                                                                                                                                          | PCI 8.5.1                                              | Sign-in rules with no bypass entries other than approved exceptions. Failed-factor test.                                    |
| 7.1        | Amended                              | First half of old 7.1. Email and browsing move to 7.5.                                                                                                                                                                                                                                                                   | F-08; IS-00 2.2                                        | List of administrators with both accounts. No administrator rights on everyday accounts.                                    |
| 7.2        | Amended                              | 12 characters chosen by a person become 25 chosen by the vault. 19 of 118 administrator passwords were recovered.                                                                                                                                                                                                        | F-03; PCI 8.3.6; left for the draft on March 4         | Vault password rule for the administrator group.                                                                            |
| 7.3        | Amended                              | Ends the build-standard password changed once a year. Kiosk PCs and servers are added. All 2,660 devices are due by April 24.                                                                                                                                                                                            | F-07; INS-3                                            | Coverage report against the asset inventory: 2,660 of 2,660.                                                                |
| 7.4        | Amended                              | Reverses the permission to sign in anywhere. Blocked by setting from April 30.                                                                                                                                                                                                                                           | F-08                                                   | Sign-in restriction policy. Sign-in log: no domain administrator session elsewhere.                                         |
| 7.5        | New                                  | Second half of old 7.1. The requirement does not change.                                                                                                                                                                                                                                                                 | F-08; IS-00 2.2                                        | No mailbox on privileged accounts. Web proxy log.                                                                           |
| 7.6        | New                                  | Phishing-resistant sign-in for every administrator, with no app prompt.                                                                                                                                                                                                                                                  | F-03, F-10; INS-2; Decision 6                          | Sign-in rule for the administrator group. Registered methods: security keys only.                                           |
| 7.7        | New                                  | The second key prevents a lockout if one is lost.                                                                                                                                                                                                                                                                        | INS-2; Decision 6                                      | Key register: two keys for each of the 118 administrators.                                                                  |
| 7.8        | New                                  | 24 is what the system generates.                                                                                                                                                                                                                                                                                         | F-07; INS-3                                            | Local administrator password settings.                                                                                      |
| 7.9        | New                                  | Replaces the yearly change. Automatic.                                                                                                                                                                                                                                                                                   | F-07                                                   | Report of password age by device: none over 30 days.                                                                        |
| 7.10       | New                                  | No administrator sets or stores a password by hand.                                                                                                                                                                                                                                                                      | F-03, F-08, F-15                                       | Vault inventory compared with the list of 118 privileged accounts.                                                          |
| 7.11       | New                                  | A password read from a machine’s memory stops working after use.                                                                                                                                                                                                                                                         | F-08                                                   | Vault check-out log with a change after each check-out.                                                                     |
| 7.12       | New                                  | Same reason as 7.11, for single devices. Automatic.                                                                                                                                                                                                                                                                      | F-07, F-08                                             | Local administrator password retrieval log compared with change times.                                                      |
| 7.13       | New                                  | Allows the two that exist and no more.                                                                                                                                                                                                                                                                                   | Decision 13                                            | List of cloud administrator accounts marked as emergency.                                                                   |
| 7.14       | New                                  | The sites are Taos and Huerfano Ridge. They are left out of the policy under IS-00 3.2.                                                                                                                                                                                                                                  | INS-2; Decision 13                                     | Safe logs at both sites. Key count: two for each account.                                                                   |
| 7.15       | New                                  | Makes each use visible.                                                                                                                                                                                                                                                                                                  | Decision 13                                            | Sign-in log for both accounts compared with reports to the CISO.                                                            |
| 7.16       | New                                  | Because use is this rare, 11.3 (90 days without use) does not apply to these accounts.                                                                                                                                                                                                                                   | Decision 13                                            | Two dated test records for each account in each year.                                                                       |
| 8.1        | Amended                              | 12 becomes 25 and the password is random. The recovered passwords had 12 to 16 characters and were set by people. 25 is the length in TRA-2025-03. The dates are the dates of the move to the vault. The exemption from 5.3 is no longer needed.                                                                         | F-01; PCI 8.6.3 (TRA-2025-03); Decision 11             | Vault rule and managed account list. Password-last-set report for all 163 accounts.                                         |
| 8.2        | Amended                              | Wording: names who has to record it.                                                                                                                                                                                                                                                                                     | F-01; IS-00 2.3                                        | Inventory export: 163 service accounts, no blank owner.                                                                     |
| 8.3        | Amended                              | Reverses the permission given “where the vendor requires it”. The last three were removed on February 9.                                                                                                                                                                                                                 | F-01; INS-4; Decision 11                               | Membership of the domain administrator groups, compared with the list of service accounts.                                  |
| 8.4        | New                                  | Priority means the 38 accounts with a service principal name. The policy does not say so, because that would point an attacker at them (IS-00 3.2).                                                                                                                                                                      | F-01; PCI 8.6.3; Decision 11                           | List of the 38 with managed or vault status and date.                                                                       |

… (the rest is in the original file)

## IS-07\_Authentication\_and\_Credential\_Policy\_v5.0.docx

[Open the file](output/IS-07_Authentication_and_Credential_Policy_v5.0.docx) · Word document, 45 KB

| **Policy number**  | IS-07                                |
|--------------------|--------------------------------------|
| **Version**        | 5.0                                  |
| **Effective date** | May 1, 2026                          |
| **Last reviewed**  | March 13, 2026 (revised as v5.0)     |
| **Next review**    | May 1, 2027                          |
| **Policy owner**   | Chief Information Security Officer   |
| **Approved by**    | Pending                              |
| **Classification** | Internal                             |
| **Applies to**     | All properties and corporate offices |

#### 1 Purpose

This policy sets out how Cimarron Crest Resorts ("the Company") controls the passwords and other credentials used to reach its systems. Its purpose is to protect guest, employee and Company information and to keep resort operations running safely.

#### 2 Scope

This policy applies to every employee, year-round or seasonal, and to contractors, vendors and any other person who has an account on a Company system. It covers all nine properties, the Taos corporate office and the reservations center, and all systems whether hosted by the Company or by a third party.

Guest Wi-Fi accounts and guest loyalty accounts are outside this policy and are covered by IS-16.

#### 3 Definitions

**Account.** A user name or other identity that a system recognizes.

**Administrator.** A person whose job includes managing Company systems with a privileged account.

**Administrator workstation.** A workstation kept only for domain administrator work and listed as such in the IT asset inventory.

**Blocked-password list.** The Company’s own list of words and patterns that are not accepted in a password. It covers every kind of word in clause 5.5.

**Card data access server.** A server that staff have to pass through to reach the systems that hold card data.

**Card data scope account.** An account used to sign in to a card data scope system. Cashier sign-ins at a point of sale are not included. They are covered in section 9.

**Card data scope system.** A system marked in the IT asset inventory as one that handles payment card data or gives access to it. The property management system, the card data access servers and the ticket-office settlement workstations are included.

**Company network account.** The main account a person uses for workstations, email and cloud systems.

**Credential.** Anything used to prove the right to use an account, such as a password, PIN or token.

**Domain administrator.** An administrator with full control of the Company network.

**Domain controller.** A server that checks sign-ins to the Company network.

**Duty manager.** The manager on call for a property.

**Emergency account.** A cloud administrator account used only when normal administrator sign-in does not work.

**Hardware security key.** A small device that proves who you are when you plug it in or tap it. It works only on the genuine sign-in page.

**Hardware token.** A small device that shows a one-time code.

**HR system.** The Human Resources system that holds the record of each person’s job, line manager, phone number and end date.

**Leaver update.** The hourly message from the HR system that tells sign-in systems whose last shift has ended.

**Line manager.** The person shown in the HR system as someone’s manager. For a contractor or vendor, the manager of their contract.

**Local administrator account.** The built-in administrator account on a single device.

**Managed service account.** A service account whose password is created and changed by the system. No person knows it.

**MFA device.** The phone with the authenticator app, the hardware token or the hardware security key registered to an account.

**Multi-factor authentication (MFA).** Signing in with two different types of proof, such as a password you know and a device you have.

**Password.** A secret that a person types, or software sends, to sign in. A PIN is a password made only of numbers. The PIN that unlocks your own phone or hardware security key is not covered by this policy.

**Priority service account.** A service account marked “priority” in the IT asset inventory because it has to move first.

**Privileged access vault.** The secure system that stores, hands out and changes the passwords of privileged accounts and service accounts.

**Privileged account.** An account with administrator rights over the Company network, servers, workstations or cloud systems. Local administrator accounts have their own rules in clauses 7.3, 7.8, 7.9 and 7.12.

**Season.** The winter or summer period when a lift is open.

**Second factor.** The proof used as well as a password in MFA.

**Service account.** An account used by software and not by a person.

**Shared account.** An account used by more than one person.

**System Owner.** The manager accountable for a system in the IT asset inventory.

**Ticket-office settlement account.** An account used on the workstations where ticket-office leads close and settle card payments.

**Vendor access gateway.** The system that vendors must pass through to reach Company systems.

**Workstation.** A Company desktop or laptop computer. Point-of-sale terminals, lift control panels, kiosk PCs and ticket-scanning handhelds are not workstations.

#### 4 Roles and responsibilities

**4.1** The Chief Information Security Officer (CISO) owns this policy and must review it at least once every 12 months.

**4.2** Identity and Infrastructure Services must set up the systems it manages so that they meet this policy.

**4.3** The Service Desk must issue and reset passwords only in the ways set out in clause 5.8 and section 10.

**4.4** System Owners must make sure that every system not managed by Identity and Infrastructure Services meets this policy or has an approved exception.

**4.5** Managers must request accounts only for people who report to them or whose contract they manage.

**4.6** Account holders must not let anyone else use an account that was issued to them.

**4.7** Managers must report the date and end time of a person’s last shift before that shift ends. Report it to Human Resources for an employee and to the Service Desk for a contractor.

#### 5 User passwords

**5.1** Account holders must use a password of at least 15 characters. Four unrelated words is an easy way to reach 15. The only shorter lengths allowed are in clauses 5.10, 9.7 and 9.9. Comply by May 29, 2026, on the day set for their property. Until then, a password already in use may stay if it has at least 8 characters, or at least 12 for a card data scope account.

**5.2** The holder of a card data scope account must use a password that contains at least one letter and at least one number. No other account has a rule about types of character.

**5.3** Identity and Infrastructure Services must set the password of every ticket-office settlement account to expire no more than 90 days after it was last changed. Other passwords that people choose do not expire on a schedule.

**5.4** Account holders must not reuse any of their last 12 passwords.

**5.5** Account holders must not use a password that contains any of these: (a) a season or month together with a year; (b) the name of the Company, a property or a town where we operate; (c) their own first name, family name or user name; (d) the name of a sports team; (e) a row of keys, such as “qwerty”.

**5.6** System Owners must set every account used by a person to lock after 5 failed sign-in attempts within 30 minutes. Clauses 9.8 and 9.10 set the rule for lift control panels and point-of-sale PINs.

**5.7** Account holders must not store a password anywhere except in the Company password manager or the privileged access vault. This rules out paper, labels, email, messages and files. Seasonal staff do not have the password manager, so they have to remember their password.

**5.8** The Service Desk must issue every first-use and reset password as a random password that is different for each person.

**5.9** Identity and Infrastructure Services must set every workstation to lock after no more than 15 minutes without use.

**5.10** Guest Systems must move property management system sign-in to the Company network account. Comply by October 12, 2026. Until then, the separate property management system password must have at least 12 characters and clause 5.1 does not apply to it.

**5.11** System Owners must set every first-use and reset password so that it has to be changed at the first sign-in.

**5.12** Identity and Infrastructure Services must have every new Company network account password checked against the blocked-password list and a list of passwords known from data breaches, and refused if it is on either.

**5.13** Offensive Security must update the blocked-password list at least once every 6 months.

**5.14** System Owners must set a locked account to stay locked for at least 30 minutes, unless the Service Desk has confirmed the person’s identity under section 10.

**5.15** Account holders must lock their workstation screen every time they leave it.

**5.16** Identity and Infrastructure Services must force a new password on any account, including a service account, within 24 hours of a report that someone else knows its password.

**5.17** Security Operations must keep an alert running at all times that detects failed sign-ins spread across many accounts. The trigger values are kept in the monitoring procedure, which is not published.

**5.18** Security Operations must start to investigate each of these alerts within 1 hour.

**5.19** Security Operations must test this alert at least once every 3 months.

**5.20** Offensive Security must search shared folders for stored passwords at least once every 6 months.

**5.21** Account holders may paste a password from the Company password manager into a sign-in page.

**5.22** Identity and Infrastructure Services must set Company network accounts to accept passwords of up to at least 64 characters.

#### 6 Multi-factor authentication

**6.1** Identity and Infrastructure Services must require MFA for every remote connection to the Company network, for employees, contractors and vendors.

**6.2** Account holders must use one of these as their second factor: the authenticator app with number matching, a hardware token or a hardware security key. Comply by May 29, 2026. Until then, codes by text message, voice call or email may be used only by people who were registered for them before May 1, 2026.

**6.3** Account holders must deny any sign-in prompt that they did not start.

**6.4** Identity and Infrastructure Services must require MFA for every sign-in to email and other cloud systems, for every account.

**6.5** Identity and Infrastructure Services must require MFA for every sign-in to a card data access server.

**6.6** Guest Systems must require MFA before anyone can reach the property management system.

**6.7** Managers must not require anyone to use a personal phone for MFA.

**6.8** Identity and Infrastructure Services must give a hardware token, free of charge, to any account holder who asks for one, within 5 business days of the request.

**6.9** Identity and Infrastructure Services must set the authenticator app to approve a sign-in only after the person enters the number shown on the sign-in screen.

**6.10** Account holders must report a sign-in prompt that they did not start to the Service Desk within 1 hour of seeing it.

**6.11** Identity and Infrastructure Services must set MFA so that access is given only after every factor has been accepted.

#### 7 Privileged accounts

**7.1** Administrators must use a separate privileged account for administrator work.

**7.2** Identity and Infrastructure Services must set the password of every privileged account to at least 25 random characters.

**7.3** Identity and Infrastructure Services must set a different local administrator password on every workstation, kiosk PC and server.

**7.4** Domain administrators must sign in with their privileged account only to domain controllers and administrator workstations.

**7.5** Administrators must not use a privileged account for email or web browsing.

**7.6** Administrators must sign in to a privileged account with a hardware security key. The authenticator app and one-time codes are not accepted for these accounts.

**7.7** Identity and Infrastructure Services must issue two hardware security keys to every administrator.

**7.8** Identity and Infrastructure Services must set every local administrator password to at least 24 random characters.

**7.9** Identity and Infrastructure Services must have every local administrator password changed at least once every 30 days.

**7.10** Identity and Infrastructure Services must keep the password of every privileged account, except the emergency accounts, in the privileged access vault.

**7.11** Identity and Infrastructure Services must have the password of a privileged account changed after each time it is taken out of the vault.

**7.12** Identity and Infrastructure Services must have every local administrator password changed after each use.

**7.13** Identity and Infrastructure Services must keep no more than two emergency accounts.

**7.14** The CISO must keep the hardware security keys for the emergency accounts in locked safes at two different Company sites.

**7.15** Anyone who uses an emergency account must report it to the CISO within 24 hours.

**7.16** Identity and Infrastructure Services must test each emergency account twice in every calendar year.

#### 8 Service accounts

**8.1** Identity and Infrastructure Services must set every service account password to at least 25 random characters. Comply by July 31, 2026 for a priority service account and by September 30, 2026 for any other. Until then, a password set before May 1, 2026 may stay in use if it has at least 12 characters. A card data scope account must comply from May 1, 2026.

**8.2** System Owners must record a named owner for every service account in the IT asset inventory.

**8.3** Identity and Infrastructure Services must not give domain administrator rights to a service account. No exception is allowed.

**8.4** Identity and Infrastructure Services must turn every priority service account into a managed service account or keep its password in the privileged access vault. Comply by July 31, 2026. Until then, clause 8.1 sets the rule for its password.

**8.5** Identity and Infrastructure Services must turn every other service account into a managed service account or keep its password in the privileged access vault. Comply by September 30, 2026. Until then, clause 8.1 sets the rule for its password.

**8.6** Identity and Infrastructure Services must have the password of every service account in the vault changed at least once every 12 months.

**8.7** A person must not sign in with a service account unless the CISO has first approved it in writing for a named person, a stated reason and no more than 8 hours.

**8.8** System Owners must not allow a service account password to be written in a script, configuration file or program code. Comply by September 30, 2026. Until then, a file that holds one must be open only to the account’s named owner and Identity and Infrastructure Services. A card data scope account must comply from May 1, 2026.

#### 9 Shared accounts

**9.1** Account holders must not use a shared account. The only exceptions are the point-of-sale sign-ins in clause 9.3 and the lift control panel sign-in in clause 9.4.

**9.2** The System Owner of the lift control panels must change each panel PIN before the first day and within 1 day after the last day of every season.

**9.3** Cashiers must sign in to a point of sale with their own badge and PIN. Comply by June 30, 2026. Until then, a point of sale with no badge reader may use a shared sign-in, and the shift supervisor must record who used it on each shift.

**9.4** Lift operators may use a shared operator sign-in at a lift control panel.

**9.5** The System Owner of the lift control panels must keep the operator sign-in working only at the panel itself and never over a network.

**9.6** Each lift operator must write their name and start time in the lift shift log when they take over a panel.

**9.7** The System Owner of the lift control panels must use a panel PIN of at least 8 digits.

**9.8** The System Owner of the lift control panels must keep each panel open to the operator at all times. Clauses 5.6 and 5.9 do not apply to the panels.

**9.9** Guest Systems must set every point-of-sale PIN to 6 digits.

**9.10** Guest Systems must set the point of sale to lock a PIN after 5 wrong entries until a supervisor unlocks it.

#### 10 Service Desk resets

**10.1** The Service Desk must not accept personal facts as proof of identity. This covers employee number, date of birth, home address and answers to security questions.

**10.2** The Service Desk must give a new password only to the account holder.

**10.3** Identity and Infrastructure Services must not offer any password reset that relies on security questions.

**10.4** The Service Desk must complete the check in clause 10.5 or 10.6 before it resets a password or adds or changes an MFA device.

**10.5** For a person at a property, the Human Resources or security office there must compare their face with a government ID or their badge photo before it confirms who they are. These offices are staffed from 7 am to 11 pm.

**10.6** For a person who is not at a property, or when the office there is closed, the Service Desk must end the call and call back on the phone number held in the HR system.

**10.7** The Service Desk must not call back on a number that the HR system shows as changed in the last 14 days.

**10.8** Human Resources must have every changed phone number flagged in the HR system for 14 days.

**10.9** If neither check can be completed, the Service Desk must have the person’s line manager confirm who they are on a live video call, or wait until the person can be checked under clause 10.5.

**10.10** For an administrator or a member of finance or payroll, the Service Desk must have the line manager confirm who they are on a live video call, as well as completing the check in clause 10.5 or 10.6. Clause 10.9 does not apply to these people.

**10.11** The Service Desk must start every line manager video call itself, using the contact details in the HR system.

**10.12** The Service Desk must accept a confirmation from a property office only after calling that office on the number in the Company directory.

**10.13** If the identity check was a call-back, the Service Desk must also have the line manager confirm who the person is on a live video call before it adds or changes an MFA device.

**10.14** The Service Desk must record in the ticket which check was used, who made it and when.

#### 11 Account lifecycle

**11.1** Identity and Infrastructure Services must create an account only on an approved request from the person’s manager or Human Resources.

**11.2** Identity and Infrastructure Services must disable every account of a person who resigns, or whose season or contract ends, no later than 4 hours after their last shift ends.

**11.3** Identity and Infrastructure Services must disable every account that has not been used for 90 days. This does not apply to service accounts or emergency accounts.

**11.4** Identity and Infrastructure Services must keep every vendor account switched off except during an approved session.

**11.5** Human Resources must not tell a person that they are dismissed until all of that person’s accounts are disabled.

**11.6** Identity and Infrastructure Services must end a leaver’s access to card data scope systems in the first leaver update after their last shift ends.

**11.7** The System Owner of a system that keeps its own passwords must disable a leaver’s account in that system within the limits in clauses 11.2 and 11.5.

**11.8** Identity and Infrastructure Services must give every seasonal account an end date when it is created.

**11.9** Identity and Infrastructure Services must disable a seasonal account by 11:59 pm on its end date, unless Human Resources has extended the date. Clause 11.2 still applies if the last shift ends earlier.

**11.10** Vendors must connect to Company systems only through the vendor access gateway.

**11.11** The System Owner must approve each vendor session before it starts.

**11.12** The duty manager may approve a vendor session in place of the System Owner during a system outage between 11 pm and 7 am.

**11.13** Identity and Infrastructure Services must set every vendor session to end after no more than 8 hours.

**11.14** Identity and Infrastructure Services must have every vendor session recorded by the vendor access gateway.

**11.15** The System Owner must review the record of each vendor session within 5 business days of the session.

#### 12 Exceptions

**12.1** Anyone who needs an exception to this policy must send the CISO a written request that gives the reason, the safeguards and an end date.

**12.2** The CISO must have every approved exception recorded in the exceptions register.

**12.3** The CISO must give every exception an end date no later than 12 months after it starts.

**12.4** The CISO must approve every exception before it starts.

**12.5** PCI and IT Governance must also approve an exception that involves a card data scope system before it starts.

**12.6** The CISO must not approve an exception to clause 8.3.

#### 13 Compliance

**13.1** Human Resources must handle a breach of this policy under the disciplinary process in the Employee Handbook, up to and including termination.

**13.2** Internal Audit may test compliance with this policy at any time.

#### 14 References

- NIST Special Publication 800-63B-4, Digital Identity Guidelines (August 2025)

- PCI Data Security Standard v4.0.1

- IS-00 Policy Development Standard v3.0

- IS-11 Secure Configuration Standard

- IS-16 Guest Network Policy

#### 15 Revision history

| **Version** | **Effective**    | **Summary**                                                                                                                                                             | **Approved**            |
|-------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| 1.0         | October 1, 2009  | First issue                                                                                                                                                             | IT Steering Group       |
| 2.0         | June 1, 2013     | Password length raised from 6 to 8. Composition rule added.                                                                                                             | IT Steering Group       |
| 3.0         | May 1, 2016      | VPN MFA added. Scope extended to the Utah and Wyoming properties.                                                                                                       | Policy Review Committee |
| 4.0         | February 1, 2020 | Service account and Service Desk sections added.                                                                                                                        | Policy Review Committee |
| 4.1         | August 1, 2021   | Wording of 4.4 and 6.3 clarified. No change to requirements.                                                                                                            | Policy Review Committee |
| 5.0         | May 1, 2026      | Full revision. New rules for password length, MFA for all staff, Service Desk identity checks, privileged, service, shared and vendor accounts, leavers and exceptions. | Pending                 |
