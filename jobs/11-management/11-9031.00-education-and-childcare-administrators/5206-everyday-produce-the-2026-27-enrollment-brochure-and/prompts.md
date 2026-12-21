# Prompts for: Produce the 2026-27 enrollment brochure and drop plan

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
> Occupation: Education and Childcare Administrators, Preschool and Daycare. Plan, direct, or coordinate academic or nonacademic activities of preschools or childcare centers and programs, including before- and after-school care.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write articles, manuals, and other publications and assist in the distribution of promotional literature about programs and facilities."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine allocations of funds for staff, supplies, materials, and equipment and authorize purchases.
> - Determine the scope of educational program offerings and prepare drafts of program schedules and descriptions to estimate staffing and facility requirements.
> - Review and evaluate new and current programs to determine their efficiency, effectiveness, and compliance with state, local, and federal regulations and recommend any necessary modifications.
> - Prepare and maintain attendance, activity, planning, accounting, or personnel reports and records for officials and agencies, or direct preparation and maintenance activities.
> - Review and interpret government codes and develop procedures to meet codes and to ensure facility safety, security, and maintenance.
> - Set educational standards and goals and help establish policies, procedures, and programs to carry them out.
> - Prepare and submit budget requests or grant proposals to solicit program funding.
> - Collect and analyze survey data, regulatory information, and demographic and employment trends to forecast enrollment patterns and the need for curriculum changes.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Cleveland, OH. When: February 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: exacting.
> - Names for anyone who appears: Dmitri Mendez, Earl Garcia, Shirley Hanson, Tamika Larson, Jack Marshall, Layla Nelson, Edward Castillo, Denise Hawkins, Gloria Vandenberg. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Education and Childcare Administrators, Preschool and Daycare. Plan, direct, or coordinate academic or nonacademic activities of preschools or childcare centers and programs, including before- and after-school care.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Shirley Hanson <shanson@walworthrunhouse.org>  
> **To:** Tamika Larson <tlarson@walworthrunhouse.org>  
> **Date:** Tuesday, February 10, 2026, 7:52 AM  
> **Subject:** FW: Children's Center brochure: printer date is set  
> **Attachments:** 8 files
>
> Tamika,
>
> Earl's note is below. I need two things from you by noon on Tuesday, February 17.
>
> 1. The 2026-27 brochure, in English: one two-page PDF, ready for the printer, built to their spec. It is for parents who have never been in our building. They should be able to see which program fits their child, what it costs, what the place is like and what to do next. Write it new. Use last year's for the panel order and nothing else. That copy read like our licensing file.
>
> 2. The drop plan, in Excel: every site on Earl's list, how many English and Spanish, who takes them and on what date. Both languages have to add up to the print run.
>
> Every price, fee and date comes from the tuition workbook. Every line marked Print Y goes in. No line marked N does. Everything else comes from the program notes. If it is in neither, leave it out. Follow the publication standards to the letter, required lines included.
>
> Edward translates into your layout once I sign off, so leave him room.
>
> I will check it against the workbook line by line. I expect to find nothing.
>
> Shirley
>
> ---------- Forwarded message ----------  
> **From:** Earl Garcia <egarcia@walworthrunhouse.org>  
> **To:** Shirley Hanson <shanson@walworthrunhouse.org>  
> **Date:** Monday, February 9, 2026, 4:31 PM  
> **Subject:** Children's Center brochure: printer date is set
>
> Shirley,
>
> Lakeshore has us booked. Both language files are due Wednesday, February 25, and the boxes come here Thursday, March 5. We are printing 2,250 English and 1,500 Spanish. Their spec is attached.
>
> The drop list is up to date as of today. How we set quantities and routes is on the second tab. Everything has to be out before the open house. The logo and the building drawing are attached too.
>
> Earl
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
