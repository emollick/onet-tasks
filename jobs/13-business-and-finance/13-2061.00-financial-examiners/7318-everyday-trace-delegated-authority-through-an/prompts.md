# Prompts for: Trace delegated authority through an insurer's minutes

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
> Occupation: Financial Examiners. Enforce or ensure compliance with laws and regulations governing financial and securities institutions and financial and real estate transactions. May examine, verify, or authenticate records.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Examine the minutes of meetings of directors, stockholders, and committees to investigate the specific authority extended at various levels of management."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Recommend actions to ensure compliance with laws and regulations, or to protect solvency of institutions.
> - Prepare reports, exhibits, and other supporting schedules that detail an institution's safety and soundness, compliance with laws and regulations, and recommended solutions to questionable financial conditions.
> - Review balance sheets, operating income and expense accounts, and loan documentation to confirm institution assets and liabilities.
> - Review audit reports of internal and external auditors to monitor adequacy of scope of reports or to discover specific weaknesses in internal routines.
> - Review and analyze new, proposed, or revised laws, regulations, policies, and procedures to interpret their meaning and determine their impact.
> - Evaluate data processing applications for institutions under examination to develop recommendations for coordinating existing systems with examination procedures.
> - Review applications for mergers, acquisitions, establishment of new institutions, acceptance in Federal Reserve System, or registration of securities sales to determine their public interest value and conformance to regulations, and recommend acceptance or rejection.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in northern Maine. When: July 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Patricia Pena, Adaeze Nichols, Lucas Hunter, Isabella Dixon, Steven Porter, Ethan Novak, Joseph Hicks, Nathan Lee, Thomas Medina. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Financial Examiners. Enforce or ensure compliance with laws and regulations governing financial and securities institutions and financial and real estate transactions. May examine, verify, or authenticate records.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Patricia Pena <patricia.pena@whitcombsayles.com>  
> **Date:** Monday, July 13, 2026, 8:12 AM  
> **Subject:** FW: Minute books and bylaws
>
> Good morning, and thank you for driving up to Fort Kent on a Sunday!
>
> Adaeze's minute books are below. I finished 2021 through 2023 on Friday. Could you take January 2024 to now and finish workpaper C-3 for our exam file? One Excel workbook, please, with four tabs:
>
> 1. **Authority schedule.** Carry my 12/31/2023 schedule forward: who could approve what, and up to how much, at 12/31/2025 and at 6/30/2026. Show each change in between with its effective date and the minutes it comes from.
> 2. **Minutes abstract.** Every meeting in date order, with the votes that gave, changed, used or ratified authority.
> 3. **Approvals test.** I picked 42 approvals from their registers (C-3.2). For each one, did the approver have the authority on that date, and where does it say so?
> 4. **Points for Adaeze.** Approvals outside authority, whether anyone ratified them, and anything the minutes leave unsettled. Just facts and cites. I'll write the conclusions.
>
> Wednesday noon would be lovely, as the Bureau's staff join us Thursday. The good coffee is upstairs by the copier.
>
> With thanks,  
> Patricia
>
> Patricia Pena, Examiner-in-Charge  
> Insurance Regulatory Examinations, Whitcomb Sayles LLP
>
> ---------- Forwarded message ----------  
> **From:** Adaeze Nichols <adaeze.nichols@fishrivermutual.com>  
> **Date:** Friday, July 10, 2026, 3:47 PM  
> **To:** Patricia Pena  
> **Subject:** Minute books and bylaws
>
> Hi Patricia,
>
> Here are the minutes from January 2024 on for the members and Board and the Executive, Investment and Claims Committees, plus our current Bylaws. That is every meeting held through June 30.
>
> The May 2026 minutes of the Board, Investment Committee and Claims Committee are still drafts. They go for approval in August. The Audit Committee book went to your controls team last week.
>
> It is a pleasure having you all here.
>
> Adaeze Nichols  
> Secretary, Fish River Mutual Insurance Company
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
