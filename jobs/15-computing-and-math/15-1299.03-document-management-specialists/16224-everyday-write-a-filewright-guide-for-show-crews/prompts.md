# Prompts for: Write a Filewright guide for show crews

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
> Occupation: Document Management Specialists. Implement and administer enterprise-wide document management systems and related procedures that allow organizations to capture, store, retrieve, share, and destroy electronic records and documents.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare support documentation and training materials for end users of document management systems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Assist in determining document management policies to facilitate efficient, legal, and secure access to electronic content.
> - Assist in the development of document or content classification taxonomies to facilitate information capture, search, and retrieval.
> - Implement electronic document processing, retrieval, and distribution systems in collaboration with other information technology specialists.
> - Identify and classify documents or other electronic content according to characteristics such as security level, function, and metadata.
> - Develop, document, or maintain standards, best practices, or system usage procedures.
> - Assist in the assessment, acquisition, or deployment of new electronic document management systems.
> - Administer document and system access rights and revision control to ensure security of system and integrity of master documents.
> - Prepare and record changes to official documents and confirm changes with legal and compliance management staff, including enterprise-wide records management staff.
> - Write, review, or execute plans for testing new or established document management systems.
> - Monitor regulatory activity to maintain compliance with records and document management laws.
> - Retrieve electronic assets from repository for distribution to users, collecting and returning to repository, if necessary.
> - Develop or configure document management system features, such as user interfaces, access profiles, and document workflow procedures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Las Vegas, NV. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: harried, written between meetings.
> - Names for anyone who appears: Kevin Dominguez, Oscar Cruz, Karen Perkins, Ruth Andrews, Martha Mejia, Marvin Green, Olga Vandenberg, Charlotte Boudreaux, Joyce King. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Document Management Specialists. Implement and administer enterprise-wide document management systems and related procedures that allow organizations to capture, store, retrieve, share, and destroy electronic records and documents.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Martha Mejia, Exhibitor Services, Red Mesa Exposition Services  
> **To:** Kevin Dominguez, Basin Ridge Document Solutions  
> **Date:** Friday, December 11, 2026, 11:52 AM  
> **Subject:** Filewright guide for the January crew, need it Wed
>
> Kevin,
>
> Between meetings so this is quick. I have about 35 people on the desk, dock and floor for the January and February shows. Most are temps and half have never opened Filewright. The old cheat sheet is from before the September upgrade and it's wrong now, so please don't carry its steps over. People did love that it was one page.
>
> What I need from you by end of day Wednesday 12/16:
>
> 1. A user guide in Word, so we can edit it later. Use Oscar's screens. It should cover what the three groups really do: sign in, find things, file things, put a new version on, send a link out, fix a mistake. People need to see fast which parts are theirs. Add a troubleshooting section built from what they actually call your help desk about. I put in your ticket log since the upgrade.
> 2. At the back of the guide, a practice page for each group that I can run on the 21st, with the answers on their own page so I can pull it before I copy.
> 3. A new quick sheet, PDF, one letter sheet, front and back at most. It gets laminated and lives at the desk and the dock.
>
> Plain words and short steps please. English is a second language for a lot of this crew, and they'll be reading it with an exhibitor standing in front of them. Operations has its own training, so leave them out except where our people hand something to them.
>
> Everything is in the folder: Oscar's config export and screens, my notes from the call with the leads, the ticket log, what's in the training show, the practice packet, the old sheet and our logo. If my notes and the config say it, that's how it works.
>
> I'm running to a move-out meeting. Thanks, you're saving me.
>
> Martha
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
