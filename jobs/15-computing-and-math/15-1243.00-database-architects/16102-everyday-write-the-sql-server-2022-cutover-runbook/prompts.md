# Prompts for: Write the SQL Server 2022 cutover runbook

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
> "Plan and install upgrades of database management system software to enhance database performance."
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
> - Identify, evaluate and recommend hardware or software technologies to achieve desired database performance.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Boston, MA. When: July 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Arjun Murray, Melissa Morrison, Linda King, Tammy Drummond, Darnell Daniels, Carmen Thibodeaux, Joe Yoshida, Debra Mills, Justin Hudson. Email addresses use the employer's own invented domain.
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

> **From:** Carmen Thibodeaux  
> **Sent:** Tuesday, June 30, 2026 9:24 AM  
> **Subject:** FW: CHG-20418, SQL04 upgrade, slot confirmed
>
> Good morning!
>
> We got the weekend we wanted (Debra's note is below), so it's time for the runbook. Would you write it, along with the scripts?
>
> This moves our six production databases off SPC-SQL04, on SQL Server 2016, and onto SPC-SQL11, on 2022. The method is the one Arjun rehearsed on Saturday, and we're staying with it. He'll be at the keyboard on the night, and I'd like him to be able to run the whole thing from your document, from configuring the new server this week through to reopening, or going back if we have to.
>
> Please send me:
>
> - the runbook, as a Word document
> - a zip of the T-SQL scripts it calls: SQL11 setup, the cutover, and the rollback. Anything that has to be exported live from SQL04, like password hashes and job definitions, can be a script that generates it.
>
> Monday, July 6 at noon would be perfect. That gives me time to read it before CAB.
>
> Attached are Arjun's inventory of SQL04 and his rehearsal log, the assessment output, Darnell's build sheet for SQL11, Justin's list of connections and tests, and our upgrade standard.
>
> Thank you so much. The order desk has waited a long time for a faster server, and I'm really glad you're on this one.
>
> Carmen
>
> ---------- Forwarded message ----------  
> **From:** Debra Mills  
> **Sent:** Monday, June 29, 2026 4:10 PM  
> **To:** Carmen Thibodeaux  
> **Cc:** Tammy Drummond  
> **Subject:** CHG-20418, SQL04 upgrade, slot confirmed
>
> Hi Carmen,
>
> Your window is Saturday, July 11, 7:00 PM to Sunday, July 12, 6:00 AM. Tammy confirmed that the last Saturday truck is checked in by 6:15 PM, and that the Sunday crew starts picking Monday's loads at 6:00 AM, so everything has to be up by then.
>
> CAB meets Tuesday, July 7 at 10:00. Please have the runbook and scripts attached to the change by then.
>
> Good luck, and thank you for planning this one so carefully!
>
> Debra
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
