# Prompts for: Write the June training-research brief for clients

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
> Occupation: Training and Development Specialists. Design or conduct work-related training and development programs to improve individual skills or organizational performance. May analyze organizational training needs or evaluate training effectiveness.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Keep up with developments in area of expertise by reading current journals, books, or magazine articles."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Obtain, organize, or develop training procedure manuals, guides, or course materials, such as handouts or visual materials.
> - Evaluate modes of training delivery, such as in-person or virtual, to optimize training effectiveness, training costs, or environmental impacts.
> - Develop alternative training methods if expected improvements are not seen.
> - Evaluate training materials prepared by instructors, such as outlines, text, or handouts.
> - Monitor training costs and prepare budget reports to justify expenditures.
> - Devise programs to develop executive potential among employees in lower-level positions.
> - Schedule classes based on availability of classrooms, equipment, or instructors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Baton Rouge, LA. When: June 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: brisk.
> - Names for anyone who appears: Lars Owens, Roy Wells, Rosemary Daniels, Samir Ferguson, Jorge Shaw, Josiah Henderson, Amber Parker, Abebe Papadakis, Ethan Dixon. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Training and Development Specialists. Design or conduct work-related training and development programs to improve individual skills or organizational performance. May analyze organizational training needs or evaluate training effectiveness.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Rosemary Daniels <rdaniels@istroumarivercrew.com>  
> **To:** Amber Parker <aparker@istroumarivercrew.com>  
> **Date:** Thursday, June 11, 2026, 7:52 AM  
> **Subject:** FW: June reading
>
> Amber,
>
> See below. I need Worth Reading No. 15 on my desk by end of day Thursday, June 18. It goes out to the port captains and training coordinators on the client list the next morning.
>
> - Word, two pages at most, same layout as March. Cover all five.
> - Lead with the overboard study. Give a straight answer on the drill question: monthly, quarterly or twice a year, and how sure we can be.
> - If something agrees or argues with what's already in the reading log, say so.
> - Where a finding touches one of our courses, name it by number. Don't promise changes to any course. I haven't agreed to any.
> - Leave Subchapter M out of it. We send compliance separately.
>
> Bring the reading log up to date too. Five new rows in the same workbook, filled in the way the Key tab says.
>
> Send me the issue (.docx) and the log (.xlsx).
>
> Rosemary
>
> ---
>
> **From:** Josiah Henderson <jhenderson@istroumarivercrew.com>  
> **To:** Rosemary Daniels <rdaniels@istroumarivercrew.com>  
> **Date:** Wednesday, June 10, 2026, 4:36 PM  
> **Subject:** June reading
>
> Rosemary,
>
> Five for the June issue, PDFs in the folder. I also put in the March issue, the log and this year's course sheet.
>
> The overboard one is what people will want. Two port captains asked me last week how often they should be running that drill. One of them has to set his drill calendar for the second half by July 1 and is choosing between monthly, quarterly and twice a year.
>
> The Wells piece is a magazine story, not a study, but crews will like it. It's the only one I've read all the way through. The other four I only read the front page.
>
> Josiah
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
