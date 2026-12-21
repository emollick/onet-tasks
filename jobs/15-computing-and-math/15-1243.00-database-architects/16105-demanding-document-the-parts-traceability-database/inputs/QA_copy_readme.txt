TRACE QA copy, SQLite
---------------------
Source      PGHSQL-TRC01\PROD, database TRACE
Taken       Mon 6 July 2026, 05:10 ET
File        TRACE_QA_copy_20260706.sqlite
Asked for   REQ0048813 (R. Williams)
Made by     subset job TRC-SUB-02, B. Sanders

What it is
  A cut-down copy for people without a login to the server. About 6,700 units
  out of 2.3 million, with everything attached to them. The job follows every link
  in both directions, so if a row points at something that is not here, it is not in
  production either. All rows for recalls RC-2025-003, RC-2026-004 and RC-2026-005
  are in, start to finish.

What is different from the server
  - SQLite has no schemas, so core.Unit is core_Unit, qa.Recall is qa_Recall, etc.
  - Only tables and data come across. No keys, checks, indexes, views, procs, triggers.
  - hr_Employee is a copy of the rows behind the hr.Employee synonym. The real table
    is in HRMASTER and belongs to HR.
  - Person names are masked. Ids, badge numbers and serials are not.
  - Dates and times are text, copied as stored. bit comes over as 0/1.
  - char columns keep their padding.
  - Types shown are the types on the server the morning the copy was taken.
