# Prompts for: Set modified property terms for almond huller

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
> Occupation: Insurance Underwriters. Review individual applications for insurance to evaluate degree of risk involved and determine acceptance of applications.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Decrease value of policy when risk is substandard and specify applicable endorsements or apply rating to ensure safe, profitable distribution of risks, using reference materials."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Examine documents to determine degree of risk from factors such as applicant health, financial standing and value, and condition of property.
> - Decline excessive risks.
> - Write to field representatives, medical personnel, or others to obtain further information, quote rates, or explain company underwriting policies.
> - Evaluate possibility of losses due to catastrophe or excessive insurance.
> - Review company records to determine amount of insurance in force on single risk or group of closely related risks.
> - Authorize reinsurance of policy when risk is high.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Bakersfield, CA. When: February 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Kavita Drummond, Robert Knight, Thuy Dubois, Maria Watkins, Janice Reed, Ryan Sorensen, Marcus Park, Bruce Patel, Martha Myers. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Insurance Underwriters. Review individual applications for insurance to evaluate degree of risk involved and determine acceptance of applications.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Kavita Drummond <kavita@posocreekprogram.com>  
> **To:** Maria Watkins <maria@posocreekprogram.com>  
> **Date:** Thursday, February 12, 2026, 8:17 AM  
> **Subject:** Lerdo Highline Hulling, terms please
>
> Morning Maria,
>
> Can you take Lerdo Highline? It's the almond huller out in Shafter that Robert Knight sent in, effective 3/15. I read Ryan's survey last night (well, most of it, then the dog got out) and I'm happy to write them. Just not the way they asked. Everybody wants replacement cost on everything, don't they. The good buildings can have it. The tired ones need lower limits, a rate that fits, and the right endorsements, and that old plant in McFarland needs all three.
>
> Everything's in the folder: application, statement of values, loss runs, the survey, our guide, and Robert's email on which recommendations are done. If he gives an invoice and a date, count it as done.
>
> Two things back from me to send on:
>
> 1. The rating worksheet in Excel. Every building, limit and rate step by step, with live formulas, because Bruce Patel wants to see how we got any number that's lower than his and I'd like to be able to walk Robert through it.
> 2. Form T-2 in Word, filled in. The blank is in there. That goes to Robert with the quote and Janice issues from it, so please write out the endorsement schedules in full. She shouldn't have to go digging in the survey.
>
> Keep the reasons on the T-2 short and polite, Robert will forward it straight to the insured.
>
> It's inside our authority, so nothing needs to go to Calloway Western. I'm in Tulare Monday and Tuesday. If both are in the folder by Wednesday I can look them over and get them to Robert before the weekend. Oh, and date the T-2 for the 18th.
>
> Thank you!! There are oranges in the kitchen, please take some.
>
> Kavita
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
