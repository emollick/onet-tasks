# Prompts for: Post May flights to the holdings database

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
> Occupation: Remote Sensing Technicians. Apply remote sensing technologies to assist scientists in areas such as natural resources, urban planning, or homeland security. May prepare flight plans or sensor configurations for flight trips.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop or maintain geospatial information databases."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Verify integrity and accuracy of data contained in remote sensing image analysis systems.
> - Integrate remotely sensed data with other geospatial data.
> - Adjust remotely sensed images for optimum presentation by using software to select image displays, define image set categories, or choose processing routines.
> - Manipulate raw data to enhance interpretation, either on the ground or during remote sensing flights.
> - Merge scanned images or build photo mosaics of large areas, using image processing software.
> - Participate in the planning or development of mapping projects.
> - Prepare documentation or presentations, including charts, photos, or graphs.
> - Correct raw data for errors due to factors such as skew or atmospheric variation.
> - Maintain records of survey data.
> - Evaluate remote sensing project requirements to determine the types of equipment or computer software necessary to meet project requirements, such as specific image types or output resolutions.
> - Document methods used and write technical reports containing information collected.
> - Develop specialized computer software routines to customize and integrate image analysis.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Grand Island, NE. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: formal.
> - Names for anyone who appears: Ashley Luna, Shirley Kelly, Jordan Thompson, Frank Friedman, Evelyn Ford, Kimberly Coleman, Bonnie Cunningham, Vincent Harper, Douglas Campbell. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Remote Sensing Technicians. Apply remote sensing technologies to assist scientists in areas such as natural resources, urban planning, or homeland security. May prepare flight plans or sensor configurations for flight trips.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **LOUP PLATTE AERIAL SURVEYS, INC.**  
> Grand Island, Nebraska
>
> **MEMORANDUM**
>
> **TO:** Jordan Thompson, Remote Sensing Technician  
> **FROM:** Evelyn Ford, Geospatial Data Manager  
> **CC:** Douglas Campbell, Director of Flight Operations; Bonnie Cunningham, Proposals  
> **DATE:** June 3, 2026  
> **SUBJECT:** May 2026 posting to the holdings database
>
> Please carry out the May posting to the company holdings database and return the updated GeoPackage to me by Monday, June 8. Ms. Cunningham's group will search it for existing coverage for a proposal due June 12.
>
> The posting consists of the following:
>
> 1. The missions flown and delivered in May: LPA-26-009, LPA-26-010, LPA-26-011 and LPA-26-012.
> 2. The new calibration of the IXM1 camera.
> 3. The change requests to existing holdings that were approved by May 31.
>
> All work is to follow standard GD-07, Revision 4, including the posting log. Please use June 5, 2026 as the posting date throughout and your own initials as the person posting.
>
> The following files are attached:
>
> - `LPA_Holdings_2026-04-30.gpkg`, the database as of the April posting
> - `GD-07_Holdings_Database_Standard_Rev4.docx`
> - `May_2026_Acquisition_Log.xlsx`, with missions, flight lines, image QC, change requests and the calibration record
> - `LPA-26-009_EO.txt` and `LPA-26-011_EO.csv`, final exterior orientation from Ms. Coleman
> - `LPA-26-010_TileIndex.zip`, the LiDAR tile index shapefile from Mr. Friedman
> - `LPA-26-012_boundary.kml`, the UAS mapping limits from Mr. Harper
>
> The file to be returned is `LPA_Holdings_2026-05-31.gpkg`. The posting log in the database will serve as the record of the work, and no separate report is required.
>
> Evelyn Ford  
> eford@loupplatteaerial.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
