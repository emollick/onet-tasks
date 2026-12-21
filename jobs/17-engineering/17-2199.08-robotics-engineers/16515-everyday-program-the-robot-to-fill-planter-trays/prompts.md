# Prompts for: Program the robot to fill planter trays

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
> Occupation: Robotics Engineers. Research, design, develop, or test robotic applications.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write algorithms or programming code for ad hoc robotic applications."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review or approve designs, calculations, or cost estimates.
> - Process or interpret signals or sensor data.
> - Debug robotics programs.
> - Create back-ups of robot programs or parameters.
> - Design end-of-arm tooling.
> - Design robotic systems, such as automatic vehicle control, autonomous vehicles, advanced displays, advanced sensing, robotic platforms, computer vision, or telematics systems.
> - Design software to control robotic systems for applications, such as military defense or manufacturing.
> - Document robotic application development, maintenance, or changes.
> - Design automated robotic systems to increase production volume or precision in high-throughput operations, such as automated ribonucleic acid (RNA) analysis or sorting, moving, or stacking production materials.
> - Make system device lists or event timing charts.
> - Design or program robotics systems for environmental clean-up applications to minimize human exposure to toxic or hazardous materials or to improve the quality or speed of clean-up operations.
> - Design robotics applications for manufacturers of green products, such as wind turbines or solar panels, to increase production time, eliminate waste, or reduce costs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Enid, OK. When: July 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: formal.
> - Names for anyone who appears: Janet Palmer, Michael Jordan, Tuan Washington, Peggy Hollis, Crystal Estrada, Jerry Vargas, Floyd Spencer, Juan Hansen, Daniel Banks. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Robotics Engineers. Research, design, develop, or test robotic applications.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Janet Palmer, Director of Operations  
> **To:** Tuan Washington, Automation Engineer  
> **Date:** Wednesday, July 15, 2026, 8:12 AM  
> **Subject:** FW: PON27 tubes into planter trays
>
> Mr. Washington,
>
> Please see Ms. Hollis's request below, which I have approved. Kindly write the Cell 2 program for this job and send it to me with the tray check sheets by end of day Friday, July 17. Cell 2 is reserved for her on Monday, July 20. The job will run once, so please follow the one-off rules in the station sheet. Your April relabel program is attached in case any of it can be reused.
>
> Please send:
>
> 1. PON27_TRAY_LOAD.script, one URScript program covering both sites.
> 2. PON27_tray_check.xlsx, with one printable page per tray, listing for each hole the plot, entry, line, and the rack and hole the tube came from, with a space to tick.
>
> Respectfully,  
> Janet Palmer  
> Skeleton Creek Wheat Genetics, LLC, Enid, Oklahoma
>
> ---------- Forwarded message ----------  
> **From:** Peggy Hollis <phollis@skeletoncreekwheat.com>  
> **To:** Janet Palmer <jpalmer@skeletoncreekwheat.com>  
> **Date:** Tuesday, July 14, 2026, 3:47 PM  
> **Subject:** PON27 tubes into planter trays
>
> Ms. Palmer,
>
> The seed for the 2027 Preliminary Observation Nursery is weighed and capped: 288 tubes in four racks, as listed in the rack file. I respectfully request the use of the Cell 2 robot to move them into the eight planter trays in planting order.
>
> Racks S1 to S4 go in the nests of the same names. Trays CAR-1 to CAR-4 go in nests T1 to T4 first. When those are full, my crew will exchange them for KRE-1 to KRE-4 in the same order. The field book shows the plots and the planter's path at each site. Tubes of the same entry and site are interchangeable, as are the FILL tubes within a site. Tubes must not cross between sites, because the seed weights differ.
>
> Mr. Vargas and Mr. Banks will check every tray by hand against your sheets before it goes to the cold room.
>
> Thank you for your consideration.
>
> Peggy Hollis  
> Nursery Coordinator
>
> Attachments: PON27_field_book.xlsx, PON27_source_racks.csv, cell2_nests.csv, Cell2_station_sheet.pdf, TUBE_RELABEL_0412.script
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
