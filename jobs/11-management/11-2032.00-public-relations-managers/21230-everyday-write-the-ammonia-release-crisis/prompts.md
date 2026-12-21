# Prompts for: Write the ammonia release crisis communications annex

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
> Occupation: Public Relations Managers. Plan, direct, or coordinate activities designed to create or maintain a favorable public image or raise issue awareness for their organization or client.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop, implement, or maintain crisis communication plans."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify main client groups and audiences, determine the best way to communicate publicity information to them, and develop and implement a communication plan.
> - Write interesting and effective press releases, prepare information for media kits, and develop and maintain company internet or intranet web pages.
> - Manage communications budgets.
> - Develop and maintain the company's corporate image and identity, which includes the use of logos and signage.
> - Observe and report on social, economic, and political trends that might affect employers.
> - Draft speeches for company executives and arrange interviews and other forms of contact for them.
> - Formulate policies and procedures related to public information programs, working with public relations executives.
> - Respond to requests for information about employers' activities or status.
> - Evaluate advertising and promotion programs for compatibility with public relations efforts.
> - Design and edit promotional publications, such as brochures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Columbia, SC. When: December 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: brisk.
> - Names for anyone who appears: Paul Patterson, John Herrera, Debra Diaz, Austin Rogers, Minh Washington, Dylan Kennedy, Vikram Cole, Stephen Chapman, Silvia Boyd. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Public Relations Managers. Plan, direct, or coordinate activities designed to create or maintain a favorable public image or raise issue awareness for their organization or client.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Debra Diaz, Vice President, Corporate Affairs  
> **To:** Austin Rogers, Public Relations Manager  
> **Date:** Monday, December 14, 2026  
> **Subject:** Annex C, ammonia release: need it Thursday
>
> Austin,
>
> Time to write Annex C of the crisis communications plan. I need a finished draft by noon Thursday. Stephen and Paul read it Friday, and I want it in force before the holidays.
>
> It covers ammonia releases at the Columbia plant and the West Columbia distribution center. Set it up like Annex A, with the same eight headings. It also has to work on its own: whoever is on call at 2 a.m. should be able to run the first two hours from it without opening the main plan, so put names and phone numbers where they're needed.
>
> Attached: the plan (v4.2), the October tabletop report, Minh's ERP excerpt, the December contacts workbook and Stephen's email on wording. Where the tabletop decisions or Stephen's terms differ from v4.2, follow them. I'll fix the main plan in January.
>
> Please include:
>
> - A one-page quick card at the front for the person on call
> - The checklist for the first two hours, plus what happens at the all clear
> - Templates ready to send: AlertLine texts (evacuation, incoming shift, all clear), the holding statements we'd need at Level 2 and Level 3, an update, a closing statement, social posts, the neighbor call, the switchboard script, the email to headquarters and Orangeburg, and a customer note for Sales
> - A short answer for Level 1 in case someone asks
> - Q&A covering what the role players asked in October
> - The one page Paul asked for
>
> English only. Silvia sends the templates for translation once Stephen signs.
>
> One Word document, please, named Annex_C_Ammonia_Release.docx. Mark it as a draft for approval.
>
> Debra
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
