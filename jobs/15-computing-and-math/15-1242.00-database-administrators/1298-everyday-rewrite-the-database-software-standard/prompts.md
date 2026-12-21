# Prompts for: Rewrite the database software standard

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
> Occupation: Database Administrators. Administer, test, and implement computer databases, applying knowledge of database management systems. Coordinate changes to computer databases. Identify, investigate, and resolve database performance issues, database capacity, and database scalability. May plan, coordinate, and implement security measures to safeguard computer databases.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop standards and guidelines for the use and acquisition of software and to protect vulnerable information."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Plan, coordinate, and implement security measures to safeguard information in computer files against accidental or unauthorized damage, modification or disclosure.
> - Plan and install upgrades of database management system software to enhance database performance.
> - Specify users and user access levels for each segment of database.
> - Test changes to database applications or systems.
> - Test programs or databases, correct errors, and make necessary modifications.
> - Develop data models describing data elements and how they are used, following procedures and using pen, template, or computer software.
> - Select and enter codes to monitor database performance and to create production databases.
> - Identify, evaluate and recommend hardware or software technologies to achieve desired database performance.
> - Review procedures in database management system manuals to make changes to database.
> - Identify and evaluate industry trends in database systems to serve as a source of information and advice for upper management.
> - Review workflow charts developed by programmer analyst to understand tasks computer will perform, such as updating records.
> - Revise company definition of data as defined in data dictionary.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Bridgeport, CT. When: December 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: harried, written between meetings.
> - Names for anyone who appears: Charlotte Barnes, Clyde Gardner, Agnieszka Bishop, Ronald Stewart, Kavita Thibodeaux, David Boudreaux, Elijah Howard, Thomas Dominguez, Steven Myers. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Database Administrators. Administer, test, and implement computer databases, applying knowledge of database management systems. Coordinate changes to computer databases. Identify, investigate, and resolve database performance issues, database capacity, and database scalability. May plan, coordinate, and implement security measures to safeguard computer databases.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **REQ0061874** | Priority 2 | Opened Tue 12/08/2026 10:42 AM  
> **From:** Ronald Stewart, Director, Data Platforms  
> **Assigned to:** Database Services, DBA queue  
> **Needed by:** Tue 12/15/2026, noon  
> **Subject:** Database Software Standard v3.0 and gap list for the committee
>
> In back-to-backs all day, so this is quick. I need two things for the Technology Governance Committee on the 17th. Steven chairs and wants to approve them there, not discuss wording.
>
> 1. **DBS-ST-03 v3.0, Word.** The full standard, ready to approve. Start from v2.1 and keep its section order and numbering. Work in the committee's decisions from Nov 19, the audit's agreed actions and the comments Clyde collected. Appendix A is the approved list: every product and version we run, plus SQL Server 2025, with status and any limits on edition or use, and the tools too. Appendix B is Kavita's request form. Mark it draft for approval, effective Feb 1, 2027. It goes on the intranet and to vendors, so no server names and no audit detail in it.
>
> 2. **Gap list, Excel.** Everything we have today that v3.0 says must change. One line per database or tool: what it is, owning team, what's wrong, the v3.0 clause, what has to happen, close-by date. Where something has more than one problem, show them all with their dates and sort on the earliest. The teams will work from this, so be specific about the fix.
>
> Store managers and app owners have to follow the standard without calling us, so write it plainly. "Should" got us into trouble last time. If it's a rule, say so.
>
> Attached: v2.1, the Nov 19 minutes, audit report, data classification standard, Clyde's email, inventory and lifecycle register. Inventory is current as of Dec 1, use it as is.
>
> Going back in. Thanks.
>
> Ronald
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
