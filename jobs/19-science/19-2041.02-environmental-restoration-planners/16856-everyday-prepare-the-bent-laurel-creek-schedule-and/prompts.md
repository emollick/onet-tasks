# Prompts for: Prepare the Bent Laurel Creek schedule and budget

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
> Occupation: Environmental Restoration Planners. Collaborate with field and biology staff to oversee the implementation of restoration projects and to develop new products. Process and synthesize complex scientific data into practical strategies for restoration, monitoring or management.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop environmental restoration project schedules and budgets."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create habitat management or restoration plans, such as native tree restoration and weed control.
> - Plan environmental restoration projects, using biological databases, environmental strategies, and planning software.
> - Communicate findings of environmental studies or proposals for environmental remediation to other restoration professionals.
> - Apply for permits required for the implementation of environmental remediation projects.
> - Develop natural resource management plans, using knowledge of environmental planning or state and federal environmental regulatory requirements.
> - Identify environmental mitigation alternatives, ensuring compliance with applicable standards, laws, or regulations.
> - Identify short- and long-term impacts of environmental remediation activities.
> - Notify regulatory or permitting agencies of deviations from implemented remediation plans.
> - Write grants to obtain funding for restoration projects.
> - Review existing environmental remediation designs.
> - Develop and communicate recommendations for landowners to maintain or restore environmental conditions.
> - Conduct feasibility and cost-benefit studies for environmental remediation projects.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Asheville, NC. When: August 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Leilani Jacobs, Raul Schultz, Curtis Greene, Gregory Myers, Bryan Ray, Gabriel Oliver, Laura Nguyen, Mei Nakamura, Michael Richards. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Environmental Restoration Planners. Collaborate with field and biology staff to oversee the implementation of restoration projects and to develop new products. Process and synthesize complex scientific data into practical strategies for restoration, monitoring or management.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Laura Nguyen, Senior Program Officer, Highland Rivers Recovery Fund  
> **To:** Mei Nakamura, Restoration Planner, Three Rivers Regional Water Authority <mnakamura@trrwa-nc.org>  
> **Cc:** Raul Schultz <rschultz@trrwa-nc.org>; Gabriel Oliver <goliver@trrwa-nc.org>  
> **Date:** Monday, August 17, 2026, 9:12 AM  
> **Subject:** Award 26-R2-017, Bent Laurel Creek: Exhibits B and C
>
> Dear Ms. Nakamura,
>
> Mr. Schultz has advised me that you will prepare the project schedule and budget for the Bent Laurel Creek grant agreement. The Fund's award letter of August 12 and our instructions for the two exhibits are attached.
>
> Please send me Exhibit B (Project Schedule) and Exhibit C (Project Budget, Parts C-1, C-2 and C-3) as one Excel workbook (.xlsx), by Friday, August 28. They will be attached to the agreement as submitted, so they should be complete and ready for signature. The approved scope of work, revision 3, will be Exhibit A, and the task numbers in your exhibits should match it.
>
> The Fund understands that the Authority already holds its engineer's 60% estimate and fee, the nursery and vegetation quotes, the notes of the June pre-application meeting and its own rates and standards. Please build the exhibits from those documents. The schedule and budget submitted with the February application have been set aside and need not be reconciled.
>
> Two points matter most to our directors. The schedule must show that all grant-funded work, including first-year monitoring and the final report, can be finished within the grant period. The budget must show the full cost of the project, with the Fund's share and each source of match identified.
>
> I am grateful for your attention to this, and the Fund looks forward to working with the Authority.
>
> Yours sincerely,
>
> Laura Nguyen  
> Senior Program Officer  
> Highland Rivers Recovery Fund  
> Asheville, North Carolina
>
> Attachments: HRRF_26-R2-017_Award_Letter.pdf; HRRF_Exhibits_B_and_C_Instructions.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
