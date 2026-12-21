# Prompts for: Answer FDA's questions on a sling failure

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
> "Provide responses to regulatory agencies regarding product information or issues."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop regulatory strategies and implementation plans for the preparation and submission of new products.
> - Review all regulatory agency submission materials to ensure timeliness, accuracy, comprehensiveness, or compliance with regulatory standards.
> - Maintain current knowledge of relevant regulations, including proposed and final rules.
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
> - Where: Nashville, TN. When: September 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: warm.
> - Names for anyone who appears: Victoria Stone, Joshua Wood, Carmen Drummond, Willie Jones, Patrick Williams, Judith Arnold, Randy Esposito, Nancy Gray, Janet Castro. Email addresses use the employer's own invented domain.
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

> **From:** Nancy Gray <ngray@caneyforkpatienthandling.com>  
> **To:** Victoria Stone <vstone@tworiversdeviceservices.com>  
> **Cc:** Joshua Wood; Willie Jones  
> **Date:** Tuesday, September 15, 2026, 8:14 AM  
> **Subject:** FDA letter on our sling report: could you write the reply?
>
> Good morning Victoria,
>
> I hope you and everyone at Two Rivers had a good Labor Day. Thank you again for getting the original report in for us in July. You made a hard week easier.
>
> FDA has now written back about it (MDR 2026-00003, the resident who fell in Franklin). They have seven questions and want a written answer by October 2. Would you write our response letter? It should be ready for me to sign, dated September 22, and answer each item under their numbers. Please put the complaint line listing they want at the back as Attachment 1, and list whatever else we should enclose. One Word file is perfect.
>
> The sling got back to us on August 24, so Willie would like to send your letter in with the follow-up report on the 22nd and stay inside the 30 days. He will fill in the follow-up form from your letter, so you don't need to do that part. If I could have the letter by end of day Friday the 18th, I can read it over the weekend.
>
> Joshua has pulled together everything we have:
>
> - FDA's letter and the July report as filed
> - the lab's evaluation of the sling
> - the history record for the lot
> - the instructions that shipped with it
> - our CAPA file, with the decision on a field action
> - the facility's answers to Joshua's questions
> - our complaint log and shipments, exported yesterday
>
> Two requests. We treat our shipment quantities and our webbing supplier's name as confidential, so please mark them that way. And please be straightforward with them. I would rather they hear it plainly from us.
>
> Thank you so much. I'm grateful we have you.
>
> Warmly,  
> Nancy
>
> Nancy Gray, President  
> Caney Fork Patient Handling, Inc.  
> 418 Sparta Street, McMinnville, TN 37110  
> 931-555-0146
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
