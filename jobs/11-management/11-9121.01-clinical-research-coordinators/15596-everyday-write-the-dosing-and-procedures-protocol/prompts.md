# Prompts for: Write the dosing and procedures protocol sections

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
> Occupation: Clinical Research Coordinators. Plan, direct, or coordinate clinical research projects. Direct the activities of workers engaged in clinical research projects to ensure compliance with protocols and overall clinical objectives. May evaluate and analyze clinical data.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Participate in the development of study protocols including guidelines for administration or data collection procedures."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Schedule subjects for appointments, procedures, or inpatient stays as required by study protocols.
> - Prepare study-related documentation, such as protocol worksheets, procedural manuals, adverse event reports, institutional review board documents, or progress reports.
> - Maintain required records of study activity including case report forms, drug dispensation records, or regulatory forms.
> - Identify protocol problems, inform investigators of problems, or assist in problem resolution efforts, such as protocol revisions.
> - Review proposed study protocols to evaluate factors such as sample collection processes, data management plans, or potential subject risks.
> - Collaborate with investigators to prepare presentations or reports of clinical study procedures, results, and conclusions.
> - Track enrollment status of subjects and document dropout information such as dropout causes and subject contact efforts.
> - Code, evaluate, or interpret collected study data.
> - Maintain contact with sponsors to schedule and coordinate site visits or to answer questions about issues such as incomplete data.
> - Order drugs or devices necessary for study completion.
> - Communicate with laboratories or investigators regarding laboratory findings.
> - Develop advertising and other informational materials to be used in subject recruitment.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Chicago, IL. When: September 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: warm.
> - Names for anyone who appears: Albert Okafor, Gloria Ross, Cheyenne Jackson, Zachary Rojas, Monique Moreno, Dylan Rodriguez, Kathleen Nichols, Justin Bradley, Wanda Torres. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Clinical Research Coordinators. Plan, direct, or coordinate clinical research projects. Direct the activities of workers engaged in clinical research projects to ensure compliance with protocols and overall clinical objectives. May evaluate and analyze clinical data.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Gloria Ross <gross@northbranchsportsmed.com>  
> **To:** Dylan Rodriguez <drodriguez@northbranchsportsmed.com>  
> **Date:** Monday, September 14, 2026, 8:34 AM  
> **Subject:** PACE-Fe protocol: Sections 6 and 7 are yours
>
> Good morning Dylan,
>
> Welcome back! We missed you at Wednesday's design meeting, but it went really well and PACE-Fe is finally taking shape.
>
> Dr. Okafor has drafted most of the protocol and left the two sections you know best. Could you write Section 6 (Study Intervention) and Section 7 (Study Procedures and Assessments), straight into his Word file? The headings are already there from our template. Please write them in full, as final protocol text, including the Schedule of Activities table and the blood volumes. The test I always use is whether someone covering for you could run a visit correctly from what's on the page.
>
> Everything we decided is in Kathleen's notes, plus Friday's email between Justin and Dr. Okafor, which settles the Week 12 timing. I've also attached the lab's directory, Zachary's supply sheet for the tablets, Cheyenne's treadmill SOP and our measures library. The library covers all our studies, so just pull what PACE-Fe uses.
>
> Please leave everyone else's sections as they are, apart from the version number, date and history on the front. Save it as v0.4 and send me the one Word document by end of day Thursday. I'll read it Friday, then it goes to Dr. Okafor and the team, and on to the IRB on October 5.
>
> Thank you so much for taking this on. The team is lucky to have you writing this part, and I'm looking forward to reading it.
>
> Warmly,  
> Gloria
>
> Gloria Ross  
> Director of Clinical Research  
> North Branch Sports Medicine, Chicago
>
> Attachments:
> - PACE-Fe_Protocol_v0.3.docx
> - PACE-Fe_design_meeting_notes_2026-09-09.docx
> - RE_PACE-Fe_Week_12_window_and_timing.eml
> - Lab_test_directory_and_hepcidin_instructions.pdf
> - PACE-Fe_product_supply_sheet.pdf
> - SOP_PL-07_Graded_Treadmill_Test_v4.pdf
> - NBSM_outcome_measures_library.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
