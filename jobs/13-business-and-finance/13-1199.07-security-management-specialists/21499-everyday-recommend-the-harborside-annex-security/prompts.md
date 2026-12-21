# Prompts for: Recommend the Harborside annex security integration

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
> Occupation: Security Management Specialists. Conduct security assessments for organizations, and design security systems and processes. May specialize in areas such as physical security or the safety of employees and facilities.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Provide system design and integration recommendations."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Recommend improvements in security systems or procedures.
> - Perform risk analyses so that appropriate countermeasures can be developed.
> - Design security policies, programs, or practices to ensure adequate security relating to alarm response, access card use, and other security needs.
> - Prepare, maintain, or update security procedures, security system drawings, or related documentation.
> - Prepare documentation for case reports or court proceedings.
> - Develop conceptual designs of security systems.
> - Review design drawings or technical documents for completeness, correctness, or appropriateness.
> - Budget and schedule security design work.
> - Develop or review specifications for design or construction of security systems.
> - Outline system security criteria for pre-bid meetings with clients and companies to ensure comprehensiveness and appropriateness for implementation.
> - Monitor tapes or digital recordings to identify the source of losses.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Providence, RI. When: March 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: formal.
> - Names for anyone who appears: Fatima Burton, Patrick Crabtree, Margaret Cook, Ashley Sorensen, Kathleen Garza, Jonathan Stallworth, Olivia Foster, Laura Long, Roger Bryant. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Security Management Specialists. Conduct security assessments for organizations, and design security systems and processes. May specialize in areas such as physical security or the safety of employees and facilities.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Kathleen Garza, Director, Corporate Security  
> **To:** Fatima Burton, Security Systems Specialist  
> **Date:** Tuesday, March 17, 2026, 8:52 AM  
> **Subject:** FW: Harborside annex: security systems recommendation
>
> Ms. Burton,
>
> Please prepare our system design and integration recommendation for the Harborside annex, in answer to Mr. Stallworth's message below. I need two files by Wednesday, March 25:
>
> 1. A recommendation report in Word, addressed to Mr. Stallworth from Corporate Security.
> 2. A design workbook in Excel, with an opening schedule, a camera schedule, the load on each closet (controllers, power, PoE), the recording and network figures, an integration matrix by event, and equipment totals by model.
>
> Please work to SS-07 and the approved device list. Once Mr. Stallworth has agreed, both files will go to Tockwotton Electronic Systems for pricing, so every opening and camera view must state what stays, what is replaced and what is new. We do not need prices or a work schedule from you.
>
> Ms. Sorensen's survey and sketches, the March 12 meeting notes and Mr. Bryant's network figures are attached.
>
> Kathleen Garza
>
> ---
>
> **From:** Jonathan Stallworth, Director, Supply Chain Facilities  
> **To:** Kathleen Garza  
> **Date:** Monday, March 16, 2026, 4:15 PM  
> **Subject:** Harborside annex: security systems recommendation
>
> Ms. Garza,
>
> Harborside opens on June 1, and I would like to release the security work soon. Before I do, I should be grateful for your department's recommendation on these points:
>
> - how much of the system we inherited with the building can stay;
> - how the building should be tied into the company's access control, video and personnel systems;
> - whether video should be recorded at Harborside or at Promenade Street;
> - what my group and Information Technology must provide.
>
> Ms. Cook's requirements were settled at the March 12 meeting.
>
> Respectfully,  
> Jonathan Stallworth
>
> **Attachments:**
> - Harborside_Security_Survey_2026-03-11.xlsx
> - Harborside_Security_Plan_SK-1_SK-2.pdf
> - Harborside_Planning_Meeting_Notes_2026-03-12.docx
> - RE_Harborside_network_recording_licenses.eml
> - SS-07_Security_Systems_Integration_Standard_Rev6.docx
> - SS-07A_Approved_Device_List_2026-01.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
