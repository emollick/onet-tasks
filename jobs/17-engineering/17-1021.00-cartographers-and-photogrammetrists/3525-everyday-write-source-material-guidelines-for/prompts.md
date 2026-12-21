# Prompts for: Write source material guidelines for pipeline atlas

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
> Occupation: Cartographers and Photogrammetrists. Research, study, and prepare maps and other spatial data in digital or graphic form for one or more purposes, such as legal, social, political, educational, and design purposes. May work with Geographic Information Systems (GIS). May design and evaluate algorithms, data structures, and user interfaces for GIS and mapping systems. May collect, analyze, and interpret geographic information provided by geodetic surveys, aerial photographs, and satellite data.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Determine guidelines that specify which source material is acceptable for use."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compile data required for map preparation, including aerial photographs, survey notes, records, reports, and original maps.
> - Study legal records to establish boundaries of local, national, and international properties.
> - Inspect final compositions to ensure completeness and accuracy.
> - Revise existing maps and charts, making all necessary corrections and adjustments.
> - Identify, scale, and orient geodetic points, elevations, and other planimetric or topographic features, applying standard mathematical formulas.
> - Examine and analyze data from ground surveys, reports, aerial photographs, and satellite images to prepare topographic maps, aerial-photograph mosaics, and related charts.
> - Build and update digital databases.
> - Select aerial photographic and remote sensing techniques and plotting equipment needed to meet required standards of accuracy.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Houston, TX. When: February 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Igor Ray, Timothy Delgado, Susan Moore, Jeanette Phillips, Donna Hudson, Soo-ah Gilbert, Marisol Peterson, Peggy Khoury, Olga Robertson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Cartographers and Photogrammetrists. Research, study, and prepare maps and other spatial data in digital or graphic form for one or more purposes, such as legal, social, political, educational, and design purposes. May work with Geographic Information Systems (GIS). May design and evaluate algorithms, data structures, and user interfaces for GIS and mapping systems. May collect, analyze, and interpret geographic information provided by geodetic surveys, aerial photographs, and satellite data.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WORK ORDER 26-0117**
>
> - **Opened:** Monday, 9 February 2026
> - **Requested by:** Susan Moore, Managing Editor, Brazos Meridian Map Company, Houston
> - **Assigned to:** Source and Standards desk
> - **Project:** Upper Texas Coast Pipeline and Facilities Atlas, Seventh Edition
> - **Due:** Wednesday, 18 February 2026
> - **Subject:** Source Material Guidelines SMG-7
>
> Please prepare the Source Material Guidelines for the Seventh Edition. They will state which source material the compilers may use, for which layers and at which scale, and on what conditions. They replace SMG-6, which was written for a 1:63,360 printed atlas. The Seventh Edition has larger scales, insets and a data subscription, so the old limits should not be assumed to hold.
>
> Two items are required:
>
> 1. **SMG-7, Word document (.docx).** Keep the section order of SMG-6. It is to be ready for my signature and for issue to the compilers on 20 February. It should settle each of the points in Mr. Delgado's message of 5 February. Where PS-7 leaves an age limit to the guidelines, please set one. Ms. Hudson also needs the document to state how many miles of the RRC pipeline layer must be repositioned under your rules, for the main sheets and for the insets, so that she can assign staff.
>
> 2. **Source Intake Register, Excel workbook (.xlsx).** Return the attached register with columns M to P completed for all 27 sources.
>
> Intake is closed, and the rulings should rest on what is in the file. If a source fails on a point the supplier could cure, please say what is needed.
>
> **Attachments**
>
> - PS-7_Product_Specification.docx
> - SMG-6_Source_Material_Guidelines_2022.docx
> - Source_Intake_Register_7th_Ed.xlsx
> - Position_Check_January_2026.csv (source and control coordinates in NAD 83 (2011), SPCS 4204, U.S. survey feet)
> - Terms_on_File_Digest.pdf
> - Corrections_Log_6th_Ed.csv
> - Delgado_Compilers_Questions_2026-02-05.eml
>
> S. Moore
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
