# Prompts for: Revise the budget plan recalculation function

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
> Occupation: Database Architects. Design strategies for enterprise databases, data warehouse systems, and multidimensional networks. Set standards for database operations, programming, query processes, and security. Model, design, and construct large relational databases or data warehouses. Create and optimize data models for warehouse infrastructure and workflow. Integrate new systems with existing warehouse structure and refine system performance and functionality.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop or maintain archived procedures, procedural codes, or queries for applications."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop and document database architectures.
> - Develop database architectural strategies at the modeling, design and implementation stages to address business or industry requirements.
> - Design databases to support business applications, ensuring system scalability, security, performance, and reliability.
> - Develop data models for applications, metadata tables, views or related database structures.
> - Design database applications, such as interfaces, data transfer mechanisms, global temporary tables, data partitions, and function-based indexes to enable efficient access of the generic database structure.
> - Develop methods for integrating different products so they work properly together, such as customizing commercial databases to fit specific needs.
> - Document and communicate database schemas, using accepted notations.
> - Develop data model describing data elements and their use, following procedures and using pen, template or computer software.
> - Identify and evaluate industry trends in database systems to serve as a source of information and advice for upper management.
> - Set up database clusters, backup, or recovery processes.
> - Develop load-balancing processes to eliminate down time for backup processes.
> - Plan and install upgrades of database management system software to enhance database performance.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Bangor, ME. When: June 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Debra Yoshida, Kavita Li, Kimberly Roberts, Jeffrey Morrison, Bruce Phillips, Richard Berry, Patricia Perkins, Omar Carter, Clyde Harrison. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Database Architects. Design strategies for enterprise databases, data warehouse systems, and multidimensional networks. Set standards for database operations, programming, query processes, and security. Model, design, and construct large relational databases or data warehouses. Create and optimize data models for warehouse infrastructure and workflow. Integrate new systems with existing warehouse structure and refine system performance and functionality.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Kavita Li, Director of Customer Accounts, Sebec Valley Oil & Propane Co.  
> **To:** Database Services, Norumbega Systems Group, Bangor (database.services@norumbegasystems.com)  
> **Cc:** Debra Yoshida, Norumbega Systems Group; Richard Berry, Sebec Valley  
> **Date:** Tuesday, June 9, 2026  
> **Subject:** CR-2026-041: budget plan recalculation function for the 2026-27 season
>
> Good morning,
>
> Under our support agreement, I am writing to request a revision to the database function that recalculates our customers' budget plan payments each June, fuelops.budget_plan_recalc.
>
> Our rules have changed considerably for the coming season, and the approved rules are attached. The function has had only its prices updated for several years. It also clears reviews our branches have already approved, which caused some embarrassment with customers last June, and it has become too slow for the Budget Review screen. Mr. Berry's note sets out what the screen and the nightly job expect, including two new options for looking at a single account.
>
> Please provide the following:
>
> 1. The deployment script for the revised function, CR-2026-041_budget_plan_recalc.sql, ready for Mr. Berry to run in test and then in production. It should meet our change standard.
> 2. The list the function returns for plan year 2026, all branches, when run against the attached test copy, as CR-2026-041_test_results.csv with a header row. The branch managers will check it against their own figures before we approve the change.
>
> Attached are the table definitions, the current function, the test data, the 2026-27 rules, Mr. Berry's interface note and our change standard. The database is PostgreSQL 16.
>
> We would be grateful to have both files by the end of the day on Friday, June 12. Customer letters are to be printed on June 22, and the first payment falls due on July 15.
>
> Thank you for your assistance.
>
> Yours sincerely,
>
> Kavita Li  
> Director of Customer Accounts  
> Sebec Valley Oil & Propane Co.  
> Dover-Foxcroft, Maine
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
