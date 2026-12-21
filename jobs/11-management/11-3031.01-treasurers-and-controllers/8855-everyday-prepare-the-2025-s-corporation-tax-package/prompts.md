# Prompts for: Prepare the 2025 S corporation tax package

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
> Occupation: Treasurers and Controllers. Direct financial activities, such as planning, procurement, and investments for all or part of an organization.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare and file annual tax returns or prepare financial information so that outside accountants can complete tax returns."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor financial activities and details, such as cash flow and reserve levels, to ensure that all legal and regulatory requirements are met.
> - Evaluate needs for procurement of funds and investment of surpluses and make appropriate recommendations.
> - Receive, record, and authorize requests for disbursements in accordance with company policies and procedures.
> - Develop internal control policies, guidelines, and procedures for activities, such as budget administration, cash and credit management, and accounting.
> - Analyze the financial details of past, present, and expected operations to identify development opportunities and areas where improvement is needed.
> - Maintain current knowledge of organizational policies and procedures, federal and state policies and directives, and current accounting standards.
> - Compute, withhold, and account for all payroll deductions.
> - Perform tax planning work.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Providence, RI. When: February 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: plain and specific.
> - Names for anyone who appears: Roy Soto, Arthur Lewis, Aisha Boyd, Edward Tucker, Denise Park, Marcus Fontenot, Jennifer Jordan, William Henderson, Sophia Walsh. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Treasurers and Controllers. Direct financial activities, such as planning, procurement, and investments for all or part of an organization.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Arthur Lewis <alewis@wanskucklab.com>  
> **To:** Denise Park <dpark@wanskucklab.com>  
> **Date:** Tuesday, February 10, 2026, 8:12 AM  
> **Subject:** 2025 tax package for Roy Soto
>
> Denise,
>
> Please put together the 2025 tax package for Roy Soto so he can do our 1120-S. His request list is attached. He wants items 1 to 8 in one Excel workbook, a tab for each, by Friday the 20th. I'd like to see it Wednesday the 18th.
>
> What you have:
>
> - Roy's request list
> - QuickBooks trial balance at 12/31/25, with 2024 next to it
> - GL detail for the accounts he looks at
> - fixed asset register, with Edward's notes on what came in and went out
> - the equipment paperwork
> - Moshassuck's year-end loan statement
> - Aisha's year-end payroll file (officers, bonuses, PTO, our health premiums)
> - Roy's client copy of the 2024 return
>
> The monthly entries are all in QuickBooks, and so are the year-end bonus, PTO and bad debt accruals. The equipment and loan cleanup is not. Edward's equipment changes haven't gone into the register, the depreciation is still the standard monthly amount, and the new Moshassuck note has had every payment booked straight to principal. Work out the entries and put them in the package. Don't post anything yet. Aisha will post them once Roy has been through it.
>
> Put a front tab on the workbook with our book net income before and after your entries, the income figure you get to on the M-1, and anything Roy has to decide or should know about before he starts. Keep that to one page. He'll read it first, and so will I.
>
> Use formulas so Roy can trace the numbers from tab to tab.
>
> Name it WDL_2025_tax_package.xlsx and send it to me. I'll forward it to him.
>
> Thanks,  
> Arthur
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
