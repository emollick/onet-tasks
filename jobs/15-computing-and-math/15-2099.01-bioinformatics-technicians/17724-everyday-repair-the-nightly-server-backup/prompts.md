# Prompts for: Repair the nightly server backup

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
> Occupation: Bioinformatics Technicians. Apply principles and methods of bioinformatics to assist scientists in areas such as pharmaceuticals, medical technology, biotechnology, computational biology, proteomics, computer information science, biology and medical informatics. Apply bioinformatics tools to visualize, analyze, manipulate or interpret molecular data. May build and maintain databases for processing and analyzing genomic or other biological information.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Perform routine system administrative functions, such as troubleshooting, back-ups, or upgrades."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Conduct quality analyses of data inputs and resulting analyses or predictions.
> - Analyze or manipulate bioinformatics data using software packages, statistical applications, or data mining techniques.
> - Document all database changes, modifications, or problems.
> - Monitor database performance and perform any necessary maintenance, upgrades, or repairs.
> - Participate in the preparation of reports or scientific publications.
> - Maintain awareness of new and emerging computational methods and technologies.
> - Test new or updated software or tools and provide feedback to developers.
> - Create data management or error-checking procedures and user manuals.
> - Write computer programs or scripts to be used in querying databases.
> - Develop or maintain applications that process biologically based data into searchable databases for purposes of analysis, calculation, or presentation.
> - Enter or retrieve information from structural databases, protein sequence motif databases, mutation databases, genomic databases or gene expression databases.
> - Develop or apply data mining and machine learning algorithms.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Spokane, WA. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: harried, written between meetings.
> - Names for anyone who appears: Christopher Owens, Heather Kelly, Charles Kealoha, Marvin West, Julie Jensen, Emeka Wright, Ashley Ray, Tammy Munoz, Jack Nichols. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Bioinformatics Technicians. Apply principles and methods of bioinformatics to assist scientists in areas such as pharmaceuticals, medical technology, biotechnology, computational biology, proteomics, computer information science, biology and medical informatics. Apply bioinformatics tools to visualize, analyze, manipulate or interpret molecular data. May build and maintain databases for processing and analyzing genomic or other biological information.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Genomics / IT sync, Tue 11 Aug 2026**
>
> Typed up by Heather between meetings, sorry for the shorthand.  
> There: Heather, Marvin, Julie, Emeka, Jack
>
> - Jack overwrote a sample sheet last Wednesday and asked for the copy from the night before. The newest copy anywhere is 24 July. So hangman has had no backup since the server move, and nobody got an alert. Jack is redoing the sheet by hand.
> - Emeka: the NextSeq 2000 does two runs a week from now on, same size as the finished ones so far. Everything else together adds about 150 GB a week to the NAS.
> - Julie: IT-014 rev 3 is in force and hangman has to meet it starting this week. She also wants to know if it all fits on palouse.
> - Marvin has the server Thursday at 5 pm. He has root, so he installs. He wants finished files, nothing left to fill in.
>
> **ACTION (you), by end of day Wednesday:** get the nightly backup on hangman working again and up to IT-014 rev 3.
>
> Please hand over:
>
> 1. The complete files, ready to drop in: `backup_hangman.sh`, `backup_hangman.conf`, `backup_hangman.exclude` and the full root crontab. Same names as now. If it needs anything else on the server, include that too.
> 2. An install note for Marvin, Word, two pages at most. What was broken, what he does on Thursday and in what order (including clearing up whatever the failed nights left behind), and how he checks the first night and does the restore test. At the bottom put the answer for Julie: does it fit, and roughly when do we get down to 10% free.
>
> Marvin pulled everything off the server this morning: the script, its config and exclude list, root's crontab, the log, and a snapshot of disks and folders. His email from the move and the standard are in there too. You won't have a login on hangman before Thursday, so try what you can on dummy folders at your end.
>
> Heather
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
