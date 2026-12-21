# Prompts for: Rate the risk of four bargaining options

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
> Occupation: Labor Relations Specialists. Resolve disputes between workers and managers, negotiate collective bargaining agreements, or coordinate grievance procedures to handle employee complaints.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Assess risk levels associated with collective bargaining strategies."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Propose resolutions for collective bargaining or other labor or contract negotiations.
> - Draft contract proposals or counter-proposals for collective bargaining or other labor negotiations.
> - Review employer practices or employee data to ensure compliance with contracts on matters such as wages, hours, or conditions of employment.
> - Recommend collective bargaining strategies, goals, or objectives.
> - Identify alternatives to proposals of unions, employees, companies, or government agencies.
> - Research case law or outcomes of previous case hearings.
> - Write letters related to labor relations activities, such as letters to amend collective bargaining agreements, letters of dispute or conciliation, or letters to seek clarification of contract terms.
> - Schedule or coordinate the details of grievance hearings or other meetings.
> - Review and approve employee disciplinary actions, such as written reprimands, suspensions, or terminations.
> - Select mediators or arbitrators for labor disputes or contract negotiations.
> - Assess the impact of union proposals on company or government operations.
> - Develop employee health and safety policies.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: exacting.
> - Names for anyone who appears: Josiah Ford, Arthur Yang, Gary Griffin, Yolanda Boyd, Miguel Barnes, Albert Burke, Jeffrey Huang, Stephen Austin, Eric Larson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Labor Relations Specialists. Resolve disputes between workers and managers, negotiate collective bargaining agreements, or coordinate grievance procedures to handle employee complaints.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order LR-2026-0418**  
> **Queue:** Labor Relations  
> **Opened:** Friday, November 20, 2026  
> **Requested by:** Yolanda Boyd, Director of Labor Relations  
> **Due:** Wednesday, November 25, 12:00 noon  
> **Subject:** Risk assessment of the four P&M bargaining options
>
> The bargaining committee meets on Tuesday, December 1 to choose one of the four options in Gary Griffin's paper (draft 3). I need all four rated under LR-07, Rev. 3, before then. Follow the standard.
>
> Hand over two files:
>
> 1. **The assessment, Word (.docx), eight pages at most.** Laid out as section 9 of LR-07 says, with the comparison on page 1. Gary and the committee will read it cold. Eric Larson, our outside counsel, will check the legal ratings.
> 2. **The working, Excel (.xlsx), live formulas.** Anyone on the committee should be able to change a capacity or a price and see the stoppage cost move.
>
> Requirements:
>
> - Rate the options as written. Do not improve them, and do not add a fifth.
> - Cost three stoppages: a strike from February 1, a lockout from February 1, and a strike from April 1 after an extension has run out. One week and three weeks each, with the route drivers crossing and not crossing. That is twelve figures. Show the accounts whose termination rights ripen in each.
> - Every likelihood rating cites the fact it rests on, with the date or article number. "In our experience" is not a basis.
> - For the legal ratings, give the rule in plain words and how it applies to our facts. No case citations needed.
> - Do not recommend an option. The committee chooses. If two options come out at the same level, say what separates them.
>
> The contingency plan and Arthur Yang's cost figures are final for this purpose. Use them as they stand.
>
> **Attached**
>
> - Bargaining_options_draft3.docx
> - LR-07_Strategy_Risk_Standard.pdf
> - Bargaining_log_PM_2026-27.docx
> - Agreement_excerpts_Local52_Local19.pdf
> - Local52_letter_2026-11-19.pdf
> - Stoppage_and_settlement_data.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
