# Prompts for: Locate old drain tile from drone imagery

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
> Occupation: Precision Agriculture Technicians. Apply geospatial technologies, including geographic information systems (GIS) and Global Positioning System (GPS), to agricultural production or management activities, such as pest scouting, site-specific pesticide application, yield mapping, or variable-rate irrigation. May use computers to develop or analyze maps or remote sensing images to compare physical topography with data on soils, fertilizer, pests, or weather.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Identify spatial coordinates, using remote sensing and Global Positioning System (GPS) data."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Document and maintain records of precision agriculture information.
> - Use geospatial technology to develop soil sampling grids or identify sampling sites for testing characteristics such as nitrogen, phosphorus, or potassium content, pH, or micronutrients.
> - Divide agricultural fields into georeferenced zones, based on soil characteristics and production potentials.
> - Create, layer, and analyze maps showing precision agricultural data, such as crop yields, soil characteristics, input applications, terrain, drainage patterns, or field management history.
> - Compare crop yield maps with maps of soil test data, chemical application patterns, or other information to develop site-specific crop management plans.
> - Analyze geospatial data to determine agricultural implications of factors such as soil quality, terrain, field productivity, fertilizers, or weather conditions.
> - Analyze data from harvester monitors to develop yield maps.
> - Draw or read maps, such as soil, contour, or plat maps.
> - Recommend best crop varieties or seeding rates for specific field areas, based on analysis of geospatial data.
> - Prepare reports in graphical or tabular form, summarizing field productivity or profitability.
> - Analyze remote sensing imagery to identify relationships between soil quality, crop canopy densities, light reflectance, and weather history.
> - Contact equipment manufacturers for technical assistance, as needed.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Albany, NY. When: January 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Andre Li, Kevin Ford, Karen Rojas, Bradley Dominguez, Luz Morris, Olga Washington, Ebony Banks, Kenneth Knight, Joyce Cruz. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Precision Agriculture Technicians. Apply geospatial technologies, including geographic information systems (GIS) and Global Positioning System (GPS), to agricultural production or management activities, such as pest scouting, site-specific pesticide application, yield mapping, or variable-rate irrigation. May use computers to develop or analyze maps or remote sensing images to compare physical topography with data on soils, fertilizer, pests, or weather.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Karen Rojas <krojas@normanskilldrainage.com>  
> **To:** Luz Morris <lmorris@normanskilldrainage.com>  
> **Date:** Tuesday, January 13, 2026, 8:22 AM  
> **Subject:** Fwd: Knight Field 7, where is the old tile?
>
> Good morning Luz,
>
> I hope you had a good weekend. Could you take this one for Bradley? He needs the old tile system in Knight Field 7 located so he can lay out new laterals between the old ones. Andre and Ebony did the field work last year, and everything is in the folder: the April drone picture, the rover export, their two field sheets and the 1984 sketch.
>
> The drone picture was positioned from the drone's own GPS, so please tie it to the ground targets before you read anything off it.
>
> Please make the usual three files from TL-3 under the new job number, 26-014: the points CSV, the lines DXF and the 11 x 17 location sheet as a PDF. Bradley would like them by Friday.
>
> Thank you so much. I always feel good handing these to you.
>
> Karen  
> Mapping and Survey
>
> ---------- Forwarded message ----------  
> **From:** Bradley Dominguez <bdominguez@normanskilldrainage.com>  
> **To:** Karen Rojas <krojas@normanskilldrainage.com>  
> **Date:** Monday, January 12, 2026, 3:47 PM  
> **Subject:** Knight Field 7, where is the old tile?
>
> Hi Karen,
>
> Happy New Year! Kenneth Knight signed for Field 7, and we're splitting the old 66 ft spacing as soon as the frost is out. Before I draw anything I need to know where the old pipe really is: the outlet, the main, every lateral from the main to its upper end, and the line they added in '97. The blowout too, please, since we'll fix it while we're there.
>
> Side to side, I need the old lines within 2 ft, or the plow could cut one. The upper ends can be within 10 ft. If there's any line you can't hold to that, tell me which one and I'll have the crew probe it before we start.
>
> The points go into Kevin Ford's rover and the DXF goes into my design.
>
> Thanks, you two are the best.
>
> Bradley  
> Drainage Design
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
