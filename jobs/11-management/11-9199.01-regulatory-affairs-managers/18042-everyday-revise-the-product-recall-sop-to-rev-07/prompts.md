# Prompts for: Revise the product recall SOP to Rev 07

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
> Occupation: Regulatory Affairs Managers. Plan, direct, or coordinate production activities of an organization to ensure compliance with regulations and standard operating procedures.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop and maintain standard operating procedures or local working practices."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop regulatory strategies and implementation plans for the preparation and submission of new products.
> - Review all regulatory agency submission materials to ensure timeliness, accuracy, comprehensiveness, or compliance with regulatory standards.
> - Provide responses to regulatory agencies regarding product information or issues.
> - Maintain current knowledge of relevant regulations, including proposed and final rules.
> - Review materials such as marketing literature or user manuals to ensure that regulatory agency requirements are met.
> - Establish procedures or systems for publishing document submissions in hardcopy or electronic formats.
> - Establish regulatory priorities or budgets and allocate resources and workloads.
> - Monitor regulatory affairs activities to ensure their alignment with corporate sustainability or green initiatives.
> - Monitor emerging trends regarding industry regulations to determine potential impacts on organizational processes.
> - Monitor regulatory affairs trends related to environmental issues.
> - Evaluate regulatory affairs aspects that are specifically green, such as the use of toxic substances in packaging, carbon footprinting issues, or green policy implementation.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Little Rock, AR. When: May 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: exacting.
> - Names for anyone who appears: Isabella Garrett, Leticia Cox, Julia Willis, Nicole Howard, Shirley Hayes, Jonathan McDonald, Lucas Hanson, Alexis Matthews, Betty Guzman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Regulatory Affairs Managers. Plan, direct, or coordinate production activities of an organization to ensure compliance with regulations and standard operating procedures.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Document Control work order DC-2026-0288**
>
> **Opened:** Monday, May 11, 2026  
> **Requested by:** Leticia Cox, Supervisor, Document Control  
> **Assigned to:** Regulatory Affairs Manager, Little Rock  
> **For approval by:** Isabella Garrett, Julia Willis, Nicole Howard  
> **Due:** Friday, May 15, 2026, 3:00 p.m.  
> **DCR number issued:** DCR-26-031
>
> RA-SOP-014, Product in Commerce: Assessment, Agency Notification and Recall, is due for periodic review on June 12. Revise it from Rev 06 to Rev 07 and send me the full revision package required by RA-SOP-001 Rev 09:
>
> 1. the clean Rev 07 (.docx)
> 2. the marked Rev 07, tracked changes against Rev 06 (.docx)
> 3. the completed Document Change Request (.docx), on the attached form
>
> Requirements:
>
> - Rev 07 takes in every accepted request on the change log, the Recall Committee's decisions of April 28, and the SOP corrective actions from mock recall MR-2026-01.
> - Pine Bluff must be fully covered by this SOP on the day Rev 07 takes effect. Regulatory Affairs is to write the FDA steps. They have not been drafted anywhere else.
> - Attachments A, B and C are part of the SOP and are revised with it.
> - The approvers sign what you send. Do not leave drafting notes, placeholders or queries in the clean copy.
> - Last approval is due Thursday, May 21. Work out the training period, effective date and next review date from RA-SOP-001 and put them in the header and on the DCR.
> - Leave the approval signatures and dates blank.
>
> I will return any package in which the clean and marked copies do not match, or in which a change log entry is not accounted for.
>
> **Attached:**
> - RA-SOP-014_R06_effective.docx
> - RA-SOP-001_R09_effective.pdf
> - RA-SOP-014_change_log.xlsx
> - Recall_Committee_decisions_2026-04-28.eml
> - MR-2026-01_mock_recall_report.pdf
> - Site_and_contact_roster_2026-05-04.xlsx
> - DC-F-003_R05_Document_Change_Request.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
