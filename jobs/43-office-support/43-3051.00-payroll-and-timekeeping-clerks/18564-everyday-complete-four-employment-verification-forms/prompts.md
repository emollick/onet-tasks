# Prompts for: Complete four employment verification forms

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
> Occupation: Payroll and Timekeeping Clerks. Compile and record employee time and payroll data. May compute employees' time worked, production, and commission. May compute and post wages and deductions, or prepare paychecks.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Conduct verifications of employment."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Verify attendance, hours worked, and pay adjustments, and post information onto designated records.
> - Compute wages and deductions, and enter data into computers.
> - Process paperwork for new employees and enter employee information into the payroll system.
> - Prepare and balance period-end reports, and reconcile issued payrolls to bank statements.
> - Review time sheets, work charts, wage computation, and other information to detect and reconcile payroll discrepancies.
> - Record employee information, such as exemptions, transfers, and resignations, to maintain and update payroll records.
> - Issue and record adjustments to pay related to previous errors or retroactive increases.
> - Keep track of leave time, such as vacation, personal, and sick leave, for employees.
> - Compile employee time, production, and payroll data from time sheets and other records.
> - Keep informed about changes in tax and deduction laws that apply to the payroll process.
> - Complete time sheets showing employees' arrival and departure times.
> - Prepare and file payroll tax returns.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Columbus, OH. When: July 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: laid-back.
> - Names for anyone who appears: Caleb Lockhart, Nicholas Jacobs, Svetlana Stevens, Abigail Cole, Piotr Shaw, Evelyn West, Emma Dixon, Julie Gonzales, Carol Fernandez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Payroll and Timekeeping Clerks. Compile and record employee time and payroll data. May compute employees' time worked, production, and commission. May compute and post wages and deductions, or prepare paychecks.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Carol Fernandez <cfernandez@alumcreeksignawning.com>  
> **To:** Julie Gonzales <jgonzales@alumcreeksignawning.com>  
> **Date:** Tuesday, July 21, 2026, 8:52 AM  
> **Subject:** Four VOEs for Thursday
>
> Morning Julie,
>
> We've got four employment verifications in the pile from last week. Could you fill them out so I can sign them all in one go Thursday morning?
>
> - Nicholas Jacobs, mortgage, Abigail Cole at Darby Plains. He closes on the 31st, so if you're picking an order, his goes first.
> - Piotr Shaw, also Abigail at Darby Plains. He's the one who left us last October. Her cover sheet says what she wants for him, since he was on commission.
> - Svetlana Stevens, apartment, Evelyn West at Walnut Bend. It's the tax credit form.
> - Caleb Lockhart, child care assistance, Emma Dixon at Olentangy Family Resource.
>
> All four have their signed releases. The PDFs are fillable, so just type right into them. I ran the pay history and printed the profiles yesterday, and everything through the July 17 check is in there. Our VOE procedure is in the folder too, with the company info you'll need for the signature blocks.
>
> What I need back:
>
> 1. The four completed forms as PDFs, one per person, same file names with "_completed" on the end. Keep all the pages together. Leave my signature and the date for me.
> 2. The VOE log (Excel) with these four added. Use the date on each request as the date received. Leave the signed by and sent columns empty, I'll do those when they go out.
>
> I'll send them to the requesters myself once they're signed.
>
> Thanks!  
> Carol
>
> Carol Fernandez  
> Controller, Alum Creek Sign & Awning, Inc.  
> (614) 555-0142
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
