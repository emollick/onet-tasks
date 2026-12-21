# Prompts for: Release survey control for canal bid set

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
> Occupation: Geodetic Surveyors. Measure large areas of the Earth's surface using satellite observations, global navigation satellite systems (GNSS), light detection and ranging (LIDAR), or related sources.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Distribute compiled geodetic data to government agencies or the general public."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze control or survey data to ensure adherence to project specifications or land survey standards.
> - Calculate the exact horizontal and vertical position of points on the Earth's surface.
> - Maintain databases of geodetic and related information, including coordinate, descriptive, or quality assurance data.
> - Verify the mathematical correctness of newly collected survey data.
> - Assess the quality of control data to determine the need for additional survey data for engineering, construction, or other projects.
> - Request additional survey data when field collection errors occur or engineering surveying specifications are not maintained.
> - Prepare progress or technical reports.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Savannah, GA. When: July 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: brisk.
> - Names for anyone who appears: Jeffrey Moore, Anita Lewis, Rosemary Tran, Miguel Dubois, Svetlana Banks, Lucas Dominguez, Luis Lawrence, Tariq Mitchell, Jeremy Ramirez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Geodetic Surveyors. Measure large areas of the Earth's surface using satellite observations, global navigation satellite systems (GNSS), light detection and ranging (LIDAR), or related sources.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Jeffrey Moore, Data Services, Lower Savannah Geodetic Cooperative  
> **Sent:** Tuesday, July 14, 2026, 10:52 AM  
> **Subject:** Fwd: Control for Cowpen Branch Canal bid set
>
> This one is yours. It's Release 26-041, dated July 16. The District isn't a member, so it goes out as an outside release under DS-4. I pulled the database export this morning. Have both files to me by noon Thursday and I'll send them on from the data desk.
>
> Jeffrey
>
> ---
>
> **From:** Anita Lewis, Project Engineer, West Chatham Drainage District  
> **Sent:** Tuesday, July 14, 2026, 9:20 AM  
> **To:** datadesk@lowersavannahgeodetic.org  
> **Subject:** Control for Cowpen Branch Canal bid set
>
> We advertise the Cowpen Branch Canal widening (Project 24-07) on Friday and the bidders need survey control. Please send everything you can release within one mile of the canal centerline, including around both ends. The centerline DXF is attached. It's in Georgia East, US survey feet.
>
> I need two files:
>
> 1. One letter-size PDF, which goes in the bid set as Exhibit D. Start with a one-page map of the marks against the canal and roads, then a one-page coordinate table, then a data sheet for each mark.
> 2. A CSV of the same marks that bidders can load into a data collector.
>
> NAD 83(2011), NAVD 88, Georgia East, US survey feet. Meters as well on the data sheets is fine.
>
> The bid set is printed in black and white, so the map has to read that way. Bidders will set up on these, so make it plain which marks are good for horizontal and which are elevation only. If a mark is gone or you couldn't find it, say so. I don't want crews spending a morning looking for it.
>
> No lidar or base station files needed.
>
> Anita
>
> **Attachments:** WCDD_24-07_canal_centerline.dxf  
> **In the job folder:** LSGC_control_export_2026-07-14.xlsx, LSGC_DS-4_release_standard.docx, LSGC_26-033_datasheets.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
