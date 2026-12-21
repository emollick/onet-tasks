# Prompts for: Check proposed findings against the hearing record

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
> Occupation: Judicial Law Clerks. Assist judges in court or by conducting research or preparing legal documents.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Research laws, court decisions, documents, opinions, briefs, or other information related to cases before the court."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare briefs, legal memoranda, or statements of issues involved in cases, including appropriate suggestions or recommendations.
> - Draft or proofread judicial opinions, decisions, or citations.
> - Review complaints, petitions, motions, or pleadings that have been filed to determine issues involved or basis for relief.
> - Keep abreast of changes in the law and inform judges when cases are affected by such changes.
> - Review dockets of pending litigation to ensure adequate progress.
> - Enter information into computerized court calendar, filing, or case management systems.
> - Coordinate judges' meeting and appointment schedules.
> - Prepare periodic reports on court proceedings, as required.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in eastern Oregon. When: April 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Brittany Carpenter, Isabella Kelly, Jessica Ferguson, Malia Petrov, Delia Alvarado, Janet Harrison, Arjun Fox, Astrid Brown, Tiffany Gordon. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Judicial Law Clerks. Assist judges in court or by conducting research or preparing legal documents.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Janet Harrison <janet.harrison@oha-bluemountain.us>  
> **To:** Astrid Brown <astrid.brown@oha-bluemountain.us>  
> **Date:** Monday, April 13, 2026, 7:48 AM  
> **Subject:** Sagehen Butte v. BLM, proposed findings
>
> Morning Astrid,
>
> Hope the pass was dry. Sagehen Butte is next up (the cows, the gate, the heater). I start writing Friday and I have to rule on every one of the parties' proposed findings, so I need them checked against the record first.
>
> Could you make me a table in Word? BLM's 24, then Sagehen's 23, keeping their numbers. For each one I'd like the finding as they wrote it, your call (supported, supported in part, not supported, or legal conclusion/argument), and what the record actually shows, with page and line or exhibit page. If part of it holds up, tell me which part. If their cite is off but the support is somewhere else, give me the right one. And please don't stop at what they cited. If something in the record cuts the other way, I want to see it there.
>
> Oh, and where one side's finding answers the other's, point me across.
>
> Where the witnesses just disagree, or it comes down to whether I believe somebody, give me both cites and leave it for me. A short list of those at the front would be lovely, half a page or so. Same with willfulness, that one's mine. No recommendation on who wins, please.
>
> Everything's attached: transcript, both exhibit sets, both filings, and my March 9 order, which has the transcript corrections and where A-5 and A-6 ended up. Cite the way the order does.
>
> Thursday end of day is fine. I'm at the dentist Wednesday afternoon, so if I sound strange, that's why.
>
> Thanks!  
> Janet
>
> Janet Harrison  
> Administrative Law Judge  
> Blue Mountain Hearings Office, Baker City  
> Office of Hearings and Appeals, U.S. Department of the Interior
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
