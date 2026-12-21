# Prompts for: Order supportive services for five neurology patients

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
> Occupation: Neurologists. Diagnose, manage, and treat disorders and diseases of the brain, spinal cord, and peripheral nerves, with a primarily nonsurgical focus.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Order supportive care services, such as physical therapy, specialized nursing care, and social services."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Order or interpret results of laboratory analyses of patients' blood or cerebrospinal fluid.
> - Diagnose neurological conditions based on interpretation of examination findings, histories, or test results.
> - Develop treatment plans based on diagnoses and on evaluation of factors, such as age and general health, or procedural risks and costs.
> - Prepare, maintain, or review records that include patients' histories, neurological examination findings, treatment plans, or outcomes.
> - Interpret the results of neuroimaging studies, such as Magnetic Resonance Imaging (MRI), Single Photon Emission Computed Tomography (SPECT), and Positron Emission Tomography (PET) scans.
> - Refer patients to other health care practitioners as necessary.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Amarillo, TX. When: October 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Emily Medina, Theresa Gonzalez, Karen Parker, Beverly Stallworth, Latoya Weber, Jeffrey James, Brandon King, Jean Sandoval, Piotr Ramirez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Neurologists. Diagnose, manage, and treat disorders and diseases of the brain, spinal cord, and peripheral nerves, with a primarily nonsurgical focus.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WORK ORDER NEU-26-10417**
>
> **Queue:** Faculty Neurology Clinic / Physician Orders  
> **Opened:** Friday, October 16, 2026, 8:10 am  
> **Requested by:** Karen Parker, RN, Nurse Coordinator (kparker@caprockplainshsc.org)  
> **Assigned to:** Jean Sandoval, MD  
> **Due:** Tuesday, October 20, 2026, 12:00 noon  
> **Subject:** Supportive services orders, team conference of October 15
>
> Dr. Sandoval:
>
> Supportive services orders are requested for the five patients reviewed at yesterday's team conference: Beverly Stallworth, Theresa Gonzalez, Jeffrey James, Brandon King and Emily Medina.
>
> Please complete one Supportive Services Order (form NEU-214) for each patient, covering therapy, nursing, aide, social services and any other supportive care you wish to order. For patients who will have home health, please also complete the certification section. Mr. James's agency needs his revised orders for the rest of the present certification period and his orders for the period that follows; both may go on one form.
>
> Please return a single Word document (.docx) containing the five completed forms, in conference order, ready for your signature. Leave the signature and date lines blank; you will sign when the forms are printed. The instruction page need not be included.
>
> I will transmit the signed forms to the agencies and programs, and Ms. Weber will receive a copy of each. The agencies act on the form as written, so each one should stand on its own.
>
> Attached:
>
> - Clinic_Notes_Sandoval_Oct2026.pdf: your most recent visit note for each patient
> - Team_Conference_Record_2026-10-15.docx
> - Outside_Records_Gonzalez_James.pdf: rehabilitation discharge summary and home health progress report
> - Coverage_and_Service_Directory.xlsx: coverage, active services and our provider directory
> - NEU-214_Supportive_Services_Order.docx: blank form with instructions
>
> Respectfully,  
> Karen Parker, RN  
> Faculty Neurology Clinic, Caprock Plains Health Sciences Center
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
