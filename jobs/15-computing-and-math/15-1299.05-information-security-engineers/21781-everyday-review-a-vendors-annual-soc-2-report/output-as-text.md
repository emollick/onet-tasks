# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_IS-07\_V-014\_Tallgrass\_2026.docx

[Open the file](output/Form_IS-07_V-014_Tallgrass_2026.docx) · Word document, 46 KB

**Vendor SOC Report Review**

#### Part 1. Vendor and report

| **Vendor and vendor no.**           | Tallgrass Document Systems, Inc., V-014                |
|-------------------------------------|--------------------------------------------------------|
| **Tier**                            | 1                                                      |
| **Report type and categories**      | SOC 2 Type 2. Security, Availability, Confidentiality. |
| **Service auditor and report date** | Wendt Albrecht & Company, P.C., June 17, 2026          |
| **Examination period**              | May 1, 2025 to April 30, 2026                          |
| **Date received**                   | June 29, 2026                                          |
| **Review date**                     | August 14, 2026                                        |

#### Part 2. Scope

*List every service HLS uses. A service in use that the report does not cover must be carried to Part 10.*

| **Service used by HLS** | **In use since** | **Covered by report? (Y/N)** | **Report page** | **Comment**                                                                                                                                                                                                              |
|-------------------------|------------------|------------------------------|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FolioBridge Imaging     | March 2024       | Y                            | 3, 7            |                                                                                                                                                                                                                          |
| FolioBridge Exchange    | July 2024        | Y                            | 3, 7            |                                                                                                                                                                                                                          |
| FolioBridge eSign       | February 2, 2026 | N                            | 3, 7            | Excluded by name. 412 packages sent through July 31, 2026, for consumer loan notes and disclosures. Tallgrass expects to include eSign in the period that began May 1, 2026; that report is due June 2027. See F-2026-1. |

#### Part 3. Opinion

| **Opinion (unmodified, qualified, adverse, disclaimer)** | Unmodified (p. 4)                                                                                                                              |
|----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Any modification or emphasis, and criteria affected**  | None. The auditor states that the examination did not extend to FolioBridge eSign or FolioBridge Analytics (p. 3). HLS does not use Analytics. |

#### Part 4. Period coverage

*A bridge letter is acceptable for up to 90 days after the end of the examination period. It is a management statement and is not audited.*

| **Gap since the prior report, if any**                          | None. Prior report ended April 30, 2025.                                                                                                |
|-----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **Bridge letter date and period**                               | July 27, 2026. Covers May 1 to July 27, 2026. Imaging and Exchange only; eSign is not covered.                                          |
| **Days from end of examination period to end of bridge period** | 88\. Within limit. The 18 days from July 27 to this review are not covered by any statement.                                            |
| **Changes or incidents disclosed**                              | No material changes and no confirmed security incident affecting customer data. Recovery retest still scheduled for September 12, 2026. |

#### Part 5. Subservice organizations

| **Subservice organization**    | **Service**                              | **Carve-out or inclusive** | **How the vendor monitors it, and test result**                                                                       | **Comment**                                                                                                                                                                        |
|--------------------------------|------------------------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Platte Ridge Data Centers, LLC | Colocation, Lincoln and Grand Island, NE | Carve-out                  | Obtains and reviews its SOC 2 report each year (CC9.2-2). Review completed January 2026. No exceptions noted (p. 19). | Report reviewed: October 1, 2024 to September 30, 2025, unmodified (p. 10). Closes F-2025-4.                                                                                       |
| Halvorsen Cloud Services, Inc. | Immutable backup storage                 | Carve-out                  | Same control, review date and result (p. 19).                                                                         | Same period and opinion (p. 10). Halvorsen also hosts eSign (p. 7). That use is outside this report, and eSign was released after the Halvorsen report period ended. See F-2026-1. |

#### Part 6. Exceptions

*List every exception in the auditor's tests. Rate each for its effect on HLS.*

- **High:** directly affects HLS data or service, is not corrected, and the report shows no other control that reduces the risk.

- **Moderate:** could affect HLS data or service, repeats an exception from the prior report, or is not yet corrected, but other controls or HLS arrangements reduce the risk.

- **Low:** isolated, corrected, and not likely to affect HLS data or service.

| **Control and criterion** | **Exception (with numbers)**                                                                                                                                      | **Vendor response**                                                                                                                                                     | **Effect on HLS and reducing controls**                                                                                                                                                                                                                                            | **Rating** |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| CC1.4-2, CC1.4            | 2 of 25 employees finished annual security training late, by 17 and 23 days (p. 12).                                                                              | Both were on leave and finished on return. Managers now get a reminder 14 days before the due date. (All responses in this column are from p. 21 and were not audited.) | No effect on HLS files seen. Isolated and corrected. No follow-up item; check in next year's report.                                                                                                                                                                               | Low        |
| CC6.2-3, CC6.2            | 2 of 25 terminated employees kept active accounts for 6 and 11 business days. The standard is one business day (p. 15).                                           | Human Resources sent notices late. Since January 2026 accounts are disabled automatically on the termination date (also p. 9).                                          | The auditor found no sign-in to either account after termination. Production also requires the bastion with MFA (CC6.1-1). Corrected, but the contract limit was missed. See F-2026-9.                                                                                             | Low        |
| CC6.3-2, CC6.3            | Quarterly review of the production database access group (9 accounts) not performed for the quarter ended September 30, 2025. 1 of 2 quarters tested (p. 16).     | Missed when the group's owner changed roles. December 2025 review was done and removed one account. New owner named; Compliance tracks it on its calendar.              | **Repeat of the 2025 exception.** It came after Tallgrass said it would add the review to its calendar by July 31, 2025. Database administrators can reach HLS files. Bastion with MFA and session recording (p. 8) reduce the risk. The March 2026 review was done. See F-2025-1. | Moderate   |
| CC7.1-3, CC7.1            | 3 of 25 critical and high vulnerabilities were fixed late: 41, 47 and 58 days against 30. All three were rated high. No risk acceptance was approved (p. 17).     | Delayed by the November 2025 web server move. A weekly report of items over 20 days old now goes to the VP, Security & Compliance.                                      | Two of the three were on web servers for Exchange, which takes about 530 HLS borrower uploads a month. All are now fixed. The web application firewall in blocking mode (CC6.6-2) and weekly scans (CC7.1-2) reduce the risk. See F-2026-5.                                        | Moderate   |
| A1.3-1, A1.3              | October 18, 2025 recovery test took 9 hours 20 minutes against 8 hours. Data loss objective met (35 minutes against 1 hour). No retest by April 30, 2026 (p. 19). | Rebuilding the document index took too long. The index is now copied to the recovery site. Retest set for September 12, 2026.                                           | Not yet shown to be corrected. HLS can work for 24 hours without FolioBridge and tested this on May 14, 2026 (HLS-BC-01), which reduces the risk. See F-2026-4.                                                                                                                    | Moderate   |

#### Part 7. Complementary user entity controls (CUECs)

*Met: in place and current at the review date. Partly met: in place, but incomplete or behind schedule. Not met: not in place. Every Partly met or Not met item must be carried to Part 10.*

| **CUEC** | **Requirement in brief**                   | **HLS control** | **Evidence checked and date**                                                                                                                                                                                                                                                                         | **Result** |
|----------|--------------------------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| CUEC-01  | Approve and set up own users               | HLS-AC-01       | Form AC-1 no. 2026-11, June 2026 (VRCU-019). All 51 accounts in the August 7, 2026 export match an approved user and role on the July 31 roster.                                                                                                                                                      | Met        |
| CUEC-02  | Disable departed users                     | HLS-AC-02       | August 7 export against July 31 rosters. 5 of 7 departed users were disabled within one business day. **Two are still active:** VRCU-018 (left May 22, 2026) and PCEC-007 (left June 30, 2026). Neither has signed in since leaving. July rosters had not been compared to FolioBridge. See F-2026-3. | Partly met |
| CUEC-03  | Review users quarterly                     | HLS-AC-03       | Q1 2026 completed March 30, 2026. **Q2 was due June 30 and is not finished:** MTCU, CVCU and CJCU returned; VRCU, PCEC and HLS staff lists outstanding. See F-2026-7.                                                                                                                                 | Partly met |
| CUEC-04  | SSO or MFA for all users                   | HLS-AC-04       | August 7 export: SSO enforced for all 6 active HLS staff since October 6, 2025. MFA enrolled for all 39 active credit union users.                                                                                                                                                                    | Met        |
| CUEC-05  | Limit Tenant Administrators                | HLS-AC-05       | August 7 export: two, R. Simmons and L. Nichols. Signed list June 15, 2026.                                                                                                                                                                                                                           | Met        |
| CUEC-06  | Protect and rotate API keys                | HLS-AC-06       | August 7 export: two keys, both limited to the HLS data server address. eSign key issued February 2, 2026, current. **LOS-IMPORT-01 last rotated February 11, 2025; rotation was due February 11, 2026.** See F-2026-8.                                                                               | Partly met |
| CUEC-07  | Secure workstations                        | HLS-EP-01, 02   | July 2026 endpoint report, 8 of 8 devices compliant. 5 of 5 credit union attestations, February 20, 2026.                                                                                                                                                                                             | Met        |
| CUEC-08  | Set retention rules                        | HLS-RM-01       | August 7 export: 84 months and 25 months, which agree with the HLS schedule. Retention check memo February 9, 2026.                                                                                                                                                                                   | Met        |
| CUEC-09  | Current security contact; report incidents | HLS-IR-01       | Reporting plan in place; tabletop April 22, 2026. **The security contact in the August 7 export is still rburke@headwatersloan.com. Mr. Burke left November 14, 2025.** The tabletop did not cover notices from Tallgrass. See F-2026-2.                                                              | Partly met |
| CUEC-10  | Own continuity plan                        | HLS-BC-01       | BCP test May 14, 2026, 24-hour outage, no issues                                                                                                                                                                                                                                                      | Met        |
| CUEC-11  | Review and test releases                   | HLS-CM-01       | Ticket 26-0640, July 16, 2026, July release, no issues                                                                                                                                                                                                                                                | Met        |
| CUEC-12  | Send NPI by encrypted means only           | HLS-DT-01       | July 2026 DLP report, July 31, 2026. 2 messages blocked and resolved.                                                                                                                                                                                                                                 | Met        |

#### Part 8. Contract commitments

*Compare the contract to the report. Where a commitment and the report differ, or the vendor missed the commitment, say so.*

| **Commitment**                                       | **Contract term and section**                                                                                                                           | **Report (page)**                                                                  | **Agrees? (Y/N)** | **Comment**                                                                                                                                                                      |
|------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SOC 2 report: services covered and delivery date     | Annual, all Subscribed Services, within 90 days of period end (C-2.1). Other assurance within 30 days of request for a service not yet covered (C-2.2). | Imaging and Exchange only (p. 7). Received June 29, 2026, day 60.                  | N                 | Delivered on time. eSign became a Subscribed Service February 2, 2026 (Amendment No. 2) and is not covered. See F-2026-1. The answers below apply to Imaging and Exchange only.  |
| Terminated staff access and privileged access review | One business day; quarterly review (C-3)                                                                                                                | Same standard. 2 of 25 disabled late (p. 15). One quarterly review missed (p. 16). | N                 | Both commitments missed. See F-2026-9 and F-2025-1.                                                                                                                              |
| Encryption                                           | AES-256; TLS 1.2 or higher (C-4)                                                                                                                        | Same (p. 7). Tested, no exceptions (pp. 15, 17).                                   | Y                 |                                                                                                                                                                                  |
| Vulnerability remediation                            | Critical 15 days, high 30 days (C-5.1)                                                                                                                  | Same (p. 7). 3 of 25 late (p. 17).                                                 | N                 | Commitment missed. Tallgrass's control allows a risk acceptance in place of a fix; the contract does not. See F-2026-5.                                                          |
| Penetration test                                     | Annual, independent (C-5.2)                                                                                                                             | November 2025. No critical and two high findings, closed on retest (p. 14).        | Y                 |                                                                                                                                                                                  |
| Security incident notice                             | 48 hours after confirmation (C-6)                                                                                                                       | 72 hours after confirmation (p. 7). Changed from 48 hours in March 2026 (p. 9).    | N                 | The contract controls unless both parties sign an amendment (C-12). None changes C-6. The auditor could not test the control because no incident occurred (p. 18). See F-2026-6. |
| Availability                                         | 99.9 percent monthly (C-7.1)                                                                                                                            | 99.9 percent. Lowest month 99.91 percent, December 2025 (p. 7).                    | Y                 |                                                                                                                                                                                  |
| Recovery time and recovery point                     | 8 hours; 1 hour; annual test (C-7.2)                                                                                                                    | Same objectives (p. 7). October 2025 test: 9 hours 20 minutes; 35 minutes (p. 19). | N                 | Recovery time missed. Recovery point met. See F-2026-4.                                                                                                                          |
| Location of data                                     | United States (C-8)                                                                                                                                     | United States (p. 7)                                                               | Y                 |                                                                                                                                                                                  |
| Return and deletion of data                          | Return on request; delete within 60 days (C-9)                                                                                                          | Same (p. 7). Tested, no exceptions (p. 20).                                        | Y                 |                                                                                                                                                                                  |
| Review of subcontractors                             | Annual review (C-10)                                                                                                                                    | Annual review of both SOC 2 reports. Tested, no exceptions (p. 19).                | Y                 | Closes F-2025-4.                                                                                                                                                                 |

#### Part 9. Open items from the prior review

| **Item no.** | **Item**                                                                                                                                 | **Status now (closed or open)**   | **Basis**                                                                                               |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|---------------------------------------------------------------------------------------------------------|
| F-2025-1     | Confirm in the 2026 report that the quarterly review of the production database access group was performed and tested without exception. | Open. Carried forward to Part 10. | Exception repeated. Review missed for the quarter ended September 30, 2025 (CC6.3-2, p. 16).            |
| F-2025-2     | Confirm in the 2026 report that laptop encryption tested without exception.                                                              | Closed                            | 25 of 219 laptops tested. No exceptions noted (CC6.7-2, p. 17).                                         |
| F-2025-3     | Enforce single sign-on with MFA for HLS staff in FolioBridge.                                                                            | Closed                            | Enforced October 6, 2025, before the October 12, 2025 due date. Confirmed in the August 7, 2026 export. |
| F-2025-4     | Ask Tallgrass to add a tested control for annual review of subservice organization SOC reports.                                          | Closed                            | Control CC9.2-2 is now in the report and was tested with no exceptions (p. 19).                         |

#### Part 10. Follow-up items

*Number items F-(year)-(no.). Give each a Part 6 rating. Due date counts from the review date: High 30 days, Moderate 60 days, Low 90 days. If the due date depends on a vendor event, give that date as well.*

[TABLE]

#### Part 11. Conclusion

- **Acceptable:** unmodified opinion, all services in use are covered, and there are no follow-up items.

- **Acceptable with Follow-Up:** HLS may rely on the report for the services it covers. Follow-up items remain, each with an owner and due date.

- **Not Acceptable:** adverse opinion or disclaimer, the report covers none of the services in use, or an exception is rated High.

[TABLE]

|                 | **Name and title**                          | **Signature** | **Date**        |
|-----------------|---------------------------------------------|---------------|-----------------|
| **Reviewer**    | Liam Nichols, Information Security Engineer |               | August 14, 2026 |
| **Approved by** |                                             |               |                 |

## Letter\_to\_Tallgrass\_SOC2\_requests\_2026.docx

[Open the file](output/Letter_to_Tallgrass_SOC2_requests_2026.docx) · Word document, 38 KB

**Headwaters Loan Services, LLC**

318 West Superior Street, Suite 410, Duluth, MN 55802

\[Date\]

By email: brose@tallgrassdocs.com

Ms. Betty Rose  
Vice President, Security & Compliance  
Tallgrass Document Systems, Inc.  
1440 Canopy Row, Suite 300, Lincoln, NE 68508

**Re: 2026 FolioBridge SOC 2 report: requests under Exhibit C, MSA No. TG-MSA-20417**

Dear Ms. Rose:

Thank you for the SOC 2 Type 2 report for May 1, 2025 to April 30, 2026 and for your July 27 bridge letter. We have completed our annual review. The auditor’s opinion is unmodified, but six matters need an answer from Tallgrass. **Please answer each in writing, with the evidence listed, by Wednesday, September 16, 2026.**

| **No.** | **What we need by September 16, 2026**                                                                                                                                                                                                                                                                                                                                                                                                                                    | **Exhibit C section**                 |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| 1       | **eSign assurance.** FolioBridge eSign has been a Subscribed Service since February 2, 2026, but the report and bridge letter do not cover it. Please send a SOC 2 Type 1 report, or an independent penetration test summary with a completed security questionnaire, or propose another independent assessment for our approval. It should cover the eSign environment hosted by Halvorsen. Please also confirm that eSign is in the examination that began May 1, 2026. | C-2.1, C-2.2; Amendment No. 2, sec. 3 |
| 2       | **Incident notice.** The report says notice to customers moved from 48 to 72 hours in March 2026. Our contract requires 48 hours and has not been amended. Please confirm that 48 hours applies to us and that your procedure says so.                                                                                                                                                                                                                                    | C-6, C-12                             |
| 3       | **Recovery time.** The October 18, 2025 test took 9 hours 20 minutes against 8 hours. Please send the September 12 retest results, with the recovery time and recovery point achieved, and say whether eSign was included. If the retest moves, please send the new date.                                                                                                                                                                                                 | C-7.2, C-2.3                          |
| 4       | **Database access review.** The review for the quarter ended September 30, 2025 was missed. The prior report had the same exception. Please send the completed reviews for the quarters ended December 31, 2025 and June 30, 2026.                                                                                                                                                                                                                                        | C-3, C-2.3                            |
| 5       | **Late vulnerability fixes.** Three of 25 took 41, 47 and 58 days against 30 for high-rated items. Two were on Exchange web servers. Please send evidence that the weekly tracking report is working and the number of critical and high items now past the contract limits.                                                                                                                                                                                              | C-5.1, C-2.3                          |
| 6       | **Terminated staff access.** Two of 25 accounts were disabled 6 and 11 business days after termination, against one. Please send evidence, such as termination and disable dates, that automatic disabling has worked since January 2026.                                                                                                                                                                                                                                 | C-3, C-2.3                            |

Sections C-2.2 and C-2.3 allow thirty days for items 1 and 3 through 6. Exhibit C sets no reply time for item 2, so we ask for the same date. Our five owner credit unions rely on this review to oversee their service providers (C-11). Please reply to me, with a copy to Liam Nichols at lnichols@headwatersloan.com. Thank you for your help.

Sincerely,

Carolyn Armstrong  
President  
carmstrong@headwatersloan.com
