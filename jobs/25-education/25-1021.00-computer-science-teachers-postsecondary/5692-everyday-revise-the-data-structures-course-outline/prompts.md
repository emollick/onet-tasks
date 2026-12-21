# Prompts for: Revise the Data Structures course outline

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
> Occupation: Computer Science Teachers, Postsecondary. Teach courses in computer science. May specialize in a field of computer science, such as the design and function of computers or operations and research analysis. Includes both teachers primarily engaged in teaching and those who do a combination of teaching and research.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Plan, evaluate, and revise curricula, course content, and course materials and methods of instruction."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare course materials, such as syllabi, homework assignments, and handouts.
> - Evaluate and grade students' class work, laboratory work, assignments, and papers.
> - Maintain student attendance records, grades, and other required records.
> - Develop and maintain Web sites for online courses.
> - Select and obtain materials and supplies, such as textbooks and laboratory equipment.
> - Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.
> - Write grant proposals to procure external research funding.
> - Compile bibliographies of specialized materials for outside reading assignments.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Enid, OK. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: plain and specific.
> - Names for anyone who appears: Jordan Jimenez, Amy Hollis, Linda Powell, Stephen Park, Steven Adams, Adam Dubois, Charlotte Dean, Melissa Cole, Robert Moore. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Science Teachers, Postsecondary. Teach courses in computer science. May specialize in a field of computer science, such as the design and function of computers or operations and research analysis. Includes both teachers primarily engaged in teaching and those who do a combination of teaching and research.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Linda Powell <lpowell@chisholmplains.edu>  
> **To:** Jordan Jimenez <jjimenez@chisholmplains.edu>  
> **Date:** Monday, August 10, 2026, 8:42 a.m.  
> **Subject:** CSC 2313 revision for the curriculum committee
>
> Jordan,
>
> It's time to write up the CSC 2313 Data Structures revision we agreed on in May. I want it in front of the curriculum committee for a Spring 2027 start. Their deadline is Friday, August 21, and I need a day to read it and sign, so please get it to me by Wednesday, August 19.
>
> I need two Word documents:
>
> 1. The proposed Master Course Outline for CSC 2313, complete, with every section the current standards call for. Hollis, Dubois, Adams and Dean will all teach from it, so the unit plan has to be specific enough for four people in Enid, in Woodward and online to run the same course.
> 2. UCC Form 2, filled in. Leave the signatures and signature dates blank.
>
> The May minutes have what the faculty decided. Hours, topics, labs, methods and outcome wording beyond that are your call as course lead. Base them on the spring final, the hours log, and Stephen's note about what his students are missing when they reach CSC 3313. The outcome results still have to be worked out from the score file, and the form asks for them.
>
> The committee reads the form first and the outline second. Robert Moore will check that the hours and weights add up and that the two documents agree.
>
> You don't need to write a syllabus, the labs themselves or exam questions. Those come after the vote.
>
> Attached:
>
> - CSC2313_Master_Course_Outline_2021.docx (current outline)
> - CSC2313_Common_Final_SP26.xlsx
> - CSC2313_Hours_Log_SP26.xlsx
> - CS_Faculty_Minutes_2026-05-14.docx
> - Park_CSC3313_entry_skills.eml
> - CSC1313_Master_Course_Outline_2025.pdf
> - UCC_Outline_Standards_2025-27.pdf
> - UCC_Form2_Course_Change_Request.docx
>
> Thanks,  
> Linda
>
> Linda Powell  
> Chair, Computer Science  
> Chisholm Plains University, Enid Campus
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
