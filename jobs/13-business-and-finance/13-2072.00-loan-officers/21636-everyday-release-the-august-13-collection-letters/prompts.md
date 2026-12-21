# Prompts for: Release the August 13 collection letters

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
> Occupation: Loan Officers. Evaluate, authorize, or recommend approval of commercial, real estate, or credit loans. Advise borrowers on financial status and payment methods. Includes mortgage loan officers and agents, collection analysts, loan servicing officers, loan underwriters, and payday loan officers.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Authorize or sign mail collection letters."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze applicants' financial status, credit, and property evaluations to determine feasibility of granting loans.
> - Approve loans within specified limits, and refer loan applications outside those limits to management for approval.
> - Submit applications to credit analysts for verification and recommendation.
> - Review loan agreements to ensure that they are complete and accurate according to policy.
> - Review and update credit and loan files.
> - Obtain and compile copies of loan applicants' credit histories, corporate financial statements, and other financial information.
> - Stay abreast of new types of loans and other financial services and products to better meet customers' needs.
> - Compute payment schedules.
> - Prepare reports to send to customers whose accounts are delinquent, and forward irreconcilable accounts for collector action.
> - Set credit policies, credit lines, procedures and standards in conjunction with senior managers.
> - Assist in selection of financial award candidates using electronic databases to certify loan eligibility.
> - Calculate amount of debt and funds available to plan methods of payoff and to estimate time for debt liquidation.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Providence, RI. When: August 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: exacting.
> - Names for anyone who appears: Ashley Bennett, Kathryn Schultz, Silvia Lee, Yolanda Kelly, Bernice Cox, Michelle Zhou, Josiah Black, Walter Petrov, Winona Lewis. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Loan Officers. Evaluate, authorize, or recommend approval of commercial, real estate, or credit loans. Advise borrowers on financial status and payment methods. Includes mortgage loan officers and agents, collection analysts, loan servicing officers, loan underwriters, and payday loan officers.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#servicing** | Wednesday, August 12, 2026
>
> **Kathryn Schultz** 5:06 PM  
> Josiah, tomorrow's collection letter run is yours. Letters dated August 13, on Silvia's 3:00 trip to the post office.
>
> **Silvia Lee** 5:11 PM  
> Files are in the run folder: Friday's past due report with the parties tab, cash posted through close today, servicing notes, the procedure, the letter forms, and the mail register. Sabor da Ilha's ACH came back this afternoon and that is in the cash file. Today's mail is all posted.
>
> **Kathryn Schultz** 5:14 PM  
> I want two files by noon.
>
> 1. `Letters_2026-08-13.docx`. Every letter we are mailing, finished and ready for ink, one per addressee, each on its own page, stacked in register order.
> 2. `Mail_Register_2026.xlsx`. Enter the August 13 run under July 30. All 19 loans on the report get an entry, mailed or held, and a held loan gets its reason. Mark off the certified labels.
>
> **Kathryn Schultz** 5:17 PM  
> To be clear about a few things:
>
> - Amounts are as of tomorrow, not Friday. A wrong figure in a default notice is our problem, not the borrower's.
> - The form wording stays as it is. The account paragraphs are yours, and I read every one. Say what the file shows, with dates and amounts, and stop there.
> - If someone should not be getting a letter, I do not want to find it in the stack.
> - Leave the signature lines blank. You sign after I have read them. I am in from 1:00 and will countersign whatever needs me.
>
> No cover memo. The register tells me what I need.
>
> **Silvia Lee** 5:19 PM  
> I'll print and stuff envelopes as soon as they are signed. The next unused label on the roll is the first blank line on the Certified Labels tab.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
