# Prompts for: Write referral letters and a family call sheet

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
> Occupation: School Psychologists. Diagnose and implement individual or schoolwide interventions or strategies to address educational, behavioral, or developmental issues that adversely impact educational functioning in a school. May address student learning and behavioral problems and counsel students or families. May design and implement performance plans, and evaluate performance. May consult with other school-based personnel.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Refer students and their families to appropriate community agencies for medical, vocational, or social services."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Report any pertinent information to the proper authorities in cases of child endangerment, neglect, or abuse.
> - Interpret test results and prepare psychological reports for teachers, administrators, and parents.
> - Maintain student records, including special education reports, confidential records, records of services provided, and behavioral data.
> - Compile and interpret students' test results, along with information from teachers and parents, to diagnose conditions and to help assess eligibility for special services.
> - Collect and analyze data to evaluate the effectiveness of academic programs and other services, such as behavioral management systems.
> - Design classes and programs to meet the needs of special students.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Spokane, WA. When: December 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: plain and specific.
> - Names for anyone who appears: Fatima Cook, Anna Dixon, Jonathan Hernandez, Lorraine Contreras, Keisha Hollis, Maria Lawson, Winona Gonzales, Lars Boudreaux, Vincent Vasquez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: School Psychologists. Diagnose and implement individual or schoolwide interventions or strategies to address educational, behavioral, or developmental issues that adversely impact educational functioning in a school. May address student learning and behavioral problems and counsel students or families. May design and implement performance plans, and evaluate performance. May consult with other school-based personnel.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Lorraine Contreras  
> **To:** Anna Dixon, School Psychologist, Inland Crest Health School Services (adixon@inlandcrest-health.org)  
> **Date:** Thursday, December 10, 2026, 8:47 PM  
> **Subject:** Vincent's referrals from Tuesday  
> **Attached:** power_shutoff_notice.jpg
>
> Hi Ms. Dixon,
>
> Thank you for the meeting on Tuesday. You said you would write up the referrals for Vincent. Can I have them by the end of the day Monday, December 14? Wednesday the 16th is my day off and I want to make all my calls then.
>
> This is what I need:
>
> 1. A letter to each place that needs one from you: the doctor, the counselor, and the state job program for students. Please put in what the school has seen so I don't have to explain it all over the phone.
>
> 2. One sheet for me, two pages at most. Who to call and in what order, the phone number and hours, how we get there on the bus, what to bring, and a second choice in case the first one doesn't work out. Please put the power bill help on there too. I attached a picture of the notice.
>
> Please pick the places from your agency list. They have to take Vincent's Apple Health plan and be taking new patients. We don't have a car. Wednesdays after school are best for appointments.
>
> Please leave his dad out of all of it. And Vincent wants the counseling part to go only to the counselor, like he said on Tuesday.
>
> I want to read the letters before they go out. If they look right I'll text you Monday night and your office can send them Tuesday.
>
> PDFs please, each letter in its own file and my sheet in its own file. I'll read them on my phone and print my sheet at the library.
>
> Thank you,  
> Lorraine Contreras  
> 509-555-0171
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
