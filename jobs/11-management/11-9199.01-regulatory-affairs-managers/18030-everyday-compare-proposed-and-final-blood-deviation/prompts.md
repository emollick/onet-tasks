# Prompts for: Compare proposed and final blood deviation reporting rule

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
> Occupation: Regulatory Affairs Managers. Plan, direct, or coordinate production activities of an organization to ensure compliance with regulations and standard operating procedures.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Maintain current knowledge of relevant regulations, including proposed and final rules."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop regulatory strategies and implementation plans for the preparation and submission of new products.
> - Review all regulatory agency submission materials to ensure timeliness, accuracy, comprehensiveness, or compliance with regulatory standards.
> - Provide responses to regulatory agencies regarding product information or issues.
> - Review materials such as marketing literature or user manuals to ensure that regulatory agency requirements are met.
> - Establish procedures or systems for publishing document submissions in hardcopy or electronic formats.
> - Establish regulatory priorities or budgets and allocate resources and workloads.
> - Develop and maintain standard operating procedures or local working practices.
> - Monitor regulatory affairs activities to ensure their alignment with corporate sustainability or green initiatives.
> - Monitor emerging trends regarding industry regulations to determine potential impacts on organizational processes.
> - Monitor regulatory affairs trends related to environmental issues.
> - Evaluate regulatory affairs aspects that are specifically green, such as the use of toxic substances in packaging, carbon footprinting issues, or green policy implementation.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Washington, DC. When: August 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: harried, written between meetings.
> - Names for anyone who appears: Luis Harris, Folake Friedman, Tyler Silva, Christopher Boyd, Jacob Estrada, Logan Hunt, Sandra Brown, Nathan Pierce, John Marshall. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Regulatory Affairs Managers. Plan, direct, or coordinate production activities of an organization to ensure compliance with regulations and standard operating procedures.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Sandra Brown, VP Quality and Regulatory Affairs  
> **To:** Logan Hunt, Regulatory Affairs Manager  
> **Date:** Monday, August 24, 2026, 11:52 AM  
> **Subject:** Side-by-side on the BPD final rule, for Thursday
>
> Logan,
>
> Between meetings so this is quick. FDA's final rule on deviation reporting came out on the 11th and they corrected it on Friday. Quality Council is Thursday and half the room still has the 2024 proposal in their heads. I heard "five days" twice this morning.
>
> I need our usual side-by-side, on the template:
>
> - Part 1: current reg, what FDA proposed, what they finalized, what moved between the two and why, and the date we have to be doing it. Cover everything that was proposed or finalized, including what they dropped. The final column should be the rule as corrected.
> - Part 2: what happened to each thing we asked for in our February 2025 letter. Folake and Luis both put a lot into that and they will ask.
> - Part 3: the dates that apply to us, in order.
>
> Jacob's hospital services people and Luis's collections managers will work from this without opening the Federal Register. So quote the reg text exactly, and keep the explanations in plain English.
>
> No implementation plan and no SOP list, please. That's the next step and I have Tyler starting on it.
>
> One Word file, to me by end of day Wednesday so I can read it on the train.
>
> In the folder:
>
> - proposed rule, 11/19/2024
> - final rule, 8/11/2026
> - correction, 8/21/2026
> - current Part 606 text (Tyler pulled it this morning)
> - our comment letter, 2/12/2025
> - the blank template, RA-F-014
>
> Thanks. Running.
>
> Sandra
>
> Sandra Brown  
> Potomac Valley Blood Services, Washington, DC  
> sbrown@potomacvalleyblood.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
