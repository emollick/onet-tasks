# Prompts for: Find the cause of mechanic turnover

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
> Occupation: Compensation and Benefits Managers. Plan, direct, or coordinate compensation and benefits activities of an organization.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze statistical data and reports to identify and determine causes of personnel problems, and develop recommendations for improvement of organization's personnel policies and practices."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design, evaluate, and modify benefits policies to ensure that programs are current, competitive, and in compliance with legal requirements.
> - Fulfill all reporting requirements of all relevant government rules and regulations, including the Employee Retirement Income Security Act (ERISA).
> - Analyze compensation policies, government regulations, and prevailing wage rates to develop competitive compensation plan.
> - Prepare detailed job descriptions and classification systems and define job levels and families, in partnership with other managers.
> - Develop methods to improve employment policies, processes, and practices, and recommend changes to management.
> - Formulate policies, procedures and programs for recruitment, testing, placement, classification, orientation, benefits and compensation, and labor and industrial relations.
> - Study legislation, arbitration decisions, and collective bargaining contracts to assess industry trends.
> - Prepare budgets for personnel operations.
> - Prepare personnel forecasts to project employment needs.
> - Maintain records and compile statistical reports concerning personnel-related data, such as hires, transfers, performance appraisals, and absenteeism rates.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: February 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Diane Gardner, Regina Morgan, Theresa Bell, George Hall, Vincent Mensah, Lisa Rivera, Roy Reyes, Fatima Schultz, Natalie Robinson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Compensation and Benefits Managers. Plan, direct, or coordinate compensation and benefits activities of an organization.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Regina Morgan, VP, Human Resources  
> **To:** Theresa Bell, Manager, Compensation and Benefits  
> **Cc:** Vincent Mensah  
> **Date:** Monday, February 9, 2026, 7:48 AM  
> **Subject:** Hourly maintenance turnover: cause and fix, due Tuesday the 17th
>
> Theresa,
>
> Voluntary turnover in hourly maintenance was 13.1% in 2024. Vincent's quick count puts 2025 above 19%. George wants \$2.00 an hour for everyone (thread attached). I will not take that to Diane until I know what is driving the exits and whether his raise would fix it.
>
> I need two things by end of day Tuesday, February 17:
>
> 1. **A memo to Diane Gardner, from me, in Word.** Four pages at most, tables included. Tell her where the turnover is, what is causing it, what is not, and what we should change in pay and in practice. Take a clear position on George's proposal. She will decide from this memo on the 19th and has not seen any of the data.
> 2. **The Excel workbook behind it.** Live formulas, so Fatima can trace every figure in the memo back to the source files.
>
> Requirements:
>
> - Use the definitions in the 2024 report, and show 2025 next to 2024.
> - Give counts with every percentage. Do not rest a conclusion on a handful of people.
> - Exit interviews cover only the people who agreed to talk. Say how many, and check what they said against the roster and the overtime records.
> - Cost your recommendations and George's on the same basis, using Fatima's rules.
> - Each recommendation needs an owner, a start date and the number we will watch to know whether it worked.
> - No employee IDs in the memo, and no comment that would identify someone.
>
> If the data cannot settle something, say so in the memo. I do not want to find out from George.
>
> Regina
>
> **Attached:**
> - HR-R118_Hourly_Maint_Roster_2025.xlsx
> - Exit_Interviews_2025.xlsx
> - OT_by_site_shift_2024-2025.csv
> - HR-T-2024_Turnover_Report.pdf
> - Pay_Survey_2025_Extract.pdf
> - HR-214_Pay_and_Scheduling_Practices.docx
> - RE_Hourly_maintenance_pay.eml
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
