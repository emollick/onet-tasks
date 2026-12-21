# Prompts for: Write hiring and selection guidelines for supervisors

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
> Occupation: Equal Opportunity Representatives and Officers. Monitor and evaluate compliance with equal opportunity laws, guidelines, and policies to ensure that employment practices and contracting arrangements give equal opportunity without regard to race, religion, color, national origin, sex, age, or disability.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop guidelines for nondiscriminatory employment practices."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare reports related to investigations of equal opportunity complaints.
> - Study equal opportunity complaints to clarify issues.
> - Interpret civil rights laws and equal opportunity regulations for individuals or employers.
> - Monitor the implementation and impact of guidelines for nondiscriminatory employment practices.
> - Coordinate, monitor, or revise complaint procedures to ensure timely processing and review of complaints.
> - Conduct surveys and evaluate findings to determine if systematic discrimination exists.
> - Prepare reports of selection, survey, or other statistics and recommendations for corrective action.
> - Review company contracts to determine actions required to meet governmental equal opportunity provisions.
> - Verify that all job descriptions are submitted for review and approval and that descriptions meet regulatory standards.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Jonesboro, AR. When: January 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: friendly and a little scattered.
> - Names for anyone who appears: Roger Andrews, Christopher Morris, Wanda Warren, Chidi Johnson, Astrid Garza, Andrew Bergstrom, Michael McDonald, Helen Hughes, Tariq Foster. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Equal Opportunity Representatives and Officers. Monitor and evaluate compliance with equal opportunity laws, guidelines, and policies to ensure that employment practices and contracting arrangements give equal opportunity without regard to race, religion, color, national origin, sex, age, or disability.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Wanda Warren <wwarren@bayoudeviewrwa.org>  
> **To:** Astrid Garza <agarza@bayoudeviewrwa.org>  
> **Date:** Wednesday, January 14, 2026, 4:52 PM  
> **Subject:** FW: April renewal, written hiring guidelines
>
> Astrid, hi! See Andrew's note below. He's right, 3.2 is an embarrassment and I'd rather fix it than patch it.
>
> Could you write us new Hiring and Selection Guidelines to replace Procedure 3.2? One Word document that can go straight in the board packet. The board votes Tuesday, February 10 and it takes effect that day. I need it by Friday the 30th.
>
> It's really for Chris, Tariq, Helen and Michael, so plain language, please. About 10 pages, and then three things at the back they can pull out and use:
>
> - a one-page "ask this, not that" for interviews
> - a chart of every job on Michael's list showing which checks and tests apply, and when
> - the application form gone through question by question: keep it, change it (with the new wording), or drop it. Helen will redo the form from that.
>
> You missed a good meeting on the 8th! Helen's notes have what I settled and everybody's questions. Please answer those in the guidelines, but leave out who asked and the particular applicants, since this goes to the board. Oh, and the question sheet Chris and Helen have been using is in there too. Brace yourself.
>
> Thank you!! There's pie in the break room.
>
> Wanda
>
> ---------- Forwarded message ----------  
> **From:** Andrew Bergstrom, Loss Control, Crowley Utility Insurance Trust  
> **Date:** Tuesday, January 13, 2026, 10:20 AM  
> **Subject:** April renewal, written hiring guidelines
>
> Wanda,
>
> Your hiring procedure dates from 2011 and doesn't meet our current standard for employment practices coverage. Before the April 1 renewal we need written guidelines, adopted by your board, that cover the 14 subjects on the attached checklist (LC-27). Please send me the adopted copy by February 27.
>
> Andrew
>
> **Attachments:** Insurer_Checklist_LC-27.pdf, Procedure_3.2_Hiring_2011.docx, Application_Form_BDV-14.pdf, Interview_Question_Sheet_2018.docx, Position_List_Jan_2026.xlsx, Supervisor_Meeting_Notes_2026-01-08.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
