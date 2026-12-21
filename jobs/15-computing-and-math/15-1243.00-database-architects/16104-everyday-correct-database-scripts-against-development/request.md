**WORK ORDER WO-26-0118**
**Box Springs Utility Data Services, Inc., Riverside, CA**

| | |
|---|---|
| Opened | Monday, January 12, 2026 |
| Requested by | Heather Gonzales, Release Manager |
| Assigned to | Hassan Hawkins, Database Architect |
| Subject | Standards review and correction: cross-connection control scripts, release 26.1 |
| Required by | Friday, January 16, 2026, 5:00 p.m. |

Dakota Bell has submitted the deployment and rollback scripts for the cross-connection control (backflow testing) module. Please review both against the Database Development Standard, DBS-001 revision 3.2, and correct every deviation. Roy Esposito will run your corrected scripts in production on Saturday, January 24, so they must be ready to deploy on the release 26.0 baseline without further editing.

The module must continue to do what the design note describes. Development has not yet built on the new tables, and names may therefore be changed where the standard requires it. Deviations covered by an approved exception are to be left as they are and logged accordingly.

Please return:

1. The corrected deployment script (.sql), with a companion script if the standard calls for one.
2. The corrected rollback script (.sql).
3. The review log, form DBS-F02 (.xlsx), with both sheets completed. Review number DBR-2026-003 has been assigned. Dakota will use the log to countersign and to regenerate the entity classes.

Attachments:

- V26_1_003__cross_connection_control.sql
- U26_1_003__cross_connection_control.sql
- DBS-001_Database_Development_Standard_r3_2.pdf
- CCC_module_design_note_v1_3.docx
- DBS_exceptions_register.xlsx
- DBS-F02_review_log_DBR-2026-003.xlsx
- schema_baseline_26_0.sql
- prod_table_stats_2026-01-09.csv

Heather Gonzales
Release Manager
heather.gonzales@boxspringsutilitydata.com
