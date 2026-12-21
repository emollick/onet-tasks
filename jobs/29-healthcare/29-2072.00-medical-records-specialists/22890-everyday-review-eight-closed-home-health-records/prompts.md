# Prompts for: Review eight closed home health records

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
> Occupation: Medical Records Specialists. Compile, process, and maintain medical records of hospital and clinic patients in a manner consistent with medical, administrative, ethical, legal, and regulatory requirements of the healthcare system. Classify medical and healthcare concepts, including diagnosis, procedures, medical services, and equipment, into the healthcare industry's numerical coding system. Includes medical coders.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review records for completeness, accuracy, and compliance with regulations."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Release information to persons or agencies according to regulations.
> - Enter data, such as demographic characteristics, history and extent of disease, diagnostic procedures, or treatment into computer.
> - Maintain or operate a variety of health record indexes or storage and retrieval systems to collect, classify, store, or analyze information.
> - Process patient admission or discharge documents.
> - Compile and maintain patients' medical records to document condition and treatment and to provide data for research or cost control and care improvement efforts.
> - Identify, compile, abstract, and code patient data, using standard classification systems.
> - Assign the patient to diagnosis-related groups (DRGs), using appropriate computer software.
> - Process and prepare business or government forms.
> - Consult classification manuals to locate information about disease processes.
> - Transcribe medical reports.
> - Schedule medical appointments for patients.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Philadelphia, PA. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: formal.
> - Names for anyone who appears: Keisha Spencer, Gloria Washington, Cynthia Lewis, Earl Valdez, Aaron Stewart, Joseph Zhou, Jacqueline Lawson, Liam Harper, Elizabeth Tran. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Medical Records Specialists. Compile, process, and maintain medical records of hospital and clinic patients in a manner consistent with medical, administrative, ethical, legal, and regulatory requirements of the healthcare system. Classify medical and healthcare concepts, including diagnosis, procedures, medical services, and equipment, into the healthcare industry's numerical coding system. Includes medical coders.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **To:** Health Records Specialist, Clinical Records  
> **From:** Gloria Washington  
> **Date:** Friday, September 18, 2026  
> **Re:** August closed record review, Olney Team
>
> I transfer to Hospice Records on Monday, and the August closed record review for the Olney Team passes to you. I have drawn the sample and printed the records. The review itself has not been started.
>
> Please review the eight records against policy HR-14 and complete the following:
>
> 1. **The review tool, HR-14A (Excel).** Score every element for every record. Enter each finding in the Deficiency Log with its batch page, the person responsible, the disposition and the claim hold. The Summary sheet calculates from your entries.
> 2. **Correction requests, form HR-14B (Word).** Prepare one form for each person who has something to correct, all in a single Word file with each form starting on a new page. Date them September 25, 2026. They will be sent that day, so they should be ready to issue.
>
> Both files go to Cynthia Lewis, Director of Quality and Clinical Records, by Friday, September 25. She takes the results to the QAPI committee on September 29, and Billing will use the claim hold column to decide which final claims to release.
>
> The files are in the inputs folder:
>
> - `Closed_Record_Batch_CR-2026-08-OLN.pdf`: the eight records, bookmarked by MRN and document
> - `HR-14_Closed_Record_Review_Policy.docx`: standards, scoring, dispositions and routing
> - `HR-14A_Review_Tool_Aug2026_Olney.xlsx`: the blank tool, with the sample already listed
> - `HR-14B_Correction_Request_Form.docx`: the blank form
> - `OASIS_Validation_Report_Olney_2026-05-01_to_2026-09-16.csv`: submission results for the whole team, needed for element 22
>
> The print is complete as of September 17. If a document is not in the batch, it is not in the record.
>
> Thank you for taking this on.
>
> Gloria Washington  
> Senior Health Records Specialist  
> gwashington@frankfordcreekvna.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
