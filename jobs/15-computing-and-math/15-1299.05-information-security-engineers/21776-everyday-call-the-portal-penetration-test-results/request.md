**SEC-4471: Portal 7.4 authorization pen test: call the results and write up findings**

| | |
|---|---|
| Opened by | Christine Luna, Application Security |
| Assigned to | Information Security Engineering |
| Opened | Thu 09/17/2026, 8:52 AM |
| Due | Tue 09/22/2026, noon |
| Priority | High |
| Watchers | Tunde Ramirez, Sandra Chavez |

Emeka finished the test runs on 7.4 Tuesday and is on the Harrisburg audit through month end. Nobody has gone through his capture yet. I need you to take it from there.

Go through every request against permission matrix v3.2 and work out where the portal lets someone do or see something they shouldn't. UAT was wiped Wednesday for load testing, so work from the capture. Severity and the release gate are in the test plan, sections 5 and 6.

Hand back one Excel workbook, `SEC-4471_authz_results_7.4.xlsx`, with:

1. **Results.** Every endpoint by persona, with the call and the test number behind it. Include bugs that aren't security problems and anything we have to run again.
2. **Findings.** One row per weakness, same columns as the SEC-4102 register, plus whether it blocks go-live. Leave dev ticket and dev status blank. Tunde's developers will work straight from these rows, so the steps and the fix have to stand on their own.
3. **Retest.** The five SEC-4102 findings, each closed or still open, with the evidence. If one is still open in any form, put it on Findings too.

Sandra takes the Findings tab into go/no-go on Thursday the 24th, so put the blockers at the top.

No separate report.

Christine

**Attachments:** SEC-4471_test_plan.docx, portal_permission_matrix_v3.2.xlsx, uat_seed_data_7.4.xlsx, SEC-4471_burp_export_uat_0914-0915.xml, emeka_handover_notes.txt, SEC-4102_findings_register_7.3.xlsx
