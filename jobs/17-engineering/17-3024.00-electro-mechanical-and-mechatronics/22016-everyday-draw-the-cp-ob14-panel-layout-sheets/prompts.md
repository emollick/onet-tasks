# Prompts for: Draw the CP-OB14 panel layout sheets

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
> Occupation: Electro-Mechanical and Mechatronics Technologists and Technicians. Operate, test, maintain, or adjust unmanned, automated, servomechanical, or electromechanical equipment. May operate unmanned submarines, aircraft, or other equipment to observe or record visual information at sites such as oil rigs, crop fields, buildings, or for similar infrastructure, deep ocean exploration, or hazardous waste removal. May assist engineers in testing and designing robotics equipment.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Produce electrical, electronic, or mechanical drawings or other related documents or graphics necessary for electromechanical design, using computer-aided design (CAD) software."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Read blueprints, schematics, diagrams, or technical orders to determine methods and sequences of assembly.
> - Select electromechanical equipment, materials, components, or systems to meet functional specifications.
> - Establish and maintain inventory, records, or documentation systems.
> - Prepare written documentation of electromechanical test results.
> - Determine whether selected electromechanical components comply with environmental standards and regulations.
> - Analyze engineering designs of logic or digital circuitry, motor controls, instrumentation, or data acquisition for implementation into new or existing automated, servomechanical, or other electromechanical systems.
> - Conduct statistical studies to analyze or compare production costs for sustainable and nonsustainable designs.
> - Translate electromechanical drawings into design specifications, applying principles of engineering, thermal or fluid sciences, mathematics, or statistics.
> - Identify energy-conserving production or fabrication methods, such as by bending metal rather than cutting and welding or casting metal.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Toledo, OH. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: friendly and a little scattered.
> - Names for anyone who appears: Tunde Montgomery, Carlos Dominguez, Katherine Rodriguez, Yolanda Arnold, Emeka Ray, Daniel Yoshida, Stephen Bergstrom, Sharon Wheeler, Raymond Ivanova. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Electro-Mechanical and Mechatronics Technologists and Technicians. Operate, test, maintain, or adjust unmanned, automated, servomechanical, or electromechanical equipment. May operate unmanned submarines, aircraft, or other equipment to observe or record visual information at sites such as oil rigs, crop fields, buildings, or for similar infrastructure, deep ocean exploration, or hazardous waste removal. May assist engineers in testing and designing robotics equipment.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WORK ORDER WO-2608-11473**  
> **Task 30:** Panel layout drawings, CP-OB14  
> **Site:** Crossland Parcel Service, Toledo Ground Hub (TOL)  
> **Requested by:** Tunde Montgomery, Controls Engineering  
> **Assigned to:** Emeka Ray  
> **Entered:** Tue 08/11/2026, 9:20 AM  
> **Need by:** Thu 08/13/2026, end of day
>
> Hi Emeka,
>
> The OB14 panel is finally moving! Stephen finished the schematics, parts are landing at Maumee Bay Controls, and Katherine Rodriguez over there starts cutting Monday. What she doesn't have is a layout, which is where you come in.
>
> I need the two layout sheets for TOL-E-2140:
>
> - Sheet 4, subpanel layout
> - Sheet 5, door layout, with cutouts and nameplates
>
> You have a free hand on the arrangement as long as it follows CPS-E-014 and the cut sheets. Katherine will drill and punch straight from these, so the numbers in the schedules have to match what's drawn.
>
> Carlos measured the spot yesterday, see his email. Yolanda has an ask in there too, please honor it. (They're swapping the whole panel over the weekend of Sept 19, so no slack for a second go at the door.)
>
> Oh, and I set up a blank DXF with the border, layers, dim style and a tab for each sheet. Fill in the title blocks: first issue is Rev A, "ISSUED FOR PANEL BUILD", your name as drawn, 08/13/2026. Leave checked and approved empty, that's me.
>
> Please attach back to this ticket:
>
> 1. One DXF with both sheets, TOL-E-2140_sht4-5_revA.dxf
> 2. One PDF of the same two sheets, plotted at D size
>
> Thanks! Coffee's on me.
>
> Tunde
>
> **Attachments**
> - TOL-E-2140_sht1-3_revA.pdf (schematics)
> - TOL-E-2140_sht4-5_blank.dxf
> - CP-OB14_BOM_revB.xlsx
> - CP-OB14_cut_sheets.pdf
> - CPS-E-014_panel_layout_standard_rev4.docx
> - RE_OB14_panel_location.eml
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
