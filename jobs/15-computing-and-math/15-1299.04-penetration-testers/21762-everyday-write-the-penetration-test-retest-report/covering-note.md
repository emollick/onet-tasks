Carmen,

The retest report for PT-2026-011 is ready to send. It is a 13-page Word document dated July 23, and Gloria's summary is on the first page.

| Status | Findings |
|---|---|
| Remediated (6) | F-01, F-02, F-06, F-09, F-12, F-13 |
| Partially Remediated (5) | F-04, F-05, F-07, F-08, F-10 |
| Not Remediated (1) | F-11 |
| Compensating Control (1) | F-03, under EXC-2026-038, which expires December 31 |

Nothing still open is rated above Medium.

**Tickets to reopen:**
- **VUL0031845 (F-04):** logins can still be captured from shipping PCs in Garland.
- **VUL0031846 (F-05):** two servers still do not require signing. One was left out on purpose, with no exception on file.
- **VUL0031848 (F-07):** four PCs still accept the April administrator password, and six did not answer.
- **VUL0031849 (F-08):** the script is gone, but the svc_invsync password was never changed. It still gives administrator rights on both inventory servers.
- **VUL0031851 (F-10):** two switches still answer to the default SNMP string.

The first four are past due.

**New ticket needed:** N-01 is the factory login on the new host THFS-HV19. I rated it Medium, due October 21. Stephanie said she would have the password changed, but nobody has checked.

**Before you send it:**
- **F-11:** the fix is approved for August 15, nine days after its August 6 due date. The report asks Raymond to move it up.
- **F-01:** Timothy did not check that the two April test certificates were revoked. The report says so and points Jonathan to Directory Services for the record.
- **F-12:** it is Remediated for the HQ management network it named. One switch each in Garland and Mesquite still answers SNMP from the HQ office. I covered that under F-10 instead of raising a second new observation.
- **Approval line:** the April report had an "Approved by" line. I left it off because OS-STD-06 does not ask for it and you have not signed off yet.

**For you only:** console log 1 still holds both captured Garland login hashes in full. Cut them before anyone shares the log with Internal Audit. They are shortened in the report.

The report is `output/PT-2026-011-R1_Internal_Pentest_Retest_Report.docx`.
