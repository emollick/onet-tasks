# Prompts for: Update a plant's machinery electrical specification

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
> Occupation: Electrical and Electronic Engineering Technologists and Technicians. Apply electrical and electronic theory and related knowledge, usually under the direction of engineering staff, to design, build, repair, adjust, and modify electrical components, circuitry, controls, and machinery for subsequent evaluation and use by engineering staff in making engineering design decisions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review existing electrical engineering criteria to identify necessary revisions, deletions, or amendments to outdated material."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review electrical engineering plans to ensure adherence to design specifications and compliance with applicable electrical codes and standards.
> - Maintain system logs or manuals to document testing or operation of equipment.
> - Compile and maintain records documenting engineering schematics, installed equipment, installation or operational problems, resources used, repairs, or corrective action performed.
> - Calculate design specifications or cost, material, and resource estimates, and prepare project schedules and budgets.
> - Select electronics equipment, components, or systems to meet functional specifications.
> - Produce electronics drawings or other graphics representing industrial control, instrumentation, sensors, or analog or digital telecommunications networks, using computer-aided design (CAD) software.
> - Design or modify engineering schematics for electrical transmission and distribution systems or for electrical installation in residential, commercial, or industrial buildings, using computer-aided design (CAD) software.
> - Review, develop, or prepare maintenance standards.
> - Interpret test information to resolve design-related problems.
> - Research equipment or component needs, sources, competitive prices, delivery times, or ongoing operational costs.
> - Conduct statistical studies to analyze or compare production costs for sustainable or nonsustainable designs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Allentown, PA. When: July 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: friendly and a little scattered.
> - Names for anyone who appears: Selam Stallworth, Oscar Burns, Yasmin Santiago, Larry Carter, Benjamin Green, Judith Bell, Emeka Vargas, Jean Kennedy, Graciela Whitfield. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Electrical and Electronic Engineering Technologists and Technicians. Apply electrical and electronic theory and related knowledge, usually under the direction of engineering staff, to design, build, repair, adjust, and modify electrical components, circuitry, controls, and machinery for subsequent evaluation and use by engineering staff in making engineering design decisions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Graciela Whitfield <g.whitfield@minsitrailbaking.com>  
> **To:** Emeka Vargas, Tilghman Controls & Electric <e.vargas@tilghmancontrols.com>  
> **Cc:** Jean Kennedy, P.E. <j.kennedy@tilghmancontrols.com>  
> **Date:** Tuesday, July 14, 2026, 8:47 AM  
> **Subject:** ES-100, our machinery electrical spec, needs its update
>
> Hi Emeka,
>
> Hope the new panel shop is treating you well! Jean said you're the person for this and that it can go on our engineering services agreement.
>
> ES-100 is the electrical spec we send to everyone who builds a machine for Fogelsville (you've built to it often enough). It has been Rev D since 2009. Since then we've put out six bulletins, Judith has a log full of deviations, the transformer got changed, and half the parts in it can't be bought. Oh, and Larry is still listed as the contact. He's been fishing since 2017.
>
> Could you go through it clause by clause and work out what has to be revised, what should come out and what needs adding? I need two things back:
>
> 1. ES-100 marked up as draft Rev E, in Word, with the changes showing against Rev D. Tracked changes is best. Please write the actual new wording, tables and Appendix A included, so that once we accept the changes it's ready to issue.
> 2. A change list in Excel, one line for each change: clause, what it says now, what it will say, why, and where the change came from. The standards committee votes from this one, and Judith will send it to the vendors afterwards.
>
> If a clause is still good, leave it alone. I don't want to re-argue the whole thing with the vendors.
>
> Everything should be attached: Rev D, the bulletins, the deviation log, Selam's codes register, the new short-circuit results, the parts check with Ben's picks, and an email with everybody's comments. Read Selam's part of that one first, she has rules about numbering.
>
> Friday the 24th would be great, the committee meets the week after. How was the lake, by the way?
>
> Thanks so much,  
> Graciela
>
> Graciela Whitfield  
> Plant Engineering Manager, Minsi Trail Baking Company
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
