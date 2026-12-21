# Prompts for: Complete the Building 14 fire report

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
> Occupation: First-Line Supervisors of Firefighting and Prevention Workers. Directly supervise and coordinate activities of workers engaged in firefighting and fire prevention and control.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Perform administrative duties, such as compiling and maintaining records, completing forms, preparing reports, or composing correspondence."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor fire suppression expenditures to ensure that they are necessary and reasonable.
> - Recommend personnel actions related to disciplinary procedures, performance, leaves of absence, and grievances.
> - Maintain knowledge of fire laws and fire prevention techniques and tactics.
> - Recommend equipment modifications or new equipment purchases.
> - Maintain required maps and records.
> - Schedule employee work assignments and set work priorities.
> - Participate in creating fire safety guidelines and evacuation schemes for nonresidential buildings.
> - Study and interpret fire safety codes to establish procedures for issuing permits to handle hazardous or flammable substances.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Greenville, SC. When: September 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: plain and specific.
> - Names for anyone who appears: Heather Dubois, Jack Dunn, Julia Williamson, Tammy Padilla, Yolanda Lucas, Carol Bradley, Logan Owens, Marilyn Simpson, Thomas Harris. Email addresses use the employer's own invented domain.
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

> You work in this occupation: First-Line Supervisors of Firefighting and Prevention Workers. Directly supervise and coordinate activities of workers engaged in firefighting and fire prevention and control.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order FS-2026-0388**  
> **Opened:** Monday, September 14, 2026, 8:10 AM  
> **Opened by:** Marilyn Simpson, Records and Administration  
> **Assigned to:** Capt. Carol Bradley, B Shift  
> **Due:** Tuesday, September 15, 5:00 PM  
> **Category:** Incident records  
> **Subject:** Complete FS-12 for 26-0163, Building 14 fire
>
> Captain,
>
> Incident 26-0163 is the September 10 fire at Tamarack Cabin Interiors, Building 14. It needs a working fire report (FS-12), and the five days are up tomorrow. You were at class that day and Lt. Dunn had the shift, so everything you need from the crew is in writing and attached.
>
> Please complete the whole form, including the narrative, and attach it to this work order as a Word file named FS-12_26-0163.docx. Add rows or space to the form where you need them, but keep the sections and numbering as they are.
>
> Chief Dubois reviews it Wednesday morning. Once she approves it, I send it to Julia Williamson at Tamarack, and she is passing it to their insurance adjuster. It should be ready to go out as is.
>
> Type your name on the "Completed by" line and leave the signatures and signature dates blank. I will print it for both of you to sign.
>
> Attached:
>
> - FS-12_blank.docx: the form
> - SOG-407_Incident_Reports.pdf: instructions and pick lists
> - CAD_F26-0910-1187.pdf: dispatch record
> - Statement_Dunn_E71.docx: officer in charge statement and command worksheet
> - Statements_Crew_E71_R75.docx: Owens, Lucas and Harris
> - FM_Worksheet_26-0163.pdf: Fire Marshal Padilla's worksheet
> - Building_Card_14.pdf: building card
> - Tamarack_damage_figures.eml: tenant's damage figures
>
> Crew exposure logs (FS-15) have not been turned in yet. List them as open.
>
> Marilyn Simpson  
> msimpson@goldengroveairpark.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
