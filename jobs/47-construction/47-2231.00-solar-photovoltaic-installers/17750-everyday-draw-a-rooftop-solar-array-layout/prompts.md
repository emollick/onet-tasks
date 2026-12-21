# Prompts for: Draw a rooftop solar array layout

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
> Occupation: Solar Photovoltaic Installers. Assemble, install, or maintain solar photovoltaic (PV) systems on roofs or other structures in compliance with site assessment and schematics. May include measuring, cutting, assembling, and bolting structural framing and solar modules. May perform minor electrical work such as current checks.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Diagram layouts and locations for photovoltaic (PV) arrays and equipment, including existing building or site features."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine materials, equipment, and installation sequences necessary to maximize installation efficiency.
> - Determine appropriate sizes, ratings, and locations for all system overcurrent devices, disconnect devices, grounding equipment, and surge suppression equipment.
> - Examine designs to determine current requirements for all parts of the photovoltaic (PV) system electrical circuit.
> - Identify methods for laying out, orienting, and mounting modules or arrays to ensure efficient installation, electrical configuration, or system maintenance.
> - Determine connection interfaces for additional subpanels or for connecting photovoltaic (PV) systems with utility services or other power generation sources.
> - Determine photovoltaic (PV) system designs or configurations based on factors such as customer needs, expectations, and site conditions.
> - Select mechanical designs, installation equipment, or installation plans that conform to environmental, architectural, structural, site, and code requirements.
> - Compile or maintain records of system operation, performance, and maintenance.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Grand Island, NE. When: October 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: friendly and a little scattered.
> - Names for anyone who appears: Kimberly Le, Diana Phillips, Adaeze Fisher, Opal Parker, Diane Maldonado, Terrence Dubois, Kayla Reyes, Theresa Mensah, Dylan Long. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Solar Photovoltaic Installers. Assemble, install, or maintain solar photovoltaic (PV) systems on roofs or other structures in compliance with site assessment and schematics. May include measuring, cutting, assembling, and bolting structural framing and solar modules. May perform minor electrical work such as current checks.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Loup Flats Seed, job 26-0417: kickoff notes, Tues Oct 13**
>
> Kimberly typing. Here: Adaeze, Terrence, Diane M., Dylan. Opal Parker on the phone for the first 20 minutes.
>
> - Opal signed Friday! 56 modules, 24.64 kW, south roof of the seed warehouse only. North slope stays empty.
> - She asked if 56 really fits with the skylights up there. Adaeze thinks so, three blocks between the skylights. Let's get it on paper.
> - She'd like the blocks to look lined up from the truck lane: same bottom edge, same rows. Fine by us.
> - Forklifts. Opal has lost two downspouts to them, so she wants bollards in front of the new gear. Terrence said two.
> - Inverter outside on the east wall by the meter, not in the lab. (She also told us a long story about the lab. Ask me later.)
> - Terrence is sending Dylan the gear sizes and conduit runs this afternoon.
> - Diane files for the permit Monday the 19th. Theresa's crew starts the 26th and will lay out the roof off the same sheets, so the dimensions have to work with a tape.
> - Harvest potluck is the 22nd, sign up by the copier.
>
> **ACTION, Dylan, by end of day Friday the 16th:** draw the layout sheets for Loup Flats.
>
> - PV-1: site plan, with what's already there plus the array and the new equipment
> - PV-2: roof array layout, with the east wall elevation
>
> Follow Diane's DS-03 standard. One 11x17 PDF with both sheets, plus the DXF. Rev 0. Copy Diane and Theresa when you send it.
>
> In the job folder: Adaeze's survey and her field sketch, the base DXF of the site, the module and inverter sheets, Terrence's email, and DS-03. If the sketch and the survey form ever look different, go with the form.
>
> Rails and clamps come from the racking supplier and the one-line is Terrence's, so leave those off.
>
> Thanks, Dylan! This one should be a pretty roof.
>
> Kimberly
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
