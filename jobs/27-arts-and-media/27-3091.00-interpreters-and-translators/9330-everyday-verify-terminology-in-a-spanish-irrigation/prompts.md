# Prompts for: Verify terminology in a Spanish irrigation manual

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
> Occupation: Interpreters and Translators. Interpret oral or sign language, or translate written text from one language into another.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Check translations of technical terms and terminology to ensure that they are accurate and remain consistent throughout translation revisions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compile terminology and information to be used in translations, including technical terms such as those for legal or medical material.
> - Refer to reference materials, such as dictionaries, lexicons, encyclopedias, and computerized terminology banks, as needed to ensure translation accuracy.
> - Compile information on content and context of information to be translated and on intended audience.
> - Check original texts or confer with authors to ensure that translations retain the content, meaning, and feeling of the original material.
> - Adapt software and accompanying technical documents to another language and culture.
> - Proofread, edit, and revise translated materials.
> - Read written materials, such as legal documents, scientific works, or news reports, and rewrite material into specified languages.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in western Nebraska. When: November 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Lori Ross, Bobby Tran, Agnieszka Gibson, Priya Coleman, Julie Reed, Kathleen Sanchez, Carolyn Tesfaye, Judy Cunningham, Zachary Sorensen. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Interpreters and Translators. Interpret oral or sign language, or translate written text from one language into another.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work Order TPR-26-1187**  
> Halvorsen Platte Industries, Inc., Irrigation Division, Bridgeport, Nebraska
>
> **Opened:** Monday, November 16, 2026  
> **Requested by:** Carolyn Tesfaye, Manager, Technical Publications (ctesfaye@halvorsenplatte.com)  
> **Assigned to:** Spanish Translation, Language Services  
> **Subject:** Terminology verification, OM-8200 Operator's Manual, Revision D, Spanish (Latin America)  
> **Required by:** Friday, November 20, 2026, end of day
>
> Please complete the terminology verification of the Spanish Revision D of the Meridian 8200 operator's manual. The vendor returned the translation on November 13. It must be correct and consistent in its terminology before Bobby Tran imports it for layout. The manual ships to our distributors in Mexico, Peru and Argentina.
>
> The check covers all 306 segments. The 100% matches from Revision C are included, because several approved terms have changed since that edition was published in March 2024. The panel software is also new in this revision, and the manual must show the display text as released in version 4.
>
> Kindly follow LI-07. The scope is terminology only; the vendor's style is accepted.
>
> Please return two files:
>
> 1. The corrected bilingual file, in the same .xlsx layout, with the status of every segment updated. Name it OM-8200_RevD_es-419_bilingual_verified.xlsx.
> 2. The completed terminology log on form TPF-12, as .xlsx. Name it OM-8200_RevD_es-419_TPF-12.xlsx. Julie Reed will use it to update the termbase, and I will send it to the vendor.
>
> **Attachments**
>
> - OM-8200_RevD_es-419_bilingual.xlsx
> - OM-8200_RevD_en-US.pdf (English manual, for context and figures)
> - HPI_Termbase_Irrigation_en-US_es-419_2026-11-16.xlsx
> - RidgeTouch_v4_UI_strings_en-US_es-419.csv
> - LI-07_Terminology_Verification.docx
> - TPF-12_Terminology_Log_blank.xlsx
>
> Thank you.
>
> Carolyn Tesfaye
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
