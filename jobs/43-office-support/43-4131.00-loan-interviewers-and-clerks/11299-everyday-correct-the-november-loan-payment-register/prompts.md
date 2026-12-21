# Prompts for: Correct the November loan payment register

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Loan Interviewers and Clerks. Interview loan applicants to elicit information; investigate applicants' backgrounds and verify references; prepare loan request papers; and forward findings, reports, and documents to appraisal department. Review loan papers to ensure completeness, and complete transactions between loan establishment, borrowers, and sellers upon approval of loan.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Calculate, review, and correct errors on interest, principal, payment, and closing costs, using computers or calculators."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Submit loan applications with recommendation for underwriting approval.
> - Verify and examine information and accuracy of loan application and closing documents.
> - Record applications for loan and credit, loan information, and disbursements of funds, using computers.
> - Prepare and type loan applications, closing documents, legal documents, letters, forms, government notices, and checks, using computers.
> - Order property insurance or mortgage insurance policies to ensure protection against loss on mortgaged property.
> - Assemble and compile documents for loan closings, such as title abstracts, insurance forms, loan forms, and tax receipts.
> - Review customer accounts to determine whether payments are made on time and that other loan terms are being followed.
> - Establish credit limits and grant extensions of credit on overdue accounts.
> - File and maintain loan records.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dayton, OH. When: December 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: laid-back.
> - Names for anyone who appears: Michelle Patterson, Ruben Robinson, Thuy James, Dakota Meyer, Edward Rodriguez, Tariq Sanders, Jorge Hanson, Marcus Perkins, Daniel Green. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What kind of work**
>
> Make it an ordinary piece of this job's real work: the kind that comes up every week or every month, and that a good, experienced professional working with normal care is expected to do well. Think first of three or four different pieces of work that this line covers in practice, and take one that people in the job would recognize at once as typical.
>
> - **Size.** Give it the size this work really has. Some of it takes an hour, much of it takes half a day, and some takes a day or two.
> - **Product.** Ask for the finished thing this work really produces, at full professional size: the drawing, the program, the schedule, the score, the lesson, the contract, the reconciled ledger. Do not ask for a sample or an outline of it, or for a report about it unless a report is what this work produces. Ask for one thing, or for the few things that normally go out together. Leave out the extra memo or summary unless this person would really want one.
> - **Skill.** It must call for the knowledge of this occupation, not generic office work.
> - **Texture.** Real files have odd cases, abbreviations and old entries, and so may yours, because that is how such files come about. But set no traps. Nothing is there to catch the worker out, nothing is missing that this person would obviously have sent, and the request is not vague on purpose.
> - **Sound.** Everything the work depends on is in the files or is standard knowledge in the occupation. The request can be met, and the files agree with it and with each other. Work out the main answers yourself, with code or careful reasoning, to be sure of that.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 80 to 350 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, describe how the work will be judged, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds one to eight files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific: reference numbers, dates, enough rows or pages to feel like the real thing. Keep the total under 3 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/card.json** is a private record of the assignment, in this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook' or 'Floor plan drawing and parts list'",  
>   "expert_hours": 3.0,  
>   "answers": ["each main answer that can be checked, with its value and how it follows from the files"]  
> }  
> expert_hours is your honest estimate of the hours an experienced professional would normally spend. Give three to eight answers, or fewer where the work is mostly a matter of craft.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone who sees only the brief and the inputs could do all of it. Check that card.json parses. Then reply with the single word done.

## 2. The AI that did the work

Claude Opus 5.6, effort "high". The request and its files were all it got.

System prompt:

> You work in this occupation: Loan Interviewers and Clerks. Interview loan applicants to elicit information; investigate applicants' backgrounds and verify references; prepare loan request papers; and forward findings, reports, and documents to appraisal department. Review loan papers to ensure completeness, and complete transactions between loan establishment, borrowers, and sellers upon approval of loan.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#loan-servicing** | Stillwater Church Extension Fund, Dayton | Tuesday, December 8, 2026
>
> **Thuy James** 9:12 AM  
> morning Dakota! got a November cleanup for you. First month on LoanPoint and it's not pretty. Somebody keyed the rate changes as 11/1 instead of 12/1, and that's not the only thing off
>
> **Edward Rodriguez** 9:15 AM  
> yeah, the register comes to \$129,960.75 in payments and I only deposited \$122,826.28. My log ties to the bank, so go by that. Also a few of the improvement loans show 30 days of interest no matter when the check came in
>
> **Marcus Perkins** 9:18 AM  
> draw record is up to date through 11/30, use my wire dates and net amounts
>
> **Thuy James** 9:21 AM  
> thx both. Dakota, can you go through every November transaction, refigure it, and fix what's wrong? October balances are good, start from those. One Excel workbook please, with:
>
> - the corrected November register, all loans, tied to Edward's deposits
> - the correcting entries, reversals and reposts, in the order you'd key them, with a few words on why for each
> - 11/30 balances by loan, LoanPoint vs. corrected: principal, late charges due, unapplied, next due
> - November interest bills for the four construction loans
> - the new January 1 payments on the six rate-change loans. Hopewell Grove came out at almost \$9,000, which can't be right lol
>
> **Thuy James** 9:23 AM  
> I'll approve the entries and key them myself, so they need to be ready to go. December receipts are on hold till these are in, don't worry about those. The borrower statements, construction bills and rate notices all wait on your numbers too. End of day Thursday would be great, the rate notices have to mail next week
>
> **Thuy James** 9:24 AM  
> everything's in the folder: October loan master, receipts log, LoanPoint register and month-end reports, draw record, Michelle's rate memo, and Section 4 of the procedures. Thank you!! ☕
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
