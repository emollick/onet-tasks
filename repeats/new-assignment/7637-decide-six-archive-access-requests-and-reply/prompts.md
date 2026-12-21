# Prompts for: Decide six archive access requests and reply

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
> Occupation: Archivists. Appraise, edit, and direct safekeeping of permanent records and historically valuable documents. Participate in research activities based on archival materials.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Establish and administer policy guidelines concerning public access and use of materials."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare archival records, such as document descriptions, to allow easy access to information.
> - Create and maintain accessible, retrievable computer archives and databases, incorporating current advances in electronic information storage technology.
> - Research and record the origins and historical significance of archival materials.
> - Specialize in an area of history or technology, researching topics or items relevant to collections to determine what should be retained or acquired.
> - Select and edit documents for publication and display, applying knowledge of subject, literary expression, and presentation techniques.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Honolulu, HI. When: February 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: friendly and a little scattered.
> - Names for anyone who appears: Arjun Fernandez, Kathleen Price, Bobby Barnes, Abigail Williamson, Opal Esposito, Karen Munoz, Delia Campbell, Jeffrey Reid, Christian Arnold. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Archivists. Appraise, edit, and direct safekeeping of permanent records and historically valuable documents. Participate in research activities based on archival materials.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMO**
>
> **To:** Arjun Fernandez, Archivist  
> **From:** Kathleen Price, Head of Archives and Records, Kewalo Settlement  
> **Date:** Tuesday, February 10, 2026  
> **Re:** The access and use requests, 004 to 009
>
> Aloha Arjun,
>
> We have six requests waiting for an answer, and I would love to get them all out on Friday the 13th. (Yes, I noticed.) Could you decide them under the policy and write the replies?
>
> Two things to hand back by Thursday afternoon, please:
>
> 1. **The register** (Excel). Bobby has entered the 36 items. Please fill in the rest of each row, Code through Reply date, the way the earlier rows are done. The second sheet says what our decision words mean. The Advisory Committee looks at this every quarter, so the reasons should make sense to someone who wasn't here.
> 2. **The reply letters** (one Word file, each letter starting on a new page). One letter per requester, dated February 13, ready for me to sign. Our template is in the folder. Use the standard wording where it fits, but please don't sound like a form. Ms. Munoz is doing this for her dad, and Mr. Arnold won't love everything he hears.
>
> Jeffrey gets a proper letter too, even though he's just upstairs. I'd hate for Development to think the rules are only for other people.
>
> What else? Bobby pulled everything yesterday and his notes are good. The deeds and releases you'll need are all in one PDF. The holdings list is only the boxes we've had out lately, so don't panic that it's short.
>
> Oh, and the mango bread in the workroom is for everybody.
>
> Mahalo,  
> Kathleen
>
> **In the folder:** Access_and_Use_Policy_2024.pdf, Request_Forms_004-009.pdf, Pull_Notes_004-009.docx, Holdings_List.xlsx, Deeds_and_Releases.pdf, Access_and_Use_Register.xlsx, Reply_Letter_Template.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
