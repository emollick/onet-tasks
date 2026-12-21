# Prompts for: Build a 3D duct bank clearance model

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
> Occupation: Geographic Information Systems Technologists and Technicians. Assist scientists or related professionals in building, maintaining, modifying, or using geographic information systems (GIS) databases. May also perform some custom application development or provide user support.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Apply three-dimensional (3D) or four-dimensional (4D) technologies to geospatial data to allow for new or different analyses or applications."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review existing or incoming data for currency, accuracy, usefulness, quality, or completeness of documentation.
> - Produce data layers, maps, tables, or reports, using spatial analysis procedures or Geographic Information Systems (GIS) technology, equipment, or systems.
> - Maintain or modify existing Geographic Information Systems (GIS) databases.
> - Select cartographic elements needed for effective presentation of information.
> - Enter data into Geographic Information Systems (GIS) databases, using techniques such as coordinate geometry, keyboard entry of tabular data, manual digitizing of maps, scanning or automatic conversion to vectors, or conversion of other sources of digital data.
> - Interpret aerial or ortho photographs.
> - Create, analyze, report, convert, or transfer data, using specialized applications program software.
> - Design, program, or model Geographic Information Systems (GIS) applications or procedures.
> - Perform geospatial data building, modeling, or analysis, using advanced spatial analysis, data manipulation, or cartography software.
> - Design or prepare graphic representations of Geographic Information Systems (GIS) data, using GIS hardware or software applications.
> - Collect, compile, or integrate Geographic Information Systems (GIS) data, such as remote sensing or cartographic data for inclusion in map manuscripts.
> - Transfer or rescale information from original photographs onto maps or other photographs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: St. Louis, MO. When: July 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Rachel Garcia, Dylan Allen, Joyce Santos, Jesse Carter, Juan Spencer, Lawrence Russell, Randy Li, Carmen Medina, Willie Lawson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Geographic Information Systems Technologists and Technicians. Assist scientists or related professionals in building, maintaining, modifying, or using geographic information systems (GIS) databases. May also perform some custom application development or provide user support.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Rachel Garcia <rachel.garcia@gravoishealth.org>  
> **To:** Dylan Allen <dylan.allen@gravoishealth.org>  
> **Date:** Friday, July 17, 2026, 8:52 AM  
> **Subject:** FW: EDB-3 duct bank, 3D look before Thursday
>
> Good morning Dylan,
>
> This one has your name all over it. Joyce's note is below. The utility extract, buildings, bare-earth grid, Willie's structure survey, the test holes, Randy's alignment and our GIS-07 standard are all attached. Please follow GIS-07 for elevations, clearances and layers.
>
> If I could have it by end of day Wednesday, that gives Joyce the evening with it. Thank you, as always. You make these look easy.
>
> Rachel
>
> ---------- Forwarded message ----------  
> **From:** Joyce Santos <joyce.santos@gravoishealth.org>  
> **To:** Rachel Garcia <rachel.garcia@gravoishealth.org>  
> **Cc:** Randy Li, Lawrence Russell  
> **Date:** Thursday, July 16, 2026, 4:37 PM  
> **Subject:** EDB-3 duct bank, 3D look before Thursday
>
> Hi Rachel,
>
> I hope the new baby is letting you all sleep! Randy has the new duct bank from the Central Utility Plant to the North Tower at 60%, and the test holes are back. Before he goes further, could your team put it in the ground in 3D with everything that's already there? Our coordination meeting is Thursday, July 23.
>
> What would help us most:
>
> 1. A 3D model (DXF) of the existing utilities and structures in the extract, the new duct bank, the ground surface and the buildings. Randy will reference it straight into Civil 3D.
> 2. A clearance schedule (Excel) listing every line the duct bank crosses, by station, and anything running alongside within 5 ft. For each, please show the elevations, the clearance we have, the clearance we need, and whether it meets. For lines alongside, give the station range that falls short.
> 3. A profile along the duct bank (11x17 PDF), with the ground, the duct bank and each crossing drawn at its real size and depth. We'll have this one on the table.
>
> Please leave the design as Randy drew it. He'll make any changes himself once we've talked.
>
> Thank you so much, I know it's a busy month.
>
> Warmly,  
> Joyce
>
> Joyce Santos  
> Senior Project Manager, Utility Infrastructure  
> Gravois Health, Tower Grove Campus, St. Louis
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
