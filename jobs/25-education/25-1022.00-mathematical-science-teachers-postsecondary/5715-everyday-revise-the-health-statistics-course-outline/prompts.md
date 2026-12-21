# Prompts for: Revise the health statistics course outline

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
> Occupation: Mathematical Science Teachers, Postsecondary. Teach courses pertaining to mathematical concepts, statistics, and actuarial science and to the application of original and standardized mathematical techniques in solving specific problems and situations. Includes both teachers primarily engaged in teaching and those who do a combination of teaching and research.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Plan, evaluate, and revise curricula, course content, and course materials and methods of instruction."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Evaluate and grade students' class work, assignments, and papers.
> - Maintain student attendance records, grades, and other required records.
> - Prepare course materials, such as syllabi, homework assignments, and handouts.
> - Select and obtain materials and supplies, such as textbooks.
> - Conduct research in a particular field of knowledge and publish findings in books, professional journals, or electronic media.
> - Develop department and course schedules.
> - Write grant proposals to procure external research funding.
> - Compile bibliographies of specialized materials for outside reading assignments.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Spokane, WA. When: December 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Homer Guzman, Jeremy Jordan, Ethan Duncan, Denise Moretti, Rosa Crawford, David Walker, Glenda Crabtree, Karen Burton, Christine Patel. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mathematical Science Teachers, Postsecondary. Teach courses pertaining to mathematical concepts, statistics, and actuarial science and to the application of original and standardized mathematical techniques in solving specific problems and situations. Includes both teachers primarily engaged in teaching and those who do a combination of teaching and research.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **LATAH RIDGE HEALTH: SERVICE PORTAL**  
> **College of Health Sciences, Academic Affairs, Spokane, WA**
>
> **Work order:** AA-2026-04417  
> **Category:** Curriculum / Course revision  
> **Opened:** Tuesday, December 15, 2026  
> **Requested by:** Denise Moretti, Associate Dean, Curriculum and Assessment (denise.moretti@latahridgehealth.org)  
> **Assigned to:** Christine Patel, Mathematics and Sciences, course lead for STAT 207  
> **Due:** Wednesday, January 6, 2027  
> **Subject:** Three-year revision of the STAT 207 master course outline
>
> **Description**
>
> Professor Patel,
>
> STAT 207, Statistics for Health Professions, is due for its three-year revision. Please prepare the revised master course outline on Form CC-12, with sections 1 through 9 complete and section 10 left blank for signatures.
>
> The revision should carry out what was agreed with Nursing and Medical Laboratory Science on November 18. It should also respond to the 2026 common final results and to this fall's pacing log. The minutes leave the division of the remaining class time to you, as well as the new outcomes, the methods of instruction and the blueprint for the common final. The outline must meet the Committee's 2026-27 standards.
>
> The Curriculum Committee, chaired by Glenda Crabtree, will vote on the outline at its January 21 meeting. After approval, all section instructors will teach from it, including any who are new to the course.
>
> Please attach one Word document (.docx) to this work order, named STAT207_MCO_2027. No separate cover memo is needed.
>
> Thank you,  
> Denise Moretti
>
> **Attachments**
>
> 1. STAT207_MCO_approved_2023-11-16.docx
> 2. Form_CC-12_Master_Course_Outline.docx
> 3. Curriculum_Committee_Standards_2026-27.pdf
> 4. STAT207_Service_Course_Review_Minutes_2026-11-18.docx
> 5. STAT207_Common_Final_Results_2026.xlsx
> 6. STAT207_Pacing_Log_Fall_2026.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
