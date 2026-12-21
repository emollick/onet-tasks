# Prompts for: Prepare a job bid bulletin and notices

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
> Occupation: Human Resources Assistants, Except Payroll and Timekeeping. Compile and keep personnel records. Record data for each employee, such as address, weekly earnings, absences, amount of sales or production, supervisory reports, and date of and reason for termination. May prepare reports for employment records, file employment records, or search employee files and furnish information to authorized persons.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Arrange for advertising or posting of job vacancies and notify eligible workers of position availability."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Process, verify, and maintain personnel related documentation, including staffing, recruitment, training, grievances, performance evaluations, classifications, and employee leaves of absence.
> - Record data for each employee, including such information as addresses, weekly earnings, absences, amount of sales or production, supervisory reports on performance, and dates of and reasons for terminations.
> - Provide assistance in administering employee benefit programs and worker's compensation plans.
> - Gather personnel records from other departments or employees.
> - Examine employee files to answer inquiries and provide information for personnel actions.
> - Search employee files to obtain information for authorized persons and organizations, such as credit bureaus and finance companies.
> - Compile and prepare reports and documents pertaining to personnel activities.
> - Process and review employment applications to evaluate qualifications or eligibility of applicants.
> - Inform job applicants of their acceptance or rejection of employment.
> - Select applicants meeting specified job requirements and refer them to hiring personnel.
> - Request information from law enforcement officials, previous employers, and other references to determine applicants' employment acceptability.
> - Arrange for in-house and external training activities.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Albany, NY. When: June 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Alexander Castillo, Bruce Hoffman, Sandra Silva, Ravi Rodriguez, Diana Montgomery, Jesse Garrett, Adam Griffin, Christine Hughes, Regina Castro. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Human Resources Assistants, Except Payroll and Timekeeping. Compile and keep personnel records. Record data for each employee, such as address, weekly earnings, absences, amount of sales or production, supervisory reports, and date of and reason for termination. May prepare reports for employment records, file employment records, or search employee files and furnish information to authorized persons.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Diana Montgomery, Manager, Staffing Services, Helderberg Gas & Electric Corporation <dmontgomery@helderberg-ge.com>  
> **To:** Regina Castro, Human Resources Assistant <rcastro@helderberg-ge.com>  
> **Date:** Monday, June 8, 2026, 8:42 a.m.  
> **Subject:** Job Bid Bulletin 2026-12, posting Wednesday, June 10
>
> Good morning, Regina,
>
> Please prepare Job Bid Bulletin 2026-12 and the individual notices that go out with it. The bulletin will be posted on Wednesday, June 10, and it should cover all of the fully approved Local 618 requisitions in the attached report.
>
> I would appreciate having the following by the end of the day on Tuesday:
>
> 1. **The bulletin**, in Word and PDF, ready to print for the boards. It should have the cover sheet and one page for each posting, on our standard forms.
> 2. **The notices**, in one Word file with one notice to a page. These are for employees who have a Transfer Request in effect for a posted position and are eligible to bid, and for persons on the recall list whose rights reach one of the vacancies. Please date them June 10.
> 3. **The notice log**, in Excel, with the Cycle 12 entries added below those for Cycles 10 and 11. Please enter June 10 as the date sent and leave the certified mail number and initials columns blank. The mail room will complete them on Wednesday. Mr. Hoffman at the Local will receive a copy of these entries with the bulletin.
>
> I have attached the requisition report, the transfer request and recall files as of Friday afternoon, the classification specifications, the relevant articles of the Agreement, our posting procedure and the blank forms. You do not need to attach the postings to the notices; the mail room will enclose them.
>
> I will review everything first thing on Wednesday morning before it is released.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Diana Montgomery  
> Manager, Staffing Services  
> Helderberg Gas & Electric Corporation  
> 118 Quackenbush Street, Albany, NY 12207  
> (518) 555-0140
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
