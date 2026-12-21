# Prompts for: Draw the Halloran–Tanner Creek collision diagram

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
> Occupation: Traffic Technicians. Conduct field studies to determine traffic volume, speed, effectiveness of signals, adequacy of lighting, and other factors influencing traffic conditions, under direction of traffic engineer.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare graphs, charts, diagrams, or other aids to illustrate observations or conclusions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare work orders for repair, maintenance, or changes in traffic systems.
> - Plan, design, and improve components of traffic control systems to accommodate current or projected traffic and to increase usability and efficiency.
> - Analyze data related to traffic flow, accident rates, or proposed development to determine the most efficient methods to expedite traffic flow.
> - Gather and compile data from hand count sheets, machine count tapes, or radar speed checks and code data for computer input.
> - Prepare drawings of proposed signal installations or other control devices, using drafting instruments or computer-automated drafting equipment.
> - Provide traffic information, such as road conditions, to the public.
> - Review traffic control or barricade plans to issue permits for parades or other special events or for construction work that affects rights of way, providing assistance with plan preparation or revision, as necessary.
> - Establish procedures for street closures or for repair or construction projects.
> - Compute time settings for traffic signals or speed restrictions, using standard formulas.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Mobile, AL. When: March 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Gerald Edwards, Anita Morgan, Raymond Novak, Omar Simmons, Lori Rogers, Josiah Watkins, Theresa Yazzie, Joyce Ramos, Monique Romero. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Traffic Technicians. Conduct field studies to determine traffic volume, speed, effectiveness of signals, adequacy of lighting, and other factors influencing traffic conditions, under direction of traffic engineer.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Lori Rogers <lori@fowlriverroadsafety.com>  
> **To:** Josiah Watkins <josiah@fowlriverroadsafety.com>  
> **Cc:** Omar Simmons  
> **Date:** Thursday, March 12, 2026, 4:52 PM  
> **Subject:** Collision diagram for Halloran / Tanner Creek
>
> Hey Josiah,
>
> Happy almost Friday! I need the collision diagram set for Halloran Rd at Tanner Creek Rd, please. Both sheets, the diagram and the crash summary, three full years, 2023 through 2025. It's for the road safety audit we're doing for the Tanner Creek Improvement District. The audit team meets next Thursday the 19th and they'll have your sheets in their hands at the table and again out at the corner, so think people squinting at 11x17s in the sun.
>
> Omar pulled the crash listing last week, and he also drew up the base after his site visit. Oh, and he says one of the records is a supplement to an earlier report, so you'll see that one twice.
>
> Follow Office Standard 4 for all of it, symbols, labels, charts, what's in and what's out. I attached it since I changed a few things in August and I can't remember if you've done one since.
>
> Raymond Novak from the District will be there and so will a couple of his board members. They've never seen one of these, so the legend and the chart titles matter more than usual.
>
> What I need back by end of day Tuesday:
>
> - one PDF, two pages, 11x17 landscape, both sheets
> - the DXF for Sheet 1, so I can move things around after the meeting
>
> Date the sheets 3/17/26, your initials under DRAWN, and leave CHECKED for me.
>
> Thanks a bunch! And somebody left a hard hat in my truck, is that yours?
>
> Lori
>
> Attached:
> - Crash_Listing_Halloran_TannerCreek_2023-2025.xlsx
> - Base_Halloran_TannerCreek_11x17.dxf
> - Base_Halloran_TannerCreek_11x17.pdf
> - Office_Std_4_Collision_Diagrams.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
