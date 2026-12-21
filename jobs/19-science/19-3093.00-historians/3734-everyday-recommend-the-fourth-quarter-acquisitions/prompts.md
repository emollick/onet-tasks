# Prompts for: Recommend the fourth-quarter acquisitions for the archive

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
> Occupation: Historians. Research, analyze, record, and interpret the past as recorded in sources, such as government and institutional records, newspapers and other periodicals, photographs, interviews, films, electronic media, and unpublished manuscripts, such as personal diaries and letters.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend actions related to historical art, such as which items to add to a collection or which items to display in an exhibit."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Organize data, and analyze and interpret its authenticity and relative significance.
> - Organize information for publication and for other means of dissemination, such as via storage media or the Internet.
> - Conduct historical research as a basis for the identification, conservation, and reconstruction of historic places and materials.
> - Present historical accounts in terms of individuals or social, ethnic, political, economic, or geographic groupings.
> - Research the history of a particular country or region, or of a specific time period.
> - Conduct historical research, and publish or present findings and theories.
> - Determine which topics to research, or pursue research topics specified by clients or employers.
> - Research and prepare manuscripts in support of public programming and the development of exhibits at historic sites, museums, libraries, and archives.
> - Trace historical development in a particular field, such as social, cultural, political, or diplomatic history.
> - Collect detailed information on individuals for use in biographies.
> - Edit historical society publications.
> - Translate or request translation of reference materials.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Hickory, NC. When: November 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Carlos Chavez, Sean Maldonado, Christian Wood, Delia Marshall, Nadia Cruz, Jacob McCoy, Joan Reynolds, Wei Harper, Samuel Kaplan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Historians. Research, analyze, record, and interpret the past as recorded in sources, such as government and institutional records, newspapers and other periodicals, photographs, interviews, films, electronic media, and unpublished manuscripts, such as personal diaries and letters.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Joan Reynolds <joan.reynolds@killianmossfurniture.com>  
> **To:** Christian Wood <christian.wood@killianmossfurniture.com>  
> **Date:** Tuesday, November 10, 2026, 8:52 AM  
> **Subject:** FW: Q4 acquisition offers, packet for November 19
>
> Christian,
>
> Wei's packet for the November 19 Collections Committee is below. Please write the staff recommendations on all twelve offers, as one Word document laid out like your Q3 report.
>
> For each offer, say what we should do, which collection it goes into if we take it, and why. If we should take only part of an offer, list the pieces to keep.
>
> The whole package has to fit what is left in the fund, so show the costs and the total. The Asheville auction is on December 5, before the committee meets again, so give them a top bid to approve.
>
> Delia Marshall chairs, and she and the members will vote from your document. They won't have the offer sheets in front of them.
>
> I need it by noon on Monday, November 16, so it can go out with the agenda.
>
> Joan
>
> ---------- Forwarded message ----------  
> **From:** Wei Harper <wei.harper@killianmossfurniture.com>  
> **To:** Joan Reynolds <joan.reynolds@killianmossfurniture.com>  
> **Date:** Monday, November 9, 2026, 4:17 PM  
> **Subject:** Q4 acquisition offers, packet for November 19
>
> Joan,
>
> The Q4 packet is ready. I have seen every piece in person, and the condition notes and cost figures are mine.
>
> Attached:
>
> - Q4-2026_Offer_Sheets.pdf: the twelve offers, one page each
> - Holdings_Export_2026-11-06.xlsx: everything we hold now
> - Fund_and_Storage_2026-11-06.xlsx: fund balance and free space
> - Collecting_Policy_and_Plan_2025-2028.docx
> - Q3-2026_Staff_Recommendations.docx: last quarter's report
>
> Wei Harper  
> Registrar, Design Archive & Heritage Collection  
> Killian-Moss Furniture Industries, Hickory, NC
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
