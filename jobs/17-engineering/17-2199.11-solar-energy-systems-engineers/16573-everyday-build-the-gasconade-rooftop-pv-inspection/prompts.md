# Prompts for: Build the Gasconade rooftop PV inspection checklist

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
> Occupation: Solar Energy Systems Engineers. Perform site-specific engineering analysis or evaluation of energy efficiency and solar projects involving residential, commercial, or industrial customers. Design solar domestic hot water and space heating systems for new and existing structures, applying knowledge of structural energy requirements, local climates, solar technology, and thermodynamics.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create checklists for review or inspection of completed solar installation projects."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create plans for solar energy system development, monitoring, and evaluation activities.
> - Design or coordinate design of photovoltaic (PV) or solar thermal systems, including system components, for residential and commercial buildings.
> - Create electrical single-line diagrams, panel schedules, or connection diagrams for solar electric systems, using computer-aided design (CAD) software.
> - Perform computer simulation of solar photovoltaic (PV) generation system performance or energy production to optimize efficiency.
> - Review specifications and recommend engineering or manufacturing changes to achieve solar design objectives.
> - Develop design specifications and functional requirements for residential, commercial, or industrial solar energy systems or components.
> - Develop standard operation procedures and quality or safety standards for solar installation work.
> - Perform thermal, stress, or cost reduction analyses for solar systems.
> - Design or develop vacuum tube collector systems for solar applications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: St. Louis, MO. When: July 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: plain and specific.
> - Names for anyone who appears: Yuki Larson, Sanjay Armstrong, Brian Freeman, Larry Wheeler, Ama Mendez, Tyrone Bradley, Nicholas Hart, Jamal McCoy, Harold Sanders. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Solar Energy Systems Engineers. Perform site-specific engineering analysis or evaluation of energy efficiency and solar projects involving residential, commercial, or industrial customers. Design solar domestic hot water and space heating systems for new and existing structures, applying knowledge of structural energy requirements, local climates, solar technology, and thermodynamics.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order 26-1184**  
> **Opened:** Monday, July 13, 2026  
> **Requested by:** Tyrone Bradley, Project Manager, Engineering & Capital Projects  
> **Assigned to:** Yuki Larson, Energy Systems  
> **Contract:** C-2025-118, Gasconade Garage Rooftop PV  
> **Due:** Friday, July 24, 2026
>
> Kriegshauser says the Gasconade roof array will be complete at the end of this month. We inspect on Tuesday, August 4 and Wednesday, August 5. Please make the completion inspection checklist for this job.
>
> Larry Wheeler will do the electrical part and Ama Mendez the roof and racking. Larry was not on this project, so he needs to be able to work from the checklist without opening the drawings for every line.
>
> - Use form EN-214. Fill in everything except what gets written during the inspection.
> - Cover the whole installation, the field tests and the closeout documents.
> - Write it for the system as it is now approved. Where the change log differs from the drawings, the change log governs. The drawings have not been reissued.
> - Order it by where they will be: roof, inverter rack, north wall and Room 104, then documents.
> - The test record needs a row for every string, with expected values. Larry will have a laptop with him for the tests, so have the sheet work out expected Voc and Isc, and the expected output for the capacity check, when he types in module temperature and irradiance.
> - We missed a lot on the first walk at Natural Bridge. Every item marked "Missed at first walk" on that punch list needs its own line here, with the Natural Bridge punch number in the Reference column.
>
> Send me the Excel workbook (.xlsx) and a PDF of it set up for 11 × 17. They will carry the PDF print on the roof.
>
> Attached: drawings Rev 1, spec section 26 31 00, approved product data, change log, utility approval letter, Natural Bridge punch list, blank EN-214.
>
> Tyrone Bradley  
> tbradley@ctdstl.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
