# Prompts for: Design daylight-responsive lighting for a meter shop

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
> Occupation: Electrical Engineers. Research, design, develop, test, or supervise the manufacturing and installation of electrical equipment, components, or systems for commercial, industrial, military, or scientific use.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Design electrical systems or components that minimize electric energy requirements, such as lighting systems designed to account for natural lighting."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Perform detailed calculations to compute and establish manufacturing, construction, or installation standards or specifications.
> - Operate computer-assisted engineering or design software or equipment to perform engineering tasks.
> - Prepare technical drawings, specifications of electrical systems, or topographical maps to ensure that installation and operations conform to standards and customer requirements.
> - Compile data and write reports regarding existing or potential electrical engineering studies or projects.
> - Prepare specifications for purchases of materials or equipment.
> - Estimate labor, material, or construction costs for budget preparation purposes.
> - Assist in developing capital project programs for new equipment or major repairs.
> - Collect data relating to commercial or residential development, population, or power system interconnection to determine operating efficiency of electrical systems.
> - Develop software to control electrical systems.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: May 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: brisk.
> - Names for anyone who appears: Bobby Morgan, Wanda Willis, Julie Weaver, Dmitri Lopez, Hassan Delgado, Malia Scott, Lauren Carter, Hector Richards, Helen Lane. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Electrical Engineers. Research, design, develop, test, or supervise the manufacturing and installation of electrical equipment, components, or systems for commercial, industrial, military, or scientific use.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#b14-relight** (Fletcher Yard, FE-26-031)
>
> **Wanda Willis** 8:12 AM  
> Need you on the Building 14 relight, back to me by Friday, May 15. Roofers start RF-2289 in July and the four new skylights are locked, so we're putting the new lights in while the lifts are there. Design it around the daylight. Lowest watts that still hold the fc targets.
>
> **Wanda Willis** 8:13 AM  
> All five interior rooms. Start the layout fresh, not one-for-one. Exterior and egress stay as they are.
>
> **Hector Richards** 8:20 AM  
> From the shop side: nothing hung over the monorail, and please don't make my guys work in the dark by the north wall. That corner's bad now.
>
> **Wanda Willis** 8:24 AM  
> Two things back from you, per ES-410 section 7:
> 1. Lighting plan, PDF, 11x17, to scale. Fixtures, daylit zones, control zones, sensors, switches, circuits.
> 2. Lighting workbook, .xlsx. Fixture schedule, room calcs, control zone schedule with settings, and annual kWh now vs. new.
>
> **Wanda Willis** 8:25 AM  
> Stay on the approved list and reuse the LP-14 lighting circuits. Mark which breakers come free. Julie Weaver's crew installs straight off the plan and Dmitri programs the controls off the zone schedule, so zone names have to match between the two.
>
> **Dmitri Lopez** 8:31 AM  
> Daylight run is in the folder, hourly for the full year, new skylights modeled. I need a setpoint, trim and time delay for every zone.
>
> **Wanda Willis** 8:33 AM  
> Files:
> - B14_A-101_plan.pdf and B14_A-101_background.dxf
> - ES-410_interior_lighting_standard.pdf
> - EBMWD_approved_lighting_2026.xlsx
> - B14_existing_lighting_survey.xlsx
> - B14_daylight_hourly.csv
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
