# Prompts for: Write the Night Lamp edition grant proposal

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
> Occupation: English Language and Literature Teachers, Postsecondary. Teach courses in English language and literature, including linguistics and comparative literature. Includes both teachers primarily engaged in teaching and those who do a combination of teaching and research.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write grant proposals to procure external research funding."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Evaluate and grade students' class work, assignments, and papers.
> - Prepare course materials, such as syllabi, homework assignments, and handouts.
> - Maintain student attendance records, grades, and other required records.
> - Plan, evaluate, and revise curricula, course content, course materials, and methods of instruction.
> - Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.
> - Schedule courses.
> - Write letters of recommendation for students.
> - Select and obtain materials and supplies, such as textbooks.
> - Compile bibliographies of specialized materials for outside reading assignments.
> - Write original literary pieces.
> - Review manuscripts for publication in professional journals.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Worcester, MA. When: March 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: harried, written between meetings.
> - Names for anyone who appears: Winona Ray, Nicholas Rojas, Jerry Drummond, Delia Gardner, Andre Brooks, Thomas Garcia, Frances Lewis, Roy Nelson, Brenda Sanders. Email addresses use the employer's own invented domain.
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

> You work in this occupation: English Language and Literature Teachers, Postsecondary. Teach courses in English language and literature, including linguistics and comparative literature. Includes both teachers primarily engaged in teaching and those who do a combination of teaching and research.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Tatnuck College of Health Professions | WorkDesk**  
> **Ticket:** SP-26-031-04  
> **Opened:** Tue, March 17, 2026, 10:52 a.m.  
> **Requester:** Winona Ray, Humanities and Writing  
> **Assigned to:** Nicholas Rojas, Humanities and Writing  
> **Cc:** Brenda Sanders (Sponsored Programs), Delia Gardner (Library)  
> **Priority:** High  
> **Due:** Wed, March 25, 2026  
> **Subject:** Lathrop-Hale application, full draft
>
> Nick,
>
> Between two accreditation meetings, so this is quick. Please write the Lathrop-Hale application for the Night Lamp edition. All of it, ready to submit, not a sketch. I'll read it on the 25th and Brenda has to have it on the 27th.
>
> Two files:
>
> 1. The proposal, in Word: title and abstract, narrative, work schedule, bibliography, budget justification. Their order, their headings, their limits.
> 2. Their budget form, filled in, in Excel.
>
> Everything is attached. My notes have what we agreed on scope, people, costs and timetable. Delia's inventory is current, so take item and page counts from there. Brenda's sheet has the salary and fringe rates and the cost share Jerry signed off. There's also the Millbrook quote, Thomas Garcia's email about the two evenings, and your own sample transcriptions.
>
> Please use the transcriptions. The panel is mostly literature people plus one board member who isn't, and they all need to hear these women by page one. My notes are a heap, so don't follow their order, and argue it better than I have.
>
> Brenda is doing the cover data, CVs and letters in the portal. You don't need to touch those.
>
> I'm in meetings until Thursday at least. I think it's all there.
>
> W.
>
> **Attachments (8):**  
> LHF_HRG_Guidelines_2026.pdf  
> LHF_HRG_Budget_Form_2026.xlsx  
> Night_Lamp_Working_Notes_WR.docx  
> TC-SC004_Item_Inventory.xlsx  
> Sample_Transcriptions_TC-SC004.docx  
> OSP_Rate_Sheet_SP-26-031.pdf  
> Millbrook_Imaging_Quote_MQ-2618.pdf  
> Garcia_WHHS_In-Kind_2026-03-11.eml
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
