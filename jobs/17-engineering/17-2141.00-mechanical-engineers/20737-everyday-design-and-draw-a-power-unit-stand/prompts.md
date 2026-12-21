# Prompts for: Design and draw a power unit stand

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
> "Assist drafters in developing the structural design of products, using drafting tools or computer-assisted drafting equipment or software."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Read and interpret blueprints, technical drawings, schematics, or computer-generated reports.
> - Recommend design modifications to eliminate machine or system malfunctions.
> - Research and analyze customer design proposals, specifications, manuals, or other data to evaluate the feasibility, cost, or maintenance requirements of designs or applications.
> - Provide feedback to design engineers on customer problems or needs.
> - Write performance requirements for product development or engineering projects.
> - Estimate costs or submit bids for engineering, construction, or extraction projects.
> - Design integrated mechanical or alternative systems, such as mechanical cooling systems with natural ventilation systems, to improve energy efficiency.
> - Recommend the use of utility or energy services that minimize carbon footprints.
> - Apply engineering principles or practices to emerging fields, such as robotics, waste management, or biomedical engineering.
> - Design test control apparatus or equipment or develop procedures for testing products.
> - Establish or coordinate the maintenance or safety procedures, service schedule, or supply of materials required to maintain machines or equipment in the prescribed condition.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in central Pennsylvania. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: harried, written between meetings.
> - Names for anyone who appears: Hiroshi Sullivan, Joshua Perkins, Reggie Walsh, Ingrid Lewis, Ruth Martinez, Dennis Kennedy, Vikram Burton, Danielle Garza, Jeremy Little. Email addresses use the employer's own invented domain.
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

> **From:** Ingrid Lewis <ilewis@rapidrunmachinery.com>  
> **To:** Vikram Burton <vburton@rapidrunmachinery.com>  
> **Date:** Tue, April 14, 2026, 11:52 AM  
> **Subject:** FW: 26-0417 HPU stand, need the structure before I can finish
>
> Vikram,
>
> Between meetings so this is quick. Jeremy is on the green chain drawings the rest of the week and this can't wait for him. Reggie wants to cut tube Monday. Please take it from here: work out the structure and finish the drawing yourself.
>
> Need by Thursday noon, ready for me to check and release:
>
> - Weldment drawing 26-0417-S02, Rev 0, one D sheet on our border, PDF and DXF. Views, details, weld symbols, BOM with cut lengths. Reggie's guys should be able to build from it without calling you.
> - Calc sheet for the job folder, PDF, couple of pages.
>
> Loads, limits and drawing rules are in ES-114. Stay with what's on Ruth's stock list, we're not buying anything for this. Leave CHECKED and APPROVED blank.
>
> Thanks  
> Ingrid
>
> ---
>
> **From:** Jeremy Little  
> **To:** Ingrid Lewis  
> **Date:** Tue, April 14, 2026, 9:17 AM  
> **Subject:** 26-0417 HPU stand, need the structure before I can finish
>
> Ingrid,
>
> The power unit stand for Sinking Valley is as far as I can take it. The layout has the conveyor envelope, walkway line, leg centers, HPU feet and top of pad. Dennis Kennedy at the mill and Danielle Garza at Standing Stone have both agreed to those so they shouldn't move.
>
> What I don't have is tube size, side bracing, base plates, mounting pads and welds.
>
> Attached:
>
> - 26-0417-L02_HPU-stand-layout (DXF, full scale, and PDF)
> - SSH-40-120_HPU-data-sheet.pdf
> - ES-114_Equipment-Support-Stands_RevD.pdf
> - Shop-stock-list_2026-03-30.xlsx
> - RRM_D-border.dxf (blank border, plot size)
>
> Jeremy
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
