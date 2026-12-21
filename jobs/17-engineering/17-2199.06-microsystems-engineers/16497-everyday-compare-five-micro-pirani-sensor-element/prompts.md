# Prompts for: Compare five micro-Pirani sensor element designs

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
> Occupation: Microsystems Engineers. Research, design, develop, or test microelectromechanical systems (MEMS) devices.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Investigate characteristics such as cost, performance, or process capability of potential microelectromechanical systems (MEMS) device designs, using simulation or modeling software."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create schematics and physical layouts of integrated microelectromechanical systems (MEMS) components or packaged assemblies consistent with process, functional, or package constraints.
> - Create or maintain formal engineering documents, such as schematics, bills of materials, components or materials specifications, or packaging requirements.
> - Conduct analyses addressing issues such as failure, reliability, or yield improvement.
> - Plan or schedule engineering research or development projects involving microelectromechanical systems (MEMS) technology.
> - Propose product designs involving microelectromechanical systems (MEMS) technology, considering market data or customer requirements.
> - Develop formal documentation for microelectromechanical systems (MEMS) devices, including quality assurance guidance, quality control protocols, process control checklists, data collection, or reporting.
> - Refine final microelectromechanical systems (MEMS) design to optimize design for target dimensions, physical tolerances, or processing constraints.
> - Develop or file intellectual property and patent disclosure or application documents related to microelectromechanical systems (MEMS) devices, products, or systems.
> - Develop customer documentation, such as performance specifications, training manuals, or operating instructions.
> - Consider environmental issues when proposing product designs involving microelectromechanical systems (MEMS) technology.
> - Design sensors or switches that require little or no power to operate for environmental monitoring or industrial metering applications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Buffalo, NY. When: August 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: exacting.
> - Names for anyone who appears: Keith Chavez, Ann Bowman, Lori Ramos, Ama George, Virginia Watkins, Andrew Morrison, Denise Ford, Emma OBrien, Sanjay McDonald. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Microsystems Engineers. Research, design, develop, or test microelectromechanical systems (MEMS) devices.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMORANDUM**
>
> **To:** Sanjay McDonald  
> **From:** Keith Chavez  
> **Date:** Monday, 17 August 2026  
> **Re:** WR-7 element, comparison of candidates A to E
>
> Genesee takes mask layouts until 28 August and we can afford one. I need the five WR-7 candidates compared on performance, process capability and cost, and one of them named.
>
> Do it with the compact model in Ama's note, TN-014 Rev C. Specifically:
>
> 1. Build the model. Fit it to the July SP-20 sweeps, then predict T7 and show me how close it comes. I will not read the rest if that part is missing.
> 2. Run all five candidates at as-built dimensions, 1E-5 to 1000 Torr in nitrogen.
> 3. Run the process spread on each from Genesee's PCM export. Tell me which process variable is driving it.
> 4. Cost each one from quote GMF-Q-2618 and Lori's email.
> 5. Hold every candidate against R1 to R7 on the Requirements sheet. Give actual values, not just pass or fail.
>
> Hand over two things by Thursday:
>
> - **The comparison report, PDF, four pages at most.** It goes to Ama, Virginia and me, and we will decide from it on Friday morning. Start with the one you would send and why. Include one table with all five candidates against all seven requirements, the response curves on one plot, and the T7 check. For each candidate you reject, say what it misses and by how much. For the one you pick, say where it has the least margin.
> - **The model, as an Excel workbook or a Python script.** Virginia will change dimensions and re-run it after you are done, so inputs go in one place, with units.
>
> Do not redesign anything. If a candidate would pass with a small change, one line saying so is enough.
>
> Keith
>
> Attached: TN-014 Rev C; WR-7 candidates and requirements; N2 sweeps, July 2026; Genesee PCM export; quote GMF-Q-2618; L. Ramos email, 13 August
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
