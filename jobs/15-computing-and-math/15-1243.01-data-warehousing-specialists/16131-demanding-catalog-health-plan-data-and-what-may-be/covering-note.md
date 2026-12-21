Christine,

The repository, the register and the memo for 26.05 are attached. All seven files can go out on time, but not as 26.05 is built today. Of 105 fields, 77 go as they are, 26 go with a change and 2 are withheld. No file is stopped over one field.

**Before May 18**
- **Notice under D.8.** Some fields already sent should not have been. They went to the stop-loss carrier, the broker, care management and the benchmark group, and possibly Finance. The memo lists them. This comes from the programs; I have not opened the files that were sent.
- **Care management.** That file goes every Monday and can show who has a substance use disorder. It needs a fix in production before May 18. Lars Campbell must decide by May 15.

**What I need from you**
1. May birth date, sex and relationship stay in the stop-loss file? D.7 does not list them. I need this by May 29; until you say otherwise, they stay.
2. What code should replace the company's name in the benchmark file? Please agree one with the Collaborative by July 3, or the name goes out blank.

The register lists ten other open items, each with who must settle it and by when.

**What to know before you rely on this**
- **The corrections are not in the release yet.** I ran the corrected programs on made-up records and they worked. They still have to go in and be retested on our test data by May 29.
- **The claimant ID on the stop-loss file has no fallback.** The carrier's portal rejects a blank, so that change must be in by June 3.
- **The list of what counts as substance use disorder is my draft.** Wanda Schultz and Lars have until May 27 to settle it. I used the wider reading.
- **Some column names, definitions and stewards are proposed.** They are marked that way until the stewards confirm them.
- **The 26.04 decisions were made now, after those files had gone.** The package also had no 26.04 reference values, so I used those from 26.05.

**26.06:** a trial 26.06 loaded with the same command and left 26.04 and 26.05 unchanged. Any field that is made differently will show as "not decided" until someone decides it. Our decisions are in `review_decisions.xlsx`, not in the script, so keep it beside the script.

**Left out on purpose:** every example in the register is made up. The memo gives no counts of people tied to substance use claims, because it goes to the committee. Other clients' names and plan terms are not in your copy of the repository.

The memo is two pages and dated May 12, the day of your request. Please change the date if it goes out later. The July 11 HIPAA date in it is counted from May 12.

Files are in /work/output:
- Memo_Release_26.05.docx
- Outbound_Register_26.05.xlsx
- repository/bdw_metadata.sqlite
- repository/build_repository.py
- repository/review_decisions.xlsx
- repository/README.md
