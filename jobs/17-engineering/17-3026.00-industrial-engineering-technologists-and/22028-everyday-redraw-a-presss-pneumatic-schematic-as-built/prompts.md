# Prompts for: Redraw a press's pneumatic schematic as built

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
> Occupation: Industrial Engineering Technologists and Technicians. Apply engineering theory and principles to problems of industrial layout or manufacturing production, usually under the direction of engineering staff. May perform time and motion studies on worker operations in a variety of industries for purposes such as establishing standard production rates or improving efficiency.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create or interpret engineering drawings, schematic diagrams, formulas, or blueprints for management or engineering staff."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compile and evaluate statistical data to determine and maintain quality and reliability of products.
> - Recommend corrective or preventive actions to assure or improve product quality or reliability.
> - Read worker logs, product processing sheets, or specification sheets to verify that records adhere to quality assurance specifications.
> - Select material quantities or processing methods needed to achieve efficient production.
> - Prepare layouts, drawings, or sketches of machinery or equipment, such as shop tooling, scale layouts, or new equipment design, using drafting equipment or computer-aided design (CAD) software.
> - Analyze, estimate, or report production costs.
> - Prepare production documents, such as standard operating procedures, manufacturing batch records, inventory reports, or productivity reports.
> - Select cleaning materials, tools, or equipment.
> - Conduct statistical studies to analyze or compare production costs for sustainable and nonsustainable designs.
> - Aid in planning work assignments in accordance with worker performance, machine capacity, production schedules, or anticipated delays.
> - Develop production, inventory, or quality assurance programs.
> - Design plant layouts or production facilities.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Bridgeport, CT. When: July 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Brenda Patterson, Guadalupe Kealoha, Tamika Brown, Russell Baker, Jonathan Daniels, Justin Rahman, Kathleen Adams, Larry OBrien, Keith Schmidt. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Industrial Engineering Technologists and Technicians. Apply engineering theory and principles to problems of industrial layout or manufacturing production, usually under the direction of engineering staff. May perform time and motion studies on worker operations in a variety of industries for purposes such as establishing standard production rates or improving efficiency.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Tamika Brown  
> **To:** Jonathan Daniels  
> **Date:** Monday, July 13, 2026, 8:12 AM  
> **Subject:** FW: Air schematic for HS-2
>
> Jonathan,
>
> See Russell's note below. Our only schematic for HS-2 is Rev A from 2009, and the machine has changed since. Please draw it as it stands today and issue it as HS2-P-001 Rev B, ECN 26-031, two 11 x 17 sheets on our border.
>
> Sheet 1 is the pneumatic schematic, shown at rest with air on. Keep the tags and the style of Rev A. Show valve port numbers, tube sizes, pressure settings and the limit switches.
>
> Sheet 2 is the sequence: cylinder motion and solenoids on/off against time, using the average of Keith's good cycles. Put a cylinder table on the same sheet with bore, rod, stroke, pressure, theoretical force out and back, and free air per cycle. Total the air in SCFM at 480 brushes an hour. Cylinders only, leave out the tubing and the blow-off.
>
> Where Keith's list and Rev A differ, go by Keith. The catalog pages cover the model numbers he wrote down.
>
> Send me one PDF with both sheets, plus the DXF, by end of day Wednesday. Sign Drawn and leave Checked and Approved blank.
>
> Thanks,  
> Tamika
>
> **Attached:** HS2-P-001_RevA_2009.pdf, HS-2_walkdown_2026-07-08.xlsx, HS-2_sequence_and_timing.xlsx, Kestrel_catalog_pages.pdf, SBC_B-size_border.dxf
>
> ---------- Forwarded message ----------  
> **From:** Russell Baker  
> **To:** Tamika Brown  
> **Date:** Friday, July 10, 2026, 3:47 PM  
> **Subject:** Air schematic for HS-2
>
> Tamika,
>
> I am getting a quote to replace the old PLC on HS-2 and put a safety dump valve at the air inlet. The controls shop wants a current air schematic and the sequence before they will price it. They also asked where air stays trapped in the machine after V1 is shut and locked, so please have that marked on the schematic.
>
> Keith traced the lines and timed it this week. His sheets are attached. I need to send the drawing out Thursday.
>
> Russell
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
