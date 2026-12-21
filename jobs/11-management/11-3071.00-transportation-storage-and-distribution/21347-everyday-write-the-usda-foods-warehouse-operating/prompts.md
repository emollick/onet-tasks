# Prompts for: Write the USDA Foods warehouse operating procedure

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
> Occupation: Transportation, Storage, and Distribution Managers. Plan, direct, or coordinate transportation, storage, or distribution activities in accordance with organizational policies and applicable government laws or regulations. Includes logistics managers.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop and document standard and emergency operating procedures for receiving, handling, storing, shipping, or salvaging products or materials."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze all aspects of corporate logistics to determine the most cost-effective or efficient means of transporting products or supplies.
> - Analyze the financial impact of proposed logistics changes, such as routing, shipping modes, product volumes or mixes, or carriers.
> - Monitor inventory levels of products or materials in warehouses.
> - Establish or monitor specific supply chain-based performance measurement systems.
> - Prepare and manage departmental budgets.
> - Prepare management recommendations, such as proposed fee and tariff increases or schedule changes.
> - Advise sales and billing departments of transportation charges for customers' accounts.
> - Analyze expenditures and other financial information to develop plans, policies, or budgets for increasing profits or improving services.
> - Implement specific customer requirements, such as internal reporting or customized transportation metrics.
> - Maintain metrics, reports, process documentation, customer service logs, or training or safety records.
> - Examine invoices and shipping manifests for conformity to tariff and customs regulations.
> - Evaluate contractors or business partners for operational efficiency or safety or environmental performance records.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: El Paso, TX. When: May 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: warm.
> - Names for anyone who appears: Theresa Stewart, Graciela James, Kwame Begay, Robert Schmidt, Julia Roberts, Jeffrey Ivanova, Matthew Garrett, Mei Hill, Stephen Vargas. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Transportation, Storage, and Distribution Managers. Plan, direct, or coordinate transportation, storage, or distribution activities in accordance with organizational policies and applicable government laws or regulations. Includes logistics managers.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Graciela James, Executive Director, Rio Norte School Nutrition Cooperative  
> **To:** Stephen Vargas, DC Distribution Manager, Hueco Basin Foodservice, Inc. (svargas@huecobasinfoodservice.com)  
> **Cc:** Theresa Stewart; Mei Hill  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** Our operating procedure for the USDA Foods
>
> Hi Stephen,
>
> It was so good to walk the building with you last week. Mei came home talking about how tidy your freezer is, which from Mei is high praise.
>
> Now that the storage agreement is signed, the next piece is the written procedure for our USDA Foods at your El Paso DC: how your crew will receive, store, ship and, when it comes to that, salvage them, and what everyone does when something goes wrong. The first trucks arrive the week of July 6. Section 9 of Exhibit C lists what it has to cover. Last summer's freezer failure is on my board's mind, so please take particular care with that part. They will want to see that the lead on a quiet weekend night would know exactly what to do with a full house of our food.
>
> Could you send me the finished procedure as one Word document, in your own house format, with the storage plan, the blank forms and the emergency card at the back? It should be ready for signatures. Your leads will work from it every day, and I'll be handing the same copy to the state's reviewer on June 9, so I'd love to have it by Friday, May 22.
>
> I've attached Exhibit C and Mei's item list. Theresa kindly added the rest from your side: the building sheet with the call list, last July's incident report and temperature log, your current receiving procedure, and the WH-231 template your document control set up for this.
>
> Thank you, Stephen. Our nine districts feed a lot of children, and it's a comfort to know their food will be with you.
>
> Warmly,  
> Graciela
>
> Graciela James  
> Rio Norte School Nutrition Cooperative  
> 915-555-0184
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
