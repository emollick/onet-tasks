# Prompts for: Write the specification for a new filter media grade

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
> Occupation: Quality Control Systems Managers. Plan, direct, or coordinate quality assurance programs. Formulate quality control policies and control quality of laboratory and production efforts.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Participate in the development of product specifications."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review and update standard operating procedures or quality assurance manuals.
> - Review quality documentation necessary for regulatory submissions and inspections.
> - Analyze quality control test results and provide feedback and interpretation to production management or staff.
> - Identify quality problems or areas for improvement and recommend solutions.
> - Produce reports regarding nonconformance of products or processes, daily production quality, root cause analyses, or quality trends.
> - Communicate quality control information to all relevant organizational departments, outside vendors, or contractors.
> - Identify critical points in the manufacturing process and specify sampling procedures to be used at these points.
> - Document testing procedures, methodologies, or criteria.
> - Review statistical studies, technological advances, or regulatory standards and trends to stay abreast of issues in the field of quality control.
> - Generate and maintain quality control operating budgets.
> - Review and approve quality plans submitted by contractors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Watertown, NY. When: July 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: brisk.
> - Names for anyone who appears: Elijah Berry, Judith Scott, Donna Lopez, Jonathan Vandenberg, Carl Knight, Liam Adams, Charles Ray, Teresa Parker, Jeremy Romero. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Quality Control Systems Managers. Plan, direct, or coordinate quality assurance programs. Formulate quality control policies and control quality of laboratory and production efforts.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Judith Scott, Director of Quality <j.scott@kirbyfallspapers.com>  
> **To:** Elijah Berry, Quality Systems Manager <e.berry@kirbyfallspapers.com>  
> **Date:** Tuesday, July 14, 2026, 8:12 AM  
> **Subject:** FW: Stadler Ridge MR-1187, KF-2714, response due Friday
>
> Elijah,
>
> See below. I need two things by end of day Thursday:
>
> 1. **PS-2714 Rev 0**, the product specification for KF-2714, as a draft ready for signature. Word, on the FRM-0712 form, every section filled in.
> 2. **Stadler Ridge's response form (SRF-22)**, completed in their Excel file, every line answered, ready for Donna to send.
>
> Set the limits by QP-07-03, Runs 2 to 4 only. Where our data carries their number, take it. Where it doesn't, our number goes in the spec and the exception goes on their form, with a reason Charles can take to his design people.
>
> The spec stays in house. Only the form goes out. Jonathan, Carl and I sign Friday morning.
>
> PS-2690 is attached if you want to see a finished one.
>
> Judith
>
> ---
>
> **From:** Donna Lopez, Technical Sales <d.lopez@kirbyfallspapers.com>  
> **To:** Judith Scott  
> **Date:** Monday, July 13, 2026, 4:47 PM  
> **Subject:** Stadler Ridge MR-1187, KF-2714, response due Friday
>
> Judith,
>
> Charles Ray needs our comments on MR-1187 by Friday the 17th. He freezes it on the 24th and the first production order follows. He is fine with exceptions as long as each one has a number and a reason. Jonathan's summary and Liam's trial data are attached with the draft and the form.
>
> Donna
>
> **Attachments:**
> - MR-1187_Draft_A.pdf
> - SRF-22_Supplier_Response_MR-1187.xlsx
> - KF-2714_Development_Summary.docx
> - KF-2714_Trial_Data.xlsx
> - QP-07-03_Rev4_Setting_Specification_Limits.pdf
> - FRM-0712_Product_Specification_Form.docx
> - PS-2690_Rev3_Released.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
