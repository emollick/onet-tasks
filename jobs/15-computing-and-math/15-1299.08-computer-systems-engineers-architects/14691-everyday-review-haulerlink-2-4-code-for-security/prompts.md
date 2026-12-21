# Prompts for: Review HaulerLink 2.4 code for security flaws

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
> Occupation: Computer Systems Engineers/Architects. Design and develop solutions to complex applications problems, system administration issues, or network concerns. Perform systems management and integration functions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Perform security analyses of developed or packaged software components."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Investigate system component suitability for specified purposes, and make recommendations regarding component use.
> - Provide customers or installation teams guidelines for implementing secure systems.
> - Monitor system operation to detect potential problems.
> - Identify system data, hardware, or software components required to meet user needs.
> - Verify stability, interoperability, portability, security, or scalability of system architecture.
> - Research, test, or verify proper functioning of software patches and fixes.
> - Configure servers to meet functional specifications.
> - Evaluate existing systems to determine effectiveness, and suggest changes to meet organizational requirements.
> - Document design specifications, installation instructions, and other system-related information.
> - Define and analyze objectives, scope, issues, or organizational impact of information systems.
> - Establish functional or system standards to address operational requirements, quality requirements, and design constraints.
> - Develop system engineering, software engineering, system integration, or distributed system architectures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Johnstown, PA. When: October 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Zachary Rose, Oscar Stallworth, Tyrone Ferguson, Pamela Dominguez, Scott Moore, Julia Gonzalez, Tiffany Romero, Keisha Okafor, Miguel Harvey. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Systems Engineers/Architects. Design and develop solutions to complex applications problems, system administration issues, or network concerns. Perform systems management and integration functions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Julia Gonzalez <jgonzalez@stonycreekscale.com>  
> **To:** Tiffany Romero <tromero@stonycreekscale.com>  
> **Cc:** Miguel Harvey <mharvey@stonycreekscale.com>  
> **Date:** Tuesday, October 13, 2026, 8:52 AM  
> **Subject:** HaulerLink 2.4 security review
>
> Hi Tiffany,
>
> Hope the long weekend was good! Ours was mostly gutters.
>
> HaulerLink 2.4.0-rc2 is ready for its security review and you're the lucky one, since Miguel wrote nearly all of it. Could you go through the code and write up the SEC-04 report? One Word document, laid out the way the standard says. I'd love it by end of day Thursday, because Scott wants to know by Friday whether the 10/22 release is on.
>
> Attached is everything: the five Python files (that's the whole API), Miguel's deployment notes, the Bandit scan he ran Friday, and SEC-04 itself in case yours is the old rev.
>
> Oh, the test server is in pieces until the rack move is finished, so plan on working from the code. Nobody expects you to have attacked a live copy.
>
> Miguel will be fixing straight from your report, so please give him the actual corrected lines for each thing and not just "validate input." He's the owner for all of it. He has Friday the 16th through Tuesday the 20th clear for fixes, and I'd want you to have Wednesday the 21st to look them over. If anything can wait until after the release, say so and give it a date. 2.4.1 is penciled in for November 12.
>
> Two things you can skip: Pamela is doing the library versions under SEC-05, and the agent software had its own review in the spring.
>
> The scan looked noisy to me, lots of SQL warnings, but I honestly can't tell which ones matter. That's why we have you!
>
> Thanks so much,  
> Julia
>
> Julia Gonzalez  
> Software Manager, Stonycreek Scale & Systems, Inc.  
> Johnstown, PA
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
