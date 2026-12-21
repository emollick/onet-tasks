# Prompts for: Review the FundBase SOC 1 and user controls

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
> Occupation: Accountants and Auditors. Examine, analyze, and interpret accounting records to prepare financial statements, give advice, or audit and evaluate statements prepared by others. Install or advise on systems of recording costs or other financial and budgetary data.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Examine and evaluate financial and information systems, recommending controls to ensure system reliability and data integrity."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare, examine, or analyze accounting records, financial statements, or other financial reports to assess accuracy, completeness, and conformance to reporting and procedural standards.
> - Process invoices for payment.
> - Review accounts for discrepancies and reconcile differences.
> - Compute taxes owed and prepare tax returns, ensuring compliance with payment, reporting, or other tax requirements.
> - Prepare adjusting journal entries.
> - Inspect account books and accounting systems for efficiency, effectiveness, and use of accepted accounting procedures to record transactions.
> - Prepare detailed reports on audit findings.
> - Prepare, analyze, or verify annual reports, financial statements, and other records, using accepted accounting and statistical procedures to assess financial condition and facilitate financial planning.
> - Collect and analyze data to detect deficient controls, duplicated effort, extravagance, fraud, or non-compliance with laws, regulations, and management policies.
> - Review data about material assets, net worth, liabilities, capital stock, surplus, income, or expenditures.
> - Report to management regarding the finances of establishment.
> - Evaluate taxpayer finances to determine tax liability, using knowledge of interest and discount rates, annuities, valuation of stocks and bonds, and amortization valuation of depletable assets.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Albany, NY. When: February 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: exacting.
> - Names for anyone who appears: Albert Nichols, Glenda Wong, Douglas Flores, Emily Morris, Graciela George, Monique Bergstrom, Russell Santiago, Olga Howell, Soo-ah Hunter. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Accountants and Auditors. Examine, analyze, and interpret accounting records to prepare financial statements, give advice, or audit and evaluate statements prepared by others. Install or advise on systems of recording costs or other financial and budgetary data.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Olga Howell <ohowell@hmfcfunds.org>  
> **To:** Soo-ah Hunter <shunter@hmfcfunds.org>  
> **Date:** Tuesday, February 10, 2026, 8:14 AM  
> **Subject:** FW: Larkfield SOC 1 and the rest
>
> Soo-ah,
>
> Russell's files are below. The auditors start March 2 and have told me that filing the SOC 1 is not the same as reviewing it. They are right. I want a proper review of FundBase for 2025, in one Excel workbook that I can sign and give them. Have it to me by Friday, February 20.
>
> It must contain:
>
> 1. The report itself: type, opinion, period against our December 31 year-end, what is and is not covered for us, the subservice organizations, and your conclusion on how far we can rely on it.
> 2. Every exception in Section IV, what it means for our Funds, and what we have that covers it.
> 3. Every user entity control in Section III, with what we actually do, the manual section, the evidence in the log, and a status. "We do this" is not evidence.
> 4. Every user ID on the January 30 listing: keep, change or remove, and why.
> 5. A recommended control for each gap: what is done, who does it, how often, what record is kept, a due date and a priority. There are eight of us and I am not hiring. Do not give me anything that needs a ninth.
>
> Cite the page, section or log tab for everything. If one of my own duties is a problem, say so.
>
> Do not have Russell change any access yet. I will approve changes from your list.
>
> Olga
>
> ---
>
> **From:** Russell Santiago <rsantiago@hmfcfunds.org>  
> **To:** Olga Howell <ohowell@hmfcfunds.org>  
> **Date:** Monday, February 9, 2026, 3:47 PM  
> **Subject:** Larkfield SOC 1 and the rest
>
> Olga,
>
> Attached:
>
> - Larkfield SOC 1 and their bridge letter
> - SEC-210 user listing, run January 30
> - 2025 control log
> - Procedures manual, with the MemberLink addendum
> - Your staff duties sheet
>
> The quarterly user listings for 2025 are in the binder. Nobody has marked them up. SEC-220 has never been run.
>
> Russell
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
