# Prompts for: Price and schedule a water authority security design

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
> "Budget and schedule security design work."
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
> - Provide system design and integration recommendations.
> - Develop or review specifications for design or construction of security systems.
> - Outline system security criteria for pre-bid meetings with clients and companies to ensure comprehensiveness and appropriateness for implementation.
> - Monitor tapes or digital recordings to identify the source of losses.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Antonio, TX. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: friendly and a little scattered.
> - Names for anyone who appears: Charles Palmer, Isabella Perkins, Vincent Castillo, Kelly Foster, Doris Arnold, Caleb Powell, Kyle Mitchell, Thuy Whitfield, Virginia Gilbert. Email addresses use the employer's own invented domain.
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

> **Ticket SEC-0418**  
> **Opened:** Tuesday, August 11, 2026, by Virginia Gilbert, Security & Technology Group, Salado Fork Consulting Engineers  
> **Type:** Proposal support  
> **Needed by:** Tuesday, August 18, end of day  
> **Subject:** Hondo Creek Task Order 4, fee and design schedule
>
> Hi! Good news, Hondo Creek Regional Water Authority is finally ready for Task Order 4. It's the security design for eleven sites. Charles Palmer's request letter is attached, and I need you to build our fee and schedule for it. Kyle and I will read it Wednesday, and it goes to Charles on Friday the 21st.
>
> One Excel workbook, please, with three sheets:
>
> 1. **Fee exhibit.** Hours by task and rate classification, a lump sum for each phase, then Pecan Valley's structural quote and our expenses.
> 2. **Design schedule.** Notice to proceed through Board award, with dates and a bar chart.
> 3. **Assumptions and exclusions.**
>
> Charles liked the layout of what we sent for Task Order 3, so follow that (PDF attached). Set each sheet up to print cleanly, because his Board gets paper copies. If you keep working sheets for how you got the hours or the mileage, put them in a second workbook for Kyle and me. I do want to see that math.
>
> On the hours: please don't just scale up our Task Order 3 proposal. We went over on it, mostly in the 90% and 100% phases. The job cost export has the real hours for that job and two similar ones, so build from those.
>
> Oh, and Kelly Foster's email about site access matters for the survey weeks! Kyle is running this one, with Thuy and Caleb on surveys and design. Everybody's open hours are in the staffing file, so check that the dates work for the people we have. Rates are in Exhibit B.
>
> Charles gives his budget number in the letter. I'd like us to come in under it with an honest fee.
>
> Thank you!!  
> Virginia
>
> **Attachments (8):** HCRWA_TO4_request_letter.pdf, HCRWA_TO4_site_list.xlsx, Foster_site_access_email.eml, MSA_2024-06_Exhibit_B_rates.pdf, HCRWA_TO3_fee_and_schedule_as_sent.pdf, Job_cost_export_security_jobs.xlsx, Security_group_staffing_FY27.xlsx, Pecan_Valley_Structural_quote_26-131.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
