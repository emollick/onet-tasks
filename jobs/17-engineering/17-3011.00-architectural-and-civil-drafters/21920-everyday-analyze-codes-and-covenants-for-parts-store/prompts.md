# Prompts for: Analyze codes and covenants for parts store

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
> Occupation: Architectural and Civil Drafters. Prepare detailed drawings of architectural and structural features of buildings or drawings and topographical relief maps used in civil engineering projects, such as highways, bridges, and public works. Use knowledge of building materials, engineering practices, and mathematics to complete drawings.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze building codes, by-laws, space and site requirements, and other technical documents and reports to determine their effect on architectural designs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Produce drawings, using computer-assisted drafting systems (CAD) or drafting machines, or by hand, using compasses, dividers, protractors, triangles, and other drafting devices.
> - Draw rough and detailed scale plans for foundations, buildings, and structures, based on preliminary concepts, sketches, engineering calculations, specification sheets, and other data.
> - Coordinate structural, electrical, and mechanical designs and determine a method of presentation to graphically represent building plans.
> - Lay out and plan interior room arrangements for commercial buildings, using computer-assisted drafting (CAD) equipment and software.
> - Review rough sketches, drawings, specifications, and other engineering data to ensure that they conform to design concepts.
> - Draw maps, diagrams, and profiles, using cross-sections and surveys, to represent elevations, topographical contours, subsurface formations, and structures.
> - Determine the order of work and method of presentation, such as orthographic or isometric drawing.
> - Correlate, interpret, and modify data obtained from topographical surveys, well logs, and geophysical prospecting reports.
> - Draft plans and detailed drawings for structures, installations, and construction projects, such as highways, sewage disposal systems, and dikes, working from sketches or notes.
> - Prepare cost estimates, contracts, bidding documents, and technical reports for specific projects under an architect's or engineer's supervision.
> - Determine procedures and instructions to be followed, according to design specifications and quantity of required materials.
> - Determine quality, cost, strength, and quantity of required materials, and enter figures on materials lists.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in the Texas Panhandle. When: July 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: friendly and a little scattered.
> - Names for anyone who appears: Diana Elliott, Dmitri Santiago, Christian Lee, Juan Meyer, Nancy Little, Randy Lindqvist, Sergio Huang, Jeremy Stevens, Dana Moretti. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Architectural and Civil Drafters. Prepare detailed drawings of architectural and structural features of buildings or drawings and topographical relief maps used in civil engineering projects, such as highways, bridges, and public works. Use knowledge of building materials, engineering practices, and mathematics to complete drawings.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Elliott Pivot & Pump, job 26-031. Over to you!**
>
> Hi! I'm off to Ruidoso tomorrow and back on the 27th, so this one is yours. Sorry for the pile.
>
> Christian sketched a building for Diana Elliott's new parts store on Lot 7 in the business park (SK-1 site, SK-2 floor plan, PDF and DXF). He only looked at the City setbacks. Nobody has gone through the rest yet: City code and zoning, the park covenants, the survey, the soils report, Diana's questionnaire. Randy starts the permit drawings Monday the 20th and needs to know what all that does to the sketch before he draws a line.
>
> So what I need is our code and site analysis, as a Word document, for Randy. He likes it in this order:
>
> 1. What has to change on SK-1 and SK-2, with the dimension, count or elevation he should draw instead, and what's making us do it.
> 2. The code and zoning data table the City wants on the first sheet, filled in for the building as changed. He'll copy it straight onto the drawing.
> 3. The figuring behind it, both as sketched and as changed, with section numbers.
> 4. Anything Diana, the City or the park committee has to decide or approve, with dates if there are any.
>
> Where there's more than one way to fix something, pick one and say why. Diana wants to stay at 80 x 120 with no sprinklers, and she's fussy about the showroom size. Her room list is in the questionnaire.
>
> Oh, and Randy's code tables are in the folder, so you don't have to dig out the books. Skip energy (the insulation supplier does the COMcheck) and the frame and foundation design (the metal building engineer's). No need to redraw anything, Randy will do that.
>
> Sergio will want a look too, but Randy's the one using it.
>
> Thanks a million!  
> Nancy  
> Thursday, July 16, 2026
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
