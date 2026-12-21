# Prompts for: Write a shared SQL homework and key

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
> "Prepare course materials, such as syllabi, homework assignments, and handouts."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Evaluate and grade students' class work, laboratory work, assignments, and papers.
> - Maintain student attendance records, grades, and other required records.
> - Plan, evaluate, and revise curricula, course content, and course materials and methods of instruction.
> - Develop and maintain Web sites for online courses.
> - Select and obtain materials and supplies, such as textbooks and laboratory equipment.
> - Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.
> - Write grant proposals to procure external research funding.
> - Compile bibliographies of specialized materials for outside reading assignments.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Richmond, VA. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: exacting.
> - Names for anyone who appears: Carl Sims, Noah Daniels, Rebecca Mendoza, Anthony Perez, Marilyn Carter, Henry West, Nicole Arnold, Thomas Walker, Stephanie Mills. Email addresses use the employer's own invented domain.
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

> **#csc240-fall26**  
> Wednesday, August 19, 2026
>
> **Rebecca Mendoza** 9:12 AM  
> @Noah Daniels Homework 3 is yours. HW1 and HW2 are locked. All three sections run this one, so it has to be right before it goes on the course page. I need it by noon Friday.
>
> **Rebecca Mendoza** 9:14 AM  
> Three files:
> 1. `HW3_Fall2026.docx`, the student handout. Same layout as HW2.
> 2. `HW3_Fall2026_Key.docx`, the instructor key. Same layout as the HW2 key, with a model answer for anything written.
> 3. `HW3_Fall2026_Key.sql`, every key query in problem order. It runs top to bottom on `clinic_fall2026.db` with no errors.
>
> **Rebecca Mendoza** 9:17 AM  
> The blueprint sets the eight slots and the points. Do not change either. The second tab has the rules for all homework. Read it before you write anything.
>
> **Rebecca Mendoza** 9:19 AM  
> Last fall's HW3 is going around with answers, so I want new questions, not old ones with a new month in them. The one exception is the no-show rate. Anthony Perez's group reports it and I want students to see it. Use the 2026 data and keep his definition. It's in the data dictionary.
>
> **Thomas Walker** 9:26 AM  
> My section only meets Wednesdays. Same due date for us?
>
> **Rebecca Mendoza** 9:28 AM  
> Same date for everyone. It's in the syllabus. Section 90 gets subqueries on September 30, so the order of the problems matters. Nothing before slot 5 should need one.
>
> **Noah Daniels** 9:31 AM  
> Got it. Do you want part points in the key?
>
> **Rebecca Mendoza** 9:33 AM  
> Only where a problem has parts, the way HW2 does it. No separate rubric.
>
> **Rebecca Mendoza** 9:35 AM  
> And run every query. I don't want a row count in the handout that the database doesn't give.
>
> *Files: CSC240_Syllabus_Fall2026.docx, HW2_Fall2026.docx, HW2_Fall2026_Key.docx, HW3_Blueprint_Fall2026.xlsx, HW3_Fall2025.pdf, clinic_data_dictionary.pdf, clinic_fall2026.db, clinic_fall2026.sql*
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
