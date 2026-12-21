# Prompts for: Write a ballasted solar array installation SOP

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
> "Develop standard operation procedures and quality or safety standards for solar installation work."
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
> - Create checklists for review or inspection of completed solar installation projects.
> - Perform thermal, stress, or cost reduction analyses for solar systems.
> - Design or develop vacuum tube collector systems for solar applications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Pittsburgh, PA. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: laid-back.
> - Names for anyone who appears: Yasmin Herrera, Shirley Yang, Monique Freeman, Robert Miller, Samuel Hall, Oscar Hansen, Tuan Anderson, Amanda Mendoza, Jennifer Crabtree. Email addresses use the employer's own invented domain.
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

> **From:** Samuel Hall, Operations Manager, Streets Run Roofing & Sheet Metal  
> **To:** Yasmin Herrera <yherrera@carrickenvelope.com>  
> **Date:** Monday, November 16, 2026  
> **Subject:** a real SOP for our solar crew
>
> Hi Yasmin,
>
> Jen Crabtree said you're the person to ask. She did the closeouts on our last three solar jobs, so you folks have seen the punch lists. Same stuff every time, and I'm tired of paying to fix it. All my guys have to go on is a one-pager Oscar typed up in 2023 for our old racking, and we've been on Halvern since last year.
>
> Can you write us a proper SOP for installing the ballasted arrays? Start when we take over the roof and go through layout, racking, ballast, modules, plugging the strings together and tidying the wire, and stop at the handover to the electrician. Kilbuck does everything after that, plus any connector made up in the field. It'll be SOP-14. SOP-11 is attached so you can see how ours are laid out. Please match it, and just point to it for hoisting.
>
> I'd like one Word doc with:
>
> - the SOP, with torque numbers, tolerances, and what gets checked, how many, and by who before they move on
> - a one-page field card we can laminate for the gang box
> - a daily sign-off sheet for the foreman
> - a page of job numbers for 26-118 in McKees Rocks, the first job we'll use it on. Make it a page we can swap out for the next job
>
> 26-118 starts January 11, so figure on cold and snow. If anything in the tool crib needs sorting out before then, put it on the 26-118 page.
>
> Write it so a guy in his second week can follow it. Robert Miller, our safety coordinator, will go over it with me before I sign. We're training the crew on December 10, so having it by the 2nd would be great.
>
> Thanks a lot,  
> Sam
>
> Attached: SOP-11, Oscar's crew sheet, Halvern and Corvane manuals, punch lists, 26-118 data sheet, Shirley Yang's roof loading letter, tool crib list
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
