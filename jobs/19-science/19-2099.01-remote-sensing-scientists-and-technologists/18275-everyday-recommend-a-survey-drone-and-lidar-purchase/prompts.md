# Prompts for: Recommend a survey drone and lidar purchase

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
> Occupation: Remote Sensing Scientists and Technologists. Apply remote sensing principles and methods to analyze data and solve problems in areas such as natural resource management, urban planning, or homeland security. May develop new sensor systems, analytical techniques, or new applications for existing systems.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend new remote sensing hardware or software acquisitions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Manage or analyze data obtained from remote sensing systems to obtain meaningful results.
> - Analyze data acquired from aircraft, satellites, or ground-based platforms, using statistical analysis software, image analysis software, or Geographic Information Systems (GIS).
> - Integrate other geospatial data sources into projects.
> - Organize and maintain geospatial data and associated documentation.
> - Compile and format image data to increase its usefulness.
> - Process aerial or satellite imagery to create products such as land cover maps.
> - Design or implement strategies for collection, analysis, or display of geographic data.
> - Develop or build databases for remote sensing or related geospatial project information.
> - Use remote sensing data for forest or carbon tracking activities to assess the impact of environmental change.
> - Develop automated routines to correct for the presence of image distorting artifacts, such as ground vegetation.
> - Apply remote sensing data or techniques, such as surface water modeling or dust cloud detection, to address environmental issues.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Las Cruces, NM. When: December 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: harried, written between meetings.
> - Names for anyone who appears: Sergio Watson, Maxine Thompson, Jamal Hansen, Maria Ward, Teresa Luna, Lawrence Wilson, Noah Roberts, Lorraine Anderson, Duane Simmons. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Remote Sensing Scientists and Technologists. Apply remote sensing principles and methods to analyze data and solve problems in areas such as natural resource management, urban planning, or homeland security. May develop new sensor systems, analytical techniques, or new applications for existing systems.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Teresa Luna, General Manager, Fillmore-Tortugas Watershed District  
> **To:** Jamal Hansen, Soledad Canyon Remote Sensing LLC (jhansen@soledadcanyonrs.com)  
> **Cc:** Lawrence Wilson (lwilson@soledadcanyonrs.com); Duane Simmons, PE  
> **Date:** Friday, December 11, 2026, 11:52 AM  
> **Subject:** Which drone system do we buy? Need by Wed noon
>
> Jamal,
>
> Two minutes before my next meeting. The Board votes next Thursday, Dec 17, on the survey drone and I told Maxine Thompson (Board chair) she'd have an independent recommendation in her packet. That's you, under the on-call contract.
>
> We have four equipment quotes, all four flew at FT-7 last month, plus a software quote because we have nothing to classify point clouds. Duane wrote up what he needs, what we already own, and the costs to use. Grant terms are attached too.
>
> What I need:
>
> 1. A recommendation memo to the Board, Word, three or four pages. Tell us what to buy, hardware and software, and why that one and not the others. Include the list of exactly what goes on the purchase orders with prices, because I'm going to cut the POs straight from it. Say which options to take and which to skip.
> 2. The Excel workbook behind it: how each system stacks up against Duane's requirements, the demo results, and the five-year cost.
>
> Things I know the Board will ask:
> - Duane and the crew liked the Llano one, and it's the cheapest lidar by a mile. Can we?
> - Why not just the camera system?
> - Why not keep paying Basin & Range to do it? Show five years next to buying.
> - What does it cost the District itself, after the grant, and every year after?
>
> The Board are ranchers and a pecan grower, not survey people, so plain English in the memo. Duane will go through the workbook line by line.
>
> Wednesday noon please, so it makes the packet. I'm in meetings Monday and Tuesday, so go with what's in the files.
>
> Thanks,  
> Teresa
>
> Attached: survey program workbook, FT-7 demo checkpoints, grant Attachment B, quotes from Caprock, Highline, Stratton and Llano, Rio Abajo software quote
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
