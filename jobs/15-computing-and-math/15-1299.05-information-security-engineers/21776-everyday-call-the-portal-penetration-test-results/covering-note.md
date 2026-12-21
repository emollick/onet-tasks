Christine,

I've called every request in Emeka's capture, and the results, findings and retest are in the workbook. **7.4 does not pass the release gate.** There are 11 findings, and nine of them block go-live (2 Critical, 7 High). The blockers are at the top of Findings.

**Blockers**

| Finding | Severity | Weakness |
|---|---|---|
| F01 | Critical | A member can make themselves a CSR by editing their own profile. |
| F02 | Critical | A provider can change another provider's payment bank account. |
| F03 | High | Uploaded enrollment forms with full SSNs download with no login. |
| F04 | High | Any signed-in user can open anyone's EOB. |
| F05 | High | The retired v1 claims route still returns anyone's claim. |
| F06 | High | Employer HR can export another employer's roster, including salaries. |
| F07 | High | The high-cost report names patients to HR and brokers. |
| F08 | High | Employer HR can read employees' claims. |
| F09 | High | A CSR can post claim adjustments above $2,500. |

The two Mediums are replies into other people's message threads (F10) and CSRs seeing broker commissions (F11).

**Retest:** Two of the five SEC-4102 findings are still open, though all five were marked fixed.
- **SEC-4102-F01:** still open, because only the v1 members route was retired.
- **SEC-4102-F03:** still open, because the new owner check is bypassed when no token is sent.
- **SEC-4102-F05:** I closed it because the roster screen is fixed. The new export has the same gap, so that is a new finding (F06).

**Before go-live**
- **Two tests must be run again:** TC-0244 returned a 504 and TC-0375 a 502. UAT needs reseeding first. TC-0244 was a write that may have saved, so check the record before and after.
- **One bug for Portal Engineering:** brokers can't open invoice PDFs for their own groups (TC-0228).

**Production may be exposed now.** Seven of the nine blockers, including both Criticals, are on endpoints that existed before 7.4. SEC-4102 already confirmed the v1 claims problem on 7.3, so holding 7.4 doesn't protect production. I'd have someone check F01, F02 and F03 there this week, starting with recent bank account and role changes.

**Calls you may want to check**
- **TC-0221 is a Pass:** a broker asking for another broker's group's invoices got an empty list, not a refusal, so no data came out.
- **F10 and F11 stay Medium:** neither exposes PHI or personal data, so your severity floors don't apply.

I added a fourth tab, Test log, with the request and response behind each call. Results also lists a few cases the capture never tried, such as a member setting their role to Admin.

The workbook is `output/SEC-4471_authz_results_7.4.xlsx`.
