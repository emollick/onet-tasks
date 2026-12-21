# Prompts for: Update the workstation application allowlist policy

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
> Occupation: Information Security Analysts. Plan, implement, upgrade, or monitor security measures for the protection of computer networks and information. Assess system vulnerabilities for security risks and propose and implement risk mitigation strategies. May ensure appropriate security controls are in place that will safeguard digital files and vital electronic infrastructure. May respond to computer security breaches and viruses.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Modify computer security files to incorporate new software, correct errors, or change individual access status."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop plans to safeguard computer files against accidental or unauthorized modification, destruction, or disclosure and to meet emergency data processing needs.
> - Monitor current reports of computer viruses to determine when to update virus protection systems.
> - Encrypt data transmissions and erect firewalls to conceal confidential information as it is being transmitted and to keep out tainted digital transfers.
> - Perform risk assessments and execute tests of data processing system to ensure functioning of data processing activities and security measures.
> - Document computer security and emergency measures policies, procedures, and tests.
> - Monitor use of data files and regulate access to safeguard information in computer files.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Francisco, CA. When: October 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: brisk.
> - Names for anyone who appears: Frances Matthews, Randy Kealoha, Maria Carter, Kelly Lynch, Michael Moreno, Evelyn Wheeler, Mason Sanders, Jin Martinez, Sean Nelson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Information Security Analysts. Plan, implement, upgrade, or monitor security measures for the protection of computer networks and information. Assess system vulnerabilities for security risks and propose and implement risk mitigation strategies. May ensure appropriate security controls are in place that will safeguard digital files and vital electronic infrastructure. May respond to computer security breaches and viruses.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WO-2026-0418: AppLocker policy v15**
>
> | | |
> |---|---|
> | **Raised** | Thu 15 Oct 2026, Evelyn Wheeler, IT & Security Manager |
> | **Assigned to** | Information Security Analyst |
> | **Due** | Mon 19 Oct, noon |
> | **Goes live** | Tue 20 Oct, evening window. Randy Kealoha imports it. |
>
> v14 of the workstation policy needs a round of changes. Follow SEC-STD-07.
>
> **Software**
> - PASS and JAGS are approved and have no rules yet.
> - R and RStudio move to the new releases. The old ones come off every laptop on the 20th.
> - WinSCP: Randy's temporary path rule goes. Write the proper rules.
> - FileZilla is retired. Take it out.
>
> **Fixes**
> - Randy rebuilt the APP-DataMgmt group on 8 Oct, so it has a new SID. Data Management has been blocked ever since.
> - Go through the block events for 1 to 14 Oct. Where approved software is being blocked for someone who should have it, fix the rule. Everything else stays blocked.
>
> **People**
> - Mason Sanders' contract ended 30 Sept. Remove his access.
> - Jin Martinez moved to Data Management on 5 Oct. His PyCharm exception goes.
> - Kelly Lynch, Maria Carter and Sean Nelson: see Frances Matthews' email.
>
> Group memberships in AD are already right. This ticket is the policy only.
>
> **Send back**
> 1. `SEC-AppLocker-Workstations_v15.xml`: the complete policy, ready to import over v14.
> 2. `AppLocker_Register.xlsx`: brought up to date for v15 (Rules, Exceptions, Block review, Change log).
>
> **Attached**
> - SEC-AppLocker-Workstations_v14.xml (current policy)
> - AppLocker_Register.xlsx
> - SEC-STD-07_Application_Allowlisting.pdf
> - AppLocker_Blocks_2026-10-01_to_2026-10-14.csv
> - New_Software_FileInfo.csv (Randy's Get-AppLockerFileInformation export for the new releases)
> - AD_Extract_2026-10-14.csv
> - RE_AppLocker_exceptions_for_October.eml
>
> Evelyn
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
