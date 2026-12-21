**TOLAND STREET PRODUCE COMPANY**  
San Francisco, California

**MEMORANDUM**

**To:** Jordan Rios, Database Administrator  
**From:** Winona Carter, Director of Information Technology  
**cc:** Brian Mendez, Svetlana Kelly  
**Date:** August 10, 2026  
**Re:** PostgreSQL 17 upgrade of the order and warehouse databases, CHG-2026-044

The upgrade of our production PostgreSQL servers from 14.22 to 17.10 is approved for Saturday, August 22, 2026, in the standard Tier 1 window. Version 14 leaves support in November. The night warehouse and the order desk also expect relief from slow lot lookups, slow order recall and the Saturday purge, whose cleanup now runs past midnight.

Brian completed the rehearsal on staging last month. Please prepare the following and send both to me by Friday, August 14, so that they may go before the Change Board on August 18:

1. **The upgrade runbook (Word, .docx)**, covering pgprd01, pgprd02 and pgdr01, from the preparation in the week before through the follow-up afterward. It must meet IT-PR-04. Brian will be at the keyboard for much of the evening and will work directly from it. Please include the corrected text of any database object or script that has to change for version 17.

2. **The new postgresql.conf for version 17 (plain text file)**, ready to be put in place on pgprd01 and pgprd02. Carry our present settings forward where they still apply. The file has not been revised since both servers went from 64 GB to 128 GB of memory in May, so please retune it for that and for the problems described above. Add a brief note beside each setting you change or remove. If pgdr01 needs different values, state them in the runbook.

The following are attached:

- Rehearsal log from staging
- Current postgresql.conf
- Scheduled jobs, scripts and related database objects
- Server and application inventory
- Performance baseline, week of July 27
- IT-PR-04, Change Procedure for Production Systems

Winona Carter
