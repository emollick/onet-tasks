**From:** Leilani Hawkins, Study Data Manager, Palo Cristi Animal Health
**To:** Database Administrator, Encanto Veterinary Biorepository
**Date:** Monday, April 6, 2026
**Subject:** Data model for the VF-24-02 sample database

Hello,

Our amendment with Encanto moves the Valley fever study samples out of the workbook and logs and into a PostgreSQL database that you will host. Before anyone builds it, we need the data model. Monique Roberts said to send this straight to you.

The folder has the workbook and log files as they stood on March 31, SOP-014, the two owner consent forms, your own data model standard, and three things from us: the questions the database has to answer, the layout of the monthly extract we load into our study system, and a first list of tables that Justin Ivanova drafted. Use as much of Justin's list as suits you.

Please send back:

1. **vf2402_model.pdf**: the entity relationship diagram.
2. **vf2402_schema.sql**: the script that creates the model on an empty PostgreSQL 16 database. Include a view that produces our monthly extract.
3. **vf2402_dictionary.xlsx**: the data dictionary and the source map, on separate tabs.
4. **vf2402_queries.sql**: one query for each of our eight questions, written against your tables.
5. **vf2402_design_memo.docx**: three pages at most. Give the answers to the eight questions for the March 31 data, the design choices we should know about and your reasons, and anything you need us to decide. Long lists can go in an appendix after the three pages.

The memo is for Justin and me, and for Christina Gomez in your lab. Justin knows databases. Christina and I do not, so please keep the memo in plain words.

The model has to hold everything in the files you have. We expect the same setup to carry the rest of the study, about 18 months, with new draws arriving every week. You do not need to send us a loaded database, but the answers should come from the real data.

We will go through the model together on Friday, April 17, and sign the amendment the week after.

Thank you,
Leilani Hawkins
Study Data Manager
Palo Cristi Animal Health, Tempe
