# Prompts for: Document a spinal-cord-injury patient's urologic history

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
> Occupation: Urologists. Diagnose, treat, and help prevent benign and malignant medical and surgical disorders of the genitourinary system and the renal glands.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Document or review patients' histories."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Order and interpret the results of diagnostic tests, such as prostate specific antigen (PSA) screening, to detect prostate cancer.
> - Prescribe medications to treat patients with erectile dysfunction (ED), infertility, or ejaculation problems.
> - Refer patients to specialists when condition exceeds experience, expertise, or scope of practice.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Riverside, CA. When: January 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Otis Hoffman, Caleb Oliver, Joshua Daniels, Jack Reid, Russell Rice, Amanda Armstrong, Jerry Huang, Brian Friedman, Sharon Novak. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Urologists. Diagnose, treat, and help prevent benign and malignant medical and surgical disorders of the genitourinary system and the renal glands.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Sharon Novak, MD, Chief Medical Officer <s.novak@mtrubidouxrehab.org>  
> **To:** Amanda Armstrong, MD, Neuro-Urology <a.armstrong@mtrubidouxrehab.org>  
> **Date:** Tuesday, January 20, 2026, 7:42 AM  
> **Subject:** Otis Hoffman, MRH-0047712: history for Thursday
>
> Amanda,
>
> Otis Hoffman is on your schedule as a new patient Friday, January 23, at 9:30. Dr. Reid referred him. He has T4 paraplegia and twelve years of urology care in Fresno, plus a urosepsis admission here in town last October. I have put him on Thursday's neurogenic bladder conference, so I need his history written before you meet him.
>
> Please review the attached records and complete the New Patient History on our form, NU-10. I want the finished document, ready to file, with all nineteen sections filled in.
>
> What I expect:
>
> - The whole room works from this one document. Nobody should have to open the Fresno packet to find a date, a dose or a pressure.
> - Anything that could hurt him in clinic or the procedure room goes in section 1, where the nurses will see it.
> - Reconcile the medications. Do not copy a list forward.
> - The records disagree in places. Follow the house rule on the form, and tell me which version you used and why.
> - Use the diary. Give me his actual volumes, leaks and pressures, not "leaks frequently."
> - History only. Examination, assessment and plan wait until you have seen him.
> - Five pages at most. The last one I was sent ran to eleven, and nobody read it.
>
> Send me one Word file, named Hoffman_NU-10_2026-01-23.docx, by 5:00 PM Wednesday. Sign the "prepared" line and leave the "reviewed with patient" line blank for Friday.
>
> Attached: Fresno urology records, the October discharge summary with CT, December notes from his PCP and Dr. Reid, culture results, his questionnaire, his three-day diary, Russell's intake call, and the blank form.
>
> Sharon
>
> Sharon Novak, MD  
> Chief Medical Officer  
> Mount Rubidoux Rehabilitation Hospital, Riverside, CA
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
