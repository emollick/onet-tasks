# Prompts for: Proofread eight jar label proofs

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
> Occupation: Prepress Technicians and Workers. Format and proof text and images submitted by designers and clients into finished pages that can be printed. Includes digital and photo typesetting. May produce printing plates.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Proofread and perform quality control of text and images."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Enter, position, and alter text size, using computers, to make up and arrange pages so that printed materials can be produced.
> - Perform "preflight" check of required font, graphic, text and image files to ensure completeness prior to delivery to printer.
> - Enter, store, and retrieve information on computer-aided equipment.
> - Select proper types of plates according to press run lengths.
> - Examine photographic images for obvious imperfections prior to plate making.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Springfield, MO. When: July 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Carol Butler, Tyrone Clark, Opal Peterson, Tiffany Young, Tunde Nakamura, Andrew Gibson, Thuy Campbell, Ann Medina, Scott West. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Prepress Technicians and Workers. Format and proof text and images submitted by designers and clients into finished pages that can be printed. Includes digital and photo typesetting. May produce printing plates.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Carol Butler <carol.butler@gallowaylabel.com>  
> **To:** Prepress  
> **Date:** Tuesday, July 14, 2026, 8:12 AM  
> **Subject:** FW: Redbud Ridge jar labels, 26-07318, ready to read
>
> Morning! Can you take this one today? It's the first read on all eight Redbud Ridge labels, words and pictures both, before Ann sees anything. Tiffany's note is below and everything she sent is attached.
>
> I need two things back by end of day:
>
> - the proof PDF with your marks on it, saved as 26-07318_RedbudRidge_Proof1_marked.pdf. Tunde will fix from that tomorrow morning.
> - the proof report (PR-7) filled in, same Excel file. Tiffany takes any questions for Ann straight off it.
>
> PP-07 is in there too if you want the house rules handy. Thanks!
>
> Carol
>
> ---------- Forwarded message ----------  
> **From:** Tiffany Young <tiffany.young@gallowaylabel.com>  
> **To:** Carol Butler  
> **Date:** Monday, July 13, 2026, 4:48 PM  
> **Subject:** Redbud Ridge jar labels, 26-07318, ready to read
>
> Hi Carol,
>
> Tunde's done with the first round on these. He built strawberry first and made the other seven from it. Proofs are due to Ann Medina Thursday at noon.
>
> Her copy sheet is rev 3. She called me Friday (7/10) with three changes that aren't in it, and Tunde has them:
>
> 1. New phone number on all eight: 417-555-0188
> 2. Blueberry story: they planted in 2011, not 2009
> 3. Apple butter: add allspice at the end of the ingredients, so it ends CINNAMON, CLOVES, ALLSPICE.
>
> Everything else is per the sheet.
>
> Tiffany
>
> **Attachments:**  
> 26-07318_RedbudRidge_Proof1.pdf  
> RedbudRidge_LabelCopy_rev3.xlsx  
> RedbudRidge_ArtKey.pdf  
> 26-07318_JobTicket.pdf  
> PP-07_ReadingLabelProofs.pdf  
> PR-7_ProofReport_26-07318.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
