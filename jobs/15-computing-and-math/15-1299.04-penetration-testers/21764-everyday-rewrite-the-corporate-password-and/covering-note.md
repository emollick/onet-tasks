Duane,

IS-07 v5.0 and the completed Policy Change Record are ready. Sixteen pieces of work behind the new text have no confirmed owner or date yet, and those need answers before Thuy closes the packet on March 16.

**The policy**
- **Dates:** A March 24 vote makes v5.0 effective May 1, 2026, with next review May 1, 2027. The last comply-by date is October 12; the 180-day limit is October 28.
- **Clauses:** 37 are amended, 73 are new and 13.2 is unchanged. No v4.1 number has moved.
- **Findings:** All 11 findings tagged IS-07 are answered by at least one clause. The policy has no finding numbers, test results, names or products.

**Values I set**

| Item | Value | Basis |
|---|---|---|
| User password | 15 characters, no general expiry | 2 of 3,652 recovered passwords were that long; NIST asks for 15 where the password is the only factor |
| Property management system password, until October 12 | 12 characters | The system takes 14 at most; 12 is the PCI minimum |
| Ticket-office settlement accounts | Change every 90 days | PCI 8.3.9; the password is their only factor |
| Lockout | 5 attempts, 30 minutes | PCI 8.3.4 |
| Screen lock | 15 minutes | PCI 8.2.8 |
| Unused accounts | Disabled at 90 days | PCI 8.2.6 |
| Privileged and service account passwords | 25 random characters | Jacqueline's risk analysis, for service accounts |
| Lift panel PIN | 8 digits | The panels have no lockout |

**Open exceptions (10)**
- **Close (5):** EX-2019-003, EX-2020-009, EX-2021-006, EX-2022-001, EX-2022-008.
- **End (2):** EX-2022-005 on May 1 and EX-2020-004 on September 30.
- **Carry (3):**
  - EX-2025-001 to November 15, 2026
  - EX-2021-002 to February 26, 2027
  - EX-2024-003 to April 30, 2027

**What I need from you before March 16**
1. **Confirm the 16 items marked NOT CONFIRMED in Part D.** The dates there are my proposals. Most sit with Anthony and Fatima. The Service Desk procedure the insurer wants (INS-5) has no named owner.
2. **Ask who runs the lift maintenance system whether it can do history, lockout and forced change.** The workbook doesn't say. If it can't, EX-2021-002 must name those clauses too.
3. **Ask Jacqueline to accept clause 11.6.** PCI says leavers lose card data access "immediately", and the March 4 limit is 4 hours. I used the first hourly HR update, which fits inside the 4 hours.

**Judgment calls to check**
- The March 4 notes allow duty manager approval of vendor access "at night". I set that as 11 pm to 7 am.
- A call-back alone isn't enough to register a new MFA device, because a thief with the phone would answer it.
- The trigger values for the password-spraying alert are in the Change Record only, so staff can't read them.

**Risks outside the text**
- The Service Desk's season-and-year password format stays allowed until May 1. I recommend stopping it now.
- The token order leaves 88 spare, while 1,310 people must move off text codes.
- The 240 security keys leave no spares.

Part E is blank for the meeting.

Files are in /work/output:
- IS-07_Authentication_and_Credential_Policy_v5.0.docx
- Form_IS-00-A_Policy_Change_Record_IS-07_v5.0.docx
