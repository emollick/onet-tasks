# Prompts for: Enter a divorce decree and property division

[Back to the assignment](README.md) · [all prompts of the study](../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Judges, Magistrate Judges, and Magistrates. Arbitrate, advise, adjudicate, or administer justice in a court of law. May sentence defendant in criminal cases according to government statutes or sentencing guidelines. May determine liability of defendant in civil cases. May perform wedding ceremonies.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Grant divorces and divide assets between spouses."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Write decisions on cases.
> - Read documents on pleadings and motions to ascertain facts and issues.
> - Award compensation for damages to litigants in civil cases in relation to findings by juries or by the court.
> - Research legal issues and write opinions on the issues.
> - Issue arrest warrants.
> - Impose restrictions upon parties in civil cases until trials can be held.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Norfolk, VA. When: November 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: laid-back.
> - Names for anyone who appears: Silvia Gonzales, Yasmin Simmons, John Crabtree, Diane Bergstrom, Elijah Dean, Douglas Silva, Svetlana Hicks, Roy Jenkins, Michelle Cole. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Judges, Magistrate Judges, and Magistrates. Arbitrate, advise, adjudicate, or administer justice in a court of law. May sentence defendant in criminal cases according to government statutes or sentencing guidelines. May determine liability of defendant in civil cases. May perform wedding ceremonies.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMO**
>
> **Elizabeth River Dispute Resolution**
>
> **To:** Judge Hicks  
> **From:** Michelle Cole, Case Manager  
> **Date:** Tuesday, November 10, 2026  
> **Re:** *Bergstrom v. Crabtree*, CL26-3417: final decree
>
> Judge,
>
> Both closing letters came in yesterday, so *Bergstrom* is all yours. The record is closed and nobody is asking for anything more.
>
> What we need from you:
>
> 1. **The final decree of divorce**, in Word, ready for endorsement. It should grant the divorce, rule on the points they left open (they're listed at the end of the stipulations), divide everything up, and pick up the terms they already agreed to. They waived a written opinion, so short findings inside the decree are plenty.
> 2. **Exhibit A, the equitable distribution schedule**, in Excel. Every item of property and debt, how you classified it, the value, who gets it, and how the totals come out. Please leave the formulas live. I know both lawyers will check your math, and it saves me a phone call.
>
> Counsel aren't sending drafts on this one. They'd both rather have it come from you.
>
> Leave the entry date and your signature line blank, and put in endorsement blocks for Ms. Simmons and Mr. Dean. I'll send it around to them, get it back to you to sign, and walk it over to the Clerk.
>
> I'd like to get it out to them by Friday the 20th, ahead of Thanksgiving. We're closed tomorrow for Veterans Day, so no rush tonight.
>
> In the folder:
>
> - 01 Consent order appointing you
> - 02 Joint stipulations
> - 03 J-1, the property and debt schedule
> - 04 The rest of the exhibits
> - 05 Transcript excerpts
> - 06 and 07 Closing letters, wife and husband
>
> There's coffee cake in the kitchen.
>
> Thanks,  
> Michelle  
> mcole@elizabethriverdr.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
