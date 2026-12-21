# Prompts for: Build the Warehouse Mobility project WBS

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
> Occupation: Information Technology Project Managers. Plan, initiate, and manage information technology (IT) projects. Lead and guide the work of technical staff. Serve as liaison between business and technical aspects of projects. Plan project stages and assess business implications for each stage. Monitor progress to assure deadlines, standards, and cost targets are met.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop and manage work breakdown structure (WBS) of information technology projects."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor or track project milestones and deliverables.
> - Submit project deliverables, ensuring adherence to quality standards.
> - Initiate, review, or approve modifications to project plans.
> - Develop implementation plans that include analyses such as cost-benefit or return on investment (ROI).
> - Identify need for initial or supplemental project resources.
> - Develop or update project plans for information technology projects including information such as project objectives, technologies, systems, information specifications, schedules, funding, and staffing.
> - Perform risk assessments to develop response strategies.
> - Prepare project status reports by collecting, analyzing, and summarizing information and trends.
> - Identify, review, or select vendors or consultants to meet project needs.
> - Develop and manage annual budgets for information technology projects.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Cleveland, OH. When: July 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Layla Cox, Betty Collins, Joe Webb, Homer Wang, Doris Young, Luis Howell, Alice Hernandez, Bonnie Montgomery, Terry Myers. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Information Technology Project Managers. Plan, initiate, and manage information technology (IT) projects. Lead and guide the work of technical staff. Serve as liaison between business and technical aspects of projects. Plan project stages and assess business implications for each stage. Monitor progress to assure deadlines, standards, and cost targets are met.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Doris Young  
> **To:** Luis Howell  
> **Cc:** Layla Cox  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** WBS for Warehouse Mobility, before kickoff
>
> Hi Luis,
>
> Welcome back! Hope the lake was good. You missed a lively breakdown session on Friday. Betty has not given up on voice picking.
>
> So, Warehouse Mobility Refresh (P26-041). Terry signed the scope statement last week, the leads have all sent their estimates, and now we need the WBS. Could you build it and get it to me by end of day Friday? I'd like to read it over the weekend, and Layla is opening charge codes from it on Monday.
>
> Two things please:
>
> 1. The WBS workbook (.xlsx), in our PMO-T-07 template, with both tabs filled in: the full WBS with hours rolled up, and the dictionary for every work package. Version 1.0 draft is fine on the header. Follow the standard. I attached rev 3 because the charge code part is new since your last project.
>
> 2. A one-page chart of the WBS down to Level 3 (PDF, 11x17 landscape) for the kickoff packet on the 23rd. Hours on the boxes would be nice. Terry will look at this and nothing else, so it has to be readable from across a table.
>
> Everyone sent their numbers their own way, sorry, I just put them all in one file. My notes from Friday are attached too and they change a few of the lines. Oh, and the Tremont SOW is in there, since their work has to show up as well.
>
> I told Terry we'd come in under the 2,000 hours in the scope statement, so let me know the total when you send it over.
>
> No dates needed yet, we'll do the schedule after kickoff.
>
> Thanks! There are still donuts in the Erie Room if you get in before Homer.
>
> Doris
>
> *Attachments:*
> - WMR_Scope_Statement_v1.0.docx
> - WMR_Team_Estimates_2026-07-08.xlsx
> - WMR_Breakdown_Session_Notes_2026-07-10.docx
> - Tremont_SOW_TWC-2026-0387.pdf
> - PMO-S-04_WBS_Standard_rev3.pdf
> - PMO-T-07_WBS_Template.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
