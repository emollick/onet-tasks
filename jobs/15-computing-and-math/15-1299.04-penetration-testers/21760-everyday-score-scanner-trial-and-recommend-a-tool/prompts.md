# Prompts for: Score scanner trial and recommend a tool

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
> Occupation: Penetration Testers. Evaluate network system security by conducting simulated internal and external cyberattacks using adversary tools and techniques. Attempt to breach and exploit critical systems and gain access to sensitive information to assess system security.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Keep up with new penetration testing tools and methods."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Document penetration test findings.
> - Identify security system weaknesses, using penetration tests.
> - Write audit reports to communicate technical and procedural findings and recommend solutions.
> - Gather cyber intelligence to identify vulnerabilities.
> - Maintain up-to-date knowledge of hacking trends.
> - Identify new threat tactics, techniques, or procedures used by cyber threat actors.
> - Conduct network and security system audits, using established criteria.
> - Develop security penetration testing processes, such as wireless, data networks, and telecommunication security tests.
> - Test the security of systems by attempting to gain access to networks, Web-based applications, or computers.
> - Evaluate vulnerability assessments of local computing environments, networks, infrastructures, or enclave boundaries.
> - Prepare and submit reports describing the results of security fixes.
> - Develop and execute tests that simulate the techniques of known cyber threat actors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Billings, MT. When: April 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: harried, written between meetings.
> - Names for anyone who appears: Nicholas Pruitt, Dana Bell, Amy Graham, Judy Webb, Isabella Nguyen, Timothy Sanders, Brian Morris, Brenda Gibson, Edward Ross. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Penetration Testers. Evaluate network system security by conducting simulated internal and external cyberattacks using adversary tools and techniques. Attempt to breach and exploit critical systems and gain access to sensitive information to assess system security.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Dana Bell <dbell@rimrockcts.coop>  
> **To:** Isabella Nguyen <inguyen@rimrockcts.coop>  
> **Date:** Tuesday, April 14, 2026, 10:52 AM  
> **Subject:** Scanner trial: need the write-up by end of day tomorrow
>
> Isabella,
>
> Between calls, so quick. Tim finished the lab runs on Scoria against Tarnwell last week and now he's out at a member site, so I need you to score it and tell us whether we switch or stay put. Tarnwell renews itself if we don't give notice by Monday, so this can't slide.
>
> Two things please, both per TP-07:
>
> 1. The scoring workbook (.xlsx). Every known condition in the lab, what each scanner did with it, then false positives, the rates and the three-year cost. I want to be able to click from a score back to the row in the export. Last time we argued for an hour about what counted, so show it.
>
> 2. The decision memo to Judy (.docx, two pages max). She signs Thursday morning. She'll read the first paragraph and the money, so put the answer up top. She also needs to know what we'd have to do differently in the field if we change, and what has to be sent to whom by when.
>
> Make the call yourself, don't give her a menu. Put your name on it. I'll read both tomorrow night.
>
> Everything's in the folder: Tim's log, both exports, the lab build sheet, both quotes, TP-07, and Brenda's member schedule for the address counts. Tim did his hand checks already, so no need to rerun anything, and the lab's torn down for the bench move anyway.
>
> Judy's one question so far was about the UPS card that went down. Make sure the memo answers that in plain English.
>
> Thanks. Back in a meeting.
>
> Dana
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
