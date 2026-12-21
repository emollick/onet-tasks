# Prompts for: Design a free-cooling retrofit for process chilled water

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
> Occupation: Mechanical Engineers. Perform engineering duties in planning and designing tools, engines, machines, and other mechanically functioning equipment. Oversee installation, operation, maintenance, and repair of equipment such as centralized heat, gas, water, and steam systems.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Design integrated mechanical or alternative systems, such as mechanical cooling systems with natural ventilation systems, to improve energy efficiency."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Read and interpret blueprints, technical drawings, schematics, or computer-generated reports.
> - Recommend design modifications to eliminate machine or system malfunctions.
> - Research and analyze customer design proposals, specifications, manuals, or other data to evaluate the feasibility, cost, or maintenance requirements of designs or applications.
> - Assist drafters in developing the structural design of products, using drafting tools or computer-assisted drafting equipment or software.
> - Provide feedback to design engineers on customer problems or needs.
> - Write performance requirements for product development or engineering projects.
> - Estimate costs or submit bids for engineering, construction, or extraction projects.
> - Recommend the use of utility or energy services that minimize carbon footprints.
> - Apply engineering principles or practices to emerging fields, such as robotics, waste management, or biomedical engineering.
> - Design test control apparatus or equipment or develop procedures for testing products.
> - Establish or coordinate the maintenance or safety procedures, service schedule, or supply of materials required to maintain machines or equipment in the prescribed condition.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in the Texas Panhandle. When: August 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: brisk.
> - Names for anyone who appears: Joan Fontenot, Noah Pruitt, Brandon Ortega, Yolanda Harvey, Gerald Moore, Billy Scott, Michael Gutierrez, Brenda Stevens, Sanjay Gonzales. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mechanical Engineers. Perform engineering duties in planning and designing tools, engines, machines, and other mechanically functioning equipment. Oversee installation, operation, maintenance, and repair of equipment such as centralized heat, gas, water, and steam systems.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Gerald Moore, Plant Engineering Manager <gmoore@tierrablancapipe.com>  
> **To:** Sanjay Gonzales, Mechanical Engineer <sgonzales@tierrablancapipe.com>  
> **Cc:** Brandon Ortega; Yolanda Harvey  
> **Date:** Monday, August 17, 2026, 7:12 AM  
> **Subject:** FW: Tower free cooling, CUP chilled water
>
> Sanjay,
>
> Yours. I need the design for review Thursday, August 27, with Brandon, Billy Scott and Brenda Stevens from extrusion. Get it to me by Tuesday the 25th.
>
> Send:
>
> 1. **Calculation workbook (.xlsx), live formulas.** Exchanger selection, pipe and pump check, changeover points, hours in each mode, and annual net kWh and dollars saved. Yolanda will put the kWh in her 2027 energy plan.
> 2. **Sheet M-602 (11x17 PDF, plus DXF).** Modified flow diagram, built off M-601, with the exchanger and valve schedules and valve positions by mode.
> 3. **Sheet M-603 (11x17 PDF).** Sequence of operation, setpoints, alarms and points list. Billy programs from this one.
>
> Follow ES-M-07.
>
> Gerald
>
> ---
>
> **From:** Brandon Ortega, Utilities Supervisor <bortega@tierrablancapipe.com>  
> **To:** Gerald Moore  
> **Date:** Friday, August 14, 2026, 3:48 PM  
> **Subject:** Tower free cooling, CUP chilled water
>
> Gerald,
>
> Here's everything for the plate exchanger. What we settled on in July:
>
> - One exchanger, in series ahead of the chillers. Process return goes through one side. Tower water goes through the other side, then on to the condenser.
> - Chiller off when the tower can carry the load. When it can't, the tower does what it can and one chiller trims.
> - Size for 360 tons, 65 in and 55 out.
> - Existing pumps and tower stay. MCC-4 is full.
>
> Michael Gutierrez quoted three selections. Pick the one that saves the most and works with the pumps and floor space we have.
>
> Attached: M-601 (PDF and DXF), 12 months of hourly trend, equipment data, tower tables, exchanger quote, ES-M-07, walkdown notes.
>
> Brandon
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
