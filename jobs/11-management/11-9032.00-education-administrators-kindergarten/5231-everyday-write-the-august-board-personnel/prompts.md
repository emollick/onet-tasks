# Prompts for: Write the August Board personnel recommendations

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
> Occupation: Education Administrators, Kindergarten through Secondary. Plan, direct, or coordinate the academic, administrative, or auxiliary activities of kindergarten, elementary, or secondary schools.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend personnel actions related to programs and services."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine the scope of educational program offerings, and prepare drafts of course schedules and descriptions to estimate staffing and facility requirements.
> - Set educational standards and goals, and help establish policies and procedures to carry them out.
> - Create school improvement plans, using student performance data.
> - Determine allocations of funds for staff, supplies, materials, and equipment, and authorize purchases.
> - Prepare and submit budget requests and recommendations, or grant proposals to solicit program funding.
> - Plan and develop instructional methods and content for educational, vocational, or student activity programs.
> - Review and approve new programs, or recommend modifications to existing programs, submitting program proposals for school board approval as necessary.
> - Write articles, manuals, and other publications, and assist in the distribution of promotional literature about facilities and programs.
> - Collect and analyze survey data, regulatory information, and data on demographic and employment trends to forecast enrollment patterns and curriculum change needs.
> - Review and interpret government codes, and develop programs to ensure adherence to codes and facility safety, security, and maintenance.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Madison, WI. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Arthur Dixon, Bryan Montgomery, Tamika Meyer, Theresa Austin, Amy Brooks, Sean Hughes, Sanjay Drummond, Alejandra Watson, Alan Pena. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Education Administrators, Kindergarten through Secondary. Plan, direct, or coordinate the academic, administrative, or auxiliary activities of kindergarten, elementary, or secondary schools.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Theresa Austin <taustin@fourlakescesa.org>  
> **To:** Sean Hughes <shughes@fourlakescesa.org>  
> **Date:** Friday, August 14, 2026, 3:52 PM  
> **Subject:** Personnel item for the August 20 Board
>
> Hi Sean,
>
> Happy Friday! I'm putting the Board packet together on Monday and the last big piece is your personnel recommendations for itinerant services. Could you have it to me by noon Monday? One Word document, set up like July's (attached), with the attachments at the back. The Board liked those two tables.
>
> It's a fuller month than July. Arthur's resignation, Tamika's leave and covering for her, Alejandra's lane change, Amy's extra days, and the two hires from the interviews. Pick whoever you think is right from what the panels wrote and tell the Board why in a couple of sentences. Arthur asked about the damages, so his item needs to say what we recommend there.
>
> Oh, and three districts changed their contracts since July. Please check that what we're recommending adds up against the current commitments, program by program. If a program is still short after all this and we have nobody for it, ask for authority to post. If one comes out over, just say so under the table and tell them what we'll do with the time.
>
> Everything goes by the handbook; the pages you need are attached, with the salary schedule and the contract calendar. HR sent over the letters and forms, and position control is as of today.
>
> This goes in the public packet under my name, so please write it ready to print. It's item 6.B again, same time, 6:00.
>
> Thank you! I owe you a kringle. Remind me to ask you about the van, too, but not now.
>
> Theresa
>
> Theresa Austin  
> Agency Administrator, Four Lakes CESA  
> Madison, Wisconsin
>
> Attachments:
> - Personnel_Recommendations_2026-07-16.docx
> - Position_Control_2026-08-14.xlsx
> - Service_Commitments_2026-27.xlsx
> - Interview_and_File_Summary_SLP_and_Psych.xlsx
> - Staff_Letters_and_Forms_August_2026.pdf
> - Staff_Handbook_Excerpt_2026-27.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
