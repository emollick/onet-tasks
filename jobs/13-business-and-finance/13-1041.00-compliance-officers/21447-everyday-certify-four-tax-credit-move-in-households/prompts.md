# Prompts for: Certify four tax credit move-in households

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
> Occupation: Compliance Officers. Examine, evaluate, and investigate eligibility for or conformity with laws and regulations governing contract compliance of licenses and permits, and perform other compliance and enforcement inspection and analysis activities not classified elsewhere.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Evaluate applications, records, or documents to gather information about eligibility or liability issues."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare reports of activities, evaluations, recommendations, or decisions.
> - Report law or regulation violations to appropriate boards or agencies.
> - Issue licenses to individuals meeting standards.
> - Prepare correspondence to inform concerned parties of licensing decisions or appeals processes.
> - Identify compliance issues that require follow-up or investigation.
> - Keep informed regarding pending industry changes, trends, or best practices.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Nashville, TN. When: September 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: harried, written between meetings.
> - Names for anyone who appears: Jamal Coleman, Jacqueline Baker, Astrid Hunt, Ruben Daniels, Regina Webb, Gabriel Pierce, Josiah Moreno, Roger Mills, Lori Reid. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Compliance Officers. Examine, evaluate, and investigate eligibility for or conformity with laws and regulations governing contract compliance of licenses and permits, and perform other compliance and enforcement inspection and analysis activities not classified elsewhere.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order 48213** | Compliance queue | Site: Sevenmile Landing  
> **Type:** File review, initial certifications | **Priority:** High  
> **Opened:** Wed 09/16/2026, 10:52 AM by Lori Reid, Director of Compliance  
> **Due:** Fri 09/18/2026, 12:00 PM
>
> Four move-in files from Roger Mills at Sevenmile, all holding units for the first week of October. These were mine, but I'm stuck in the investor audit through Thursday, so they're yours.
>
> I need each household's income worked up and a yes or no on the unit they're held for. Everything Roger collected is in the packets. I flipped through them and they're complete.
>
> Use our blank workbook (Form C-12) and send back one .xlsx:
>
> - **Calc tab for all four.** Show how you got each number so I can follow it without opening the packet.
> - **TIC tab for each household that clears**, filled in and ready to sign. Leave the signature lines blank. Roger prints these, so each one needs to come out on a single page.
> - **Batch tab** at the front, one row per household.
>
> If somebody misses on the unit they're held for but would clear another open one the same size, do the TIC on that unit and put the unit number on Batch. Roger already told all of them the unit could shift. If they don't fit anywhere, one plain line on Batch saying why is enough. I'll do the letter.
>
> Limits, rents and how we do the math are in the site sheet. Rent roll is from this morning.
>
> Name it C-12_Sevenmile_2026-10.xlsx and attach it here. Noon Friday please, Roger is calling people that afternoon.
>
> Lori
>
> **Attachments**
> - APP-2291_Webb_packet.pdf
> - APP-2294_Coleman-Baker_packet.pdf
> - APP-2296_Hunt_packet.pdf
> - APP-2297_Daniels-Pierce_packet.pdf
> - Sevenmile_Site_Sheet_2026.docx
> - Sevenmile_Rent_Roll_2026-09-16.xlsx
> - Form_C-12_blank.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
