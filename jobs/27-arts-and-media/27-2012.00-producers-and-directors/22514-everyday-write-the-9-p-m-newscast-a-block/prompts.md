# Prompts for: Write the 9 p.m. newscast A block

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
> Occupation: Producers and Directors. Produce or direct stage, television, radio, video, or film productions for entertainment, information, or instruction. Responsible for creative decisions, such as interpretation of script, choice of actors or guests, set design, sound, special effects, and choreography.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write and edit news stories from information collected by reporters and other sources."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Plan details such as framing, composition, camera movement, sound, and actor movement for each shot or scene.
> - Research production topics using the internet, video archives, and other informational sources.
> - Study and research scripts to determine how they should be directed.
> - Perform management activities, such as budgeting, scheduling, planning, and marketing.
> - Establish pace of programs and sequences of scenes according to time requirements and cast and set accessibility.
> - Compile scripts, program notes, and other material related to productions.
> - Write and submit proposals to bid on contracts for projects.
> - Compose and edit scripts or provide screenwriters with story outlines from which scripts can be written.
> - Cut and edit film or tape to integrate component parts into desired sequences.
> - Review film daily to check on work in progress and to plan for future filming.
> - Perform administrative duties, such as preparing operational reports, distributing rehearsal call sheets and script copies, and arranging for rehearsal quarters.
> - Select plays, scripts, books, news content, or ideas to be produced.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: St. Louis, MO. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Earl Fowler, Helen Cruz, Lori Myers, Shirley Henderson, Homer Vega, Darnell Patel, Jacob Begay, Peggy Porter, Otis Hunt. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Producers and Directors. Produce or direct stage, television, radio, video, or film productions for entertainment, information, or instruction. Responsible for creative decisions, such as interpretation of script, choice of actors or guests, set design, sound, special effects, and choreography.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Helen Cruz, News Director, KPCM-TV, Port Chouteau  
> **To:** 9 p.m. producer, Newscast Services, Laclede Broadcasting Company, St. Louis (9pproducer@lacledebroadcast.com)  
> **Sent:** Tuesday, September 15, 2026, 5:02 PM  
> **Subject:** Tonight's A block: scripts to me by 7:30
>
> To tonight's producer,
>
> I need the finished A block scripts for KPCM News at 9. The rundown is set. Do not move, drop or add stories. Write every page marked Y, from the cold open headlines through the first tease.
>
> Attached:
>
> - Rundown for tonight, with the clip list on the second tab
> - Our script standards (Exhibit C of your contract with us)
> - Darnell Patel's package draft on the elevator fire
> - Jacob Begay's notes on Lincoln Elementary and the river
> - Fire district updates 1 to 3, the road closure notice, the sheriff's release and the Brandt Trailer release
>
> Darnell's draft is well over time and he filed it before the fire district's last update. Cut it to 1:30 and bring it up to date. He tracks from your version at 7:45, so it has to be final, not marked up.
>
> Jacob sent notes, not copy. Those two stories are yours to write.
>
> Follow the standards to the letter. Last week I sent back three pages for copy that ran long and one for saying "charged" when nobody had been. I will check times, names, numbers and supers against the source material. If something is not in what I sent, leave it out. Do not write around a gap with a guess.
>
> Send one Word document, one story to a page, in rundown order, named KPCM_9P_0915_ABLOCK.docx. Lori reads from it as written, so it should be ready for the prompter. I do not need a cover note.
>
> Helen Cruz  
> News Director, KPCM-TV
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
