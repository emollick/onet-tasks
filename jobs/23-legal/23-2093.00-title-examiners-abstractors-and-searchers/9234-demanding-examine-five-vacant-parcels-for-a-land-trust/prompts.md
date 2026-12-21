# Prompts for: Examine five vacant parcels for a land trust

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You design work assignments that test how well someone does a real job. You know how work in each occupation is really done: what people are handed, what they hand back, what a seasoned professional notices and a hasty one misses. You build each assignment as a small folder of files, together with a private marking guide that a stranger could use to mark the work fairly.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Title Examiners, Abstractors, and Searchers. Search real estate records, examine titles, or summarize pertinent legal or insurance documents or details for a variety of purposes. May compile lists of mortgages, contracts, and other instruments pertaining to titles by searching public and private records for law firms, real estate agencies, or title insurance companies.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Examine individual titles to determine if restrictions, such as delinquent taxes, will affect titles and limit property use."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare and issue title commitments and title insurance policies, based on information compiled from title searches.
> - Examine documentation such as mortgages, liens, judgments, easements, plat books, maps, contracts, and agreements to verify factors such as properties' legal descriptions, ownership, or restrictions.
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
> - Where: Reno, NV. When: June 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Olga Miller, George Gordon, Tunde Reed, Yuki Price, Anita Welch, Sanjay Arnold, Sandra Pierce, Lucas Choi, Walter Espinoza. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 150 to 450 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, list marking criteria, hint that anything in the files is wrong, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds three to twelve files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific and a little untidy: reference numbers, dates, odd cases, enough rows or pages to feel like the real thing. Keep the total under 5 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/guide.json** is the private marking guide, described below.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **How hard**
>
> Aim for the hard end of this job's real work: the assignment that goes to the best person in the office, that would take a professional with ten years in the job one or two full days, and that most good professionals would not get entirely right. A very capable worker has already done hundreds of ordinary assignments like this one without a slip. They tie out totals, spot stale rates and find the rule tucked in an attachment every time, so traps like those prove nothing. You are writing the one that separates very good from the best.
>
> The difficulty has to come from the work itself. Use several of these, whichever this occupation really has:
> - **Scale.** More to take in, with the facts that matter spread across long or numerous files. More to produce: the whole drawing set, score, manuscript, program, model, filing or campaign at full professional size, not a sample of it.
> - **Parts that interact.** A choice in one place changes the right answer in others. The constraints do not all fit, so something has to give, and the worker must find the best trade-off and defend it.
> - **Knowledge the files do not contain.** Standards, methods, usual values, how things behave in practice, what a regulator, court, editor, patient or client will really accept. Rest at least a quarter of the points on this. Leave it out of the files, but use only what is well established, so a marker can be sure of it.
> - **Judgment.** Evidence that points more than one way, where the obvious professional response is wrong or incomplete, and the right call takes weighing.
> - **Craft.** Where the job makes something to be seen, heard, read or run, the finished thing must stand beside the best professional work of its kind.
>
> Build in three to six complications where people who do this job well still go wrong. At least two must need facts from different files, or from a file and expert knowledge, to be put together. Do not hint at them in the brief.
>
> It must still be fair and real. It is something that does happen in this job, one person can do it at a computer, and it is hard because the work is hard, not because the brief is vague, the files are broken or the answer is arbitrary. Apart from the complications, everything must be right. Work out the correct answers with code or careful reasoning, and check that they follow from the files and established professional knowledge alone.
>
> **The marking guide**
>
> key/guide.json has this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook and one-page memo'",  
>   "expert_hours": 12,  
>   "criteria": [  
>     {"id": "c1", "points": 12, "kind": "accuracy | judgment | completeness | craft",  
>      "test": "the one thing to check, under 20 words",  
>      "full": "what earns all the points, with the expected values",  
>      "partial": "what earns about half, or 'none' if it is all or nothing"}  
>   ],  
>   "fatal": ["a mistake that makes the work unusable however good the rest is"],  
>   "complications": ["each planted complication, where it is, and how a professional handles it"],  
>   "answers": "the right answers and how they are reached, with the key figures, so a marker need not rework them; also any acceptable alternatives"
> }
>
> - 10 to 14 criteria, whole-number points adding up to exactly 100.
> - Each criterion is one thing a marker can check by opening the work, with the expected value or finding spelled out.
> - At least 65 points go on substance: right answers, sound judgment, complications handled and, for work made to be seen, heard, read or run, how good it really is. At most 15 go on tidy presentation.
> - Give no points just for including a section, following the requested format, or anything else every worker would do.
> - Ask only for what the brief asks for or what a competent professional would take as given.
> - Write it for someone who does not know the trade.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone seeing only the brief and the inputs could earn every point. Check that guide.json parses and its points total 100. Then reply with the single word done.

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

> **From:** Sandra Pierce <spierce@huffakerlandservices.com>  
> **To:** Lucas Choi <lchoi@huffakerlandservices.com>  
> **Date:** Monday, June 22, 2026, 8:17 AM  
> **Subject:** FW: Espinoza parcels, Washoe Commons
>
> Lucas,
>
> This one is yours. Anita's note is below. The record copies, index run, tax printout and letters are in the folder.
>
> I need two files by Friday, June 26:
>
> 1. A memo to Anita in Word (.docx), ready for me to sign, seven pages at most. Start with which parcels to take and why. Then cover each parcel: whether the sellers can deliver title by July 31, whether her homes and ground leases can go there, and what she would still be carrying after closing. Cite document numbers. Her lawyer will check them. For each town lot you say yes to, put in a scaled sketch showing where the duplex goes.
> 2. An Excel workbook (.xlsx) with every tax, assessment and lien claim by parcel: the amount claimed, what stands against the land on July 31, who pays it, and why. Show whether the sale proceeds cover what the sellers have to pay.
>
> Work from the folder. Don't call the sellers, the creditors or the County. If you are relying on a rule of law, say which one.
>
> Sandra
>
> ---------- Forwarded message ----------  
> **From:** Anita Welch, Housing Director, Washoe Commons Community Land Trust  
> **Date:** Friday, June 19, 2026, 4:42 PM  
> **Subject:** Espinoza parcels
>
> Hi Sandra,
>
> We have a signed letter of intent on five vacant parcels owned by Walter Espinoza and his company. We can take all of them or only some. We have to name our choices by July 10 and close on July 31.
>
> Our grant requires at least eight homes from this purchase. The board has set a limit of \$300,000. That covers the price plus any back tax, assessment, lien or other one-time charge that ends up being ours, either at closing or because we build. The regular 2026-27 tax bills are in a different budget, so leave them out.
>
> George Gordon, who represents the sellers, sent a schedule of claims with his view of each one. I can't tell how much of it to rely on. Our site standards are attached too. They show what we plan to build on each parcel.
>
> Please tell us which parcels to take, what each would really cost us, and what has to happen before July 31. If eight homes won't fit within \$300,000, tell me how far off we are and what you would do about it.
>
> Thanks,  
> Anita
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
