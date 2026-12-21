# Prompts for: Build the Technical Operations career path report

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
> Occupation: Compensation, Benefits, and Job Analysis Specialists. Conduct programs of compensation and benefits and job analysis for employer. May specialize in specific areas, such as position classification and pension programs.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare reports, such as organization and flow charts and career path reports, to summarize job analysis and evaluation and compensation analysis information."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Ensure company compliance with federal and state laws, including reporting requirements.
> - Research employee benefit and health and safety practices, and recommend changes or modifications to existing policies.
> - Assist in preparing and maintaining personnel records and handbooks.
> - Develop and administer compensation programs, such as merit or incentive pay.
> - Evaluate job positions, determining classification, exempt or non-exempt status, and salary.
> - Prepare occupational classifications, job descriptions, and salary scales.
> - Perform multifactor data and cost analyses that may be used in areas such as support of collective bargaining agreements.
> - Analyze organizational, occupational, and industrial data to facilitate organizational functions and provide technical information to business, industry, and government.
> - Assess need for and develop job analysis instruments and materials.
> - Plan, develop, evaluate, improve, and communicate methods and techniques for selecting, promoting, compensating, evaluating, and training workers.
> - Research job and worker requirements, structural and functional relationships among jobs and occupations, and occupational trends.
> - Prepare research results for publication in form of journals, books, manuals, and film.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: St. Louis, MO. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: plain and specific.
> - Names for anyone who appears: Kevin Jones, Brittany Powell, Layla Moore, Bonnie Ford, Keisha Smith, Tamika Soto, Mason West, Debra Mills, Guadalupe Baker. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Compensation, Benefits, and Job Analysis Specialists. Conduct programs of compensation and benefits and job analysis for employer. May specialize in specific areas, such as position classification and pension programs.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Keisha Smith, Director of Human Resources, Carondelet Sterile Products <ksmith@carondeletsterile.com>  
> **To:** Layla Moore, Compensation Consultant, Hollis Brandt LLP <lmoore@hollisbrandt.com>  
> **Cc:** Tamika Soto <tsoto@hollisbrandt.com>; Brittany Powell <bpowell@carondeletsterile.com>  
> **Date:** Monday, September 14, 2026, 9:12 AM  
> **Subject:** Career path report for Technical Operations (CSP-2611)
>
> Layla,
>
> Now that the grades are approved, we need the career path report for the 22 Technical Operations jobs. Kevin Jones sees it first. Then the managers and supervisors use it in development talks with employees, starting October 12.
>
> Please send two things:
>
> 1. The report, in Word. It should have:
>    - a short opening section on what the last three years of job changes show: where people moved, how often, and how long they were in a job first
>    - a career path chart for each of the four families, including the moves to and from other families
>    - a profile of each job: what it does, grade and pay range, overtime status, what it takes to get in, what makes it a bigger job than the one below it, how many people are in it and their median base pay
>    - a table of every move on the charts: what the person still needs to have in place, whether it is by sign-off or posting, time in job, grade change and pay change
>
> 2. A one-page chart of all 22 jobs for the break rooms, as a PDF at 11 x 17. Titles, grades, pay ranges and the moves. It has to be readable from a few feet away.
>
> Brittany's notes from our September 9 session are attached. They have what we settled on which moves to show, how to figure pay, and what stays out. Also attached are your final evaluation workbook and job summaries, our August 31 roster, and job changes since September 2023. Changes before July 1, 2026 are under the old titles. The conversion list is in your workbook.
>
> I need both by Friday, September 25.
>
> Thanks,
>
> Keisha Smith  
> Director of Human Resources  
> Carondelet Sterile Products, St. Louis, MO
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
