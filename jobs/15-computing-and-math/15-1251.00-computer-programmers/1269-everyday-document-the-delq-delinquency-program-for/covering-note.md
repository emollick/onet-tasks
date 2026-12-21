Folake,

The commented delq.py and delq.ini and the 2.6 documentation are ready, written to PS-07 Rev. C. The program does exactly what it did before.

**Checks**
- With comments set aside, every statement in delq.py and every setting in delq.ini matches production.
- On Python 3.11, the commented copy reproduces the November 30 assess.csv, letters.txt and delq.log byte for byte.
- It also matched the production copy on 45 other run dates and 40 altered payment files.

**Comments**
- Three old comments in delq.py were out of date, and I corrected them:
  - LD and interest shown as 10% and 7%
  - the run on the 26th
  - 120-byte letter records
- The version stays 2.6. PS-07 records comment-only edits in the document control table, not in the program header.

**January side-by-side**
Give both copies the same input files and the same `--asof` date. Interest is counted to that date, so different dates will not match.

**Things Homer should know**
I changed none of these. They are in the documentation, mostly under Known limits.
- If the run stops on an error, out/ still holds last month's files, including letters.txt. Check the date before anything is sent.
- If the July rates are not added to rates.csv, DELQ uses the old ones without a warning.
- A missing input file ends with return code 1. The change log covers only 0, 4 and 8, so I can't tell whether anyone is alerted on a 1.

**Please confirm, Rachel or Michelle**
- **Carried over from 1.2:** the 4:00 pm CTXTR extract, the arch/yyyymm archive and the letter names. I found nothing newer that changes them.
- **File paths in delq.ini:** no source says who may change them. I put Application Programming.
- **Author:** the 2.6 issue names Rachel, since the request came to her, and is dated 12/11/2026.

Files are in output/:
- delq.py
- delq.ini
- DELQ_Program_Documentation_v2.6.docx
