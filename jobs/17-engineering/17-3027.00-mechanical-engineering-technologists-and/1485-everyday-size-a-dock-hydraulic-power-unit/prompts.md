# Prompts for: Size a dock hydraulic power unit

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
> Occupation: Mechanical Engineering Technologists and Technicians. Apply theory and principles of mechanical engineering to modify, develop, test, or adjust machinery and equipment under direction of engineering staff or physical scientists.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Calculate required capacities for equipment of proposed system to obtain specified performance and submit data to engineering personnel for approval."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Interpret engineering sketches, specifications, or drawings.
> - Review project instructions and blueprints to ascertain test specifications, procedures, and objectives, and test nature of technical problems such as redesign.
> - Draft detail drawing or sketch for drafting room completion or to request parts fabrication by machine, sheet or wood shops.
> - Prepare specifications, designs, or sketches for machines, components, or systems related to the generation, transmission, or use of mechanical or fluid energy.
> - Design molds, tools, dies, jigs, or fixtures for use in manufacturing processes.
> - Review project instructions and specifications to identify, modify and plan requirements fabrication, assembly and testing.
> - Design specialized or customized equipment, machines, or structures.
> - Prepare layouts of machinery, tools, plants, or equipment.
> - Prepare equipment inspection schedules, reliability schedules, work plans, or other records.
> - Evaluate tool drawing designs by measuring drawing dimensions and comparing with original specifications for form and function using engineering skills.
> - Analyze energy requirements and distribution systems to maximize the use of intermittent or inflexible renewable energy sources, such as wind or nuclear.
> - Prepare parts sketches and write work orders and purchase requests to be furnished by outside contractors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Pittsburgh, PA. When: February 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: brisk.
> - Names for anyone who appears: Kyle Drummond, Patricia Rojas, Stephen Whitfield, Jeffrey Lawrence, Frank Kelly, Marvin Rice, Bernice Washington, Piotr Nunez, Gary Garcia. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mechanical Engineering Technologists and Technicians. Apply theory and principles of mechanical engineering to modify, develop, test, or adjust machinery and equipment under direction of engineering staff or physical scientists.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WORK ORDER 26-014-03**  
> **Brunot Fluid Power LLC, Pittsburgh, PA**
>
> | | |
> |---|---|
> | Opened | Tue 2/10/2026, 7:48 AM |
> | Opened by | Patricia Rojas, PE (projas@brunotfluidpower.com) |
> | Assigned to | Kyle Drummond |
> | Customer | Glenwood Bend Terminal Co. |
> | Job | Dock hydraulic system replacement |
> | Due | Thu 2/12/2026, noon |
> | Priority | High |
>
> **Work required**
>
> Kyle, size the new dock HPU for Glenwood Bend and send me the capacities for approval.
>
> Size these:
>
> - boom luff cylinders, bore and rod
> - pump
> - electric motor
> - reservoir
> - oil cooler
> - return filter
> - gate accumulator
> - suction, mains and working lines
>
> Also check the existing winch motors against what we'll ask of them, and give me the compensator, relief, volume stop and precharge settings.
>
> The customer's requirement and Frank Kelly's answers to my questions are attached. Marvin was on site 1/29 and his survey is attached too. I've already run the boom cylinder loads, so use mine. Size to ES-04 and pick from ES-04A.
>
> Leave the valve stand and controls off. Stephen has those.
>
> **Hand over**
>
> 1. Calculation workbook, .xlsx, with live formulas. I check these line by line, so show inputs, units and where each number came from.
> 2. F-07, filled in, .docx. Leave section 7 blank for me.
>
> If a pick is close to a limit, say so in the F-07 notes. Bernice orders the pump and motor off the signed F-07 Friday morning, so it has to stand on its own.
>
> PR
>
> **Attachments**
>
> - GBT_performance_requirement_dock_hydraulics.pdf
> - 2026-02-04_FKelly_RE_five_questions.eml
> - 26-014_field_survey_MRice.xlsx
> - 26-014_boom_cylinder_loads.pdf
> - ES-04_HPU_sizing_rules.pdf
> - ES-04A_standard_components.xlsx
> - F-07_equipment_capacity_data_sheet.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
