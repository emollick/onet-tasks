# Prompts for: Rewrite the IT support and on-call policy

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
> Occupation: Computer and Information Systems Managers. Plan, direct, or coordinate activities in such fields as electronic data processing, information systems, systems analysis, and computer programming.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop and interpret organizational goals, policies, and procedures."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review project plans to plan and coordinate project activity.
> - Develop computer information resources, providing for data security and control, strategic computing, and disaster recovery.
> - Stay abreast of advances in technology.
> - Evaluate the organization's technology use and needs and recommend improvements, such as hardware and software upgrades.
> - Review and approve all systems charts and programs prior to their implementation.
> - Prepare and review operational reports or project progress reports.
> - Evaluate data processing proposals to assess project feasibility and requirements.
> - Control operational budget and expenditures.
> - Purchase necessary equipment.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Grand Island, NE. When: January 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: laid-back.
> - Names for anyone who appears: Mason Clark, Joan Contreras, Monique Elliott, Scott Whitfield, Pamela Snyder, Christopher Hunt, Peter Olson, Kayla Kealoha, Dmitri Sullivan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer and Information Systems Managers. Plan, direct, or coordinate activities in such fields as electronic data processing, information systems, systems analysis, and computer programming.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Ops meeting notes, Wed Jan 14, 2026**  
> Kessler & Dunn Supply, typed up by Monique Elliott
>
> Here: me, Joan Contreras, Dmitri, Pamela, Kayla. Christopher for the first half.
>
> Quick ones: year-end count went fine. Norfolk lease is still with the landlord.
>
> **IT support and on-call**
>
> Everybody's tired of arguing about what counts as an emergency. IT-04 is from 2019 and nobody follows it. Where we landed:
>
> - Four priorities, set by the grid on the whiteboard. Not by who's asking or how loud.
> - Response and fix targets come from what IT really did July through December. Pick easy-to-remember numbers we'd have hit about 9 times in 10. The 2026 goal is to hit each one 90% of the time. Dmitri brings the numbers to this meeting every month.
> - Priority 1 clock runs straight through, nights and weekends. The rest count desk hours only.
> - On-call is for Priority 1 only. One week each: Dmitri, Peter, Scott, Mason, repeat.
> - If on-call hasn't called back within the Priority 1 target, the branch calls Kayla. Fifteen minutes after that, me.
> - Joan wants the branch to hear something every hour while a 1 is open.
> - If a branch and IT disagree on the number, work it at the higher one. Kayla settles it the next business day.
> - The ground rules in section 4 of the old one still stand. Carry them over.
>
> **Action item: Kayla, by Fri Jan 23**
>
> Rewrite IT-04 start to finish, in the AD-01 format, effective Mon Feb 2. Christopher signs on the 26th, so make it the signing copy. Use some real tickets as examples so people can see what's a 1 and what isn't. Contacts and the first eight weeks of on-call go in the back.
>
> Also a one-page sheet to tape up at the counters: how to tell what number you've got, who to call and when, how fast we'll be.
>
> Send me the policy in Word and the sheet as a PDF.
>
> Dmitri and Pamela are emailing Kayla their pieces. Everything's in the folder.
>
> Donuts are on Joan next time.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
