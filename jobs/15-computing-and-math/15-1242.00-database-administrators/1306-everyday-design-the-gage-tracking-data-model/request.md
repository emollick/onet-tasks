**REQ-48213: Data model for gage tracking**
Opened: Fri 12/11/2026, 11:52 AM
Requested by: Glenda Cruz, Manager, Business Applications
Assigned to: Database Services
Priority: High
Needed by: Fri 12/18/2026

Sorry, between meetings, so quick. We're getting the metrology lab and the tool crib off Bonnie's gage spreadsheet and into PlantOps. Gary starts on the screens right after New Year's and he can't until there are tables. I need the data model from you.

It covers gages and their intervals, calibrations with the readings, the standards used, out of tolerance notices and the jobs they touch, and crib checkouts. Gary walked the floor with everybody Wednesday and his notes are attached. Go by those for how it works. Bonnie and Richard already corrected them.

Please hand over the usual three files per DBA-STD-04:
- ERD, one page (.pdf)
- data dictionary on the DBA-F-11 template (.xlsx)
- create script (.sql), SQL Server 2019, new schema called `gage`, tied into the dbo tables we already have

Subject area for the file names is Gage. Soo-ah reviews, then it goes to Gary, who'll use the dictionary to map his load. So the Source column matters, please don't skimp on it.

Bonnie's workbook is an extract, 250 gages plus the standards, with their cals from 2024 on and crib activity since October 1. The full one is too big to email. Same columns, and the full counts are in Gary's notes.

Don't worry about permissions or loading data, those are separate tickets. If you have to make a call on something, make it and put it on the Assumptions tab. I'm in budget reviews through Wednesday.

Thx
Glenda

Attachments:
- Gage_Walkthrough_Notes_2026-12-09.docx
- Gage_Tracking_Master_extract.xlsx
- MF-114_completed_examples.pdf
- PlantOps_dbo_shared_tables.sql
- DBA-STD-04_Data_Modeling_and_Naming_Rev5.pdf
- DBA-F-11_Data_Dictionary_template.xlsx
