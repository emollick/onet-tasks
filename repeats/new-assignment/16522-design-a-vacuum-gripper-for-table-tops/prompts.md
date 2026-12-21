# Prompts for: Design a vacuum gripper for table tops

[Back to the assignment](README.md) · [all prompts of the study](../../../prompts/README.md)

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
> "Design end-of-arm tooling."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review or approve designs, calculations, or cost estimates.
> - Process or interpret signals or sensor data.
> - Debug robotics programs.
> - Create back-ups of robot programs or parameters.
> - Design robotic systems, such as automatic vehicle control, autonomous vehicles, advanced displays, advanced sensing, robotic platforms, computer vision, or telematics systems.
> - Design software to control robotic systems for applications, such as military defense or manufacturing.
> - Document robotic application development, maintenance, or changes.
> - Design automated robotic systems to increase production volume or precision in high-throughput operations, such as automated ribonucleic acid (RNA) analysis or sorting, moving, or stacking production materials.
> - Write algorithms or programming code for ad hoc robotic applications.
> - Make system device lists or event timing charts.
> - Design or program robotics systems for environmental clean-up applications to minimize human exposure to toxic or hazardous materials or to improve the quality or speed of clean-up operations.
> - Design robotics applications for manufacturers of green products, such as wind turbines or solar panels, to increase production time, eliminate waste, or reduce costs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Green Bay, WI. When: February 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: exacting.
> - Names for anyone who appears: Willie Dubois, Sandra Diaz, Layla Willis, Debra Crabtree, Arthur Cunningham, Hannah Nakamura, Kayla Kowalski, Logan Spencer, Luis Hollis. Email addresses use the employer's own invented domain.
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

> **WORK ORDER ENG-26-0188**  
> **Opened:** Tue 02/10/2026  **Priority:** 2  **Asset:** R-14 (Plant 1, Line 3, Cell 14)  
> **Requested by:** Sandra Diaz, Manufacturing Engineering Manager, s.diaz@bairdcreekcf.com  
> **Assigned to:** Logan Spencer, Robotics Engineering  
> **Due:** Thu 02/19/2026, 12:00  
> **Subject:** Design tool ET-0417, vacuum end-of-arm tool for six tops
>
> Logan,
>
> Design the end-of-arm tool that lets R-14 unload and rack all six tops on TT-FAM-014 Rev C. One tool, no hand adjustment between part numbers. It replaces ET-0352. The robot, station and carts do not change.
>
> Work to ES-27 Rev 6 and CDS-14 Rev D. Use Layla's crib list of 02/09. ET-STD-011 gives the component dimensions.
>
> Submit:
>
> 1. **Drawing set ET-0417, Rev A.** On our D border, as one PDF, plus one DXF per sheet.
>    - Assembly, with BOM and vacuum schematic
>    - Detail of the adapter plate, and of any other part the toolroom has to make
>    - Cup overlay for all six tops
> 2. **Calculation sheet ET-0417**, .xlsx, per ES-27 Section 7.
>
> Who uses it:
>
> - Luis Hollis has the mill booked for the adapter plate on Mon 02/23. He machines from the detail sheet alone, so it must be complete.
> - Layla Willis pulls parts from the BOM. Crib numbers and quantities must be exact, including screws, fittings and tube.
> - Kayla Kowalski takes the pick positions, the zones to switch on for each part number, and the robot load data straight from your sheets. State them in tool coordinates as CDS-14 defines them.
>
> Robot program, guarding and cell wiring are on other work orders. Leave them out.
>
> Put your name in DESIGNED. Leave CHECKED, TOOLROOM and APPROVED blank. Arthur Cunningham checks the package Thursday afternoon. Install is planned for 03/09, so any purchased item has to arrive before then.
>
> S. Diaz
>
> **Attachments:** TT-FAM-014_revC.pdf, TT-FAM-014_revC.dxf, CDS-14_cell_data_sheet_revD.pdf, ES-27_EOAT_design_rev6.docx, EOAT_crib_list_2026-02-09.xlsx, ET-STD-011_component_dims_revD.pdf, BCF_D_border.dxf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
