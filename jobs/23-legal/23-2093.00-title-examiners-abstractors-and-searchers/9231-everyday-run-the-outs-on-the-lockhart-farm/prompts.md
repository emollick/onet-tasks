# Prompts for: Run the outs on the Lockhart farm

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
> Occupation: Title Examiners, Abstractors, and Searchers. Search real estate records, examine titles, or summarize pertinent legal or insurance documents or details for a variety of purposes. May compile lists of mortgages, contracts, and other instruments pertaining to titles by searching public and private records for law firms, real estate agencies, or title insurance companies.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Examine documentation such as mortgages, liens, judgments, easements, plat books, maps, contracts, and agreements to verify factors such as properties' legal descriptions, ownership, or restrictions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare and issue title commitments and title insurance policies, based on information compiled from title searches.
> - Examine individual titles to determine if restrictions, such as delinquent taxes, will affect titles and limit property use.
> - Prepare reports describing any title encumbrances encountered during searching activities and outlining actions needed to clear titles.
> - Prepare lists of all legal instruments applying to a specific piece of land and the buildings on it.
> - Copy or summarize recorded documents, such as mortgages, trust deeds, and contracts, that affect property titles.
> - Verify accuracy and completeness of land-related documents accepted for registration, preparing rejection notices when documents are not acceptable.
> - Read search requests to ascertain types of title evidence required and to obtain descriptions of properties and names of involved parties.
> - Retrieve and examine real estate closing files for accuracy and to ensure that information included is recorded and executed according to regulations.
> - Obtain maps or drawings delineating properties from company title plants, county surveyors, or assessors' offices.
> - Enter into record-keeping systems appropriate data needed to create new title records or to update existing ones.
> - Summarize pertinent legal or insurance details, or sections of statutes or case law from reference books for use in examinations or as proofs or ready reference.
> - Prepare real estate closing statements, using knowledge and expertise in real estate procedures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Philadelphia, PA. When: March 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: warm.
> - Names for anyone who appears: Lauren Novak, Terry Lockhart, Sharon Mendoza, Gregory Luna, Sergio Butler, Patrick Khoury, Mark Turner, Gabriel Black, Diana Hernandez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Title Examiners, Abstractors, and Searchers. Search real estate records, examine titles, or summarize pertinent legal or insurance documents or details for a variety of purposes. May compile lists of mortgages, contracts, and other instruments pertaining to titles by searching public and private records for law firms, real estate agencies, or title insurance companies.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Sharon Mendoza, Director of Land Protection <smendoza@wisterrunconservancy.org>  
> **To:** Gabriel Black, Title Examiner <gblack@wisterrunconservancy.org>  
> **Date:** Monday, March 16, 2026, 8:52 AM  
> **Subject:** Lockhart Farm: Exhibit A and what the family still owns
>
> Good morning Gabriel,
>
> Happy news: Terry Lockhart and his sister Lauren have said yes to donating an easement on the family farm in East Nantmeal. Thank you for getting the search ordered so quickly.
>
> Before anything goes to them, I need to know exactly what they own. Diana drafted the front section from the county tax cards, and the executor's deed just excepts prior conveyances "by deeds duly recorded", so somebody has to run the outs from the 1951 deed forward. The index run and copies are all in the folder.
>
> Could you please send me, by end of day Thursday the 19th:
>
> 1. **Diana's draft, completed (Word).** Fill in Exhibit A in our usual form: the base tracts and any added land in full, each exception still outstanding with its full courses and recording reference, then appurtenant rights, what the land is under and subject to, and the source of title. Please also correct the owners, acreage, UPI numbers and anything else in the draft that doesn't match the record, with your changes showing so Diana can see them.
> 2. **Acreage ledger (Excel).** Every conveyance in or out since 1951, with book and page, the acreage recited, the acreage you compute from the calls, and how well each description closes. Carry it down to the net, and tie that to the tax card acreage.
> 3. **Deed plot (PDF, one 11x17 sheet).** Drawn to scale from the calls, showing the base tracts, the added land, the outs and the power line strip. I'll have it on the table when we meet the family, and the appraiser will get a copy.
>
> Please don't write a new perimeter description. Our surveyor will do that in April, so work from the record calls. Roadbeds stay in the acreage.
>
> I'm so glad this one is in your hands. Thank you!
>
> Sharon
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
